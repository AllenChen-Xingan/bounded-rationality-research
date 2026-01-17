# 增强版搜索策略 - 基于Bibliometrix方法论

## Bibliometrix核心方法借鉴

### 1. Bradford定律（核心期刊识别）
识别有限理性研究的核心期刊，针对性搜索

### 2. Lotka定律（关键作者识别）
识别高产和高影响力作者，搜索其代表作

### 3. 引文分析（Citation Analysis）
- 使用min-citations过滤获取高被引核心文献
- 分层获取：经典文献(500+) → 重要文献(100+) → 近期文献(50+)

### 4. 关键词共现分析（Keyword Co-occurrence）
从核心文献提取高频关键词，扩展搜索词

### 5. 历史直接引文网络（Historiograph）
追溯有限理性概念的知识演化路径

---

## 搜索策略设计

### 阶段1：奠基性高被引文献（经典文献层）

**1.1 有限理性核心概念**
- "bounded rationality" (min-citations: 200)
- "satisficing" decision (min-citations: 100)
- "Simon" bounded rationality (min-citations: 100)

**1.2 认知启发式经典**
- "heuristics and biases" (min-citations: 200)
- "prospect theory" Kahneman (min-citations: 200)
- "dual process" cognition (min-citations: 100)

**1.3 生态理性**
- "ecological rationality" (min-citations: 50)
- "fast and frugal heuristics" (min-citations: 50)

### 阶段2：关键作者文献

**核心作者列表：**
1. Herbert A. Simon - 有限理性创始人
2. Daniel Kahneman - 行为经济学、双系统理论
3. Amos Tversky - 启发式与偏差
4. Gerd Gigerenzer - 生态理性、快速节俭启发式
5. Reinhard Selten - 有限理性博弈论
6. Richard Thaler - 行为经济学

### 阶段3：AI与有限理性交叉领域

**3.1 计算理性**
- "computational rationality" (min-citations: 50)
- "resource-rational" cognition
- "bounded optimality" AI

**3.2 AI决策**
- "artificial intelligence" "bounded rationality" (min-citations: 30)
- "machine learning" "cognitive bias"
- "AI agent" satisficing

### 阶段4：大语言模型认知特征

**4.1 LLM推理研究**
- "large language model" reasoning (min-citations: 30, 2022-2026)
- "LLM" "cognitive bias" (2022-2026)
- "GPT" reasoning limitations (2022-2026)

**4.2 LLM行为分析**
- "language model" "decision making" (min-citations: 20)
- "ChatGPT" OR "GPT-4" psychological
- "LLM" "dual process" OR "System 1" OR "System 2"

### 阶段5：关键词扩展搜索

基于初步结果的高频关键词进行补充搜索：
- decision under uncertainty
- cognitive limitations
- information processing
- judgment and decision making
- behavioral economics
- nudge theory

---

## 预期文献数量

| 阶段 | 搜索次数 | 每次获取 | 预期总量 |
|------|---------|---------|---------|
| 阶段1 | 8 | 100 | 800 |
| 阶段2 | 6 | 100 | 600 |
| 阶段3 | 6 | 100 | 600 |
| 阶段4 | 6 | 100 | 600 |
| 阶段5 | 5 | 100 | 500 |
| **总计** | 31 | - | ~3100 |
| **去重后预估** | - | - | ~1500-2000 |

---

*策略版本：v2.0*
*创建日期：2026-01-17*
