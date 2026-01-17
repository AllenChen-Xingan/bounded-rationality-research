# 效应量计算与解释指南

效应量是 APA 第 7 版要求报告的重要统计指标，用于衡量效应的实际意义。

## 为什么报告效应量？

1. *p* 值受样本量影响，效应量不受
2. 便于跨研究比较（元分析）
3. 评估实际/临床意义
4. APA 要求所有统计分析报告效应量

## 常用效应量

### Cohen's *d*（组间差异）

用于比较两组均值差异。

**公式：**
```
d = (M₁ - M₂) / SD_pooled

SD_pooled = √[(SD₁² + SD₂²) / 2]
```

**解释标准（Cohen, 1988）：**

| *d* 值 | 解释 |
|--------|------|
| 0.20 | 小效应 |
| 0.50 | 中效应 |
| 0.80 | 大效应 |

**心理学领域参考（Lovakov & Agadullina, 2021）：**

| *d* 值 | 解释 |
|--------|------|
| 0.15 | 小效应 |
| 0.36 | 中效应 |
| 0.65 | 大效应 |

**APA 报告格式：**
```
*d* = 0.65, 95% CI [0.42, 0.88]
```

### Hedges' *g*

修正小样本偏差的 Cohen's *d*。

**公式：**
```
g = d × (1 - 3/(4(n₁ + n₂) - 9))
```

**适用场景：**
- 样本量 < 20
- 元分析
- 组间样本量不等

### η²（Eta-squared）

方差分析中的效应量。

**公式：**
```
η² = SS_effect / SS_total
```

**解释标准：**

| η² | 解释 |
|----|------|
| .01 | 小效应 |
| .06 | 中效应 |
| .14 | 大效应 |

**APA 报告格式：**
```
*F*(2, 87) = 5.67, *p* = .005, η² = .12
```

### ω²（Omega-squared）

更保守的方差分析效应量估计。

**公式：**
```
ω² = (SS_effect - df_effect × MS_error) / (SS_total + MS_error)
```

**优势：**
- 总体效应量的无偏估计
- 适合小样本

### Partial η²

多因素设计中的效应量。

**公式：**
```
η²_p = SS_effect / (SS_effect + SS_error)
```

**注意：** Partial η² 通常大于 η²，不可直接比较。

### *r*（相关系数）

**解释标准：**

| |*r*| | 解释 |
|-------|------|
| .10 | 小效应 |
| .30 | 中效应 |
| .50 | 大效应 |

**APA 报告格式：**
```
*r*(48) = .45, *p* < .001, 95% CI [.21, .64]
```

### *R²*（决定系数）

解释方差比例。

**APA 报告格式：**
```
*R²* = .25, *F*(3, 96) = 10.67, *p* < .001
调整 *R²* = .23
```

### OR（比值比）与 RR（相对风险）

用于二分类结局。

**OR 解释：**

| OR | 解释 |
|----|------|
| 1.0 | 无效应 |
| 1.5 | 小效应 |
| 2.5 | 中效应 |
| 4.0 | 大效应 |

**APA 报告格式：**
```
OR = 2.34, 95% CI [1.56, 3.51]
RR = 1.85, 95% CI [1.23, 2.78]
```

## 效应量转换

### Cohen's *d* 与 *r* 互转

```
r = d / √(d² + 4)
d = 2r / √(1 - r²)
```

### Cohen's *d* 与 OR 互转

```
log(OR) = d × π / √3
d = log(OR) × √3 / π
```

### η² 与 *d* 互转

```
d = 2 × √(η² / (1 - η²))
η² = d² / (d² + 4)
```

## 置信区间

APA 第 7 版要求报告效应量的置信区间：

```
*d* = 0.65, 95% CI [0.42, 0.88]
*r* = .45, 95% CI [.21, .64]
η² = .12, 90% CI [.04, .22]
```

**注意：** η² 通常报告 90% CI（因为单侧检验）

## 元分析效应量

### 加权平均效应量

```
d̄ = Σ(wᵢ × dᵢ) / Σwᵢ
wᵢ = 1 / SEᵢ²
```

### 异质性指标

**Q 统计量：**
```
Q = Σwᵢ(dᵢ - d̄)²
```

**I² 统计量：**
```
I² = (Q - df) / Q × 100%
```

| I² | 异质性程度 |
|----|-----------|
| 25% | 低 |
| 50% | 中 |
| 75% | 高 |

## 实用建议

1. **始终报告效应量**，即使结果不显著
2. **报告置信区间**，不仅仅是点估计
3. **使用领域特定标准**，Cohen 的标准可能不适用所有领域
4. **考虑实际意义**，统计显著 ≠ 实际重要
5. **元分析使用 Hedges' *g***，而非 Cohen's *d*

## Python 计算示例

```python
import numpy as np
from scipy import stats

# Cohen's d
def cohens_d(group1, group2):
    n1, n2 = len(group1), len(group2)
    var1, var2 = np.var(group1, ddof=1), np.var(group2, ddof=1)
    pooled_std = np.sqrt(((n1-1)*var1 + (n2-1)*var2) / (n1+n2-2))
    return (np.mean(group1) - np.mean(group2)) / pooled_std

# Hedges' g
def hedges_g(d, n1, n2):
    return d * (1 - 3 / (4*(n1+n2) - 9))

# r to d
def r_to_d(r):
    return 2 * r / np.sqrt(1 - r**2)

# d to r
def d_to_r(d):
    return d / np.sqrt(d**2 + 4)
```

## 参考文献

Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum Associates.

Lakens, D. (2013). Calculating and reporting effect sizes to facilitate cumulative science. *Frontiers in Psychology*, 4, 863. https://doi.org/10.3389/fpsyg.2013.00863

Lovakov, A., & Agadullina, E. R. (2021). Empirically derived guidelines for effect size interpretation in social psychology. *European Journal of Social Psychology*, 51(3), 485-504. https://doi.org/10.1002/ejsp.2752
