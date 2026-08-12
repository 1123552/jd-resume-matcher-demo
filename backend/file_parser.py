"""文件解析模块 — 解析 PDF / DOCX / TXT 文本内容。PDF 扫描件自动 AI OCR。"""
from __future__ import annotations

import io
import logging

from fastapi import UploadFile

logger = logging.getLogger(__name__)


async def _parse_pdf_ai_ocr(content: bytes) -> str:
    """PDF 扫描件 AI OCR 解析：PyMuPDF 转图片 → AI 视觉模型提取文字。"""
    try:
        import fitz  # PyMuPDF
    except ImportError:
        raise RuntimeError("PyMuPDF 未安装，无法进行 PDF 图片转换")

    doc = fitz.open(stream=io.BytesIO(content), filetype="pdf")
    pages_text = []
    ocr_errors = []

    for i in range(len(doc)):
        page = doc[i]
        pix = page.get_pixmap(dpi=150)
        img_bytes = pix.tobytes("png")
        logger.info(f"PDF 第 {i+1} 页转图片: {pix.width}x{pix.height}, {len(img_bytes)} bytes")

        # 调用 AI 视觉模型 OCR
        try:
            from ai import ocr_image_claude
            text = await ocr_image_claude(img_bytes)
            if text and text.strip():
                import re as _re
                text = _re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', text)
                text = text.strip()
            if text:
                pages_text.append(f"[第{i+1}页]\n{text}")
                logger.info(f"Claude OCR 成功解析第 {i+1} 页，提取 {len(text)} 字")
            else:
                ocr_errors.append(f"第 {i+1} 页 OCR 返回空")
                logger.warning(f"第 {i+1} 页 OCR 返回空")
        except Exception as e:
            err_msg = f"第 {i+1} 页 OCR 失败: {type(e).__name__}: {e}"
            ocr_errors.append(err_msg)
            logger.warning(err_msg)

    doc.close()

    if pages_text:
        logger.info(f"AI OCR 完整解析 PDF，共 {len(pages_text)} 页")
        result = "\n\n".join(pages_text)
        if ocr_errors:
            result += f"\n\n⚠️ 部分页面解析警告:\n" + "\n".join(ocr_errors)
        return result

    # OCR 全部失败，尝试直接提取 PDF 内嵌 JPEG 重试
    logger.warning("所有页面 OCR 失败，尝试直接提取 PDF 内嵌 JPEG...")
    try:
        import re as _re
        jpegs = _re.findall(rb'stream\r?\n(\xff\xd8.*?)\r?\nendstream', content, _re.DOTALL)
        if jpegs:
            from ai import ocr_image_claude
            all_text = []
            for idx, jpeg_bytes in enumerate(jpegs[:4]):
                t = await ocr_image_claude(jpeg_bytes)
                if t and t.strip():
                    all_text.append(t.strip())
                    logger.info(f"JPEG Claude OCR 成功：第{idx+1}张图, {len(t)}字")
            if all_text:
                return "\n\n".join(all_text)
    except Exception as e:
        logger.warning(f"JPEG直接提取也失败: {e}")

    raise RuntimeError(
        f"PDF 扫描件无法解析（AI OCR 被安全过滤或内容为空）。"
        f"建议：将简历内容直接复制粘贴到文本框中。\n" + "\n".join(ocr_errors)
    )


async def parse_pdf(file: UploadFile) -> str:
    """解析 PDF 文件内容。三层回退：pdfplumber → PyPDF2 → AI OCR。"""
    # 一开始就读取全部内容，避免后续流耗尽
    content = await file.read()
    filename = file.filename or "unknown.pdf"
    logger.info(f"解析 PDF: {filename}, {len(content)} bytes")

    # 第 1 层: pdfplumber（对中文/表格支持更好）
    try:
        import pdfplumber
        with pdfplumber.open(io.BytesIO(content)) as pdf:
            pages = []
            for page in pdf.pages:
                text = page.extract_text()
                if text and text.strip():
                    pages.append(text.strip())
            if pages:
                logger.info(f"pdfplumber 成功解析 PDF，{len(pages)} 页")
                return "\n".join(pages)
    except ImportError:
        logger.info("pdfplumber 未安装，回退 PyPDF2")
    except Exception as e:
        logger.warning(f"pdfplumber 解析失败，回退 PyPDF2: {e}")

    # 第 2 层: PyPDF2
    try:
        import PyPDF2
        reader = PyPDF2.PdfReader(io.BytesIO(content))
        pages = []
        for page in reader.pages:
            text = page.extract_text()
            if text and text.strip():
                pages.append(text.strip())
        if pages:
            logger.info(f"PyPDF2 成功解析 PDF，{len(pages)} 页")
            return "\n".join(pages)
    except ImportError:
        logger.warning("PyPDF2 未安装")
    except Exception as e:
        logger.warning(f"PyPDF2 解析也失败: {e}")

    # 第 3 层: AI OCR（扫描件/图片型 PDF）
    logger.info("文字提取均无结果，切换 AI OCR 模式解析扫描件")
    return await _parse_pdf_ai_ocr(content)


async def parse_docx(file: UploadFile) -> str:
    """解析 DOCX / DOC 文件内容。"""
    raw = await file.read()
    # 先尝试 DOCX（ZIP 格式）
    try:
        from docx import Document
        doc = Document(io.BytesIO(raw))
        paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
        # 也提取表格里的文字
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        paragraphs.append(cell.text.strip())
        text = "\n".join(paragraphs)
        if text.strip():
            return text
    except Exception:
        pass  # 不是标准 DOCX，继续尝试其他方式

    # 尝试直接提取可读文本（兼容 .doc / 损坏的 DOCX）
    try:
        # 尝试用 striprtf 或直接解码可见字符
        decoded = raw.decode('utf-8', errors='ignore')
        # 去掉二进制乱码，只保留可打印中文和ASCII
        import re
        cleaned = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', decoded)
        # 提取中文和常见标点
        lines = [l.strip() for l in cleaned.split('\n') if l.strip()]
        chinese_lines = [l for l in lines if re.search(r'[\u4e00-\u9fff]', l)]
        if len(chinese_lines) >= 5:
            return "\n".join(chinese_lines[:200])
    except Exception:
        pass

    # 最后兜底：用 AI OCR 当作图片处理（对某些 WPS 格式有效）
    try:
        text = await _parse_pdf_ai_ocr(raw)  # 借用 OCR 逻辑
        if text and len(text.strip()) > 20:
            return text
    except Exception:
        pass

    raise RuntimeError("DOCX/DOC 解析失败：文件可能损坏、加密或为不支持的格式，请另存为 .txt 或 .pdf 后重新上传")


async def parse_txt(file: UploadFile) -> str:
    """解析 TXT 文件内容。"""
    content = await file.read()
    return content.decode("utf-8", errors="ignore")


async def parse_upload(file: UploadFile) -> str:
    """根据文件类型解析上传文件，返回纯文本。"""
    filename = (file.filename or "").lower()
    if filename.endswith(".pdf"):
        return await parse_pdf(file)
    elif filename.endswith(".docx"):
        return await parse_docx(file)
    elif filename.endswith(".txt"):
        return await parse_txt(file)
    else:
        # 默认当 txt 处理
        return await parse_txt(file)
