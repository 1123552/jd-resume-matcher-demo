"""面试展示Demo — 静态模拟数据。
所有候选人/面试官/公司名均为虚构测试数据，与真实招聘系统完全无关。
字段结构对齐生产系统真实接口，方便前端组件保持一致的展示逻辑。
"""

INTERVIEW_PROGRESS = [
    {
        "positionName": "AI Native 工程师（后端开发）",
        "candidates": [
            {
                "interviewId": 900001,
                "name": "测试候选人A",
                "interviewStepName": "面试环节（进行中）",
                "rounds": [
                    {"round": "一面", "interviewers": "测试面试官甲", "beginTimeStr": "2026-08-10 14:00",
                     "endTimeStr": "2026-08-10 15:00", "result": "通过", "hasFeedback": True,
                     "isTimeout": False, "isPending": False},
                    {"round": "二面", "interviewers": "测试面试官乙", "beginTimeStr": "2026-08-13 10:00",
                     "endTimeStr": "2026-08-13 11:00", "result": None, "hasFeedback": False,
                     "isTimeout": False, "isPending": True},
                ],
            },
            {
                "interviewId": 900002,
                "name": "测试候选人B",
                "interviewStepName": "面试环节（进行中）",
                "rounds": [
                    {"round": "一面", "interviewers": "测试面试官甲", "beginTimeStr": "2026-08-09 16:00",
                     "endTimeStr": "2026-08-09 17:00", "result": None, "hasFeedback": False,
                     "isTimeout": True, "isPending": False},
                ],
            },
        ],
    },
    {
        "positionName": "AI Native 产品开发工程师（iOS方向）",
        "candidates": [
            {
                "interviewId": 900003,
                "name": "测试候选人C",
                "interviewStepName": "面试环节（进行中）",
                "rounds": [
                    {"round": "一面", "interviewers": "测试面试官丙", "beginTimeStr": "2026-08-11 19:00",
                     "endTimeStr": "2026-08-11 20:00", "result": "通过", "hasFeedback": True,
                     "isTimeout": False, "isPending": False},
                    {"round": "三面(交叉)", "interviewers": "测试面试官丁", "beginTimeStr": "2026-08-14 19:30",
                     "endTimeStr": None, "result": None, "hasFeedback": False,
                     "isTimeout": False, "isPending": True},
                ],
            },
        ],
    },
]

# ==================== 招聘数据：岗位漏斗（字段名对齐生产接口） ====================
RECRUIT_STATS_POSITIONS = [
    {
        "positionId": 900101,
        "positionName": "AI Native 工程师（后端开发）",
        "funnel": {
            "total": 128, "resumePass": 46, "resumePassRate": 35.9,
            "deptPass": 22, "deptPassRate": 47.8,
            "intoInterview": 22, "intoInterviewRate": 100.0,
            "offerStarted": 3, "offerRate": 13.6,
            "entry": 2, "entryRate": 66.7,
        },
    },
    {
        "positionId": 900102,
        "positionName": "AI Native 产品开发工程师（iOS方向）",
        "funnel": {
            "total": 96, "resumePass": 31, "resumePassRate": 32.3,
            "deptPass": 15, "deptPassRate": 48.4,
            "intoInterview": 15, "intoInterviewRate": 100.0,
            "offerStarted": 2, "offerRate": 13.3,
            "entry": 1, "entryRate": 50.0,
        },
    },
    {
        "positionId": 900103,
        "positionName": "行业研究（战略）",
        "funnel": {
            "total": 54, "resumePass": 19, "resumePassRate": 35.2,
            "deptPass": 9, "deptPassRate": 47.4,
            "intoInterview": 9, "intoInterviewRate": 100.0,
            "offerStarted": 1, "offerRate": 11.1,
            "entry": 0, "entryRate": 0.0,
        },
    },
]

# 按 positionId 组织：各轮面试通过率
RECRUIT_ROUND_STATS = {
    900101: [
        {"round": "一面", "pass": 15, "reject": 9, "pending": 0, "passRate": 62.5},
        {"round": "二面", "pass": 8, "reject": 7, "pending": 0, "passRate": 53.3},
    ],
    900102: [
        {"round": "一面", "pass": 9, "reject": 6, "pending": 0, "passRate": 60.0},
        {"round": "二面", "pass": 4, "reject": 5, "pending": 0, "passRate": 44.4},
    ],
    900103: [
        {"round": "一面", "pass": 5, "reject": 4, "pending": 0, "passRate": 55.6},
    ],
}

# 按 positionId 组织：按面试官统计
RECRUIT_STATS_INTERVIEWERS = {
    900101: [
        {"interviewerName": "测试面试官甲", "pass": 15, "reject": 9, "pending": 0, "passRate": 62.5},
        {"interviewerName": "测试面试官乙", "pass": 8, "reject": 7, "pending": 0, "passRate": 53.3},
    ],
    900102: [
        {"interviewerName": "测试面试官丙", "pass": 6, "reject": 12, "pending": 0, "passRate": 33.3},
    ],
    900103: [
        {"interviewerName": "测试面试官丁", "pass": 5, "reject": 4, "pending": 0, "passRate": 55.6},
    ],
}

# 按 positionId 组织：淘汰原因 AI 归因
REJECTION_ANALYSIS = {
    900101: {
        "reasons": [
            {"title": "AI能力停留在工具使用/浅度探索阶段，缺乏底层架构设计经验", "frequency": "9例",
             "detail": "候选人能描述AI工具使用场景，但对Agent loop、动态toolset、prefix cache等底层机制掌握不扎实（测试数据）。"},
            {"title": "缺乏真实C端用户规模验证，偏个人研究/demo级项目", "frequency": "7例",
             "detail": "项目描述偏个人探索性尝试，未能提供真实用户规模/调用量的量化验证（测试数据）。"},
            {"title": "代码编辑工具schema设计题表现较弱", "frequency": "5例",
             "detail": "常见考察题，多数候选人只能想到文件路径/行号，缺少版本校验/diff/失败恢复等关键设计（测试数据）。"},
        ],
        "summary": "建议在简历初筛阶段加强对'生产级落地 vs 探索性描述'的甄别，可参考本系统权重迭代方法论（语言学信号翻译为打分档位规则）。（测试数据）",
        "sampleSize": 16,
    },
    900102: {
        "reasons": [
            {"title": "AI经验停留在工具使用/浅度探索阶段", "frequency": "6例",
             "detail": "使用Cursor/Claude Code提效，但未深入Agent架构设计或模型调优（测试数据）。"},
            {"title": "沟通冗长，缺少结构化表达", "frequency": "4例",
             "detail": "面试中回应发散，难以形成清晰结论（测试数据）。"},
        ],
        "summary": "建议面试时强化'一句话总结项目'环节，快速识别表达结构化能力。（测试数据）",
        "sampleSize": 10,
    },
    900103: {
        "reasons": [
            {"title": "偏向商业化/经营分析视角，非行业趋势视角", "frequency": "4例",
             "detail": "经历偏重收入优化/GMV提升，与行业研究方向不完全匹配（测试数据）。"},
        ],
        "summary": "建议面试中针对性追探'真实行研方法论 vs 单纯数据整理'。（测试数据）",
        "sampleSize": 5,
    },
}

# ==================== 锁定候选人监控 ====================
LOCK_MONITOR_CURRENT = {
    "groups": [
        {
            "positionName": "AI Native 工程师（后端开发）",
            "candidates": [
                {
                    "interviewId": 900201,
                    "name": "测试候选人D",
                    "interviewStepName": "简历初筛（进行中）",
                    "locked": True,
                    "conflictInfo": {
                        "positionName": "测试岗位-基础架构组",
                        "departmentName": "测试基础架构组",
                        "recruitChargerName": "测试HR-张三",
                        "interviewStatus": "用人部门筛选通过",
                        "recruitStatus": "招聘中",
                    },
                },
                {
                    "interviewId": 900202,
                    "name": "测试候选人E",
                    "interviewStepName": "简历初筛（进行中）",
                    "locked": True,
                    "conflictInfo": {
                        "positionName": "测试岗位-增长产品组",
                        "departmentName": "测试增长产品组",
                        "recruitChargerName": "测试HR-李四",
                        "interviewStatus": "面试环节（进行中）",
                        "recruitStatus": "招聘中",
                    },
                },
            ],
        },
    ],
    "total": 2,
}

LOCK_MONITOR_HISTORY = [
    {
        "interviewId": 900301,
        "candidateName": "测试候选人F",
        "positionName": "AI Native 工程师（后端开发）",
        "action": "advanced",
        "createdAt": "2026-08-11T09:06:00+08:00",
    },
    {
        "interviewId": 900302,
        "candidateName": "测试候选人G",
        "positionName": "AI Native 产品开发工程师（iOS方向）",
        "action": "advanced",
        "createdAt": "2026-08-10T15:36:00+08:00",
    },
    {
        "interviewId": 900303,
        "candidateName": "测试候选人H",
        "positionName": "行业研究（战略）",
        "action": "advance_failed",
        "createdAt": "2026-08-09T11:07:00+08:00",
    },
]
