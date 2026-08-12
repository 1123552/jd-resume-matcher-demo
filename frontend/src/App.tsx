import React, { useEffect, useState, useRef } from 'react'

// ==================== 样式变量 ====================
const C = {
  primary: '#8b7355',
  primaryDark: '#6f5c44',
  accent: '#a0826d',
  bg: '#faf9f7',
  card: '#ffffff',
  border: '#e8e2d8',
  text: '#3a332b',
  textMuted: '#8a8074',
  danger: '#b5544a',
  success: '#4a7c59',
  warning: '#c08a3e',
}

type View = 'home' | 'screening' | 'progress' | 'stats' | 'lock'

interface Position {
  id: string
  title: string
  team: string
  jd_summary: string
}

interface AnalyzeResult {
  candidateName?: string
  overallScore?: number
  overallComment?: string
  requirementScores?: Array<{ category: string; item: string; score: number; weight: number; comment: string }>
  softFactorObservations?: Array<{ category: string; observation: string; risk: string }>
  strengths?: string[]
  concerns?: string[]
  recommendation?: string
  selectedType?: string
  error?: string
}

// ==================== Banner ====================
function DemoBanner() {
  return (
    <div style={{
      background: '#fff4e6', border: `1px solid ${C.warning}`, borderRadius: 8,
      padding: '10px 16px', margin: '0 0 16px', fontSize: 13, color: '#7a5a1e', lineHeight: 1.6,
    }}>
      ⚠️ 本页面为<b>面试展示 Demo</b>，用于演示「RPDC招聘综合体」项目的产品设计与工程实现思路。
      「🎯 简历筛选」模块为<b>真实功能</b>（真实调用 AI 完成打分），其余三个模块（面试进度 / 招聘数据 / 锁定候选人监控）展示的候选人、面试官、公司名<b>均为虚构测试数据</b>，不依赖任何公司内部系统。
    </div>
  )
}

// ==================== 首页 ====================
function Home({ onNav }: { onNav: (v: View) => void }) {
  const cards: Array<{ view: View; icon: string; title: string; desc: string; live?: boolean }> = [
    { view: 'screening', icon: '🎯', title: '简历筛选', desc: 'AI 逐项打分 · 真实功能，可上传/粘贴简历体验', live: true },
    { view: 'progress', icon: '📅', title: '面试进度', desc: '按岗位分组 · 待面试/待反馈智能区分（演示数据）' },
    { view: 'stats', icon: '📊', title: '招聘数据', desc: '招聘漏斗 · 面试官通过率 · 淘汰归因（演示数据）' },
    { view: 'lock', icon: '🔒', title: '锁定候选人监控', desc: '候选人跨岗锁定冲突检测（演示数据）' },
  ]
  return (
    <div>
      <div style={{ textAlign: 'center', marginBottom: 28 }}>
        <h1 style={{ fontSize: 30, color: C.primaryDark, margin: '0 0 8px' }}>RPDC 招聘综合体</h1>
        <p style={{ color: C.textMuted, fontSize: 15 }}>AI 驱动的招聘效能平台 · 面试展示 Demo 版</p>
      </div>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: 18, maxWidth: 760, margin: '0 auto' }}>
        {cards.map(c => (
          <div key={c.view} onClick={() => onNav(c.view)} style={{
            background: C.card, border: `1px solid ${C.border}`, borderRadius: 14, padding: '26px 22px',
            cursor: 'pointer', transition: 'all .15s', position: 'relative',
            boxShadow: '0 1px 3px rgba(0,0,0,0.04)',
          }}
            onMouseEnter={e => { (e.currentTarget as HTMLDivElement).style.boxShadow = '0 6px 18px rgba(139,115,85,0.18)'; (e.currentTarget as HTMLDivElement).style.transform = 'translateY(-2px)' }}
            onMouseLeave={e => { (e.currentTarget as HTMLDivElement).style.boxShadow = '0 1px 3px rgba(0,0,0,0.04)'; (e.currentTarget as HTMLDivElement).style.transform = 'none' }}
          >
            {c.live && <span style={{ position: 'absolute', top: 14, right: 14, fontSize: 11, background: C.success, color: '#fff', borderRadius: 20, padding: '2px 10px' }}>真实功能</span>}
            <div style={{ fontSize: 32, marginBottom: 10 }}>{c.icon}</div>
            <div style={{ fontSize: 18, fontWeight: 600, color: C.text, marginBottom: 6 }}>{c.title}</div>
            <div style={{ fontSize: 13, color: C.textMuted, lineHeight: 1.5 }}>{c.desc}</div>
          </div>
        ))}
      </div>
    </div>
  )
}

// ==================== 简历筛选（真实功能） ====================
function Screening() {
  const [positions, setPositions] = useState<Position[]>([])
  const [samples, setSamples] = useState<Array<{ key: string; label: string }>>([])
  const [positionId, setPositionId] = useState('')
  const [resumeText, setResumeText] = useState('')
  const [file, setFile] = useState<File | null>(null)
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<AnalyzeResult | null>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)

  useEffect(() => {
    fetch('/api/positions').then(r => r.json()).then(d => {
      setPositions(d.positions || [])
      if (d.positions?.length) setPositionId(d.positions[0].id)
    })
    fetch('/api/sample-resumes').then(r => r.json()).then(d => setSamples(d.samples || []))
  }, [])

  async function runAnalyze(sampleKey?: string) {
    if (!positionId) return
    setLoading(true); setResult(null)
    const fd = new FormData()
    fd.append('positionId', positionId)
    if (sampleKey) {
      fd.append('sampleKey', sampleKey)
    } else if (file) {
      fd.append('file', file)
    } else if (resumeText.trim()) {
      fd.append('resumeText', resumeText)
    } else {
      setLoading(false)
      alert('请上传文件 / 粘贴文本 / 点击下方示例简历')
      return
    }
    try {
      const r = await fetch('/api/analyze', { method: 'POST', body: fd })
      const d = await r.json()
      setResult(d)
    } catch (e: any) {
      setResult({ error: String(e) })
    } finally {
      setLoading(false)
    }
  }

  const riskColor = (risk: string) => risk === '高' ? C.danger : risk === '中' ? C.warning : C.success

  return (
    <div style={{ maxWidth: 760, margin: '0 auto' }}>
      <h2 style={{ color: C.primaryDark }}>🎯 简历筛选</h2>
      <p style={{ color: C.textMuted, fontSize: 13, marginTop: -6 }}>
        真实调用 AI 网关对简历进行逐项打分，评估维度取自真实岗位权重配置。可上传文件/粘贴文本，或点击下方示例简历一键体验。
      </p>

      <div style={{ background: C.card, border: `1px solid ${C.border}`, borderRadius: 12, padding: 20, marginBottom: 16 }}>
        <label style={{ fontSize: 13, color: C.textMuted, display: 'block', marginBottom: 6 }}>选择岗位</label>
        <select value={positionId} onChange={e => setPositionId(e.target.value)} style={{
          width: '100%', padding: '10px 12px', borderRadius: 8, border: `1px solid ${C.border}`, fontSize: 14, marginBottom: 16,
        }}>
          {positions.map(p => <option key={p.id} value={p.id}>{p.title}（{p.team}）</option>)}
        </select>

        <label style={{ fontSize: 13, color: C.textMuted, display: 'block', marginBottom: 6 }}>粘贴简历文本</label>
        <textarea value={resumeText} onChange={e => setResumeText(e.target.value)} placeholder="粘贴简历全文……"
          style={{ width: '100%', minHeight: 120, padding: 12, borderRadius: 8, border: `1px solid ${C.border}`, fontSize: 13, marginBottom: 12, resize: 'vertical' }} />

        <div style={{ display: 'flex', gap: 10, alignItems: 'center', marginBottom: 16 }}>
          <input ref={fileInputRef} type="file" accept=".pdf,.docx,.txt" onChange={e => setFile(e.target.files?.[0] || null)} />
          {file && <span style={{ fontSize: 12, color: C.textMuted }}>已选择: {file.name}</span>}
        </div>

        <button onClick={() => runAnalyze()} disabled={loading} style={{
          background: C.primary, color: '#fff', border: 'none', borderRadius: 8, padding: '10px 24px',
          fontSize: 14, cursor: 'pointer', fontWeight: 600,
        }}>{loading ? 'AI 分析中…' : '开始分析'}</button>

        <div style={{ marginTop: 16, paddingTop: 16, borderTop: `1px dashed ${C.border}` }}>
          <div style={{ fontSize: 12, color: C.textMuted, marginBottom: 8 }}>或一键体验内置示例简历（虚构人物）：</div>
          <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
            {samples.map(s => (
              <button key={s.key} onClick={() => runAnalyze(s.key)} disabled={loading} style={{
                background: '#f3eee6', color: C.primaryDark, border: `1px solid ${C.border}`, borderRadius: 20,
                padding: '6px 14px', fontSize: 12, cursor: 'pointer',
              }}>{s.label}</button>
            ))}
          </div>
        </div>
      </div>

      {result?.error && (
        <div style={{ background: '#fdeeec', border: `1px solid ${C.danger}`, borderRadius: 10, padding: 16, color: C.danger, fontSize: 13 }}>
          ⚠️ {result.error}
        </div>
      )}

      {result && !result.error && (
        <div style={{ background: C.card, border: `1px solid ${C.border}`, borderRadius: 12, padding: 22 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 14 }}>
            <div>
              <div style={{ fontSize: 18, fontWeight: 700, color: C.text }}>{result.candidateName || '候选人'}</div>
              {result.selectedType && <div style={{ fontSize: 12, color: C.accent, marginTop: 2 }}>选型判断：{result.selectedType}</div>}
            </div>
            <div style={{ textAlign: 'right' }}>
              <div style={{ fontSize: 30, fontWeight: 800, color: (result.overallScore || 0) >= 70 ? C.success : (result.overallScore || 0) >= 50 ? C.warning : C.danger }}>
                {result.overallScore ?? '-'}
              </div>
              <div style={{ fontSize: 12, color: C.textMuted }}>{result.recommendation}</div>
            </div>
          </div>

          {result.overallComment && (
            <div style={{ fontSize: 13, color: C.text, background: '#faf7f2', borderRadius: 8, padding: 12, marginBottom: 14, whiteSpace: 'pre-line', lineHeight: 1.7 }}>
              {result.overallComment}
            </div>
          )}

          {!!result.requirementScores?.length && (
            <div style={{ marginBottom: 14 }}>
              <div style={{ fontSize: 13, fontWeight: 600, color: C.primaryDark, marginBottom: 8 }}>评分维度</div>
              {result.requirementScores.map((r, i) => (
                <div key={i} style={{ display: 'flex', gap: 10, padding: '8px 0', borderBottom: i < result.requirementScores!.length - 1 ? `1px solid ${C.border}` : 'none' }}>
                  <div style={{ width: 40, height: 40, borderRadius: 8, background: '#f3eee6', color: C.primaryDark, display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 700, fontSize: 15, flexShrink: 0 }}>{r.score}</div>
                  <div>
                    <div style={{ fontSize: 13, fontWeight: 600 }}>[{r.category}] {r.item}</div>
                    <div style={{ fontSize: 12, color: C.textMuted, marginTop: 2 }}>{r.comment}</div>
                  </div>
                </div>
              ))}
            </div>
          )}

          {!!result.softFactorObservations?.length && (
            <div style={{ marginBottom: 14 }}>
              <div style={{ fontSize: 13, fontWeight: 600, color: C.primaryDark, marginBottom: 8 }}>软性观察</div>
              {result.softFactorObservations.map((s, i) => (
                <div key={i} style={{ fontSize: 12, padding: '6px 0', display: 'flex', gap: 8 }}>
                  <span style={{ color: riskColor(s.risk), fontWeight: 700, flexShrink: 0 }}>[{s.risk}]</span>
                  <span><b>{s.category}：</b>{s.observation}</span>
                </div>
              ))}
            </div>
          )}

          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 14 }}>
            {!!result.strengths?.length && (
              <div>
                <div style={{ fontSize: 13, fontWeight: 600, color: C.success, marginBottom: 6 }}>✓ 优势</div>
                {result.strengths.map((s, i) => <div key={i} style={{ fontSize: 12, color: C.text, marginBottom: 4 }}>• {s}</div>)}
              </div>
            )}
            {!!result.concerns?.length && (
              <div>
                <div style={{ fontSize: 13, fontWeight: 600, color: C.danger, marginBottom: 6 }}>⚠ 顾虑</div>
                {result.concerns.map((s, i) => <div key={i} style={{ fontSize: 12, color: C.text, marginBottom: 4 }}>• {s}</div>)}
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  )
}

// ==================== 面试进度（演示数据） ====================
function Progress() {
  const [groups, setGroups] = useState<any[]>([])
  const [copiedKey, setCopiedKey] = useState<string | null>(null)
  useEffect(() => { fetch('/api/interview-progress').then(r => r.json()).then(d => setGroups(d.groups || [])) }, [])

  function urge(c: any, r: any) {
    const key = `${c.interviewId}-${r.round}`
    const promptText = `【${c.name}】老师好，想问下这位人选是否还要推进呀〜（演示文案，无真实链接）`
    navigator.clipboard?.writeText(promptText).then(() => {
      setCopiedKey(key)
      setTimeout(() => setCopiedKey(k => k === key ? null : k), 1500)
    })
  }

  return (
    <div style={{ maxWidth: 760, margin: '0 auto' }}>
      <h2 style={{ color: C.primaryDark }}>📅 面试进度</h2>
      {groups.map((g, gi) => (
        <div key={gi} style={{ marginBottom: 20 }}>
          <div style={{ fontSize: 14, fontWeight: 700, color: C.primaryDark, marginBottom: 8 }}>{g.positionName}</div>
          {g.candidates.map((c: any) => {
            const hasTimeout = c.rounds.some((r: any) => r.isTimeout)
            return (
              <div key={c.interviewId} style={{ background: C.card, border: hasTimeout ? `1.5px solid ${C.danger}` : `1px solid ${C.border}`, borderRadius: 10, padding: 14, marginBottom: 8 }}>
                <div style={{ fontWeight: 600, marginBottom: 8 }}>
                  {c.name} <span style={{ fontSize: 12, color: C.textMuted }}>· {c.interviewStepName}</span>
                  {hasTimeout && <span style={{ marginLeft: 8, fontSize: 11, background: '#fff1f0', color: C.danger, border: `1px solid ${C.danger}`, borderRadius: 10, padding: '1px 8px' }}>⏰ 有轮次超时未反馈</span>}
                </div>
                {c.rounds.map((r: any, ri: number) => {
                  const key = `${c.interviewId}-${r.round}`
                  return (
                    <div key={ri} style={{ fontSize: 12, display: 'grid', gridTemplateColumns: '60px 1fr 110px 60px 70px', gap: 8, alignItems: 'center', padding: '6px 8px', borderRadius: 6, background: r.isTimeout ? '#fff7f6' : '#faf7f2', marginBottom: 4 }}>
                      <span style={{ color: C.primary, fontWeight: 500 }}>{r.round}</span>
                      <span>{r.interviewers}</span>
                      <span style={{ color: C.textMuted }}>{r.beginTimeStr}</span>
                      <span style={{
                        color: r.hasFeedback ? (r.result === '通过' ? C.success : r.result === '淘汰' ? C.danger : C.warning) : (r.isPending ? C.textMuted : '#bfbfbf'),
                      }}>
                        {r.hasFeedback ? (r.result || '-') : (r.isPending ? '待面试' : '待反馈')}
                      </span>
                      {r.isTimeout ? (
                        <button onClick={() => urge(c, r)} style={{
                          padding: '3px 8px', borderRadius: 6, border: 'none', cursor: 'pointer',
                          background: copiedKey === key ? C.success : C.danger, color: '#fff', fontSize: 11, fontWeight: 500,
                        }}>
                          {copiedKey === key ? '✓ 已复制' : '📢 提醒'}
                        </button>
                      ) : null}
                    </div>
                  )
                })}
              </div>
            )
          })}
        </div>
      ))}
    </div>
  )
}

// ==================== 招聘数据（演示数据，结构对齐真实系统） ====================
function Stats() {
  const [positions, setPositions] = useState<any[]>([])
  const [expandedId, setExpandedId] = useState<number | null>(null)
  const [interviewerData, setInterviewerData] = useState<Record<number, any>>({})
  const [rejectionData, setRejectionData] = useState<Record<number, any>>({})
  const [loadingDetail, setLoadingDetail] = useState<number | null>(null)

  useEffect(() => {
    fetch('/api/recruit-stats/positions').then(r => r.json()).then(d => setPositions(d.positions || []))
  }, [])

  async function toggleExpand(positionId: number) {
    if (expandedId === positionId) { setExpandedId(null); return }
    setExpandedId(positionId)
    if (!interviewerData[positionId]) {
      setLoadingDetail(positionId)
      const [iv, rj] = await Promise.all([
        fetch(`/api/recruit-stats/interviewers/${positionId}`).then(r => r.json()),
        fetch(`/api/recruit-stats/rejection-analysis/${positionId}`).then(r => r.json()),
      ])
      setInterviewerData(prev => ({ ...prev, [positionId]: iv }))
      setRejectionData(prev => ({ ...prev, [positionId]: rj }))
      setLoadingDetail(null)
    }
  }

  return (
    <div style={{ maxWidth: 760, margin: '0 auto' }}>
      <h2 style={{ color: C.primaryDark }}>📊 招聘数据</h2>
      <p style={{ color: C.textMuted, fontSize: 13, marginTop: -6 }}>统计范围：演示数据，当前仅包含虚构测试岗位（字段结构对齐生产系统真实接口）</p>

      {positions.map(p => {
        const f = p.funnel
        const funnelSteps = [
          { label: '投递', value: f.total, rate: null },
          { label: '初筛通过', value: f.resumePass, rate: f.resumePassRate },
          { label: '部门通过', value: f.deptPass, rate: f.deptPassRate },
          { label: '进入面试', value: f.intoInterview, rate: f.intoInterviewRate },
          { label: 'Offer', value: f.offerStarted, rate: f.offerRate },
          { label: '入职', value: f.entry, rate: f.entryRate },
        ]
        const isExpanded = expandedId === p.positionId
        const iv = interviewerData[p.positionId]
        const rj = rejectionData[p.positionId]
        return (
          <div key={p.positionId} style={{ background: C.card, border: `1px solid ${C.border}`, borderRadius: 12, padding: 20, marginBottom: 16 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 14 }}>
              <h3 style={{ fontSize: 16, fontWeight: 600, color: C.text, margin: 0 }}>{p.positionName}</h3>
              <button onClick={() => toggleExpand(p.positionId)} style={{
                padding: '4px 12px', borderRadius: 6, border: `1px solid ${C.border}`,
                background: isExpanded ? '#f5f3f0' : '#fff', color: C.primary, fontSize: 12, cursor: 'pointer',
              }}>{isExpanded ? '收起面试通过率详情 ▲' : '查看面试通过率详情 ▼'}</button>
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: `repeat(${funnelSteps.length}, 1fr)`, gap: 8 }}>
              {funnelSteps.map((s, idx) => (
                <div key={idx} style={{ textAlign: 'center', padding: '10px 4px', borderRadius: 8, background: '#faf7f2' }}>
                  <div style={{ fontSize: 18, fontWeight: 700, color: C.text }}>{s.value}</div>
                  <div style={{ fontSize: 11, color: C.textMuted, marginTop: 2 }}>{s.label}</div>
                  {s.rate !== null && <div style={{ fontSize: 11, color: C.primary, marginTop: 2 }}>{s.rate}%</div>}
                </div>
              ))}
            </div>

            {isExpanded && (
              <div style={{ marginTop: 16, paddingTop: 16, borderTop: `1px solid ${C.border}` }}>
                {loadingDetail === p.positionId && (
                  <div style={{ textAlign: 'center', padding: 16, color: C.textMuted, fontSize: 13 }}>正在统计面试官数据...</div>
                )}
                {iv?.rounds?.length > 0 && (
                  <div style={{ marginBottom: 16 }}>
                    <div style={{ fontSize: 13, fontWeight: 600, color: C.text, marginBottom: 8 }}>各轮面试通过率</div>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 50px 50px 50px 55px', gap: 6, padding: '4px 8px', fontSize: 11, color: C.textMuted }}>
                      <span>轮次</span><span>通过</span><span>淘汰</span><span>待定</span><span>通过率</span>
                    </div>
                    {iv.rounds.map((r: any, i: number) => (
                      <div key={i} style={{ display: 'grid', gridTemplateColumns: '1fr 50px 50px 50px 55px', gap: 6, padding: '8px 8px', borderRadius: 6, background: '#faf7f2', fontSize: 12, marginBottom: 4, alignItems: 'center' }}>
                        <span style={{ fontWeight: 500 }}>{r.round}</span>
                        <span style={{ color: C.success }}>{r.pass}</span>
                        <span style={{ color: C.danger }}>{r.reject}</span>
                        <span style={{ color: C.warning }}>{r.pending}</span>
                        <span style={{ color: C.primary, fontWeight: 600 }}>{r.passRate}%</span>
                      </div>
                    ))}
                  </div>
                )}
                {iv?.interviewers?.length > 0 && (
                  <div style={{ marginBottom: 16 }}>
                    <div style={{ fontSize: 13, fontWeight: 600, color: C.text, marginBottom: 8 }}>按面试官统计</div>
                    <div style={{ display: 'grid', gridTemplateColumns: '1.3fr 50px 50px 50px 55px', gap: 6, padding: '4px 8px', fontSize: 11, color: C.textMuted }}>
                      <span>面试官</span><span>通过</span><span>淘汰</span><span>待定</span><span>通过率</span>
                    </div>
                    {iv.interviewers.map((s: any, i: number) => (
                      <div key={i} style={{ display: 'grid', gridTemplateColumns: '1.3fr 50px 50px 50px 55px', gap: 6, padding: '8px 8px', borderRadius: 6, background: '#fafafa', fontSize: 12, marginBottom: 4, alignItems: 'center' }}>
                        <span style={{ fontWeight: 500 }}>{s.interviewerName}</span>
                        <span style={{ color: C.success }}>{s.pass}</span>
                        <span style={{ color: C.danger }}>{s.reject}</span>
                        <span style={{ color: C.warning }}>{s.pending}</span>
                        <span style={{ color: C.primary, fontWeight: 600 }}>{s.passRate}%</span>
                      </div>
                    ))}
                  </div>
                )}
                {rj && (
                  <div style={{ marginTop: 8 }}>
                    <div style={{ fontSize: 13, fontWeight: 600, color: C.text, marginBottom: 8 }}>🤖 淘汰原因 AI 归因</div>
                    {(!rj.reasons || rj.reasons.length === 0) ? (
                      <p style={{ color: C.textMuted, fontSize: 12 }}>{rj.summary}</p>
                    ) : (
                      <div>
                        {rj.reasons.map((r: any, i: number) => (
                          <div key={i} style={{ background: '#fff8f6', border: '1px solid #ffe4d6', borderRadius: 8, padding: '10px 12px', marginBottom: 8 }}>
                            <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                              <span style={{ fontWeight: 600, color: '#c0621f', fontSize: 12 }}>{i + 1}. {r.title}</span>
                              <span style={{ fontSize: 11, color: '#c0621f', background: '#ffe4d6', padding: '1px 8px', borderRadius: 10 }}>{r.frequency}</span>
                            </div>
                            <p style={{ margin: '6px 0 0', fontSize: 12, color: C.textMuted, lineHeight: 1.5 }}>{r.detail}</p>
                          </div>
                        ))}
                        <div style={{ background: '#f5f3f0', borderRadius: 8, padding: '10px 12px' }}>
                          <span style={{ fontSize: 11, color: C.primary, fontWeight: 600 }}>💡 总结建议（基于 {rj.sampleSize || 0} 份淘汰面评）</span>
                          <p style={{ margin: '6px 0 0', fontSize: 12, color: C.textMuted, lineHeight: 1.5 }}>{rj.summary}</p>
                        </div>
                      </div>
                    )}
                  </div>
                )}
              </div>
            )}
          </div>
        )
      })}
    </div>
  )
}

// ==================== 锁定候选人监控（演示数据） ====================
function LockMonitor() {
  const [groups, setGroups] = useState<any[]>([])
  const [history, setHistory] = useState<any[]>([])
  useEffect(() => {
    fetch('/api/lock-monitor/current').then(r => r.json()).then(d => setGroups(d.groups || []))
    fetch('/api/lock-monitor/history').then(r => r.json()).then(d => setHistory(d.records || []))
  }, [])
  return (
    <div style={{ maxWidth: 760, margin: '0 auto' }}>
      <h2 style={{ color: C.primaryDark }}>🔒 锁定候选人监控</h2>

      <div style={{ fontSize: 14, fontWeight: 700, color: C.primaryDark, margin: '16px 0 8px' }}>当前锁定中（跨岗冲突）</div>
      {groups.map((g, gi) => (
        <div key={gi} style={{ marginBottom: 14 }}>
          <div style={{ fontSize: 13, fontWeight: 600, marginBottom: 6 }}>{g.positionName}</div>
          {g.candidates.map((c: any) => (
            <div key={c.interviewId} style={{ background: C.card, border: `1px solid ${C.border}`, borderRadius: 10, padding: 14, marginBottom: 8 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 6 }}>
                <b>{c.name}</b>
                <span style={{ fontSize: 12, background: '#fdeeec', color: C.danger, borderRadius: 12, padding: '2px 8px' }}>锁定中</span>
              </div>
              <div style={{ fontSize: 12, color: C.textMuted }}>占用方：{c.conflictInfo.positionName}（{c.conflictInfo.departmentName}）</div>
              <div style={{ fontSize: 12, color: C.textMuted }}>负责人：{c.conflictInfo.recruitChargerName} · 进度：{c.conflictInfo.interviewStatus}</div>
            </div>
          ))}
        </div>
      ))}

      <div style={{ fontSize: 14, fontWeight: 700, color: C.primaryDark, margin: '20px 0 8px' }}>自动推进历史</div>
      <div style={{ background: C.card, border: `1px solid ${C.border}`, borderRadius: 10, overflow: 'hidden' }}>
        {history.map((h, i) => (
          <div key={i} style={{ display: 'flex', padding: '10px 14px', fontSize: 12, borderBottom: i < history.length - 1 ? `1px solid ${C.border}` : 'none' }}>
            <span style={{ flex: 1 }}>{h.candidateName} → {h.positionName}</span>
            <span style={{ color: h.action === 'advanced' ? C.success : C.danger, fontWeight: 600 }}>{h.action === 'advanced' ? '已推进' : '推进失败'}</span>
          </div>
        ))}
      </div>
    </div>
  )
}

// ==================== 主应用 ====================
export default function App() {
  const [view, setView] = useState<View>('home')

  return (
    <div style={{ minHeight: '100vh', background: C.bg, color: C.text, fontFamily: '-apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif', fontSize: 15 }}>
      <div style={{ maxWidth: 900, margin: '0 auto', padding: '24px 20px 60px' }}>
        <DemoBanner />
        {view !== 'home' && (
          <div onClick={() => setView('home')} style={{ cursor: 'pointer', color: C.primary, fontSize: 13, marginBottom: 16, fontWeight: 600 }}>← 返回首页</div>
        )}
        {view === 'home' && <Home onNav={setView} />}
        {view === 'screening' && <Screening />}
        {view === 'progress' && <Progress />}
        {view === 'stats' && <Stats />}
        {view === 'lock' && <LockMonitor />}
      </div>
    </div>
  )
}
