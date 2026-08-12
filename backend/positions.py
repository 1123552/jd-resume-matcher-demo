"""预置岗位 JD 配置（4 个岗位）。"""
from __future__ import annotations

POSITIONS: dict[str, dict] = {
    "backend-engineer": {
        "id": "backend-engineer",
        "title": "后端开发工程师",
        "team": "AI 创新业务",
        "jd_summary": "负责 AI 创新业务后端核心功能设计与开发，搭建高效后端架构，利用 AI Coding 工具实现闭环开发流程。POC定位，5年以上资深，必须有C端或间接C端经验（搜索/推荐/基础设施），5年以下直接Pass。",
        "hard_requirements": [
            "必须有C端相关产品开发经验：包括直接C端（电商/社交/内容/音乐/视频等面向普通消费者的App）或间接C端（搜索/推荐系统/基础设施等服务于C端产品的平台）。完全无C端相关经验（纯B端/纯内部工具）直接Pass",
            "必须5年以上服务端开发经验，少于5年直接Pass",
            "所在行业必须为互联网消费类（电商/社交/内容/搜索/推荐等），游戏/IoT/金融/传统软件行业直接Pass",
        ],
        "keyRequirements": [
            {"category": "连续深耕经验", "item": "在同一业务方向持续积累5年以上，有从执行到设计到主导的演进过程，而非频繁切换堆砌经历；单公司/单业务深耕比多段大厂更受认可", "weight": 0.30},
            {"category": "技术亮点输出", "item": "有标志性的差异化技术成果：主导过技术架构升级/AI工程化实战落地，有量化成果（准确率/性能/降本数据），能讲出一件顶级亮点，而非泛泛罗列", "weight": 0.25},
            {"category": "AI感知与行业认知", "item": "有AI工程化实践（Agent/LLM/RAG/MCP等），非传统CRUD背景；所在行业为互联网消费类（电商/社交/内容/音乐/搜索/推荐），游戏/IoT/金融/传统企业Pass。【关键甲别标准】必须严格区分AI经验的落地状态：若描述中使用'已上线/已投产/独立设计并实现/建设了...并优化了XX指标'这类词汇，且有具体量化效果，可评为高分（8-10分）；若仅使用'了解/探索/小范围尝试/参与过调研/探索可行性'等探索性描述、或只提及AI关键词但无实际上线/效果证据，即使关键词密度高也最高不超过6分；该维度得分低于6分时，必须在concerns中明确标注'AI经验疑似停留在探索阶段而非生产落地，建议面试重点验证'", "weight": 0.20},
            {"category": "C端经验", "item": "有直接或间接C端产品开发经验：直接C端（电商/社交/内容/音乐/视频等App）或间接C端（搜索/推荐/基础设施等服务于C端产品的平台），处于公司核心链路；有大体量业务背景（亿级用户/千万DAU等）；纯B端/纯内部工具Pass", "weight": 0.15},
            {"category": "后端技术能力", "item": "精通 Java/Golang/C++/Python 等后端语言，有分布式/并发/线上监控/容器化经验（基础项）", "weight": 0.10},
        ],
        "softFactors": [
            {"category": "跳槽频率", "description": "计算候选人实际在职时长，频繁跳槽（每1-2年一次）在连续深耕维度已扣分，这里额外观察稳定性风险"},
            {"category": "学校背景", "description": "985/211或海外名校背景优先，但非硬性门槛，重点看实际业务成果"},
            {"category": "AI Coding实践", "description": "是否用过Cursor/Claude Code/Codex等，有无实际项目产出，区分深度使用和浅尝辄止"},
            {"category": "AI兴趣与认知", "description": "对AI产品/Agent技术的理解深度，是否持续关注行业动态，有无实际探索"},
            {"category": "跨职能能力", "description": "有前端/客户端跨职能经验加分，体现全栈能力和产品视角"},
        ],
        "bonus_items": [
            "有前端(React/Vue)或客户端跨职能开发经验",
            "对 AI vibe coding 有了解和实践",
            "对 AI Agent 相关知识有过探索和实践（MCP/A2A等）",
        ],
    },
    "ios-engineer": {
        "id": "ios-engineer",
        "title": "iOS 开发工程师",
        "team": "AI 创新业务",
        "jd_summary": "负责AI创新业务iOS客户端核心功能设计与开发，优化性能，利用AI Coding工具实现闭环开发流程。5年以上，必须有大型C端App经验（腾讯/字节/快手等），AI实战+跨端能力优先，5年以下直接Pass。",
        "hard_requirements": [
            "必须有大型C端App的iOS开发经验（面向普通消费者的产品，如短视频/直播/音乐/内容/电商等），纯B端/内部工具直接Pass",
            "必须5年以上iOS开发经验，少于5年直接Pass",
        ],
        "keyRequirements": [
            {"category": "AI实战落地", "item": "有AI功能实际落地经验：AI Agent开发/端侧模型部署/LLM接入/AI Coding工具深度使用，是通过/淘汰的核心区分项。【关键甲别标准】必须严格区分AI经验的落地状态：若描述中体现'完整工程化实践（设计→上线→效果验证）/独立主导完成AI能力建设/有具体技术方案可述述'，可评为高分（8-10分）；若仅体现'了解概念/浅度使用工具/对XX有概念性理解但实际操作比较少/想尝试但迟迟没有行动'这类探索性描述，即使提及了Agent/MCP/RAG等术语，最高不超过6分；该维度得分低于6分时，必须在concerns中明确标注'AI经验疑似停留在工具使用层面而非工程化落地，建议面试重点验证'", "weight": 0.25},
            {"category": "产品主导经验", "item": "做的是面向用户的产品功能（Feed流/直播/支付/内容等），而非纯技术框架/基建（网络库/CI/CD/跨端容器）；能独立负责一个功能从需求到上线到数据反馈的完整闭环，区分产品执行者与框架建设者", "weight": 0.25},
            {"category": "C端iOS核心开发", "item": "有大型C端App iOS核心业务（用户侧功能）开发经验；顶级产品（字节系/腾讯系/快手/抖音等亿级DAU）=9-10分，普通C端大厂=7-8分，中小App或基建岗=4-6分", "weight": 0.20},
            {"category": "技术深度与亮点", "item": "有标志性技术成果：主导过性能优化（有量化数据）/复杂方案落地（直播/音视频/跨平台等），能讲出一件代表性顶级成果，而非泛泛罗列", "weight": 0.10},
            {"category": "跨端与全栈能力", "item": "有跨端经验（KMM/Flutter/RN等）或全栈能力（Go/Node.js/React等），体现技术视野和全栈产品感", "weight": 0.15},
            {"category": "AI Coding工具", "item": "熟练使用Cursor/Claude Code/Codex等，有实际项目中用AI提升开发效率的经验（加分项，非硬门槛）", "weight": 0.05},
        ],
        # 注意：原iOS技术深度（OC/Swift底层）权重降低，产品主导经验为新增维度
        "softFactors": [
            {"category": "Hands-on程度", "description": "判断候选人是自己动手写代码实现，还是主要主导别人做——业务更看重能亲自上手的人，架构师型但hands-on不足会是减分项"},
            {"category": "技术表达能力", "description": "简历描述是否结构清晰、有层次，能否用简洁语言说清楚做了什么、怎么做的、有什么结果——散点输出、冗长绕圈是负面信号"},
            {"category": "跳槽频率", "description": "计算实际在职时长，频繁跳槽（每1-2年）是风险信号，但创业经历特殊处理"},
            {"category": "学校背景", "description": "学历和专业作为参考，非硬性门槛——技术深度和实战经验可以弥补学历（如英语专业但12年iOS深耕也可以通过）"},
            {"category": "技术输出与沉淀", "description": "有无技术文章、开源项目、内部分享等，体现技术总结能力和持续学习意愿"},
        ],
        "bonus_items": [
            "独立开发并上线过自己的iOS应用",
            "有音视频/直播/实时互动（TRTC/WebRTC/OpenGL/Metal）深度经验",
            "有鸿蒙ArkTS开发经验",
            "有Agent开发或端侧AI模型部署经验",
        ],
    },

    "ai-agent-engineer": {
        "id": "ai-agent-engineer",
        "title": "AI Agent 开发工程师",
        "team": "AI 创新业务",
        "jd_summary": "负责C端创新产品AI Agent能力建设，从概念验证到真实用户可用产品，设计落地智能交互、任务协作、个性化服务等能力。1-5年均可，重点看Agent项目实质深度，有C端Agent落地经验优先。",
        "hard_requirements": [
            "必须有LLM/Agent相关项目实际落地经验（不是了解概念，是真正做过工程化实现和上线验证），没有直接Pass",
            "必须有C端产品经验或C端Agent落地经验（面向真实用户场景），纯B端/纯实验室研究直接Pass",
            "C端产品经验评分≤4分（纯运维平台/纯法务toB/纯内部工具）直接Pass",
            "产品意识评分≤4分（只会讲技术实现、完全无用户视角）直接Pass",
        ],
        "keyRequirements": [
            {"category": "C端产品落地", "item": "有面向真实用户的C端Agent产品落地经验（电商/内容/生活服务/导购等场景），理解真实用户需求而不只是完成模型接入，有真实用户规模验证；C端得分≤4分（纯toB运维/纯内部工具/纯实验室）直接Pass。【关键甲别标准】必须严格区分'真实C端流量验证'与'离线批处理/内部框架探索/垂域POC'：若描述中使用'离线生成/内部框架/个人探索项目/垂域POC/框架调研'等描述，且未提及DAU/QPS/真实用户规模等量化数据，即使涉及C端场景，最高不超过5分；只有明确提及真实上线流量/用户规模/线上效果数据的，才可评为高分（8分+）", "weight": 0.35},
            {"category": "产品意识与用户视角", "item": "能从真实用户场景出发设计AI能力，有产品判断力，不只是技术实现者；能描述自己如何从用户需求出发决策功能设计，而非只讲技术实现；产品意识≤4分直接Pass", "weight": 0.20},
            {"category": "Agent工程化落地", "item": "有生产级Agent系统从0到1的设计、实现、上线和迭代经验，覆盖意图理解/任务规划/工具执行/结果反馈/效果评估等关键环节，能描述自己亲手解决的工程难题（注意：toC场景的Agent落地权重更高）", "weight": 0.20},
            {"category": "全栈工程能力", "item": "具备全链路交付能力：后端开发（Python/Java/Go等）+ AI工程化（LLM调用/RAG/工具链/Prompt优化）+ 前端基础，能独立完成Agent应用的端到端实现", "weight": 0.15},
            {"category": "数据驱动与效果评估", "item": "建立过AI效果评估机制，通过数据/实验/用户反馈判断Agent能力的实际价值，有效果评测链路设计经验，结果导向", "weight": 0.10},
        ],
        "softFactors": [
            {"category": "学历背景", "description": "参考项，不作硬性门槛——顶尖院校（清华/上交/哈工大等）是加分，普通本科但有顶级竞赛（ACM国际赛）或超强项目经验可以弥补，专科/专升本系统层直接淘汰"},
            {"category": "跳槽频率", "description": "计算实际在职时长，频繁跳槽是风险信号，但应届/1-2年经验的候选人特殊处理，重点看项目深度而非年限"},
            {"category": "适应能力与变通", "description": "在需求变化快、路径不明确的环境下推进复杂项目的能力，是否有在快速迭代环境下交付过产品的经验"},
            {"category": "AI前沿跟进", "description": "是否持续关注Agent/大模型前沿技术，有无独立探索和总结沉淀的习惯（技术文章/开源项目/个人产品）"},
            {"category": "沟通与跨团队协作", "description": "能否清晰表达技术方案，与产品/设计团队协作推进，沟通逻辑是否清晰，不绕圈"},
        ],
        "bonus_items": [
            "有MCP/A2A/多Agent协同框架的实际工程经验",
            "有端侧Agent或Computer Use相关经验",
            "独立开发过自己的AI产品或工具",
            "有顶级算法竞赛经历（ACM/NOI等）",
            "来自字节/腾讯/美团/百度等大厂AI业务",
        ],
    },

    "fullstack_dev": {
        "id": "fullstack_dev",
        "title": "全栈开发工程师",
        "team": "AI 创新业务",
        "jd_summary": "至少掌握2个端开发能力，深度使用AI Coding工具，快速0-1落地AI创新产品。双选型：选型一(应届/1-3年)或选型二(5年+资深专家)",
        "dual_type": True,
        "dual_type_config": {
            "type1": {
                "label": "选型一（应届生/1-3年）",
                "desc": "毕业年限短（应届生或1-3年），技术全面，有产品想法，做过0-1，深度使用AI工具",
                "keyRequirements": [
                    {"category": "多端经验", "item": "至少掌握2个端（前端/iOS/Android/后端）的开发经验", "weight": 0.20},
                    {"category": "AI Coding", "item": "非常熟悉Cursor/Codex/Claude Code等，已深度集成到开发流程", "weight": 0.25},
                    {"category": "产品思维", "item": "有产品想法，做过0-1产品或功能落地", "weight": 0.20},
                    {"category": "AI信仰", "item": "对AI产品和技术有深厚信仰，时刻关注AI发展趋势", "weight": 0.15},
                    {"category": "学历/专业", "item": "本科及以上，计算机或相关专业", "weight": 0.10},
                    {"category": "开发效率", "item": "具备快速迭代、高效交付的工作方式", "weight": 0.10},
                ],
            },
            "type2": {
                "label": "选型二（资深专家，5年+）",
                "desc": "5年以上，某一端资深专家（对标抖音UG/Feed POC、阿里P7、腾讯T10），深入做过业务，能带起业务+技术团队",
                "keyRequirements": [
                    {"category": "C端大业务", "item": "某一端深入做过C端大业务，有大厂大业务线POC级别经验", "weight": 0.25},
                    {"category": "技术深度", "item": "某一端技术资深专家，对标抖音POC/阿里P7/腾讯T10级别", "weight": 0.25},
                    {"category": "业务思维", "item": "深入做过业务，能带起业务和技术团队", "weight": 0.20},
                    {"category": "AI Coding", "item": "熟悉AI Coding工具，能利用AI提升开发效率", "weight": 0.15},
                    {"category": "AI信仰", "item": "对AI产品和技术有深厚信仰，时刻关注AI发展趋势", "weight": 0.15},
                ],
            },
        },
        "keyRequirements": [
            {"category": "多端经验", "item": "至少掌握2个端的开发经验", "weight": 0.20},
            {"category": "AI Coding", "item": "非常熟悉AI Coding工具，已深度集成到开发流程", "weight": 0.25},
            {"category": "产品思维", "item": "有产品想法，做过0-1", "weight": 0.20},
            {"category": "AI信仰", "item": "对AI产品和技术有深厚信仰", "weight": 0.15},
            {"category": "学历/专业", "item": "本科及以上，计算机或相关专业", "weight": 0.10},
            {"category": "开发效率", "item": "具备快速迭代、高效交付的工作方式", "weight": 0.10},
        ],
        "softFactors": [
            {"category": "工作年限", "description": "选型一优先1-3年（含应届生）；选型二需5年以上"},
            {"category": "跳槽频率", "description": "关注候选人稳定性，频繁跳槽需关注原因"},
            {"category": "AI工具深度", "description": "是否实际上线过AI Coding，还是仅做过基础使用"},
            {"category": "学校背景", "description": "关注985/211或计算机/AI强校背景"},
            {"category": "独立产品经验", "description": "是否有独立开发上线过自己的产品或开源作品"},
        ],
        "bonus_items": [
            "独立开发过自己的产品",
            "具备产品/设计/运营增长等相关经验",
            "有自己的开源作品或技术博客",
        ],
    },

    "ai-native-engineer": {
        "id": "ai-native-engineer",
        "title": "AI Native 产品开发工程师",
        "team": "AI 创新业务",
        "jd_summary": "技术出身+产品sense，负责AI Native产品客户端或服务端开发，优先方向：AI驱动用户增长（智能触达/归因分析）。3-7年，偏向成熟，优先Android客户端背景，目标公司MiniMax/拼多多增长方向。",
        "dual_type": True,
        "dual_type_config": {
            "type1": {
                "label": "选型一（客户端方向，Android优先）",
                "desc": "精通iOS（Swift/OC）或Android（Kotlin/Java），熟悉UI框架、网络层、多媒体处理及性能优化；有大型C端App开发经验和AI工程化落地能力",
                "keyRequirements": [
                    {"category": "AI工程化落地", "item": "LLM集成、端侧推理、流式对话、多模态交互、Agent编排——把AI能力engineering进产品的硬实力；有完整AI功能从设计到上线的工程实践", "weight": 0.30},
                    {"category": "客户端核心开发", "item": "精通iOS（Swift/OC）或Android（Kotlin/Java），熟悉UI框架、网络层、多媒体处理及性能优化；大型C端App开发经验；MiniMax/拼多多/字节/快手背景加分", "weight": 0.30},
                    {"category": "产品Owner能力", "item": "独立负责功能闭环（需求→开发→上线→数据反馈）、用户视角、AI Native产品sense；能区分产品执行者与纯技术实现者", "weight": 0.20},
                    {"category": "全栈与工程效率", "item": "能对接服务端AI能力、跨端经验（Flutter/RN/KMM）、快速验证迭代、AI Coding工具深度使用", "weight": 0.15},
                    {"category": "AI增长实践", "item": "⭐加分项：智能Push触达、归因分析、个性化Onboarding、AI裂变活动；有AARRR方法论落地经验；关键词「推送」「归因」", "weight": 0.05},
                ],
            },
            "type2": {
                "label": "选型二（服务端方向）",
                "desc": "精通Go/Java/Python/C++，熟悉微服务架构、分布式系统、数据库设计与API开发；能搭建AI能力中台和增长策略系统",
                "keyRequirements": [
                    {"category": "AI工程化架构", "item": "LLM服务化、Agent编排引擎、RAG架构、工具调用框架、多Agent协作系统；从0到1搭建AI能力中台的实际经验", "weight": 0.30},
                    {"category": "服务端架构能力", "item": "精通Go/Java/Python/C++，熟悉微服务架构、分布式系统、数据库设计与API开发；高并发场景（亿级用户）性能优化；AI服务稳定性保障", "weight": 0.30},
                    {"category": "产品与数据sense", "item": "理解产品需求、数据指标驱动、能把AI能力转化为用户价值；有产品判断力而非纯技术实现者", "weight": 0.20},
                    {"category": "端到端交付", "item": "全栈思维、快速落地、跨端协作推进能力；能理解客户端交互实现并对接", "weight": 0.15},
                    {"category": "增长系统经验", "item": "⭐加分项：实验平台、归因系统、推荐策略、增长中台、智能触达后端；关键词「归因」「实验」「策略」", "weight": 0.05},
                ],
            },
        },
        "hard_requirements": [
            "必须有3年以上客户端或服务端开发经验，有完整产品上线经历，少于3年直接Pass",
            "必须有LLM/AI相关项目实际落地经验（不是只了解概念，是真正做过AI工程化），无AI项目经验直接Pass",
            "必须具备全栈思维，能独立完成从服务端AI能力到客户端交互的端到端开发，只会单端且无跨栈意识直接Pass",
        ],
        "keyRequirements": [
            {"category": "AI工程化落地/架构", "item": "LLM集成、端侧推理、流式对话、Agent编排；或服务端LLM服务化、RAG、工具调用框架（根据选型侧重）", "weight": 0.30},
            {"category": "客户端/服务端核心开发", "item": "精通iOS/Android（客户端选型）或Go/Java/Python/C++（服务端选型），有大型C端产品或高并发架构经验", "weight": 0.30},
            {"category": "产品能力与sense", "item": "独立功能Owner、用户视角、AI Native产品理解、数据指标驱动；区分产品执行者与纯技术实现者", "weight": 0.20},
            {"category": "全栈与工程效率", "item": "端到端交付、跨端/跨栈协作、快速验证迭代、AI Coding工具深度使用", "weight": 0.15},
            {"category": "AI增长/增长系统", "item": "⭐加分项：智能触达、归因分析、实验平台、增长中台（根据选型侧重不同）", "weight": 0.05},
        ],
        "softFactors": [
            {"category": "目标公司背景", "description": "MiniMax/拼多多（增长方向）背景强加分；字节/快手/美团/百度次之；传统企业/纯B端减分"},
            {"category": "增长关键词匹配", "description": "客户端：「推送」「归因」「Onboarding」「DAU」；服务端：「归因」「实验」「策略」「指标」"},
            {"category": "工作年限与成熟度", "description": "偏向3-7年成熟候选人，有独立主导能力；不宜过浅（<3年）或过度资深（>8年管理化）"},
            {"category": "技术方向优先级", "description": "客户端方向：Android > iOS；服务端方向：Go > Java > Python > C++"},
            {"category": "跳槽频率", "description": "计算平均在职时长，频繁跳槽风险信号；创业/AI公司经历特殊处理"},
        ],
        "bonus_items": [
            "AI增长方向：智能触达/归因分析/AARRR方法论落地经验",
            "Agent架构：LangChain/LlamaIndex/AutoGen/CrewAI框架经验",
            "内容平台：社交/电商/内容类产品增长经验",
            "技术影响力：博客/开源/社区影响力",
            "来自MiniMax/拼多多增长方向/字节增长团队",
            "Android客户端背景（iOS其次）",
        ],
    },

    "industry-research": {
        "id": "industry-research",
        "title": "行业研究（战略）",
        "team": "Lab1327 战略/行业研究",
        "jd_summary": "战略背景，侧重行业研究方向，2年以上经验（倾向年轻但无硬性限制）。不限咨询背景，互联网大厂/小厂均可，看重职业早期扎实的行业分析能力与多元经历，不要纯用研背景，不要过度偏向商业化/经营分析视角。",
        "hard_requirements": [
            "必须2年以上相关工作经验，不满2年直接Pass",
            "纯用户研究（UX Research/用研）背景直接Pass：即使职位名带“研究员”，如果核心工作是可用性测试/用户访谈/问卷调研，而非行业/市场/竞争格局分析，不符合要求",
            "背景必须体现行业研究/战略/经营分析方向的实际产出（报告、分析框架、决策支持），而非纯执行性事务岗",
        ],
        "keyRequirements": [
            {"category": "行业研究扎实度", "item": "职业早期（入行1-3年内）是否做过扎实的行业分析——赛道拆解、竞争格局梳理、产业链分析、市场空间测算；能看出方法论功底（不是拼凑资料/复制结论），而非空泛的“参与过行业报告”", "weight": 0.35},
            {"category": "背景多元度", "item": "经历跨度：行业研究+战略+经营分析中至少覆癖2类，体现视角迁移能力；来源不限咨询公司，互联网大厂战略部/投研/商业分析等均可；【关键甲别】警惕单一路径依赖——只在一家公司/一种方法论框架里重复做同类型分析超3年以上，视为路径依赖风险，适当降分", "weight": 0.25},
            {"category": "分析框架与结构化思维", "item": "能否体现清晰的分析框架搭建能力（如MECE拆解、多维度对比框架），而非罗列信息；简历描述本身的逻辑性、结论提炼能力是重要信号", "weight": 0.20},
            {"category": "视角警惕项（反向指标）", "item": "【明确降分】如果经历高度偏向“商业化/经营分析”视角（如收入优化、GMV增长、变现效率分析），而非“行业趋势/竞争格局”视角，视为方向不匹配，不宜给高分", "weight": 0.15},
            {"category": "成长潜力与年轻度", "item": "无硬性年龄限制，但工作年限较短（2-4年）、成长曲线清晰的候选人优先；不因“年轻”单独降分，仅作为同等条件下的加分参考", "weight": 0.05},
        ],
        "softFactors": [
            {"category": "路径依赖信号", "description": "简历里长期使用同一套分析模板/框架描述所有项目（比如永远是“波特五力+SWOT”），缺少方法论的迭代和场景适配，视为思维僵化风险"},
            {"category": "咨询公司背景", "description": "不作为加分项也不作为减分项，客观评价，避免“唯咨询背景论”"},
            {"category": "公司背景多样性", "description": "曾在多家不同类型机构（大厂/小厂/咨询/研究院）任职，视为视角丰富的正向信号"},
            {"category": "表达与写作能力", "description": "简历/报告描述是否清晰、有结构，能否用简洁语言表达复杂分析结果"},
        ],
        "bonus_items": [
            "多个不同赛道的深度行业分析经历（如先做消费赛道、又做科技赛道）",
            "有独立完成过完整行业研究报告并被采纳用于决策的经历",
            "有跨行业/跨领域的竞争对标分析经验",
            "具备数据分析工具使用能力（SQL/Python等）辅助行业研究",
        ],
    },

}


def list_positions() -> list[dict]:
    """返回岗位列表（不含详细 JD，供首页展示）。"""
    return [
        {
            "id": p["id"],
            "title": p["title"],
            "team": p["team"],
            "jd_summary": p["jd_summary"],
            "requirementCount": len(p["keyRequirements"]),
            "bonusCount": len(p["bonus_items"]),
        }
        for p in POSITIONS.values()
    ]


def get_position(position_id: str) -> dict | None:
    """返回单个岗位详情。"""
    return POSITIONS.get(position_id)
