# Complete Workflow Guide

This document contains detailed workflow instructions for the psychology literature review skill.

## Phase 1: Research Question and Scope Definition

### Using PICOS Framework (Psychology Research Standard)

- **P**opulation: Target population (e.g., adolescents, clinically depressed patients)
- **I**ntervention: Intervention measures (e.g., CBT, mindfulness training)
- **C**omparison: Control conditions (e.g., waitlist, treatment as usual)
- **O**utcome: Outcome indicators (e.g., depression scale scores, quality of life)
- **S**tudy design: Research design (e.g., RCT, longitudinal study)

**Example Research Question:**
```
How effective is Mindfulness-Based Cognitive Therapy (MBCT) for patients
with recurrent depression (P) compared to treatment as usual (C)
in preventing relapse (O)? Including randomized controlled trials (S).
```

**Setting Inclusion/Exclusion Criteria:**
- Time range (typically 5-15 years)
- Language (primarily English, may include Chinese)
- Publication type (peer-reviewed journals, APA publications)
- Research design (quantitative, qualitative, mixed methods)

## Phase 2: Multi-Database Systematic Search

### 2.1 Semantic Scholar (Recommended)

Free and open academic search engine covering 200M+ papers.

```bash
# Basic search
python scripts/search_semantic_scholar.py "cognitive behavioral therapy" \
  --field Psychology \
  --year 2020-2024 \
  --limit 50 \
  --output results.json

# Highly cited papers
python scripts/search_semantic_scholar.py "emotion regulation" \
  --field Psychology \
  --min-citations 50 \
  --output high_cited.json

# Open access
python scripts/search_semantic_scholar.py "ADHD treatment" \
  --open-access \
  --output oa_results.json
```

**Available Field Filters:** Psychology, Cognitive Science, Neuroscience, Sociology, Medicine

### 2.2 OpenAlex (Open Access)

Open database with 200M+ scholarly works.

```bash
# Basic search (no concept filter, broader results)
python scripts/search_openalex.py "adolescent depression anxiety" \
  --from-year 2020 \
  --to-year 2024 \
  --peer-reviewed \
  --sort cited \
  --per-page 30 \
  --output openalex_results.json

# With concept filter (may return fewer results)
python scripts/search_openalex.py "mindfulness" \
  --concept Psychology \
  --from-year 2020 \
  --cited-by-count ">10" \
  --output openalex_results.json
```

**OpenAlex Psychology Concept IDs:**
- `C15744967`: Psychology
- `C144024400`: Clinical Psychology
- `C138885662`: Cognitive Psychology
- `C134560507`: Social Psychology
- `C2908647359`: Developmental Psychology

### 2.3 APA PsycINFO (Institutional Subscription)

Core psychology database covering 1800+ journals.

```bash
python scripts/search_psycinfo.py "mindfulness AND depression" \
  --years 2015-2024 \
  --peer-reviewed \
  --output psycinfo_results.json
```

**PsycINFO Search Syntax:**
- Subject terms: `DE "Term"` or `MM "Term"` (exact match)
- Field qualifiers: `TI:` (title), `AB:` (abstract), `AU:` (author)
- Boolean operators: `AND`, `OR`, `NOT`
- Proximity search: `N5` (within 5 words), `W3` (within 3 words, ordered)
- Truncation: `*` (e.g., `psychotherap*`)

**Classification Codes:**
| Code | Field |
|------|-------|
| 3310 | Psychotherapy & Counseling |
| 3211 | Affective Disorders |
| 2800 | Developmental Psychology |
| 3000 | Social Psychology |

### 2.4 MIT CogNet

Core resource for cognitive science, neuroscience, and linguistics.

```bash
python scripts/search_cognet.py "working memory attention" \
  --content-type journal-article \
  --output cognet_results.json
```

### 2.5 Supplementary Databases

| Database | Purpose | Access |
|----------|---------|--------|
| Web of Science | Citation analysis, high-impact papers | Institutional subscription |
| Scopus | Cross-disciplinary coverage | Institutional subscription |
| ERIC | Educational psychology | Free API |
| Google Scholar | Grey literature, preprints | Manual search |
| PsyArXiv | Psychology preprints | Free access |

## Phase 3: Screening and Quality Assessment

**PRISMA Flow Documentation:**
```
Database search: n = X
├─ Semantic Scholar: n = a
├─ OpenAlex: n = b
├─ PsycINFO: n = c
└─ Other: n = d

After deduplication: n = Y
After title screening: n = Z
After abstract screening: n = W
After full-text screening: n = V
Included in review: n = N
```

**Quality Assessment Tools:**

| Study Type | Assessment Tool |
|------------|-----------------|
| RCT | Cochrane Risk of Bias 2.0 |
| Non-randomized intervention | ROBINS-I |
| Cross-sectional studies | JBI Critical Appraisal Checklist |
| Qualitative studies | CASP Qualitative Checklist |
| Measurement instruments | COSMIN |

## Phase 4: Data Extraction and Synthesis

**Extraction Checklist:**
- Authors, year, country/region
- Sample characteristics (N, age, gender, clinical diagnosis)
- Research design and methods
- Measurement instruments (scale names, reliability/validity)
- Main results (effect sizes, confidence intervals, p-values)
- Limitations and risk of bias

**Effect Size Reporting (APA Requirements):**
- Cohen's *d*, Hedges' *g* (between-group differences)
- η², ω² (ANOVA)
- *r*, *R²* (correlation and regression)
- OR, RR (binary outcomes)

## Phase 5: APA Format Output

### In-Text Citation Format

**Single author:** (Smith, 2023) or Smith (2023) found...

**Two authors:** (Smith & Jones, 2023)

**Three or more authors:** (Smith et al., 2023)

**Multiple citations:** (Jones, 2021; Smith, 2023; Wang, 2022)

**Page numbers:** (Smith, 2023, p. 42)

### Reference Format

**Journal article:**
```
Author, A. A., & Author, B. B. (Year). Title of article. Title of
    Periodical, Volume(Issue), Page–Page. https://doi.org/xxxxx
```

**Book chapter:**
```
Author, A. A. (Year). Title of chapter. In E. E. Editor (Ed.),
    Title of book (pp. xx–xx). Publisher. https://doi.org/xxxxx
```

### Generate APA Format PDF

```bash
python scripts/generate_apa_pdf.py my_review.md \
  --template apa7 \
  --running-head "MINDFULNESS AND DEPRESSION" \
  --output my_review.pdf
```

## FAQ and Solutions

### Q1: OpenAlex returns 0 results with `--concept` parameter

OpenAlex concept tagging is based on machine learning. Try:
1. Search without concept filter for broader results
2. Use multiple concepts: `--concepts "Psychology,Mental Health,Psychiatry"`
3. Enable debug mode: `--debug`

### Q2: Semantic Scholar Rate Limited

The script automatically waits and retries. For higher quota, apply for an API Key at https://www.semanticscholar.org/product/api

### Q3: How to choose a database?

| Scenario | Recommended |
|----------|-------------|
| Quick start / Free | Semantic Scholar |
| Core psychology | PsycINFO (subscription) |
| Open access | OpenAlex |
| Cognitive science | MIT CogNet |

### Q4: Too many results?

1. Sort by citation: `--sort cited`
2. Limit time: `--from-year 2020`
3. Set min citations: `--min-citations 50`
4. Peer-reviewed only: `--peer-reviewed`

### Q5: Handle duplicates?

```bash
python scripts/aggregate_results.py \
  data/semantic_scholar_results.json \
  data/openalex_results.json \
  --deduplicate \
  --output data/merged_results.json
```

## Common Errors

| Error | Fix |
|-------|-----|
| Searching only one database | Search at least 2-3 databases |
| Missing DOI | All journal articles must include DOI |
| Incorrect et al. format | Use et al. from first citation for 3+ authors |
| Not reporting effect sizes | Report effect sizes for all analyses |
