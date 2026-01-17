# Psych Review Skill

心理学系统文献综述技能 - 基于 [Agent Skills](https://github.com/agentskills/agentskills) 开放格式的学术研究助手。

## 功能简介

这是一个帮助研究者进行心理学领域系统文献综述的 Agent Skill，支持：

- 多数据库文献检索（Semantic Scholar、OpenAlex、PsycINFO）
- PRISMA 标准流程
- APA 第 7 版格式输出
- 自动生成引用和参考文献

## 文件结构

```
psych-review/
│
├── SKILL.md                 # 核心技能定义文件（英文）
├── SKILL.zh.md              # 核心技能定义文件（中文）
│
├── scripts/                 # Python 脚本工具
│   ├── search_semantic_scholar.py   # Semantic Scholar 搜索（推荐）
│   ├── search_openalex.py           # OpenAlex 开放数据库搜索
│   ├── aggregate_results.py         # 多数据库结果聚合去重
│   ├── verify_apa_citations.py      # APA 引用格式验证
│   └── generate_apa_pdf.py          # 生成 APA 格式 PDF
│
├── references/              # 参考文档
│   ├── workflow-guide.md    # 完整工作流程指南
│   ├── apa7_guide.md        # APA 第 7 版完整格式指南
│   ├── effect_sizes.md      # 效应量计算与解释
│   ├── psycinfo_thesaurus.md # PsycINFO 主题词表
│   └── quality_tools.md     # 研究质量评估工具
│
├── assets/                  # 模板资源
│   └── apa7_template.md     # APA 格式论文模板
│
└── README.md                # 本文件
```

## 快速开始

### 1. 环境准备

```bash
# 确保已安装 Python 3.8+
python --version

# 安装依赖
pip install requests
```

### 2. 安装技能

将整个 `psych-review` 文件夹放置到 Agent 的技能目录。

以 Claude Code 为例：

```bash
# 项目级别（仅当前项目可用）
your-project/.claude/skills/psych-review/

# 用户级别（所有项目可用）
~/.claude/skills/psych-review/
```

### 3. 技能如何工作

Agent Skills 采用**渐进式披露**机制：

1. **发现阶段**：Agent 启动时加载技能的 `name` 和 `description` 元数据
2. **激活阶段**：当用户任务匹配技能描述时，Agent 读取完整的 `SKILL.md` 指令
3. **执行阶段**：Agent 按照指令执行，调用脚本和参考文档

### 4. 使用技能

通过**自然语言描述任务**，Agent 会自动匹配并激活相关技能：

```
帮我做一个关于青少年心理健康的系统文献综述，时间范围 2020-2024
```

```
I need a systematic review on mindfulness-based interventions for anxiety
```

> **注意**：Skills 不是通过 `/skill-name` 斜杠命令调用的（那是 Commands 的调用方式）。Skills 是 Agent 根据任务描述自动匹配激活的。

## 使用示例

### 示例 1：基础文献搜索

```bash
# 搜索 Semantic Scholar（推荐，免费且稳定）
python scripts/search_semantic_scholar.py "cognitive behavioral therapy" \
  --field Psychology \
  --year 2020-2024 \
  --limit 30 \
  --output results.json
```

### 示例 2：高引用论文筛选

```bash
# 只获取引用数 > 50 的论文
python scripts/search_semantic_scholar.py "emotion regulation" \
  --field Psychology \
  --min-citations 50 \
  --output high_cited.json
```

### 示例 3：多数据库搜索并去重

```bash
# 搜索两个数据库
python scripts/search_semantic_scholar.py "mindfulness depression" \
  --output data/ss_results.json

python scripts/search_openalex.py "mindfulness depression" \
  --from-year 2020 \
  --output data/oa_results.json

# 聚合并去重
python scripts/aggregate_results.py \
  data/ss_results.json \
  data/oa_results.json \
  --deduplicate \
  --output data/merged.json
```

### 示例 4：验证 APA 引用格式

```bash
python scripts/verify_apa_citations.py my_review.md
```

## 脚本参数速查

### search_semantic_scholar.py

| 参数 | 说明 | 示例 |
|------|------|------|
| `query` | 搜索词（必填） | `"anxiety treatment"` |
| `--field` | 学科领域 | `Psychology`, `Neuroscience` |
| `--year` | 年份范围 | `2020-2024` |
| `--min-citations` | 最低引用数 | `50` |
| `--open-access` | 仅开放获取 | 无需值 |
| `--limit` | 返回数量 | `30`（默认 50，最大 100）|
| `--output` | 输出文件 | `results.json` |

### search_openalex.py

| 参数 | 说明 | 示例 |
|------|------|------|
| `query` | 搜索词（必填） | `"depression adolescent"` |
| `--concept` | 学科概念 | `Psychology` |
| `--from-year` | 起始年份 | `2020` |
| `--to-year` | 结束年份 | `2024` |
| `--peer-reviewed` | 仅同行评审 | 无需值 |
| `--sort` | 排序方式 | `cited`, `recent`, `relevance` |
| `--output` | 输出文件 | `results.json` |

## 输出格式

搜索结果保存为 JSON 格式：

```json
{
  "query": "adolescent mental health",
  "total_count": 181923,
  "results": [
    {
      "title": "论文标题",
      "authors": "Smith, J., & Jones, M.",
      "year": 2024,
      "journal": "Journal Name",
      "doi": "https://doi.org/xxx",
      "cited_by_count": 150,
      "apa_citation": "Smith, J., & Jones, M. (2024). Title. *Journal*. https://doi.org/xxx",
      "abstract": "摘要内容..."
    }
  ]
}
```

## 工作流程

```
1. 界定研究问题（PICOS 框架）
   ↓
2. 多数据库搜索
   ├── Semantic Scholar（首选）
   ├── OpenAlex（备选）
   └── PsycINFO（需订阅）
   ↓
3. 结果聚合去重
   ↓
4. 筛选与质量评估
   ↓
5. 数据提取与综合
   ↓
6. 生成 APA 格式综述
```

## 常见问题

### Q: Semantic Scholar 提示 "Rate limited"

脚本会自动等待重试。如需更高配额，可申请 API Key：
https://www.semanticscholar.org/product/api

### Q: OpenAlex 使用 `--concept` 返回 0 结果

OpenAlex 的概念标记基于机器学习，建议：
- 不使用概念过滤进行宽泛搜索
- 或使用多个概念：`--concepts "Psychology,Mental Health"`

### Q: 如何选择数据库？

| 场景 | 推荐 |
|------|------|
| 快速开始 | Semantic Scholar |
| 心理学核心文献 | PsycINFO（需订阅）|
| 开放获取/引文分析 | OpenAlex |
| 认知科学 | MIT CogNet |

## 参考资源

- [Agent Skills 规范](https://github.com/agentskills/agentskills)
- [APA Style 官方指南](https://apastyle.apa.org/)
- [PRISMA 2020 声明](http://www.prisma-statement.org/)
- [Semantic Scholar API](https://www.semanticscholar.org/product/api)
- [OpenAlex 文档](https://docs.openalex.org/)

## 版本历史

- **v0.0.4** (2025-12-25) - 重构以符合 Agent Skills 规范
- **v0.0.3** - 新增完整教程示例、常见问题解答
- **v0.0.2** - 修复 OpenAlex 概念过滤，新增缓存和调试模式
- **v0.0.1** - 初始版本

## 许可证

MIT License
