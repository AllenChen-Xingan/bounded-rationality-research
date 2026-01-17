---
name: psych-review
description: Conduct systematic literature reviews using psychology databases like PsycINFO, Semantic Scholar, and OpenAlex, generating professional documents in APA 7th edition format. Use this skill for systematic reviews, meta-analyses, or scoping reviews in psychology, cognitive science, and neuroscience.
allowed-tools: Read Write Edit Bash WebFetch
metadata:
  author: 42ailab
  version: "0.0.5"
  domain: psychology
---

# Psychology Systematic Literature Review

Conduct systematic literature reviews following APA standards and PRISMA guidelines. For detailed instructions, see [references/workflow-guide.md](references/workflow-guide.md).

## When to Use

**Suitable for:**
- Systematic reviews in psychology, cognitive science, and neuroscience
- Meta-analyses of clinical psychology intervention effects
- Scoping reviews in developmental and social psychology
- Literature review chapters for dissertations or journal submissions

**Not suitable for:**
- Biomedical/clinical medical research (use general `literature-review` skill)
- Non-academic quick information gathering

## Quick Start Example

### Step 1: Create Project Directory

Each literature review should be in its own directory to keep files organized:

```bash
# Create a project directory with timestamp or descriptive name
PROJECT_NAME="adolescent-mental-health-2020-2024"
# Or use timestamp: PROJECT_NAME="review-$(date +%Y%m%d-%H%M%S)"
mkdir -p "data/$PROJECT_NAME"
```

**Directory Structure:**
```
data/
├── adolescent-mental-health-2020-2024/
│   ├── research_framework.md
│   ├── ss_results.json
│   ├── oa_results.json
│   ├── review.md
│   └── README.md
├── another-review-project/
│   └── ...
```

### Step 2: Define Research Question (PICOS)

```markdown
**Research Question:** What are the research advances in adolescent mental health (2020-2024)?

**PICOS:**
- **P**opulation: Adolescents (10-19 years)
- **I**nterest: Mental health (anxiety, depression)
- **C**omparison: N/A (scoping review)
- **O**utcome: Mental health status, interventions
- **S**tudy design: Various
```

Save this to `data/$PROJECT_NAME/research_framework.md`

### Step 3: Search Databases

```bash
# Semantic Scholar (Recommended - Free)
python scripts/search_semantic_scholar.py "adolescent mental health" \
  --field Psychology \
  --year 2020-2024 \
  --limit 30 \
  --output "data/$PROJECT_NAME/ss_results.json"

# OpenAlex (Alternative - Free)
python scripts/search_openalex.py "adolescent mental health" \
  --from-year 2020 \
  --peer-reviewed \
  --sort cited \
  --output "data/$PROJECT_NAME/oa_results.json"
```

### Step 4: Generate Review

Write the review following this structure and save to `data/$PROJECT_NAME/review.md`:

```markdown
# Review Title

## Abstract
## 1. Introduction
## 2. Methods
## 3. Results
## 4. Discussion
## 5. Conclusion
## References (APA 7th edition)
```

### Step 5: Verify Citations

```bash
python scripts/verify_apa_citations.py "data/$PROJECT_NAME/review.md"
```

## Quick Reference

| Task | Command |
|------|---------|
| Search Semantic Scholar | `scripts/search_semantic_scholar.py "query" --field Psychology --year 2020-2024` |
| Search OpenAlex | `scripts/search_openalex.py "query" --from-year 2020 --peer-reviewed` |
| Aggregate & Deduplicate | `scripts/aggregate_results.py *.json --deduplicate` |
| Verify APA Citations | `scripts/verify_apa_citations.py document.md` |

## Database Selection

| Scenario | Recommended |
|----------|-------------|
| Quick start / Free | Semantic Scholar |
| Core psychology | PsycINFO (subscription required) |
| Open access / Citations | OpenAlex |
| Cognitive science | MIT CogNet |

## Scripts

| Script | Function |
|--------|----------|
| `scripts/search_semantic_scholar.py` | Semantic Scholar search (Primary) |
| `scripts/search_openalex.py` | OpenAlex API search |
| `scripts/aggregate_results.py` | Result aggregation & deduplication |
| `scripts/verify_apa_citations.py` | APA citation verification |
| `scripts/generate_apa_pdf.py` | Generate APA format PDF |

## Reference Documents

- [references/workflow-guide.md](references/workflow-guide.md) - Complete workflow guide
- [references/apa7_guide.md](references/apa7_guide.md) - APA 7th Edition format guide
- [references/effect_sizes.md](references/effect_sizes.md) - Effect size calculation
- [references/quality_tools.md](references/quality_tools.md) - Quality assessment tools

## APA Citation Quick Reference

**In-text:** (Smith, 2023) | Smith (2023) | (Smith et al., 2023)

**Reference:**
```
Author, A. A. (Year). Title. Journal, Volume(Issue), Pages. https://doi.org/xxx
```

## Best Practices

### Project Naming Conventions

**Recommended formats:**
- Descriptive: `adolescent-mental-health-2020-2024`
- Topic-based: `covid-impact-on-youth-psychology`
- Timestamp: `review-20251225-095000`
- Combined: `meta-analysis-cbt-effectiveness-2025`

**Directory organization:**
```
data/
├── adolescent-mental-health-2020-2024/   # Active project
├── archived/                              # Completed reviews
│   └── previous-review-2024/
└── templates/                             # Template files
    └── research_framework_template.md
```

### Workflow Tips

1. **Always create a new project directory** for each review
2. **Document your search strategy** in `research_framework.md`
3. **Keep raw data** (JSON files) for reproducibility
4. **Use version control** (git) for tracking changes
5. **Generate a README** summarizing key findings

## Common Issues

| Issue | Solution |
|-------|----------|
| OpenAlex returns 0 results | Remove `--concept` filter or use `--debug` |
| Rate limited | Script auto-retries; consider API key |
| Too many results | Add `--min-citations 50` or `--sort cited` |
| Files mixed between projects | Use separate directories per project |

## External Resources

- APA Style: https://apastyle.apa.org/
- PRISMA 2020: http://www.prisma-statement.org/
- Semantic Scholar API: https://www.semanticscholar.org/product/api

---

**Changelog:**
- *v0.0.5 - Added project directory organization for better file management*
- *v0.0.4 - Restructured for Agent Skills specification compliance*
