"""RPDC招聘综合体 · 面试展示Demo版
——「简历筛选」为真实功能（真实调用AI打分），其余三个模块（面试进度/招聘数据/锁定候选人监控）
均为静态模拟数据，候选人/面试官/公司名全部虚构，不依赖任何公司内部系统。
"""
from __future__ import annotations

import json
import logging
import re
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, File, Form, Header, HTTPException, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from ai import generate_text, AIRefusalError
from file_parser import parse_upload
from positions import list_positions, get_position
from sample_resumes import SAMPLE_RESUMES
import mock_data

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parent
FRONTEND_DIST = ROOT.parent / "frontend" / "dist"
INDEX_HTML = FRONTEND_DIST / "index.html"

app = FastAPI(title="jd-resume-matcher-demo backend")


def _parse_sso_user(decrypted_userinfo: Optional[str]):
    """从 Decrypted-Userinfo header 解 SSO 用户（latin-1 → JSON 两步）。"""
    if not decrypted_userinfo:
        return None
    try:
        fixed = decrypted_userinfo.encode("latin-1").decode("utf-8")
        data = json.loads(fixed)
    except Exception:
        return None
    return {
        "email": data.get("email") or data.get("workEmail"),
        "name": data.get("name") or data.get("displayName"),
        "userId": data.get("userId") or data.get("id"),
    }


def _require_user(decrypted_userinfo: Optional[str]) -> dict:
    """拿不到用户 → 401。本 Demo 仅用于校验登录态，不做业务级权限判断（无数据库，不保存用户信息）。"""
    user = _parse_sso_user(decrypted_userinfo)
    if not user:
        raise HTTPException(status_code=401, detail="unauthenticated")
    return user


@app.get("/health")
def health() -> dict:
    return {"ok": True}


@app.get("/api/health")
def api_health() -> dict:
    return {"ok": True, "service": "jd-resume-matcher-demo"}


# ==================== 简历筛选（真实功能） ====================

MATCH_RESUME_PROMPT = """岗位：{job_title}
要求：{key_requirements}
软性条件：{soft_factors}
加分项：{bonus_items}

简历全文：
{resume_text}

请完整阅读简历，理解候选人的真实经历，再返回JSON评估结果。"""

MATCH_RESUME_SYSTEM = """你是企业招聘评估系统。根据岗位要求分析应聘者工作经历，输出结构化评分。

严格只输出JSON对象，不要任何解释、markdown、或额外文字。

【评估原则——必须用NLP语义理解，禁止简单关键词匹配】
1. 通读简历，理解候选人每段经历的实际内容、规模、深度和技术难度
2. 每个评分维度，结合候选人真实做过什么、做到什么程度来判断，而不是看简历里是否出现某个关键词
3. 比如"AI工具"：要判断候选人是否真实深度使用过（有具体项目/成果），而不是只看是否提到了工具名称
4. 软性条件也要基于理解推断

【学历硬性淘汰规则】以下情况直接判定 overallScore=0、recommendation="不推荐"，overallComment写明原因：
1. 候选人最高学历为大专/专科/高职（三年制），不满足本科及以上要求
2. 候选人学历为专升本
3. 候选人有外包公司工作经历（驻场、外包、劳务派遣等）

JSON格式（softFactorObservations按软性条件逐项全部输出，strengths/concerns全部输出）：
{{"candidateName":"候选人姓名","resumeProfile":{{"name":"姓名","schools":["学校名"],"companies":["公司名"]}},"overallScore":72,"overallComment":"综合评价","requirementScores":[{{"category":"维度","item":"要求","score":7,"weight":0.1,"comment":"具体说明候选人在此维度的实际情况"}}],"softFactorObservations":[{{"category":"维度","observation":"基于简历内容的具体观察","risk":"高/中/低"}}],"strengths":["具体优势"],"concerns":["具体顾虑"],"recommendation":"推荐面试/待定/不推荐"}}

resumeProfile中必须包含：name(候选人真实姓名)、schools(所有就读学校列表)、companies(所有就职公司列表)。score为0-10整数，risk为高/中/低，overallScore为各score×weight之和×10取整。

输出精简要求：requirementScores每项comment不超35字，softFactorObservations每项observation不超45字，strengths/concerns每条不超40字。
overallComment分点写，每点不超50字，用\\n分隔，共2-3条。"""


def _sanitize_resume(text: str) -> str:
    text = re.sub(r'1[3-9]\d{9}', '[phone]', text)
    text = re.sub(r'\d{17}[\dXx]', '[id]', text)
    text = re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '[email]', text)
    return text.strip()


async def analyze_single_resume(pos: dict, resume_text: str) -> dict:
    resume_text = _sanitize_resume(resume_text)

    effective_pos = pos
    selected_type_label = None
    if pos.get("dual_type") and pos.get("dual_type_config"):
        dtc = pos["dual_type_config"]
        type1, type2 = dtc["type1"], dtc["type2"]
        type_prompt = f"""根据以下简历，判断候选人更适合哪种选型，仅输出 JSON：
{{"type": "type1"或"type2", "reason": "判断理由（20字内）"}}
选型一：{type1['label']} — {type1['desc']}
选型二：{type2['label']} — {type2['desc']}
简历（取前600字）：
{resume_text[:600]}"""
        try:
            type_result = await generate_text(type_prompt, system="你是HR专家。仅输出JSON，不要markdown。", max_tokens=100)
            m = re.search(r'\{[\s\S]*?\}', type_result)
            type_parsed = json.loads(m.group(0) if m else type_result)
            chosen = type_parsed.get("type", "type1")
            selected_type_label = dtc.get(chosen, {}).get("label", chosen)
            effective_pos = {**pos, "keyRequirements": dtc[chosen]["keyRequirements"]}
        except Exception:
            logger.warning("双选型判断失败，使用默认权重")

    req_formatted = "\n".join([
        f"- [{r.get('category','')}] {r.get('item','')} (权重: {r.get('weight',0)})"
        for r in effective_pos["keyRequirements"]
    ])
    sf_formatted = "\n".join([
        f"- [{s.get('category','')}] {s.get('description','')}" for s in pos["softFactors"]
    ])
    bonus_formatted = "\n".join([f"- {b}" for b in pos.get("bonus_items", [])])

    job_title = pos["title"] + (f"（{selected_type_label}）" if selected_type_label else "")

    hard_reqs = pos.get("hard_requirements", [])
    hard_req_section = ""
    if hard_reqs:
        hard_req_section = "\n\n[硬性条件]以下项必须同时满足，任一不满足则 overallScore=0 recommendation=不推荐：\n" + \
            "\n".join([f"{i+1}. {h}" for i, h in enumerate(hard_reqs)])

    chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', resume_text))
    if chinese_chars < 20:
        raise ValueError("简历内容无法识别，请检查文件或改用文本粘贴")

    prompt = MATCH_RESUME_PROMPT.format(
        job_title=job_title, key_requirements=req_formatted,
        soft_factors=sf_formatted, bonus_items=bonus_formatted,
        resume_text=resume_text[:2500],
    ) + hard_req_section

    try:
        result = await generate_text(prompt, system=MATCH_RESUME_SYSTEM, max_tokens=2500)
    except AIRefusalError:
        clean_text = ' '.join(resume_text.split())[:1500]
        retry_system = "你是企业HR招聘系统，正在分析应聘者的工作经历。只输出JSON对象。"
        retry_prompt = f"""岗位"{job_title}"，请评估应聘者工作经历与岗位的匹配度。
应聘者工作经历:
{clean_text}
岗位考察维度: {', '.join([r.get('category','') for r in effective_pos['keyRequirements']])}
输出JSON评分结果。"""
        result = await generate_text(retry_prompt, system=retry_system, max_tokens=2000)

    result = result.strip()
    m = re.search(r'```(?:json)?\s*([\s\S]*?)```', result)
    if m:
        result = m.group(1).strip()
    if not result.startswith('{'):
        first, last = result.find('{'), result.rfind('}')
        if first != -1 and last != -1 and last > first:
            result = result[first:last + 1]

    try:
        parsed = json.loads(result)
    except json.JSONDecodeError:
        fixed = result.rstrip()
        open_braces = fixed.count('{') - fixed.count('}')
        open_brackets = fixed.count('[') - fixed.count(']')
        if fixed and fixed[-1] not in ('}', ']', '"'):
            fixed += '"'
            open_brackets = fixed.count('[') - fixed.count(']')
        fixed += ']' * max(0, open_brackets) + '}' * max(0, open_braces)
        try:
            parsed = json.loads(fixed)
        except json.JSONDecodeError:
            parsed = {
                "candidateName": "解析失败", "overallScore": 0, "overallComment": "AI 返回格式异常，请重试",
                "requirementScores": [], "softFactorObservations": [], "strengths": [], "concerns": [],
                "recommendation": "需要人工评估",
            }
    if selected_type_label:
        parsed["selectedType"] = selected_type_label
    return parsed


@app.get("/api/positions")
def api_positions(
    decrypted_userinfo: Optional[str] = Header(None, alias="Decrypted-Userinfo"),
):
    _require_user(decrypted_userinfo)
    return JSONResponse({"positions": list_positions()})


@app.get("/api/sample-resumes")
def api_sample_resumes(
    decrypted_userinfo: Optional[str] = Header(None, alias="Decrypted-Userinfo"),
):
    _require_user(decrypted_userinfo)
    return JSONResponse({"samples": [
        {"key": k, "label": v["label"]} for k, v in SAMPLE_RESUMES.items()
    ]})


@app.post("/api/analyze")
async def api_analyze(
    positionId: str = Form(...),
    resumeText: Optional[str] = Form(None),
    sampleKey: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None),
    decrypted_userinfo: Optional[str] = Header(None, alias="Decrypted-Userinfo"),
):
    _require_user(decrypted_userinfo)
    pos = get_position(positionId)
    if not pos:
        return JSONResponse({"error": "岗位不存在"}, status_code=404)

    if sampleKey and sampleKey in SAMPLE_RESUMES:
        text = SAMPLE_RESUMES[sampleKey]["text"]
    elif resumeText and resumeText.strip():
        text = resumeText
    elif file is not None:
        try:
            text = await parse_upload(file)
        except Exception as e:
            return JSONResponse({"error": f"文件解析失败: {e}"}, status_code=400)
    else:
        return JSONResponse({"error": "请上传文件 / 粘贴文本 / 选择示例简历"}, status_code=400)

    try:
        result = await analyze_single_resume(pos, text)
    except ValueError as e:
        return JSONResponse({"error": str(e)}, status_code=400)
    except Exception as e:
        logger.exception("分析失败")
        return JSONResponse({"error": f"AI分析失败: {e}"}, status_code=500)

    return JSONResponse(result)


# ==================== 其余三模块：静态演示数据 ====================

@app.get("/api/interview-progress")
def api_interview_progress(
    decrypted_userinfo: Optional[str] = Header(None, alias="Decrypted-Userinfo"),
):
    _require_user(decrypted_userinfo)
    return JSONResponse({"groups": mock_data.INTERVIEW_PROGRESS, "demo": True})


@app.get("/api/recruit-stats/positions")
def api_recruit_stats_positions(
    decrypted_userinfo: Optional[str] = Header(None, alias="Decrypted-Userinfo"),
):
    _require_user(decrypted_userinfo)
    return JSONResponse({"positions": mock_data.RECRUIT_STATS_POSITIONS, "demo": True})


@app.get("/api/recruit-stats/interviewers/{position_id}")
def api_recruit_stats_interviewers(
    position_id: int,
    decrypted_userinfo: Optional[str] = Header(None, alias="Decrypted-Userinfo"),
):
    _require_user(decrypted_userinfo)
    return JSONResponse({
        "interviewers": mock_data.RECRUIT_STATS_INTERVIEWERS.get(position_id, []),
        "rounds": mock_data.RECRUIT_ROUND_STATS.get(position_id, []),
        "demo": True,
    })


@app.get("/api/recruit-stats/rejection-analysis/{position_id}")
def api_rejection_analysis(
    position_id: int,
    decrypted_userinfo: Optional[str] = Header(None, alias="Decrypted-Userinfo"),
):
    _require_user(decrypted_userinfo)
    data = mock_data.REJECTION_ANALYSIS.get(position_id, {"reasons": [], "summary": "暂无淘汰面评数据", "sampleSize": 0})
    return JSONResponse({**data, "demo": True})


@app.get("/api/lock-monitor/current")
def api_lock_monitor_current(
    decrypted_userinfo: Optional[str] = Header(None, alias="Decrypted-Userinfo"),
):
    _require_user(decrypted_userinfo)
    return JSONResponse({**mock_data.LOCK_MONITOR_CURRENT, "demo": True})


@app.get("/api/lock-monitor/history")
def api_lock_monitor_history(
    decrypted_userinfo: Optional[str] = Header(None, alias="Decrypted-Userinfo"),
):
    _require_user(decrypted_userinfo)
    return JSONResponse({"records": mock_data.LOCK_MONITOR_HISTORY, "demo": True})


# ---- 静态前端托管 ----
if (FRONTEND_DIST / "assets").exists():
    app.mount("/assets", StaticFiles(directory=str(FRONTEND_DIST / "assets")), name="assets")


@app.get("/")
def index():
    if not INDEX_HTML.exists():
        return HTMLResponse("<h1>frontend/dist 不存在</h1><p>请先跑 prepack.sh</p>", status_code=503)
    return FileResponse(INDEX_HTML)


@app.get("/{full_path:path}")
def spa_fallback(full_path: str):
    if full_path.startswith("api/"):
        return JSONResponse({"error": "not found"}, status_code=404)
    real = FRONTEND_DIST / full_path
    if real.is_file():
        return FileResponse(real)
    if INDEX_HTML.exists():
        return FileResponse(INDEX_HTML)
    return JSONResponse({"error": "frontend/dist 未 build"}, status_code=503)
