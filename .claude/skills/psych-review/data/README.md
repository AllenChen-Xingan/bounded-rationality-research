# 心理学系统文献综述 - 项目目录

## 目录结构

本目录包含所有文献综述项目。每个项目都在独立的子目录中，便于组织和管理。

```
data/
├── adolescent-mental-health-2020-2024/   # 示例：青少年心理健康综述
│   ├── research_framework.md             # 研究框架（PICOS）
│   ├── oa_psychology.json                # OpenAlex 搜索结果
│   ├── oa_results.json                   # OpenAlex 通用搜索结果
│   ├── adolescent_mental_health_review.md # 最终综述文档
│   └── README.md                          # 项目说明
├── templates/                             # 模板文件
│   └── research_framework_template.md    # 研究框架模板
└── README.md                              # 本文件
```

## 当前项目

### 活跃项目

| 项目名称 | 主题 | 状态 | 最后更新 |
|---------|------|------|---------|
| adolescent-mental-health-2020-2024 | 青少年心理健康研究进展 | ✅ 已完成 | 2025-12-25 |

### 归档项目

暂无归档项目。

## 创建新项目

### 快速开始

```bash
# 1. 创建项目目录
PROJECT_NAME="your-review-topic-$(date +%Y%m%d)"
mkdir -p "data/$PROJECT_NAME"

# 2. 复制模板
cp data/templates/research_framework_template.md "data/$PROJECT_NAME/research_framework.md"

# 3. 编辑研究框架
# 使用你喜欢的编辑器编辑 research_framework.md

# 4. 开始搜索文献
python scripts/search_openalex.py "your query" \
  --from-year 2020 \
  --sort cited \
  --output "data/$PROJECT_NAME/results.json"
```

### 项目命名规范

**推荐格式：**
- 描述性：`adolescent-mental-health-2020-2024`
- 主题式：`covid-impact-youth-psychology`
- 时间戳：`review-20251225-095000`
- 组合式：`meta-analysis-cbt-effectiveness-2025`

**命名建议：**
- ✅ 使用小写字母和连字符
- ✅ 包含主题和时间范围
- ✅ 保持简洁（< 50 字符）
- ❌ 避免空格和特殊字符
- ❌ 避免非ASCII字符

## 项目文件清单

每个项目目录应包含：

### 必需文件
- `research_framework.md` - 研究框架（PICOS）
- `*.json` - 文献搜索结果
- `review.md` - 最终综述文档
- `README.md` - 项目说明

### 可选文件
- `notes.md` - 研究笔记
- `data_extraction.xlsx` - 数据提取表
- `prisma_flowchart.png` - PRISMA流程图
- `references.bib` - BibTeX参考文献

## 项目生命周期

### 1. 规划阶段
- [x] 创建项目目录
- [x] 定义研究问题（PICOS）
- [x] 确定检索策略

### 2. 检索阶段
- [x] 搜索数据库
- [x] 保存搜索结果
- [x] 记录检索参数

### 3. 筛选阶段
- [ ] 标题/摘要筛选
- [ ] 全文筛选
- [ ] 记录排除原因

### 4. 提取阶段
- [ ] 提取关键数据
- [ ] 质量评估
- [ ] 记录特征

### 5. 综合阶段
- [ ] 撰写综述
- [ ] 验证引用格式
- [ ] 同行评审

### 6. 完成阶段
- [x] 生成最终文档
- [x] 创建项目README
- [ ] 归档（可选）

## 归档项目

完成的项目可以移动到 `archived/` 子目录：

```bash
mkdir -p data/archived
mv data/completed-project-name data/archived/
```

## 模板使用

### 研究框架模板

使用模板快速开始新项目：

```bash
# 复制模板到新项目
cp data/templates/research_framework_template.md \
   data/your-new-project/research_framework.md

# 编辑模板
open data/your-new-project/research_framework.md
```

模板包含：
- PICOS 框架结构
- 纳入/排除标准
- 检索策略规划
- 时间线追踪

## 最佳实践

### 文件命名
- 使用描述性名称
- 保持一致性
- 避免版本号（使用git）

### 数据管理
- 保留原始搜索结果（JSON）
- 记录所有检索参数
- 定期备份

### 版本控制
- 使用 git 追踪变更
- 提交有意义的消息
- 定期推送到远程仓库

### 文档化
- 记录所有决策
- 更新项目README
- 注释特殊处理

## 故障排查

### 常见问题

**Q: 项目目录太多，如何管理？**
A: 使用归档目录，或按年份、主题创建子目录。

**Q: 如何在多个项目间共享参考文献？**
A: 考虑使用 Zotero 或 EndNote 等文献管理工具。

**Q: 项目中途想更改目录名？**
A: 使用 `git mv` 保留历史记录：
```bash
git mv data/old-name data/new-name
```

## 获取帮助

- 查看 [SKILL.md](../SKILL.md) 或 [SKILL.zh.md](../SKILL.zh.md)
- 查看 [MIGRATION_GUIDE.md](../MIGRATION_GUIDE.md) 了解版本迁移
- 查看模板文件获取示例

## 统计信息

- **总项目数：** 1
- **活跃项目：** 0
- **已完成项目：** 1
- **归档项目：** 0
- **最后更新：** 2025-12-25

---

**维护者：** 42ailab  
**版本：** 0.0.5  
**最后更新：** 2025-12-25
