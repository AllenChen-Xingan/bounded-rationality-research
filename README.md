# Bounded Rationality Research

有限理性概念的演变及其在AI/大语言模型时代的应用 - 系统性文献综述

## 项目简介

本项目是一个系统性文献综述研究，探讨赫伯特·西蒙（Herbert A. Simon）的有限理性（Bounded Rationality）概念从1955年提出至今的理论发展，以及这一经典概念在人工智能时代——特别是大语言模型（LLM）研究中的应用与拓展。

## 研究问题

1. 有限理性概念自1955年以来经历了怎样的理论演变？
2. 有限理性框架如何被应用于理解人工智能系统的决策行为？
3. 大语言模型是否表现出有限理性特征？其认知局限与人类有何异同？
4. 有限理性视角为LLM研究和应用提供了哪些启示？

## 文献计量数据

| 指标 | 数值 |
|------|------|
| 总检索文献 | 2,488篇 |
| 去重后唯一文献 | **1,937篇** |
| 数据来源 | Semantic Scholar, OpenAlex |
| 检索策略 | Bibliometrix方法论 |

## 核心高被引文献

| 文献 | 引用数 |
|------|--------|
| Kahneman & Tversky - Prospect Theory (1979) | 37,016 |
| Tversky & Kahneman - Heuristics and Biases (1974) | 29,467 |
| Tversky & Kahneman - Framing of Decisions (1981) | 17,320 |
| Wei et al. - Chain-of-Thought Prompting (2022) | 4,168 |
| Gigerenzer & Goldstein - Fast and Frugal (1996) | 3,412 |

## 项目结构

```
bounded-rationality/
├── README.md                          # 项目说明
├── data/
│   └── bounded-rationality-ai-llm-review/
│       ├── research_framework.md      # 研究框架
│       ├── review.md                  # 初版综述
│       └── v2/                        # 增强版
│           ├── review_enhanced.md     # 增强版综述（主文档）
│           ├── bibliometric_analysis_report.md  # 计量分析报告
│           ├── search_strategy_v2.md  # 搜索策略
│           ├── aggregated_all_v2.json # 聚合文献数据
│           └── *.json                 # 各主题搜索结果
└── .claude/
    └── skills/
        └── psych-review/              # 文献检索工具
```

## 主要发现

### 1. 有限理性理论演变

- **奠基期（1955-1978）**：Simon的满意化概念
- **发展期（1979-2000）**：Kahneman-Tversky的启发式与偏差研究
- **整合期（1990-2015）**：Gigerenzer的生态理性与快速节俭启发式
- **融合期（2015-至今）**：计算理性与AI时代

### 2. LLM的有限理性特征

- **认知偏差**：锚定效应、框架效应、确认偏差
- **推理局限**：多步推理困难、幻觉问题
- **双系统特征**：快速响应（系统1）vs 链式思维（系统2）

### 3. 理论互惠

- 有限理性框架为理解LLM提供理论指导
- LLM为有限理性研究提供新的实验平台

## 使用的工具

- **Semantic Scholar API**：学术文献搜索
- **OpenAlex API**：开放获取文献搜索
- **psych-review skill**：心理学文献综述工具

## 引用

如果使用本研究，请引用：

```
有限理性概念的演变及其在AI/大语言模型时代的应用：系统性文献综述
Bounded Rationality: From Simon to Large Language Models
2026
```

## 许可证

MIT License

---

*项目创建日期：2026-01-17*
