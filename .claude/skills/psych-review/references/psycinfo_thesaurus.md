# PsycINFO 主题词表参考

PsycINFO 使用受控词表（Thesaurus of Psychological Index Terms）来标引文献。使用主题词可以提高检索的准确性和全面性。

## 主题词类型

### 描述词 (Descriptors)

标准主题词，用于标引文献的主要主题。

**搜索语法：**
```
DE "Depression"
DE "Cognitive Behavioral Therapy"
```

### 主要主题词 (Major Descriptors)

文献的核心主题。

**搜索语法：**
```
MM "Depression"
```

## 常用心理学主题词

### 心理障碍

| 主题词 | 说明 |
|--------|------|
| Major Depression | 重性抑郁障碍 |
| Anxiety Disorders | 焦虑障碍 |
| Posttraumatic Stress Disorder | 创伤后应激障碍 |
| Obsessive Compulsive Disorder | 强迫症 |
| Bipolar Disorder | 双相障碍 |
| Schizophrenia | 精神分裂症 |
| Attention Deficit Disorder with Hyperactivity | ADHD |
| Autism Spectrum Disorders | 自闭症谱系障碍 |
| Eating Disorders | 进食障碍 |
| Substance Use Disorder | 物质使用障碍 |

### 心理治疗

| 主题词 | 说明 |
|--------|------|
| Psychotherapy | 心理治疗（广义） |
| Cognitive Behavioral Therapy | 认知行为疗法 |
| Behavior Therapy | 行为疗法 |
| Cognitive Therapy | 认知疗法 |
| Psychoanalysis | 精神分析 |
| Mindfulness | 正念 |
| Acceptance and Commitment Therapy | 接纳承诺疗法 |
| Dialectical Behavior Therapy | 辩证行为疗法 |
| Eye Movement Desensitization Therapy | EMDR |
| Group Psychotherapy | 团体心理治疗 |
| Family Therapy | 家庭治疗 |

### 认知过程

| 主题词 | 说明 |
|--------|------|
| Cognition | 认知 |
| Attention | 注意 |
| Memory | 记忆 |
| Working Memory | 工作记忆 |
| Executive Function | 执行功能 |
| Decision Making | 决策 |
| Problem Solving | 问题解决 |
| Language | 语言 |
| Learning | 学习 |
| Metacognition | 元认知 |

### 情绪与动机

| 主题词 | 说明 |
|--------|------|
| Emotions | 情绪 |
| Emotion Regulation | 情绪调节 |
| Anxiety | 焦虑（症状） |
| Fear | 恐惧 |
| Anger | 愤怒 |
| Happiness | 幸福感 |
| Motivation | 动机 |
| Self Efficacy | 自我效能 |
| Resilience (Psychological) | 心理韧性 |

### 发展心理学

| 主题词 | 说明 |
|--------|------|
| Developmental Psychology | 发展心理学 |
| Child Development | 儿童发展 |
| Adolescent Development | 青少年发展 |
| Aging | 老化 |
| Attachment Behavior | 依恋行为 |
| Parenting | 养育 |
| Early Childhood Development | 早期儿童发展 |

### 社会心理学

| 主题词 | 说明 |
|--------|------|
| Social Cognition | 社会认知 |
| Interpersonal Relationships | 人际关系 |
| Social Support | 社会支持 |
| Stigma | 污名 |
| Prejudice | 偏见 |
| Group Dynamics | 群体动力学 |
| Social Influence | 社会影响 |

### 测量与评估

| 主题词 | 说明 |
|--------|------|
| Psychological Assessment | 心理评估 |
| Psychometrics | 心理测量学 |
| Test Validity | 测验效度 |
| Test Reliability | 测验信度 |
| Screening | 筛查 |
| Diagnosis | 诊断 |

### 研究方法

| 主题词 | 说明 |
|--------|------|
| Experimental Design | 实验设计 |
| Longitudinal Studies | 纵向研究 |
| Meta Analysis | 元分析 |
| Qualitative Research | 质性研究 |
| Randomized Controlled Trials | 随机对照试验 |
| Cross Sectional Studies | 横断面研究 |

## 分类代码

PsycINFO 使用分类代码组织文献：

| 代码 | 领域 |
|------|------|
| 2100 | 普通心理学 |
| 2200 | 心理测量与统计 |
| 2300 | 人类实验心理学 |
| 2400 | 动物实验心理学 |
| 2500 | 生理心理学与神经科学 |
| 2600 | 心理学与人文科学 |
| 2700 | 沟通系统 |
| 2800 | 发展心理学 |
| 2900 | 社会过程与社会问题 |
| 3000 | 社会心理学 |
| 3100 | 人格心理学 |
| 3200 | 心理与身体障碍 |
| 3300 | 健康与心理健康治疗与预防 |
| 3400 | 专业心理学与健康人员问题 |
| 3500 | 教育心理学 |
| 3600 | 工业与组织心理学 |
| 3700 | 运动心理学与休闲 |
| 3800 | 军事心理学 |
| 3900 | 消费者心理学 |
| 4000 | 工程与环境心理学 |
| 4100 | 智能系统 |
| 4200 | 法医心理学与法律问题 |

## 搜索技巧

### 布尔运算符

```
DE "Depression" AND DE "Cognitive Behavioral Therapy"
DE "Anxiety" OR DE "Fear"
DE "Psychotherapy" NOT DE "Pharmacotherapy"
```

### 邻近搜索

```
N5  - 5 词内（无序）
W3  - 3 词内（有序）

emotion N5 regulation  # emotion 和 regulation 在 5 词内
cognitive W3 therapy   # cognitive 在 therapy 前 3 词内
```

### 截词

```
psychotherap*  # psychotherapy, psychotherapist, psychotherapeutic
behavio?r      # behavior 或 behaviour
```

### 字段限定

```
TI: - 标题
AB: - 摘要
AU: - 作者
KW: - 关键词
SO: - 来源（期刊名）

TI:mindfulness AND AB:depression
```

## 爆炸搜索 (Explode)

使用 EXPLODE 可以同时搜索主题词及其所有下位词：

```
EXPLODE "Anxiety Disorders"
# 同时搜索：Generalized Anxiety Disorder, Panic Disorder,
#          Social Anxiety, Phobias 等
```

## 常用组合检索式

### 抑郁症 CBT 研究

```
(DE "Major Depression" OR DE "Depressive Disorder")
AND DE "Cognitive Behavioral Therapy"
AND (DE "Treatment Outcomes" OR DE "Treatment Effectiveness Evaluation")
```

### 儿童焦虑干预

```
(DE "Childhood Development" OR AG children)
AND DE "Anxiety Disorders"
AND (DE "Intervention" OR DE "Treatment")
```

### 正念元分析

```
DE "Mindfulness"
AND DE "Meta Analysis"
```
