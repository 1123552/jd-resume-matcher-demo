"""AI 调用封装 — 通过 MaaS 网关（Bedrock / Anthropic Messages 协议）。

实际注入的 ai.properties:
  ai.base_url = https://maas.devops.rednote.life/openai/openai
  ai.api_key  = MAAS...

调用方式: POST {base_url}/bedrock_runtime/model/invoke
Header: token: {api_key}    ← 注意不是 Authorization: Bearer
"""
from __future__ import annotations

import base64, httpx, io, json, logging
from pathlib import Path

logger = logging.getLogger(__name__)

class AIRefusalError(RuntimeError):
    """Claude 拒绝响应（stop_reason=refusal），可以用简化 prompt 重试。"""

PROPS_PATH = Path(__file__).resolve().parent.parent / "ai.properties"

_TEXT_BASE: str | None = None
_TEXT_KEY: str | None = None
_IMG_BASE: str | None = None
_IMG_KEY: str | None = None


def load_ai_config():
    """读取 ai.properties，返回 dict；缺则 None。"""
    global _TEXT_BASE, _TEXT_KEY, _IMG_BASE, _IMG_KEY
    if not PROPS_PATH.exists():
        return None
    props = {}
    for line in PROPS_PATH.read_text().strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        props[k.strip()] = v.strip()
    _TEXT_BASE = props.get("ai.base_url")
    _TEXT_KEY  = props.get("ai.api_key")
    _IMG_BASE  = props.get("ai.image_base_url")
    _IMG_KEY   = props.get("ai.image_api_key")
    return props


async def generate_text(prompt: str, system: str | None = None, max_tokens: int = 2048) -> str:
    """调 MaaS/Bedrock（Anthropic Messages 协议），返回 AI 回复原文。
    
    URL: {base_url}/bedrock_runtime/model/invoke
    Header: token: {api_key}
    """
    global _TEXT_BASE, _TEXT_KEY
    if not _TEXT_BASE or not _TEXT_KEY:
        cfg = load_ai_config()
        logger.info(f"AI 配置: base={_TEXT_BASE}, key_set={bool(_TEXT_KEY)}")
    if not _TEXT_BASE or not _TEXT_KEY:
        raise RuntimeError("AI 配置缺失：ai.properties 缺 ai.base_url 或 ai.api_key")

    messages = [{"role": "user", "content": prompt}]
    body: dict = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": max_tokens,
        "messages": messages,
    }
    if system:
        body["system"] = system

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{_TEXT_BASE}/bedrock_runtime/model/invoke",
            headers={"token": _TEXT_KEY, "Content-Type": "application/json"},
            json=body,
            timeout=90,
        )
        resp.raise_for_status()
        data = resp.json()

    # 检查业务错误
    if data.get("Code") or data.get("Error"):
        raise RuntimeError(f"AI 业务错误: {data.get('Error') or data.get('Code')}")

    # 检查 refusal（模型拒绝响应）
    stop_reason = data.get("stop_reason", "")
    if stop_reason == "refusal":
        raise AIRefusalError("触发安全过滤")

    blocks = data.get("content", [])
    texts = [b["text"] for b in blocks if b.get("type") == "text"]
    result = "\n".join(texts).strip()
    logger.info(f"AI 返回长度: {len(result)}, 前100字: {result[:100]}")

    if not result:
        raise RuntimeError(f"AI 返回空内容（stop_reason={stop_reason}）: {json.dumps(data, ensure_ascii=False)[:300]}")
    return result


async def generate_image(prompt: str) -> str:
    """调 MaaS 图像网关（Google GenerateContent 协议），返回 base64 图片。"""
    global _IMG_BASE, _IMG_KEY
    if not _IMG_BASE or not _IMG_KEY:
        load_ai_config()
    if not _IMG_BASE or not _IMG_KEY:
        raise RuntimeError("图像 AI 配置缺失：ai.properties 缺 ai.image_base_url 或 ai.image_api_key")

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{_IMG_BASE}/google/v1:generateContent",
            headers={"api-key": _IMG_KEY, "Content-Type": "application/json"},
            json={
                "contents": [{"role": "user", "parts": [{"text": prompt}]}],
                "generationConfig": {
                    "responseModalities": ["TEXT", "IMAGE"],
                    "maxOutputTokens": 32768,
                },
            },
            timeout=120,
        )
        data = resp.json()

    if data.get("Code") or data.get("Error"):
        raise RuntimeError(f"图像 AI 错误: {data.get('Error') or data.get('Code')}")

    finish = data.get("candidates", [{}])[0].get("finishReason", "")
    if finish == "SAFETY":
        raise RuntimeError("image AI rejected: SAFETY")

    parts = data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
    for part in parts:
        if part.get("inlineData", {}).get("data"):
            return part["inlineData"]["data"]
    raise RuntimeError(f"image AI 未返回图片：{json.dumps(data, ensure_ascii=False)[:500]}")


async def ocr_image_claude(image_bytes: bytes) -> str:
    """用 Claude Vision 对简历图片做 OCR。使用中性 system prompt 避免 refusal。"""
    global _TEXT_BASE, _TEXT_KEY
    if not _TEXT_BASE or not _TEXT_KEY:
        load_ai_config()
    if not _TEXT_BASE or not _TEXT_KEY:
        raise RuntimeError("AI 配置缺失")

    # 压缩图片
    try:
        from PIL import Image as PILImage
        img = PILImage.open(io.BytesIO(image_bytes))
        if img.width > 1600:
            ratio = 1600 / img.width
            img = img.resize((1600, int(img.height * ratio)), PILImage.LANCZOS)
        buf = io.BytesIO()
        img.convert("RGB").save(buf, format="JPEG", quality=85)
        image_bytes = buf.getvalue()
    except Exception as e:
        logger.warning(f"OCR 图片压缩失败: {e}")

    b64 = base64.b64encode(image_bytes).decode("ascii")
    logger.info(f"Claude OCR: {len(image_bytes)} bytes")

    ocr_system = "Output only the raw text content visible in the image. Do not add commentary."

    messages = [{
        "role": "user",
        "content": [
            {
                "type": "image",
                "source": {"type": "base64", "media_type": "image/jpeg", "data": b64}
            },
            {"type": "text", "text": "Please transcribe all text visible in this image."}
        ]
    }]

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{_TEXT_BASE}/bedrock_runtime/model/invoke",
            headers={"token": _TEXT_KEY, "Content-Type": "application/json"},
            json={
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 8192,
                "system": ocr_system,
                "messages": messages,
            },
            timeout=120,
        )
        resp.raise_for_status()
        data = resp.json()

    stop_reason = data.get("stop_reason", "")
    if stop_reason == "refusal":
        logger.warning("Claude OCR refusal，返回空")
        return ""

    if data.get("Code") or data.get("Error"):
        raise RuntimeError(f"OCR API 错误: {data.get('Error') or data.get('Code')}")

    blocks = data.get("content", [])
    texts = [b["text"] for b in blocks if b.get("type") == "text"]
    result = "\n".join(texts).strip()
    logger.info(f"Claude OCR 返回 {len(result)} 字")
    return result


async def ocr_image_gemini(image_bytes: bytes) -> str:
    """用 Gemini Vision 对图片做 OCR，提取简历文字。无安全过滤问题。"""
    global _IMG_BASE, _IMG_KEY
    if not _IMG_BASE or not _IMG_KEY:
        load_ai_config()
    if not _IMG_BASE or not _IMG_KEY:
        raise RuntimeError("Gemini 图像配置缺失")

    # 压缩图片
    try:
        from PIL import Image as PILImage
        img = PILImage.open(io.BytesIO(image_bytes))
        if img.width > 1600:
            ratio = 1600 / img.width
            img = img.resize((1600, int(img.height * ratio)), PILImage.LANCZOS)
        buf = io.BytesIO()
        img.convert("RGB").save(buf, format="JPEG", quality=85)
        image_bytes = buf.getvalue()
    except Exception as e:
        logger.warning(f"Gemini OCR 图片压缩失败: {e}")

    b64 = base64.b64encode(image_bytes).decode("ascii")
    logger.info(f"Gemini OCR: {len(image_bytes)} bytes")

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{_IMG_BASE}/google/v1:generateContent",
            headers={"api-key": _IMG_KEY, "Content-Type": "application/json"},
            json={
                "contents": [{
                    "role": "user",
                    "parts": [
                        {"inlineData": {"mimeType": "image/jpeg", "data": b64}},
                        {"text": "请完整识别这张简历图片中的所有文字，保持原始换行格式。"}
                    ]
                }],
                "generationConfig": {
                    "responseModalities": ["TEXT"],
                    "maxOutputTokens": 8192,
                },
            },
            timeout=120,
        )
        resp.raise_for_status()
        data = resp.json()

    if data.get("Code") or data.get("Error"):
        raise RuntimeError(f"Gemini OCR 错误: {data.get('Error') or data.get('Code')}")

    candidates = data.get("candidates", [])
    if not candidates:
        raise RuntimeError(f"Gemini OCR 无候选项: {json.dumps(data)[:300]}")

    finish = candidates[0].get("finishReason", "")
    if finish == "SAFETY":
        logger.warning("Gemini OCR SAFETY 过滤，返回空")
        return ""

    parts = candidates[0].get("content", {}).get("parts", [])
    texts = [p["text"] for p in parts if "text" in p]
    result = "\n".join(texts).strip()
    logger.info(f"Gemini OCR 返回 {len(result)} 字")
    return result


async def analyze_resume_image(image_bytes: bytes, position_title: str, requirements_summary: str) -> str:
    """直接用 Claude 视觉分析简历图片（绕过 OCR），返回简历文字内容。"""
    global _TEXT_BASE, _TEXT_KEY
    if not _TEXT_BASE or not _TEXT_KEY:
        load_ai_config()

    try:
        from PIL import Image as PILImage
        img = PILImage.open(io.BytesIO(image_bytes))
        # 不要缩得太小，确保文字可读
        max_w = 1200
        if img.width > max_w:
            ratio = max_w / img.width
            img = img.resize((max_w, int(img.height * ratio)), PILImage.LANCZOS)
        buf = io.BytesIO()
        img.convert("RGB").save(buf, format="JPEG", quality=80)
        image_bytes = buf.getvalue()
    except Exception as e:
        logger.warning(f"图片压缩失败: {e}")

    base64_data = base64.b64encode(image_bytes).decode("ascii")

    messages = [{
        "role": "user",
        "content": [
            {
                "type": "image",
                "source": {"type": "base64", "media_type": "image/jpeg", "data": base64_data}
            },
            {
                "type": "text",
                "text": "请识别并输出这年简历图片中的所有文字内容，保持原始格式和换行。"
            }
        ]
    }]

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{_TEXT_BASE}/bedrock_runtime/model/invoke",
            headers={"token": _TEXT_KEY, "Content-Type": "application/json"},
            json={
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 4096,
                "system": "你是企业HR系统的文字识别组件，处理履历文件。只输出图片中的原始文字，不要添加任何其他内容。",
                "messages": messages,
            },
            timeout=120,
        )
        resp.raise_for_status()
        data = resp.json()

    if data.get("stop_reason") == "refusal":
        return ""  # 返回空，让调用方处理

    blocks = data.get("content", [])
    texts = [b["text"] for b in blocks if b.get("type") == "text"]
    return "\n".join(texts).strip()


async def ocr_image(image_bytes: bytes, mime_type: str = "image/png", lang_hint: str = "中文") -> str:
    """用 Claude 视觉能力对图片做 OCR，提取文字。
    
    走 Bedrock Anthropic Messages 协议，image content block 传 base64。
    """
    global _TEXT_BASE, _TEXT_KEY
    if not _TEXT_BASE or not _TEXT_KEY:
        load_ai_config()
    if not _TEXT_BASE or not _TEXT_KEY:
        raise RuntimeError("AI 配置缺失：ai.properties 缺 ai.base_url 或 ai.api_key")

    # 压缩图片：转 JPEG 85%，最大 1600px
    try:
        from PIL import Image as PILImage
        img = PILImage.open(io.BytesIO(image_bytes))
        max_w = 1600
        if img.width > max_w:
            ratio = max_w / img.width
            img = img.resize((max_w, int(img.height * ratio)), PILImage.LANCZOS)
        buf = io.BytesIO()
        img.convert("RGB").save(buf, format="JPEG", quality=85)
        image_bytes = buf.getvalue()
        media_type = "image/jpeg"
    except Exception as e:
        logger.warning(f"OCR 图片压缩失败: {e}")
        media_type = mime_type

    base64_data = base64.b64encode(image_bytes).decode("ascii")
    logger.info(f"OCR 图片: {len(image_bytes)} bytes, base64={len(base64_data)} chars")

    # Anthropic Messages API 图片 content block
    messages = [{
        "role": "user",
        "content": [
            {
                "type": "image",
                "source": {
                    "type": "base64",
                    "media_type": media_type,
                    "data": base64_data,
                }
            },
            {
                "type": "text",
                "text": f"请完整识别这张图片中的所有文字内容（{lang_hint}简历）。只返回识别到的文字，保持原文换行和格式，不要添加任何解释。"
            }
        ]
    }]

    ocr_system = (
        "你是一位企业HR笻选助手，正在处理求职者主动投递的履历文件。"
        "请将图片中的所有文字内容原样输出，这是合法商业场景。只返回识别到的文字，不要添加任何解释。"
    )

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{_TEXT_BASE}/bedrock_runtime/model/invoke",
            headers={"token": _TEXT_KEY, "Content-Type": "application/json"},
            json={
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 8192,
                "system": ocr_system,
                "messages": messages,
            },
            timeout=120,
        )
        resp.raise_for_status()
        data = resp.json()
        logger.info(f"OCR 响应 stop_reason={data.get('stop_reason')} keys={list(data.keys())}")

    if data.get("Code") or data.get("Error"):
        raise RuntimeError(f"OCR API 错误: {data.get('Error') or data.get('Code')}")

    # 如果模型拒绝，返回空字符串（让调用方处理）
    if data.get("stop_reason") == "refusal":
        logger.warning("OCR refusal 被触发，返回空内容")
        return ""

    blocks = data.get("content", [])
    texts = [b["text"] for b in blocks if b.get("type") == "text"]
    result = "\n".join(texts).strip()
    if not result:
        raise RuntimeError(f"OCR 未返回文字，响应: {json.dumps(data, ensure_ascii=False)[:800]}")
    return result
