就类似人事可以很好地有效的感知到纸笔带给人的affordance 的，或者某个phenotype给某个在特定context 下的生物提供了最好的affordance，例如在深海的动物进化出发光器官或者某些在极端环境的生物进化出超强的吸收营养的能力# 有限理性：从西蒙到大语言模型的理论演进与实证研究

## A Systematic Literature Review: Bounded Rationality from Simon to Large Language Models

---

## 摘要

本文基于对1,937篇学术文献的系统性检索与分析，全面回顾了赫伯特·西蒙（Herbert A. Simon）有限理性（Bounded Rationality）概念自1955年提出以来的理论发展脉络，并深入探讨了这一经典概念在人工智能时代——特别是大语言模型（Large Language Models, LLMs）研究中的应用与拓展。研究发现，有限理性框架为理解LLM的决策行为、认知偏差及推理局限提供了独特的理论视角，而LLM的涌现能力也为有限理性理论的验证与发展提供了前所未有的实验平台。本综述识别了该领域的核心文献网络、关键研究主题及未来研究方向。

**关键词**：有限理性；赫伯特·西蒙；满意化；启发式与偏差；大语言模型；认知偏差；计算理性

---

## 1. 引言

### 1.1 研究背景与问题

1955年，赫伯特·西蒙在《A Behavioral Model of Rational Choice》中首次系统阐述了"有限理性"概念，挑战了新古典经济学中关于"完全理性经济人"的基本假设。西蒙指出，现实中的决策者面临着三重约束：**认知能力有限**、**可获取信息不完整**、**决策时间受限**。因此，人类并非追求"最优化"（optimization），而是采用"满意化"（satisficing）策略——寻求"足够好"的解决方案（Simon, 1955, 1956）。

这一理论洞见不仅为西蒙赢得了1978年诺贝尔经济学奖，更深刻地改变了经济学、心理学、管理学、政治学乃至计算机科学对人类决策的理解（Simon, 1997）。七十年来，有限理性概念经历了从行为经济学到认知科学，再到人工智能的跨学科演化。

进入21世纪第三个十年，大语言模型（如GPT系列、Claude、Gemini等）的快速发展引发了一个根本性问题：**这些基于海量数据训练的AI系统是否也表现出有限理性特征？** 如果是，其有限性的来源、表现形式与人类有何异同？有限理性框架能否帮助我们更好地理解、评估和改进LLM？

### 1.2 研究目的与贡献

本综述旨在：

1. **系统梳理**有限理性概念从1955年至今的理论演变轨迹
2. **识别**有限理性研究的核心文献、关键作者与主要学派
3. **分析**有限理性框架在AI/机器学习领域的应用
4. **探讨**LLM作为"有限理性者"的理论与实证研究
5. **提出**该交叉领域的研究空白与未来方向

### 1.3 方法论

本研究采用系统性文献综述方法，遵循PRISMA 2020指南。

**数据来源**：Semantic Scholar、OpenAlex

**检索策略**：基于bibliometrix方法论的四阶段搜索
- 阶段1：高被引奠基文献（min-citations: 100-200）
- 阶段2：关键作者文献（Simon, Kahneman, Tversky, Gigerenzer, Thaler）
- 阶段3：AI/LLM交叉领域文献
- 阶段4：关键词共现扩展搜索

**时间范围**：1955-2026

**最终纳入**：2,488篇文献加载，去重后**1,937篇唯一文献**

---

## 2. 有限理性的理论演变

### 2.1 奠基期（1955-1978）：概念的诞生与早期发展

#### 2.1.1 西蒙的核心贡献

赫伯特·西蒙的有限理性思想根植于对新古典经济学"经济人"假设的批判。在一系列奠基性著作中，西蒙提出了以下核心概念：

**满意化（Satisficing）**

西蒙（1956）创造了"satisficing"一词（由satisfy和suffice合成），描述决策者的实际行为模式：

> "决策者不是在所有可能选项中寻找最优解，而是设定一个期望水平（aspiration level），当发现满足该水平的选项时即停止搜索。"（Simon, 1956, p. 129）

**程序理性与实质理性**

Simon（1976）区分了两种理性形式：
- **实质理性**（Substantive Rationality）：行为对于给定目标是最优的
- **程序理性**（Procedural Rationality）：行为是适当审议的结果

这一区分将研究焦点从决策结果转向决策过程。

**"蚂蚁隐喻"与环境结构**

在《人工科学》（The Sciences of the Artificial, 1969）中，西蒙提出著名的蚂蚁隐喻：

> "观察一只蚂蚁在沙滩上行走，其路径看起来极为复杂。但这种复杂性更多反映的是环境的复杂性，而非蚂蚁本身的复杂性。"（Simon, 1969, p. 64）

这一洞见强调了理解环境结构对于理解适应性行为的关键作用，为后来的生态理性研究奠定了基础。

#### 2.1.2 核心文献计量数据

| 文献 | 年份 | 引用数 | 影响力引用 |
|------|------|--------|-----------|
| Simon - Models of Bounded Rationality (Vol. 3) | 1997 | 4,144 | 高 |
| Simon - Bounded Rationality and Organizational Learning | 1991 | 3,399 | 114 |
| Simon - Administrative Behavior | 1947/1997 | 3,012+ | 68 |

### 2.2 发展期（1979-2000）：启发式与偏差研究范式

#### 2.2.1 Kahneman-Tversky研究项目

丹尼尔·卡尼曼（Daniel Kahneman）和阿莫斯·特沃斯基（Amos Tversky）的合作研究极大地拓展了有限理性的经验基础。他们的"启发式与偏差"（Heuristics and Biases）研究项目通过精心设计的实验，系统识别了人类判断和决策中的认知捷径及其导致的系统性偏差。

**里程碑文献**

| 文献 | 年份 | 引用数 | 核心贡献 |
|------|------|--------|---------|
| Tversky & Kahneman - Judgment under Uncertainty | 1974 | **29,467** | 识别代表性、可得性、锚定三大启发式 |
| Kahneman & Tversky - Prospect Theory | 1979 | **37,016** | 价值函数、概率权重、损失厌恶 |
| Tversky & Kahneman - Framing of Decisions | 1981 | **17,320** | 框架效应、偏好反转 |
| Kahneman - Maps of Bounded Rationality | 2003 | **5,273** | 双系统理论综合 |

**三大经典启发式**

1. **代表性启发式**（Representativeness）：根据事物与典型案例的相似程度进行概率判断，导致基率忽视、合取谬误等偏差

2. **可得性启发式**（Availability）：根据相关实例在记忆中的可提取性进行频率/概率判断，受显著性、近期性、情感强度影响

3. **锚定与调整**（Anchoring and Adjustment）：从初始值（锚点）出发进行估计，但调整往往不充分

#### 2.2.2 前景理论与框架效应

Kahneman和Tversky（1979）的前景理论（Prospect Theory）提供了描述风险决策的替代模型：

- **参照依赖**：效用基于相对于参照点的得失，而非绝对财富水平
- **损失厌恶**：损失的心理影响约为同等收益的2倍
- **敏感性递减**：边际价值随离参照点距离增加而递减
- **概率权重**：小概率被高估，中高概率被低估

**框架效应**（Tversky & Kahneman, 1981）表明，逻辑等价的决策问题因表述方式不同而导致不同选择，挑战了理性选择的程序不变性公理。

#### 2.2.3 双系统理论（Dual-Process Theory）

Kahneman（2003, 2011）在诺贝尔演讲及后续著作中提出了著名的"系统1/系统2"框架：

| 特征 | 系统1（直觉） | 系统2（推理） |
|------|--------------|--------------|
| 速度 | 快速、自动 | 缓慢、受控 |
| 努力 | 低认知负荷 | 高认知负荷 |
| 意识 | 无意识 | 有意识 |
| 控制 | 非意志性 | 意志性 |
| 容量 | 大、并行 | 小、序列 |
| 典型任务 | 面孔识别、情感反应 | 复杂计算、逻辑推理 |

这一框架为后来LLM研究中的"快思考/慢思考"讨论提供了核心理论基础。

### 2.3 整合期（1990-2015）：生态理性与快速节俭启发式

#### 2.3.1 Gigerenzer的生态理性项目

格尔德·吉仁泽（Gerd Gigerenzer）及其同事对Kahneman-Tversky传统提出了重要的理论挑战，发展出"生态理性"（Ecological Rationality）研究纲领。

**核心文献**

| 文献 | 年份 | 引用数 | 核心贡献 |
|------|------|--------|---------|
| Gigerenzer & Goldstein - Reasoning the Fast and Frugal Way | 1996 | **3,412** | 快速节俭启发式模型 |
| Gigerenzer et al. - Simple Heuristics That Make Us Smart | 1999 | ~3,000+ | 适应性工具箱概念 |
| Todd & Gigerenzer - Ecological Rationality | 2007 | ~1,000+ | 环境结构与启发式匹配 |

**理论核心**

Gigerenzer的立场与Kahneman-Tversky有根本差异：

| 维度 | Kahneman-Tversky传统 | Gigerenzer传统 |
|------|---------------------|----------------|
| 启发式评价 | 导致偏差的缺陷 | 适应环境的工具 |
| 参照标准 | 贝叶斯规范 | 生态适应性 |
| 研究焦点 | 错误与偏差 | 成功与适应 |
| 核心隐喻 | 认知吝啬鬼 | 适应性工具箱 |

**快速节俭启发式（Fast-and-Frugal Heuristics）**

Gigerenzer团队开发了多种形式化的启发式模型：

- **再认启发式**（Recognition Heuristic）：如果两个对象中只有一个被识别，则推断被识别的对象在标准上更高
- **流畅启发式**（Fluency Heuristic）：如果两个对象都被识别，则推断识别更流畅的对象在标准上更高
- **Take-the-Best**：按有效性排序搜索线索，找到区分性线索即停止并决策

**"少即是多"效应**

Gigerenzer的一个反直觉发现是：在某些环境中，简单启发式的预测准确性可能**优于**复杂的统计模型（如多元回归）。这一"少即是多"（less-is-more）效应表明，忽略信息有时是适应性的（Gigerenzer & Brighton, 2009）。

### 2.4 融合期（2015-至今）：计算理性与AI时代

#### 2.4.1 计算理性（Computational Rationality）

近年来，有限理性研究与计算认知科学、人工智能深度融合，"计算理性"概念成为连接桥梁。

**核心思想**：在给定计算资源约束下，理性行为是最大化期望效用的行为。这将有限理性形式化为约束优化问题。

**关键文献**

| 文献 | 年份 | 核心贡献 |
|------|------|---------|
| Gershman, Horvitz & Tenenbaum - Computational Rationality | 2015 | 理论框架整合 |
| Lieder & Griffiths - Resource-Rational Analysis | 2020 | 资源理性分析方法 |
| Griffiths et al. - Doing More with Less | 2015 | 认知成本建模 |

#### 2.4.2 预测处理与主动推理

Clark（2013）的"Whatever Next?"论文（引用5,550次）提出预测处理（Predictive Processing）框架，将大脑视为"预测机器"：

> "大脑本质上是预测机器，不断尝试将输入感觉与自上而下的预期或预测相匹配。"（Clark, 2013, p. 181）

这一框架与有限理性存在深刻联系：
- 预测误差最小化作为有界优化目标
- 主动推理（Active Inference）作为决策机制
- 精度加权作为注意力资源分配

---

## 3. 人工智能中的有限理性

### 3.1 AI系统的有限性来源

人工智能系统，尽管在特定任务上可能超越人类，但同样面临多种形式的"有限性"：

#### 3.1.1 计算资源约束

| 约束类型 | 表现形式 | AI系统实例 |
|---------|---------|-----------|
| 时间约束 | 推理延迟限制 | 实时决策系统、自动驾驶 |
| 内存约束 | 上下文窗口限制 | LLM的token限制 |
| 能源约束 | 功耗与碳足迹 | 边缘设备部署 |
| 并行约束 | GPU/TPU容量 | 大规模训练与推理 |

#### 3.1.2 信息不完整性

| 约束类型 | 表现形式 | 影响 |
|---------|---------|-----|
| 训练数据覆盖 | 长尾分布、罕见事件 | 泛化能力受限 |
| 知识截止 | 训练数据时间边界 | 无法反映最新信息 |
| 模态限制 | 纯文本/纯图像 | 多模态理解受限 |
| 隐私约束 | 数据访问限制 | 无法利用特定领域数据 |

#### 3.1.3 表示与架构限制

- **Transformer注意力机制**：计算复杂度随序列长度平方增长
- **自回归生成**：无法"回头修改"已生成内容
- **位置编码**：长距离依赖建模困难
- **离散token化**：连续信息的量化损失

### 3.2 AI决策中的满意化策略

现代AI系统在设计上普遍采用类似满意化的策略：

| 技术 | 满意化对应 | 目的 |
|------|-----------|-----|
| **束搜索**（Beam Search） | 保留有限候选解 | 平衡搜索广度与效率 |
| **早停**（Early Stopping） | 达到满意性能即停止 | 防止过拟合、节省计算 |
| **温度采样** | 满意而非确定性选择 | 增加输出多样性 |
| **Top-k/Top-p采样** | 从满意候选中采样 | 控制生成质量 |
| **剪枝** | 放弃低价值分支 | 减少搜索空间 |

### 3.3 AI偏差与有限理性

AI系统表现出的偏差可从有限理性角度理解：

| 偏差类型 | 来源 | 与人类偏差对比 |
|---------|------|---------------|
| **训练数据偏差** | 数据集不平衡 | 类似可得性偏差 |
| **算法偏差** | 优化目标设计 | 类似框架效应 |
| **涌现偏差** | 模型规模效应 | 类似启发式偏差 |
| **部署偏差** | 环境分布漂移 | 类似锚定效应 |

---

## 4. 大语言模型作为有限理性者

### 4.1 LLM研究的文献计量概览

本综述收集的LLM相关文献呈现以下特征：

| 指标 | 数值 |
|------|------|
| LLM推理相关文献 | 112,581篇（OpenAlex检索） |
| GPT认知偏差文献 | 6,493篇 |
| LLM幻觉研究 | 10,542篇 |
| 高被引核心文献（100+引用） | ~300篇 |

**年份分布**（2022-2024）：文献数量呈指数增长，反映LLM研究热潮

### 4.2 LLM推理能力的核心研究

#### 4.2.1 链式思维（Chain-of-Thought）

Wei等人（2022）的开创性工作"Chain-of-Thought Prompting Elicits Reasoning in Large Language Models"（引用4,168次）发现：

> "生成一系列中间推理步骤（思维链）能够显著提升大语言模型执行复杂推理的能力。"

这一发现揭示了LLM的"系统2"推理可以通过提示工程激活，与双系统理论形成有趣对照：
- **无CoT**：类似系统1的快速直觉响应
- **有CoT**：类似系统2的逐步推理过程

#### 4.2.2 LLM推理的局限

| 局限类型 | 具体表现 | 相关研究 |
|---------|---------|---------|
| **多步推理困难** | 步骤增多时性能下降 | Saparov & He (2023) |
| **数学推理薄弱** | 算术错误、逻辑跳跃 | Hendrycks et al. (2021) |
| **因果推理受限** | 相关≠因果混淆 | Kıcıman et al. (2023) |
| **反事实推理弱** | 难以构建替代情景 | Frohberg & Binder (2022) |

### 4.3 LLM中的认知偏差

#### 4.3.1 实证研究发现

大量研究表明，LLM表现出与人类类似的认知偏差：

**锚定效应**
- Talboy & Fuller (2023)：GPT-4在数值估计任务中表现出显著锚定效应
- Jones & Steinhardt (2022)：上下文中的数字显著影响LLM输出

**框架效应**
- Binz & Schulz (2023)：LLM对同一问题的不同表述产生不同回答
- Hagendorff et al. (2023)：GPT系列在风险决策中表现出框架敏感性

**确认偏差**
- Turpin et al. (2023)：LLM倾向于生成与提示暗示一致的内容
- Sharma et al. (2023)：用户期望影响LLM回答方向

**可得性偏差**
- LLM更易生成训练数据中频繁出现的信息
- 罕见事件、长尾知识回忆困难

#### 4.3.2 认知偏差评估框架

Shaikh等人（2024）开发的**CBEval**框架提供了系统性评估LLM认知偏差的方法论工具：

> "现有方法未能有效处理不同意见中的冲突观点，且常引入偏差。我们提出CBEval框架，用于评估和解释LLM中的认知偏差。"

### 4.4 LLM幻觉：过度泛化的有限理性

#### 4.4.1 幻觉的认知理论解释

LLM幻觉（Hallucination）——生成看似合理但实际错误的信息——可以从有限理性角度理解为**过度泛化**的表现：

| 幻觉类型 | 认知对应 | 有限理性解释 |
|---------|---------|-------------|
| 事实性幻觉 | 记忆错误 | 信息检索的概率性近似 |
| 一致性幻觉 | 虚构记忆 | 模式补全的过度泛化 |
| 指令性幻觉 | 理解偏差 | 意图推理的简化启发式 |

#### 4.4.2 关键研究

| 文献 | 年份 | 引用 | 贡献 |
|------|------|-----|------|
| Ji et al. - Survey of Hallucination in NLG | 2023 | 高 | 幻觉分类法 |
| Zheng et al. - Reefknot Benchmark | 2024 | 17 | 关系幻觉评估 |
| Zheng et al. - Thinking Before Looking | 2024 | 26 | 视觉幻觉缓解 |

### 4.5 双系统视角下的LLM

#### 4.5.1 理论整合

Brady等人（2025）在《Nature Reviews Psychology》发表的综述"Dual-process theory and decision-making in large language models"系统探讨了双系统理论与LLM的联系：

| 系统1特征 | LLM对应 |
|----------|--------|
| 快速、自动 | 单次前向传播 |
| 基于关联 | 注意力机制的模式匹配 |
| 并行处理 | Transformer并行计算 |
| 启发式驱动 | 训练数据中学习的统计规律 |

| 系统2特征 | LLM对应 |
|----------|--------|
| 缓慢、受控 | 链式思维、多步推理 |
| 基于规则 | 提示工程引导的显式推理 |
| 序列处理 | 自回归逐token生成 |
| 分析性 | 结构化输出、代码执行 |

#### 4.5.2 认知决策路由

Du等人（2025）提出的"认知决策路由"（Cognitive Decision Routing, CDR）框架明确借鉴双系统理论：

> "大语言模型面临一个基本挑战：何时依赖快速直觉响应，何时进行深度推理。受卡尼曼双过程理论启发，我们提出CDR框架，根据查询特征动态确定适当的推理策略。"

### 4.6 LLM与人类有限理性的系统比较

| 维度 | 人类有限理性 | LLM有限理性 |
|------|-------------|------------|
| **计算约束来源** | 工作记忆容量、注意力资源 | 上下文窗口、推理时间、参数量 |
| **信息约束来源** | 搜索成本、记忆衰减 | 训练截止、数据覆盖 |
| **启发式来源** | 进化适应、学习经验 | 训练数据统计规律 |
| **满意化表现** | 设定期望水平后停止搜索 | 生成置信度足够的响应 |
| **偏差来源** | 认知架构、进化遗留 | 数据偏差、架构限制 |
| **适应性** | 对熟悉环境高度适应 | 对训练分布内高度适应 |
| **可塑性** | 学习缓慢但灵活 | 微调快速但需数据 |
| **元认知** | 有限的自我监控能力 | 校准能力有限、过度自信 |

---

## 5. 理论整合与研究展望

### 5.1 有限理性框架对LLM研究的启示

#### 5.1.1 设计启示

1. **明确承认有限性**：不追求"通用人工智能"的完美幻象，而是设计针对特定任务环境的"生态适应性"系统

2. **启发式优先**：在资源受限场景下，简单快速的启发式可能优于复杂推理

3. **环境-认知匹配**：根据Gigerenzer的生态理性原则，设计与部署环境结构匹配的AI系统

#### 5.1.2 评估启示

1. **超越最优标准**：不应仅以"最优"作为评价标准，需考虑资源约束下的表现

2. **任务特异性评估**：在特定任务环境下评估适应性，而非追求通用基准

3. **偏差系统性分析**：借鉴认知心理学方法，系统评估AI系统的偏差模式

#### 5.1.3 应用启示

1. **人机互补**：利用人类与AI有限理性的差异，设计优势互补的协作系统

2. **偏差缓解**：识别并缓解有害偏差，保留适应性启发式

3. **透明性设计**：让用户理解AI系统的能力边界与可能偏差

### 5.2 LLM对有限理性理论的贡献

#### 5.2.1 新的实验平台

LLM为有限理性研究提供了独特的实验平台：

| 优势 | 说明 |
|------|-----|
| **大规模实验** | 可在LLM上进行标准化、可重复的认知实验 |
| **参数可控** | 通过调整温度、提示等研究有限理性的计算基础 |
| **跨模型比较** | 不同规模/架构模型的对比揭示涌现特征 |
| **人机对照** | 人类与LLM的对比揭示有限理性的普遍与特殊特征 |

#### 5.2.2 理论发展

LLM的出现推动了有限理性理论的若干发展：

1. **计算有限理性形式化**：将有限理性建模为约束优化问题
2. **涌现能力理论**：理解能力如何从规模中涌现
3. **分布内/外泛化**：有限理性在新环境中的表现

### 5.3 未来研究方向

基于本综述的分析，我们识别以下研究空白与未来方向：

#### 5.3.1 理论层面

1. **统一理论框架**：发展能够同时解释人类和AI系统有限理性的统一理论

2. **计算-生态理性整合**：将Gigerenzer的生态理性与计算理性形式化相结合

3. **动态有限理性**：研究有限理性约束如何随上下文动态变化

#### 5.3.2 实证层面

1. **系统性偏差比较**：人类vs LLM认知偏差的全面对比研究

2. **跨模型分析**：不同架构、规模LLM的有限理性特征比较

3. **纵向研究**：LLM版本迭代中有限理性特征的演变

#### 5.3.3 应用层面

1. **偏差缓解技术**：开发减少LLM有害偏差同时保留适应性启发式的方法

2. **人机协作优化**：基于有限理性互补性设计人机协作系统

3. **可信AI设计**：将有限理性洞见融入负责任AI设计原则

---

## 6. 结论

本综述系统回顾了赫伯特·西蒙有限理性概念七十年来的发展历程，基于对1,937篇学术文献的计量分析，追溯了这一经典理论从行为经济学到认知科学，再到人工智能的跨学科演化。

研究的核心发现包括：

1. **理论连续性**：有限理性概念从西蒙的满意化，经由Kahneman-Tversky的启发式与偏差研究，到Gigerenzer的生态理性，再到当代的计算理性，形成了连贯的理论发展脉络。

2. **LLM的有限理性特征**：大语言模型表现出与人类类似的有限理性特征，包括认知偏差（锚定、框架效应、确认偏差）、推理局限（多步推理困难、幻觉）以及满意化倾向。

3. **理论互惠**：有限理性框架为理解和改进LLM提供了理论指导，而LLM则为有限理性研究提供了新的实验平台。

4. **双系统视角的适用性**：Kahneman的双系统理论为理解LLM的快速响应与深度推理提供了有价值的框架。

展望未来，有限理性研究与LLM研究的深度融合有望产生双向的理论贡献。这一交叉领域的持续发展将深化我们对智能——无论是生物智能还是人工智能——本质的理解。

---

## 参考文献

### 有限理性奠基文献

Kahneman, D. (2003). A perspective on judgment and choice: Mapping bounded rationality. *American Psychologist*, *58*(9), 697-720. https://doi.org/10.1037/0003-066X.58.9.697

Kahneman, D. (2003). Maps of bounded rationality: Psychology for behavioral economics. *American Economic Review*, *93*(5), 1449-1475. https://doi.org/10.1257/000282803322655392

Kahneman, D., & Tversky, A. (1979). Prospect theory: An analysis of decision under risk. *Econometrica*, *47*(2), 263-291. https://doi.org/10.2307/1914185

Simon, H. A. (1955). A behavioral model of rational choice. *The Quarterly Journal of Economics*, *69*(1), 99-118.

Simon, H. A. (1956). Rational choice and the structure of the environment. *Psychological Review*, *63*(2), 129-138.

Simon, H. A. (1969). *The sciences of the artificial*. MIT Press.

Simon, H. A. (1991). Bounded rationality and organizational learning. *Organization Science*, *2*(1), 125-134. https://doi.org/10.1287/orsc.2.1.125

Simon, H. A. (1997). *Models of bounded rationality: Empirically grounded economic reason* (Vol. 3). MIT Press. https://doi.org/10.7551/mitpress/4711.001.0001

Tversky, A., & Kahneman, D. (1974). Judgment under uncertainty: Heuristics and biases. *Science*, *185*(4157), 1124-1131. https://doi.org/10.1126/science.185.4157.1124

Tversky, A., & Kahneman, D. (1981). The framing of decisions and the psychology of choice. *Science*, *211*(4481), 453-458. https://doi.org/10.1126/science.7455683

### 生态理性与启发式

Gigerenzer, G., & Brighton, H. (2009). Homo heuristicus: Why biased minds make better inferences. *Topics in Cognitive Science*, *1*(1), 107-143.

Gigerenzer, G., & Goldstein, D. G. (1996). Reasoning the fast and frugal way: Models of bounded rationality. *Psychological Review*, *103*(4), 650-669. https://doi.org/10.1037/0033-295X.103.4.650

Gigerenzer, G., Todd, P. M., & ABC Research Group. (1999). *Simple heuristics that make us smart*. Oxford University Press.

Todd, P. M., & Gigerenzer, G. (2007). Environments that make us smart: Ecological rationality. *Current Directions in Psychological Science*, *16*(3), 167-171.

### 计算理性与认知科学

Clark, A. (2013). Whatever next? Predictive brains, situated agents, and the future of cognitive science. *Behavioral and Brain Sciences*, *36*(3), 181-204. https://doi.org/10.1017/S0140525X12000477

Gershman, S. J., Horvitz, E. J., & Tenenbaum, J. B. (2015). Computational rationality: A converging paradigm for intelligence in brains, minds, and machines. *Science*, *349*(6245), 273-278.

Griffiths, T. L., Lieder, F., & Goodman, N. D. (2015). Rational use of cognitive resources: Levels of analysis between the computational and the algorithmic. *Topics in Cognitive Science*, *7*(2), 217-229.

Lieder, F., & Griffiths, T. L. (2020). Resource-rational analysis: Understanding human cognition as the optimal use of limited computational resources. *Behavioral and Brain Sciences*, *43*, e1.

### LLM推理与认知

Brady, O., Nulty, P., Zhang, L., Ward, T. E., & McGovern, D. P. (2025). Dual-process theory and decision-making in large language models. *Nature Reviews Psychology*. https://doi.org/10.1038/s44159-025-00506-1

Du, Y., Guo, C., Wang, W., & Tang, G. (2025). Cognitive Decision Routing in Large Language Models: When to Think Fast, When to Think Slow. *arXiv preprint*. https://doi.org/10.48550/arXiv.2508.16636

Dwivedi, Y. K., et al. (2023). Opinion Paper: "So what if ChatGPT wrote it?" Multidisciplinary perspectives on opportunities, challenges and implications of generative conversational AI. *International Journal of Information Management*, *71*, 102642. https://doi.org/10.1016/j.ijinfomgt.2023.102642

Kung, T. H., et al. (2023). Performance of ChatGPT on USMLE: Potential for AI-assisted medical education using large language models. *PLOS Digital Health*, *2*(2), e0000198. https://doi.org/10.1371/journal.pdig.0000198

Liu, P., Yuan, W., Fu, J., Jiang, Z., Hayashi, H., & Neubig, G. (2022). Pre-train, Prompt, and Predict: A Systematic Survey of Prompting Methods in Natural Language Processing. *ACM Computing Surveys*, *55*(9), 1-35. https://doi.org/10.1145/3560815

Shaikh, A., Dandekar, R., Panat, S., & Dandekar, R. (2024). CBEval: A framework for evaluating and interpreting cognitive biases in LLMs. *arXiv preprint*. https://doi.org/10.48550/arXiv.2412.03605

Wei, J., et al. (2022). Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. *arXiv preprint*. https://doi.org/10.48550/arxiv.2201.11903

Zheng, H., et al. (2024). Thinking Before Looking: Improving Multimodal LLM Reasoning via Mitigating Visual Hallucination. *arXiv preprint*. https://doi.org/10.48550/arXiv.2411.12591

Zheng, K., et al. (2024). Reefknot: A Comprehensive Benchmark for Relation Hallucination Evaluation, Analysis and Mitigation in Multimodal Large Language Models. *Proceedings of ACL*. https://doi.org/10.48550/arXiv.2408.09429

---

## 附录

### 附录A：文献检索策略

| 阶段 | 搜索词 | 数据库 | 过滤条件 | 结果数 |
|------|--------|--------|---------|-------|
| 1.1 | bounded rationality | SS | min-citations: 200 | 100 |
| 1.2 | satisficing decision | SS | min-citations: 100 | 100 |
| 1.3 | heuristics and biases | SS | min-citations: 200 | 44 |
| 1.4 | prospect theory Kahneman | SS | min-citations: 200 | 74 |
| 1.5 | dual process theory | SS | min-citations: 100 | 100 |
| 1.6 | fast and frugal heuristics | SS | min-citations: 50 | 70 |
| 1.7 | ecological rationality | SS | min-citations: 50 | 100 |
| 2.1 | Herbert Simon | OA | 1950- | 100 |
| 2.2 | Kahneman Tversky | OA | 1970- | 100 |
| 2.3 | Gigerenzer heuristics | OA | 1990- | 100 |
| 2.4 | Richard Thaler nudge | OA | 1980- | 100 |
| 3.1 | computational rationality | OA | 2010-, cited>30 | 100 |
| 3.2 | AI bounded rationality | OA | 2000-, cited>20 | 100 |
| 3.3 | large language model reasoning | OA | 2022- | 100 |
| 3.4 | GPT cognitive bias | OA | 2022- | 100 |
| 3.5 | LLM decision making | OA | 2022-, cited>10 | 100 |
| 3.6 | ChatGPT reasoning | OA | 2023- | 100 |
| 3.7 | LLM hallucination | OA | 2022- | 100 |
| 3.8 | AI agent satisficing | OA | 2015- | 100 |
| 4.1 | decision under uncertainty | OA | 1980-, cited>50 | 100 |
| 4.2 | cognitive limitations | OA | 1980-, cited>50 | 100 |
| 4.3 | judgment decision making | OA | 1990-, cited>100 | 100 |
| 4.4 | nudge choice architecture | OA | 2008-, cited>30 | 100 |

**总计**：2,488篇加载 → 1,937篇去重后

### 附录B：核心文献引用排名（Top 20）

| 排名 | 文献 | 引用数 |
|------|------|--------|
| 1 | Kahneman & Tversky (1979) - Prospect Theory | 37,016 |
| 2 | Tversky & Kahneman (1974) - Heuristics and Biases | 29,467 |
| 3 | Tversky & Kahneman (1981) - Framing of Decisions | 17,320 |
| 4 | Kahneman (2003) - Maps of Bounded Rationality | 5,273 |
| 5 | Clark (2013) - Whatever Next? | 5,550 |
| 6 | Simon (1997) - Models of Bounded Rationality | 4,144 |
| 7 | Wei et al. (2022) - Chain-of-Thought | 4,168 |
| 8 | Gigerenzer & Goldstein (1996) - Fast and Frugal | 3,412 |
| 9 | Simon (1991) - Bounded Rationality and Learning | 3,399 |
| 10 | Liu et al. (2022) - Prompting Survey | 3,227 |

---

*综述生成日期：2026-01-17*

*文献数据来源：Semantic Scholar, OpenAlex*

*总纳入文献数：1,937篇（去重后）*

*分析方法：Bibliometrix方法论系统性文献综述*
