---
name: psych-review
description: 使用 PsycINFO、Semantic Scholar、OpenAlex 等心理学数据库进行系统文献综述，生成 APA 第 7 版格式的专业文档。当进行心理学、认知科学、神经科学领域的系统综述、元分析或范围综述时使用此技能。
allowed-tools: Read Write Edit Bash WebFetch
metadata:
  author: 42ailab
  version: "0.0.5"
  domain: psychology
---

# 心理学系统文献综述

遵循 APA 标准和 PRISMA 指南进行系统文献综述。详细说明请参阅 [references/workflow-guide.md](references/workflow-guide.md)。

## 何时使用

**适用场景：**
- 心理学、认知科学、神经科学领域的系统综述
- 临床心理学干预效果的元分析
- 发展心理学、社会心理学的范围综述
- 学位论文或期刊投稿的文献综述章节

**不适用：**
- 生物医学/临床医学研究（使用通用 `literature-review` 技能）
- 非学术性的快速资料收集

## 快速开始示例

### 步骤 1：创建项目目录

每次文献综述都应该在独立的目录中，以保持文件组织清晰：

```bash
# 使用描述性名称或时间戳创建项目目录
PROJECT_NAME="adolescent-mental-health-2020-2024"
# 或使用时间戳：PROJECT_NAME="review-$(date +%Y%m%d-%H%M%S)"
mkdir -p "data/$PROJECT_NAME"
```

**目录结构：**
```
data/
├── adolescent-mental-health-2020-2024/
│   ├── research_framework.md    # 研究框架
│   ├── ss_results.json          # Semantic Scholar 结果
│   ├── oa_results.json          # OpenAlex 结果
│   ├── review.md                # 综述文档
│   └── README.md                # 项目说明
├── another-review-project/
│   └── ...
```

### 步骤 2：界定研究问题（PICOS）

```markdown
**研究问题：** 2020-2024年青少年心理健康领域有哪些研究进展？

**PICOS：**
- **P**opulation：青少年（10-19岁）
- **I**nterest：心理健康（焦虑、抑郁）
- **C**omparison：不适用（范围综述）
- **O**utcome：心理健康状况、干预效果
- **S**tudy design：各类研究设计
```

将此内容保存到 `data/$PROJECT_NAME/research_framework.md`

### 步骤 3：搜索数据库

```bash
# Semantic Scholar（推荐 - 免费）
python scripts/search_semantic_scholar.py "adolescent mental health" \
  --field Psychology \
  --year 2020-2024 \
  --limit 30 \
  --output "data/$PROJECT_NAME/ss_results.json"

# OpenAlex（备选 - 免费）
python scripts/search_openalex.py "adolescent mental health" \
  --from-year 2020 \
  --peer-reviewed \
  --sort cited \
  --output "data/$PROJECT_NAME/oa_results.json"
```

### 步骤 4：生成综述

按以下结构撰写综述并保存到 `data/$PROJECT_NAME/review.md`：

```markdown
# 综述标题

## 摘要
## 1. 引言
## 2. 方法
## 3. 结果
## 4. 讨论
## 5. 结论
## 参考文献（APA 第 7 版格式）
```

### 步骤 5：验证引用格式

```bash
python scripts/verify_apa_citations.py "data/$PROJECT_NAME/review.md"
```

## 快速参考

| 任务 | 命令 |
|------|------|
| 搜索 Semantic Scholar | `scripts/search_semantic_scholar.py "query" --field Psychology --year 2020-2024` |
| 搜索 OpenAlex | `scripts/search_openalex.py "query" --from-year 2020 --peer-reviewed` |
| 聚合去重 | `scripts/aggregate_results.py *.json --deduplicate` |
| 验证 APA 引用 | `scripts/verify_apa_citations.py document.md` |

## 数据库选择

| 场景 | 推荐 |
|------|------|
| 快速开始 / 免费 | Semantic Scholar |
| 心理学核心文献 | PsycINFO（需订阅）|
| 开放获取 / 引文分析 | OpenAlex |
| 认知科学 | MIT CogNet |

## 脚本

| 脚本 | 功能 |
|------|------|
| `scripts/search_semantic_scholar.py` | Semantic Scholar 搜索（首选）|
| `scripts/search_openalex.py` | OpenAlex API 搜索 |
| `scripts/aggregate_results.py` | 结果聚合与去重 |
| `scripts/verify_apa_citations.py` | APA 引用验证 |
| `scripts/generate_apa_pdf.py` | 生成 APA 格式 PDF |

## 参考文档

- [references/workflow-guide.md](references/workflow-guide.md) - 完整工作流程指南
- [references/apa7_guide.md](references/apa7_guide.md) - APA 第 7 版格式指南
- [references/effect_sizes.md](references/effect_sizes.md) - 效应量计算指南
- [references/quality_tools.md](references/quality_tools.md) - 质量评估工具

## APA 引用速查

**文内引用：** (Smith, 2023) | Smith (2023) | (Smith et al., 2023)

**参考文献：**
```
Author, A. A. (Year). Title. Journal, Volume(Issue), Pages. https://doi.org/xxx
```

## 最佳实践

### 项目命名规范

**推荐格式：**
- 描述性：`adolescent-mental-health-2020-2024`
- 主题式：`covid-impact-on-youth-psychology`
- 时间戳：`review-20251225-095000`
- 组合式：`meta-analysis-cbt-effectiveness-2025`

**目录组织：**
```
data/
├── adolescent-mental-health-2020-2024/   # 活跃项目
├── archived/                              # 已完成综述
│   └── previous-review-2024/
└── templates/                             # 模板文件
    └── research_framework_template.md
```

### 工作流程建议

1. **始终为每个综述创建新的项目目录**
2. **在 `research_framework.md` 中记录搜索策略**
3. **保留原始数据**（JSON 文件）以确保可重现性
4. **使用版本控制**（git）追踪变更
5. **生成 README** 总结关键发现

## 常见问题

| 问题 | 解决方案 |
|------|----------|
| OpenAlex 返回 0 结果 | 移除 `--concept` 过滤或使用 `--debug` |
| 速率限制 | 脚本自动重试；考虑申请 API Key |
| 结果太多 | 添加 `--min-citations 50` 或 `--sort cited` |
| 不同项目文件混在一起 | 为每个项目使用独立目录 |

## 外部资源

- APA Style: https://apastyle.apa.org/
- PRISMA 2020: http://www.prisma-statement.org/
- Semantic Scholar API: https://www.semanticscholar.org/product/api

---

**更新日志：**
- *v0.0.5 - 添加项目目录组织功能，改善文件管理*
- *v0.0.4 - 重构以符合 Agent Skills 规范*
