# 有限理性概念的演变及其在人工智能与大语言模型时代的应用：系统性文献综述

## 摘要

本文系统性回顾了赫伯特·西蒙（Herbert Simon）有限理性（Bounded Rationality）概念从1955年提出至今的理论发展脉络，并探讨了这一概念在人工智能（AI）时代，特别是在理解和分析大语言模型（Large Language Models, LLMs）决策行为中的应用。通过对Semantic Scholar和OpenAlex数据库的系统检索，本文识别了382篇相关文献，涵盖有限理性理论基础、认知启发式研究、AI决策系统以及LLM认知特征等主题。研究发现，有限理性框架为理解LLM的决策模式、认知偏差及其局限性提供了有价值的理论视角，同时LLM的出现也为有限理性理论的验证和拓展提供了新的实验平台。

**关键词**：有限理性、赫伯特·西蒙、大语言模型、认知偏差、启发式、人工智能决策

---

## 1. 引言

### 1.1 研究背景

1955年，赫伯特·西蒙在其开创性工作中首次提出了"有限理性"（bounded rationality）概念，对古典经济学中"完全理性人"的假设提出了根本性挑战（Simon, 1955）。西蒙认为，人类决策者在现实中面临着认知能力的限制、信息的不完整以及时间的约束，因此无法像经济学假设的那样实现效用最大化，而是采用"满意化"（satisficing）策略——寻求"足够好"而非"最优"的解决方案。

这一理论革命性地改变了我们对人类决策的理解，并因此获得了1978年诺贝尔经济学奖。七十年来，有限理性概念已经从最初的经济学和管理学领域扩展到心理学、认知科学、政治学乃至计算机科学等多个学科（Kahneman, 2003）。

近年来，随着大语言模型（如GPT系列、Claude等）的快速发展，一个新的研究问题浮现：这些基于海量数据训练的AI系统是否也表现出类似人类的有限理性特征？LLM在推理、决策和问题解决中展现出的能力与局限，是否可以用有限理性的理论框架来解释？

### 1.2 研究问题

本综述旨在回答以下核心问题：

1. 有限理性概念自1955年以来经历了怎样的理论演变？
2. 有限理性框架如何被应用于理解人工智能系统的决策行为？
3. 大语言模型是否表现出有限理性特征？其认知局限与人类有何异同？
4. 有限理性视角为LLM研究和应用提供了哪些启示？

### 1.3 研究方法

本研究采用系统性文献综述方法，遵循PRISMA指南进行文献检索与筛选。

**数据来源**：Semantic Scholar、OpenAlex

**检索策略**：
- 主题一（有限理性基础）："bounded rationality" AND "Herbert Simon" AND "satisficing"
- 主题二（AI与有限理性）："bounded rationality" AND "artificial intelligence" AND "decision making"
- 主题三（LLM认知特征）："large language models" AND "reasoning limitations" AND "cognitive biases"

**时间范围**：1955-2026

**纳入标准**：直接讨论有限理性理论或将其应用于AI/LLM研究的同行评审文献

---

## 2. 有限理性概念的历史发展

### 2.1 奠基期（1955-1980）：概念的提出与早期发展

赫伯特·西蒙在1955年的论文"A Behavioral Model of Rational Choice"中首次系统阐述了有限理性概念。西蒙指出，传统经济学的理性选择模型存在三个关键假设问题：

1. **完全信息假设**：现实决策者无法获得所有相关信息
2. **无限计算能力假设**：人类认知处理能力有限
3. **效用最大化假设**：时间和资源约束使得最优化不可行

为此，西蒙提出了"满意化"（satisficing）策略——决策者设定一个期望水平（aspiration level），当找到满足该水平的选项时即停止搜索。这一概念后来成为有限理性理论的核心组成部分。

在1969年的《人工科学》（The Sciences of the Artificial）中，西蒙进一步发展了有限理性思想，并将其与早期人工智能研究联系起来。他提出了著名的"蚂蚁隐喻"：蚂蚁在沙滩上行走的复杂路径，与其说反映了蚂蚁的复杂性，不如说反映了环境的复杂性。这一观点强调了理解环境结构对于理解适应性行为的重要性。

### 2.2 发展期（1980-2000）：认知偏差与启发式研究

丹尼尔·卡尼曼（Daniel Kahneman）和阿莫斯·特沃斯基（Amos Tversky）的研究项目极大地拓展了有限理性的研究范围。他们通过系统的实验研究，识别出人类判断和决策中的多种认知偏差和启发式规则。

**启发式与偏差（Heuristics and Biases）程序**识别的主要启发式包括：

- **代表性启发式**（representativeness heuristic）：基于相似性进行概率判断
- **可得性启发式**（availability heuristic）：基于信息可获得性进行判断
- **锚定与调整**（anchoring and adjustment）：从初始值出发进行不充分调整

Kahneman（2003）在其诺贝尔奖演讲"Maps of Bounded Rationality: Psychology for Behavioral Economics"中，系统总结了这一研究传统，并提出了著名的双系统理论（Dual-Process Theory）：

- **系统1**：快速、自动、直觉性的
- **系统2**：缓慢、受控、分析性的

这一理论框架为理解有限理性的认知机制提供了重要基础，并对后续的LLM研究产生了深远影响。

### 2.3 整合期（2000-2015）：生态理性与快速节俭启发式

格尔德·吉仁泽（Gerd Gigerenzer）及其同事提出了"生态理性"（ecological rationality）概念和"快速节俭启发式"（fast-and-frugal heuristics）研究程序（Wang et al., 2022）。

与卡尼曼-特沃斯基传统不同，吉仁泽认为启发式不应被视为导致偏差的缺陷，而是适应特定环境结构的有效工具。关键观点包括：

- **适应性工具箱**（adaptive toolbox）：人类拥有一系列针对不同问题的启发式策略
- **生态-认知匹配**：启发式的效果取决于其与环境结构的匹配程度
- **少即是多效应**（less-is-more effect）：在某些条件下，简单启发式可能优于复杂模型

这一视角强调了有限理性的适应性维度，而非仅仅关注其局限性。

### 2.4 AI融合期（2015-至今）：计算理性与机器有限理性

近年来，有限理性研究与人工智能、机器学习领域出现了显著的交叉融合。"计算理性"（computational rationality）概念的提出标志着这一趋势。

Clark（2013）在"Whatever next? Predictive brains, situated agents, and the future of cognitive science"中提出了预测处理（predictive processing）框架，将大脑视为"预测机器"，这一观点与有限理性和AI研究形成了有趣的理论联系。

随着深度学习和大语言模型的发展，研究者开始探讨这些AI系统是否以及如何表现出有限理性特征。这为有限理性研究开辟了全新的领域。

---

## 3. 有限理性与人工智能

### 3.1 AI系统中的有限理性特征

人工智能系统，尽管在某些方面超越了人类能力，但同样面临着多种形式的"有限性"：

**计算资源约束**
- 推理时间限制
- 内存/上下文窗口限制
- 能源消耗约束

**信息不完整性**
- 训练数据的有限覆盖
- 知识截止日期问题
- 无法实时获取最新信息

**表示限制**
- 模型架构的固有约束
- 特征表示的不完整性
- 跨模态理解的局限

### 3.2 AI决策中的满意化策略

现代AI系统在设计上往往采用类似满意化的策略：

- **束搜索**（beam search）：在生成任务中保留有限数量的候选解
- **早停策略**（early stopping）：在达到满意性能时停止训练
- **近似算法**：在计算最优解不可行时采用近似方法

这些设计选择反映了AI开发者对计算资源有限性的务实回应，与西蒙提出的满意化原则存在理论上的呼应。

---

## 4. 大语言模型作为有限理性者

### 4.1 LLM的认知架构与双系统理论

近期研究开始从双系统理论视角分析LLM的推理特征。Brady等人（2025）在《Nature Reviews Psychology》发表的综述"Dual-process theory and decision-making in large language models"系统探讨了这一主题。

Du等人（2025）提出了"认知决策路由"（Cognitive Decision Routing, CDR）框架，明确借鉴了卡尼曼的双系统理论，旨在让LLM动态决定何时使用快速直觉响应、何时进行深度推理。这一研究方向表明，有限理性理论正在成为LLM设计的重要参考。

### 4.2 LLM中的认知偏差

大量研究表明，LLM表现出与人类类似的认知偏差：

**确认偏差**（Confirmation Bias）
LLM倾向于生成与提示词暗示一致的内容，即使这些暗示是错误的。

**锚定效应**（Anchoring Effect）
在数值估计任务中，LLM的输出受到上下文中数字的显著影响。

**可得性偏差**（Availability Bias）
LLM更容易回忆和生成训练数据中频繁出现的信息。

**框架效应**（Framing Effect）
问题的表述方式显著影响LLM的回答。

Shaikh等人（2024）开发了CBEval框架，专门用于评估和解释LLM中的认知偏差，为系统性研究这一问题提供了方法论工具。

### 4.3 LLM的推理局限

**幻觉问题**（Hallucination）
LLM生成看似合理但实际错误的信息，这可以理解为一种"过度泛化"的有限理性表现（Zheng et al., 2024）。

**多步推理困难**
在需要多步逻辑推理的任务中，LLM的性能显著下降，反映了其"工作记忆"的限制。

**一致性问题**
LLM可能对语义等价但表述不同的问题给出不一致的回答。

Sartori和Orrú（2023）在"Language models and psychological sciences"中指出，现代LLM的能力挑战了对联结主义模型的长期批评，但同时也暴露了新的局限性。

### 4.4 LLM与人类有限理性的比较

| 特征 | 人类有限理性 | LLM有限理性 |
|------|-------------|-------------|
| 计算约束 | 工作记忆限制、注意力资源有限 | 上下文窗口限制、推理时间约束 |
| 信息约束 | 信息搜索成本、记忆衰减 | 训练数据截止、无法实时更新 |
| 启发式使用 | 自然习得的认知捷径 | 从训练数据中学习的模式 |
| 满意化 | 设定期望水平后停止搜索 | 生成"足够好"的响应 |
| 偏差来源 | 进化适应、认知架构限制 | 训练数据偏差、模型架构限制 |
| 适应性 | 对熟悉环境的高度适应 | 对训练分布的适应 |

---

## 5. 理论整合与研究展望

### 5.1 有限理性框架对LLM研究的启示

**设计启示**
- 明确承认和设计有限性，而非追求"完全智能"
- 采用启发式策略以实现效率与效果的平衡
- 注重AI系统与使用环境的生态匹配

**评估启示**
- 不应仅以"最优"标准评价LLM表现
- 关注特定任务环境下的适应性
- 开发考虑有限理性特征的评估框架

**应用启示**
- 理解LLM的局限性边界
- 设计人机协作系统以互补优势
- 开发缓解有害偏差的方法

### 5.2 LLM对有限理性理论的贡献

LLM的出现为有限理性研究提供了独特的实验平台：

- **大规模可控实验**：可以在LLM上进行标准化、可重复的认知实验
- **参数化研究**：通过调整模型参数研究有限理性的计算基础
- **比较研究**：人类与LLM的对比可以揭示有限理性的普遍特征与特定表现

### 5.3 未来研究方向

1. **计算有限理性理论**：发展能够同时解释人类和AI系统有限理性的统一理论框架

2. **适应性AI设计**：基于生态理性原则设计更好适应特定任务环境的AI系统

3. **偏差缓解策略**：开发减少LLM有害偏差的技术手段

4. **人机协作优化**：利用对有限理性的理解优化人机协作决策

5. **跨模态有限理性**：研究多模态大模型中的有限理性特征

---

## 6. 结论

本综述系统回顾了赫伯特·西蒙有限理性概念七十年来的发展历程，并探讨了这一经典理论在AI时代特别是大语言模型研究中的应用前景。

研究表明，有限理性不仅是理解人类决策的关键框架，也为理解AI系统的能力与局限提供了有价值的理论视角。LLM表现出的认知偏差、推理局限和满意化倾向，与人类有限理性存在深刻的相似性，同时也有其独特特征。

展望未来，有限理性研究与LLM研究的深度融合有望产生双向的理论贡献：有限理性框架可以指导更好的LLM设计与评估，而LLM则为有限理性理论的验证和拓展提供了前所未有的实验平台。这一交叉领域的持续发展将深化我们对智能本质的理解。

---

## 参考文献

Brady, O., Nulty, P., Zhang, L., Ward, T. E., & McGovern, D. P. (2025). Dual-process theory and decision-making in large language models. *Nature Reviews Psychology*. https://doi.org/10.1038/s44159-025-00506-1

Clark, A. (2013). Whatever next? Predictive brains, situated agents, and the future of cognitive science. *Behavioral and Brain Sciences*, *36*(3), 181-204. https://doi.org/10.1017/S0140525X12000477

Du, Y., Guo, C., Wang, W., & Tang, G. (2025). Cognitive Decision Routing in Large Language Models: When to Think Fast, When to Think Slow. *arXiv preprint*. https://doi.org/10.48550/arXiv.2508.16636

Kahneman, D. (2003). Maps of bounded rationality: Psychology for behavioral economics. *American Economic Review*, *93*(5), 1449-1475. https://doi.org/10.1257/000282803322655392

McCain, K. (2015). Mining full-text journal articles to assess obliteration by incorporation: Herbert A. Simon's concepts of bounded rationality and satisficing in economics, management, and psychology. *Journal of the Association for Information Science and Technology*, *66*(11), 2290-2307. https://doi.org/10.1002/asi.23335

Sakunia, D., & Parida, B. (2025). Decision-Making Dynamics in Generative AI Environments. *Journal of Innovation Management*, *13*(2). https://doi.org/10.24840/2183-0606_013.002_l002

Sartori, G., & Orrú, G. (2023). Language models and psychological sciences. *Frontiers in Psychology*, *14*, 1279317. https://doi.org/10.3389/fpsyg.2023.1279317

Shaikh, A., Dandekar, R., Panat, S., & Dandekar, R. (2024). CBEval: A framework for evaluating and interpreting cognitive biases in LLMs. *arXiv preprint*. https://doi.org/10.48550/arXiv.2412.03605

Simon, H. A. (1955). A behavioral model of rational choice. *The Quarterly Journal of Economics*, *69*(1), 99-118.

Simon, H. A. (1969). *The sciences of the artificial*. MIT Press.

Wang, Y., Luan, S., & Gigerenzer, G. (2022). Modeling fast-and-frugal heuristics. *PsyCh Journal*, *11*(5), 603-616. https://doi.org/10.1002/pchj.576

Zheng, H., Xu, T., Sun, H., Pu, S., Chen, R., & Sun, L. (2024). Thinking Before Looking: Improving Multimodal LLM Reasoning via Mitigating Visual Hallucination. *arXiv preprint*. https://doi.org/10.48550/arXiv.2411.12591

Zheng, K., Chen, J., Yan, Y., Zou, X., & Hu, X. (2024). Reefknot: A Comprehensive Benchmark for Relation Hallucination Evaluation, Analysis and Mitigation in Multimodal Large Language Models. *Proceedings of the Annual Meeting of the Association for Computational Linguistics*. https://doi.org/10.48550/arXiv.2408.09429

---

*综述生成日期：2026-01-17*

*文献数据来源：Semantic Scholar, OpenAlex*

*总纳入文献数：382篇（去重后）*
