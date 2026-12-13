<div align="center">

# 📱💸 数字金融使用与大学生过度消费倾向

**Digital Finance Use and Over-consumption Propensity among College Students**

*本科毕业论文 · 实证分析代码与结果*

[![CI](https://github.com/shuaixia117/DF-OCP/actions/workflows/ci.yml/badge.svg)](https://github.com/shuaixia117/DF-OCP/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![statsmodels](https://img.shields.io/badge/statsmodels-OLS%20%7C%20Ordered%20Logit-8CAAE6)
![pandas](https://img.shields.io/badge/pandas-2.x-150458?logo=pandas&logoColor=white)
![Sample](https://img.shields.io/badge/样本-N%3D198-success)
![Data](https://img.shields.io/badge/原始数据-不公开-lightgrey)

[核心发现](#-核心发现) ·
[快速开始](#-快速开始) ·
[研究设计](#-研究设计) ·
[分析与输出](#-分析内容与输出) ·
[图表预览](#-图表预览) ·
[项目结构](#-项目结构)

</div>

---

> [!NOTE]
> **一句话结论**：数字金融使用每提高 **1 个标准差**，大学生过度消费倾向约提高 **0.37 个标准差**（p < 0.01）。显著的是 **信贷**、**理财** 与使用强度维度，日常移动支付本身并无显著关系。

本项目基于 **198 份大学生问卷**，研究数字金融使用（DFU）对过度消费倾向（OP）的影响，并进一步考察：

- 🧠 **机制**：金融素养（主观 / 客观）在其中可能发挥的作用；
- 👥 **异质性**：这一关系在不同学生群体之间是否存在差异；
- 🛡️ **稳健性**：换模型、拆维度、换被解释变量后结论是否依然成立。

数据清洗、量表检验、回归估计到图表排版全部使用 Python 完成，**一条命令** 即可复现论文中的全部 16 张表格与 5 幅图。

## ✨ 核心发现

| | 结果 | 结论 |
|---|---|---|
| 📈 **基准回归** | ZDFU 系数 0.387 / 0.373 / 0.363 / 0.373，均 *p* < 0.01 | 逐步加入控制变量后效应稳定 |
| 🔁 **Ordered Logit** | 系数 0.775\*\*\*，OR = **2.171** | DFU 每升高 1 SD，处于更高消费倾向等级的几率约翻倍 |
| 🧩 **分维度** | 信贷 0.347\*\*\* · 强度 0.280\*\*\* · 理财 0.212\*\*\* · 支付 0.046 | 显著的是信贷、强度与理财维度，移动支付不显著 |
| 📝 **替换被解释变量** | 五个分项系数 0.184 – 0.356，全部显著 | 结论不依赖于指标的合成方式 |
| 🧠 **机制** | 综合金融素养 0.215\*\*\* · 主观 0.277\*\*\* · 客观 0.064 | DFU 与主观金融素养显著正相关，与客观金融知识关系不显著 |
| 👥 **异质性** | 各组系数均为正；交互项 *p* = 0.24 – 0.77 | 组间差异在统计上不显著，宜理解为关系强弱的样本内差异 |
| 📏 **量表质量** | Cronbach's α = 0.862 · KMO = 0.852 · 单因子解释 64.9% 方差 | 过度消费倾向量表信效度良好 |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/key_results_dark.png">
    <img src="docs/assets/key_results.png" alt="ZDFU 系数森林图：基准回归、分维度、分项、机制与异质性分组" width="100%">
  </picture>
  <br>
  <sub>图：各模型中 ZDFU 的系数与 95% 置信区间（由 <code>scripts/make_readme_figure.py</code> 根据导出的结果表格绘制）</sub>
</p>

## 🚀 快速开始

### 1. 安装依赖

```bash
git clone https://github.com/shuaixia117/DF-OCP.git
```

```bash
cd DF-OCP
```

```bash
pip install -r requirements.txt
```

<sub>也可以 `pip install -e ".[dev]"` 以包的形式安装，并获得 `dfocp` 命令与测试工具。</sub>

### 2. 没有数据？先跑演示 🎲

真实问卷数据涉及受访者隐私，**不随仓库公开**。为了让任何人都能检验代码，项目内置了一个 **模拟数据生成器**（`src/dfocp/synthetic.py`），按与真实数据完全相同的字段与取值范围随机生成样本：

```bash
python main.py --demo
```

结果写入 `demo/output/`，**不会覆盖** `output/` 中的论文结果。

> [!WARNING]
> 模拟数据只用于验证流程能否跑通，其数值 **不代表** 论文结论。论文结果见 [`output/结果.pdf`](output/结果.pdf)。

### 3. 使用真实数据复现论文结果

把两个数据文件放入 `data/`（格式见 [数据字典](#-数据字典)），然后：

```bash
python main.py
```

<details>
<summary>⚙️ 全部命令行参数</summary>

```text
python main.py [--demo] [--data-dir DIR] [--output-dir DIR] [--seed N]

  --demo            使用模拟数据运行（结果写入 demo/output）
  --data-dir DIR    数据目录（默认 data/）
  --output-dir DIR  输出目录（默认 output/）
  --seed N          模拟数据随机种子（仅 --demo 时有效，默认 2024）
```

安装为包后，也可以使用 `dfocp ...` 或 `python -m dfocp ...`，参数相同。

</details>

图中的中文字体依次尝试黑体、微软雅黑、苹方、Noto Sans CJK、文泉驿等，使用已安装的第一个。

## 🧭 研究设计

```mermaid
flowchart LR
    DFU["📱 数字金融使用 DFU<br/>支付 · 信贷 · 强度 · 理财"]
    FL["🧠 金融素养 FL<br/>主观 SFL · 客观 OFL"]
    OP["💸 过度消费倾向 OP<br/>五题 Likert 量表"]
    X["🎓 控制变量<br/>性别 · 年级 · 专业 · 城市 · 生源地<br/>独生子女 · 父母教育 · 生活费"]
    H["👥 异质性分组<br/>7 个维度"]

    DFU -- "基准回归 β" --> OP
    DFU -. "机制分析" .-> FL
    X --> OP
    H -. "分组回归 / 交互项" .-> DFU
```

### 计量模型

**基准模型**（OLS，HC1 异方差稳健标准误）：

```math
ZOP_i = \alpha + \beta\, ZDFU_i + \sum_k \gamma_k\, Control_{ki} + \varepsilon_i
```

**异质性交互项模型**（检验组间差异是否显著）：

```math
ZOP_i = \alpha + \beta_1 ZDFU_i + \beta_2 G_i + \beta_3 \left( ZDFU_i \times G_i \right) + \gamma' X_i + \varepsilon_i
```

### 变量构造

<details open>
<summary><b>💸 过度消费倾向（OP）</b></summary>

- 第 26 题五个 Likert 题项取均值，标准化后记为 **ZOP**；
- 五题之和 **OPsum**（5–25）作为 Ordered Logit 的被解释变量。

</details>

<details open>
<summary><b>📱 数字金融使用（DFU）</b></summary>

四个维度先归一化到 [0, 1]，再等权平均并标准化为 **ZDFU**：

```math
DFU_i = \frac{1}{4}\left[\frac{\text{pay\_share}_i - 1}{3} + \text{creditpay}_i + \frac{\text{credit\_freq}_i}{2} + \text{invest}_i\right]
```

| 维度 | 题目 | 处理方式 |
|---|---|---|
| 支付 | 第 12 题 手机支付占比（1–4） | (取值 − 1) / 3 |
| 信贷 | 第 13 题 是否使用信用支付（0/1） | 原值 |
| 强度 | 第 14 题 分期或先用后付频率（0–2） | 取值 / 2 |
| 理财 | 第 18 题 是否通过互联网购买金融产品（0/1） | 原值 |

</details>

<details open>
<summary><b>🧠 金融素养（FL）</b></summary>

- 主观金融素养 **SFL**：四项自评得分（0–5）的均值；
- 客观金融素养 **OFL**：四道知识题的正确率；
- 两者各自标准化后等权平均，再次标准化得到 **ZFL**。

</details>

<details open>
<summary><b>🎓 控制变量</b></summary>

- 分类变量以虚拟变量形式进入模型：性别、年级、专业、学校城市层级、生源地、独生子女、月均生活费；
- 父母平均受教育程度（parentedu，数值越大学历越低）作为连续变量进入；
- 基准组依次为：男、大四/大五、理工类、新一线、省会及以上、非独生子女、2000—3000 元。

</details>

## 📊 分析内容与输出

```mermaid
flowchart LR
    A[("📄 问卷数据<br/>data/*.xlsx")] --> B["🧹 data.py<br/>变量构造"]
    B --> C1["第4章<br/>量表检验"]
    B --> C2["第5章<br/>描述统计"]
    B --> C3["第6章<br/>相关 · 基准 · 稳健"]
    B --> C4["第7章<br/>机制 · 异质性"]
    C1 & C2 & C3 & C4 --> D["🧾 report.py"]
    D --> E1["📕 结果.pdf"]
    D --> E2["📗 全部结果表格.xlsx"]
    D --> E3["🖼️ figures/*.png"]
```

| 章节 | 模块 | 方法 | 输出 |
|---|---|---|---|
| 量表检验 | `analysis/scale.py` | Cronbach's α、KMO、巴特利特球形检验、主成分因子载荷 | 表4-1 ~ 表4-3 |
| 描述性统计 | `analysis/descriptive.py` | 核心变量统计量、分类变量频数、样本与消费特征图 | 表5-1、表5-2，图5-1 ~ 图5-4 |
| 相关性分析 | `analysis/correlation.py` | Pearson 相关系数及热力图 | 表6-1，图6-1 |
| 基准回归 | `analysis/baseline.py` | 逐步加入控制变量的 OLS（HC1）；控制变量联合 Wald 检验 | 表6-2 及附表 |
| 稳健性检验 | `analysis/robustness.py` | Ordered Logit；分维度回归；五个分项替换被解释变量；VIF | 表6-3 ~ 表6-6 |
| 机制分析 | `analysis/mechanism.py` | ZDFU 对 ZFL、ZSFL、ZOFL 的回归 | 表7-1 |
| 异质性检验 | `analysis/heterogeneity.py` | 七个维度分组回归；全样本交互项模型检验组间差异 | 表7-2 ~ 表7-4 |

全部表格以 **三线表** 样式排版进 [`output/结果.pdf`](output/结果.pdf)，并按“一表一工作表”导出到 [`output/tables/全部结果表格.xlsx`](output/tables/全部结果表格.xlsx)，可直接粘贴进论文。

## 🎨 图表预览

<table>
  <tr>
    <td width="50%"><img src="output/figures/图5-1_样本人口学特征.png" alt="图5-1 样本人口学特征"></td>
    <td width="50%"><img src="output/figures/图6-1_相关系数热力图.png" alt="图6-1 相关系数热力图"></td>
  </tr>
  <tr>
    <td align="center"><sub>图5-1 样本人口学特征</sub></td>
    <td align="center"><sub>图6-1 核心变量 Pearson 相关性热力图</sub></td>
  </tr>
  <tr>
    <td><img src="output/figures/图5-3_数字金融服务使用.png" alt="图5-3 数字金融服务使用情况"></td>
    <td><img src="output/figures/图5-4_数字信贷用途.png" alt="图5-4 数字信贷主要用途"></td>
  </tr>
  <tr>
    <td align="center"><sub>图5-3 数字金融服务使用情况</sub></td>
    <td align="center"><sub>图5-4 数字信贷主要用途</sub></td>
  </tr>
</table>

## 📁 项目结构

```text
DF-OCP/
├── main.py                       # 🚀 一键运行（python main.py [--demo]）
├── pyproject.toml                # 包配置、依赖、ruff / pytest 设置
├── requirements.txt
├── src/dfocp/
│   ├── cli.py                    # 命令行参数
│   ├── pipeline.py               # 串联全部步骤；表格 / 图形清单
│   ├── config.py                 # 路径（Paths）、变量标签、基准组
│   ├── data.py                   # 读取数据，构造 OP / DFU / FL 等指标
│   ├── synthetic.py              # 🎲 模拟数据生成器（演示 & 测试）
│   ├── stats_utils.py            # OLS（HC1）、Wald 检验、回归表格整理
│   ├── plotting.py               # 中文字体与绘图样式
│   ├── report.py                 # 生成 结果.pdf 与 全部结果表格.xlsx
│   └── analysis/                 # 各章节分析
│       ├── scale.py              #   第4章 量表信效度
│       ├── descriptive.py        #   第5章 描述性统计
│       ├── correlation.py        #   第6章 相关性分析
│       ├── baseline.py           #   第6章 基准回归
│       ├── robustness.py         #   第6章 稳健性检验
│       ├── mechanism.py          #   第7章 机制分析
│       └── heterogeneity.py      #   第7章 异质性检验
├── scripts/
│   └── make_readme_figure.py     # 绘制 README 中的系数森林图
├── tests/                        # 🧪 基于模拟数据的端到端测试
├── docs/assets/                  # README 用图
├── data/                         # 🔒 真实数据（已 gitignore，不公开）
└── output/                       # 📦 论文结果
    ├── 结果.pdf                   #   全部图表汇编
    ├── tables/                   #   全部结果表格.xlsx
    └── figures/                  #   各图 PNG
```

## 📒 数据字典

运行真实分析前，需在 `data/` 下放入：

| 文件 | 内容 |
|---|---|
| `thesis_analysis_data.xlsx` | 分析数据，198 个样本，工作表名为“数据” |
| `处理版.xlsx` | 问卷导出数据，仅读取第 10、11、17 题（多选题，以 `┋` 分隔），用于图5-2 ~ 图5-4 |

<details>
<summary><b>📋 <code>thesis_analysis_data.xlsx</code> 变量说明（点击展开）</b></summary>

| 变量 | 含义 | 取值 |
|---|---|---|
| `id` | 受访者序号（与问卷数据匹配） | — |
| `gender` / `grade` / `major` | 性别 / 年级 / 专业 | 1=男 2=女；1–5（5=研究生）；1=理工 2=经管 3=文史 4=医学 |
| `city` / `origin` | 学校城市层级 / 生源地 | 1=一线 … 4=地级市；1=省会及以上 … 4=农村 |
| `single` | 是否独生子女 | 0/1 |
| `fatheredu` / `motheredu` | 父亲 / 母亲受教育程度 | 1=研究生及以上 … 6=初中及以下 |
| `le` | 月均生活费 | 1=1000元以下 … 4=3000元以上 |
| `pay_share` | 第 12 题 手机支付占比 | 1–4 |
| `creditpay` / `invest` | 第 13 题 信用支付 / 第 18 题 互联网理财 | 0/1 |
| `credit_freq` | 第 14 题 分期或先用后付频率 | 0=从未 1=偶尔 2=经常 |
| `y1`–`y5` | 第 26 题 过度消费倾向五个题项 | 1–5 |
| `sfl_stock` / `sfl_funds` / `sfl_bonds` / `sfl_credits` | 主观金融素养自评 | 0–5 |
| `ofl1`–`ofl4` | 客观金融素养知识题 | 1=正确 0=错误 |

</details>

## 🧪 测试与复现

```bash
pip install -e ".[dev]"
```

```bash
pytest -q
```

测试用模拟数据完整跑一遍流程，检查变量构造（标准化、取值范围）、16 张表与 5 幅图是否全部生成，以及植入的正向效应能否被基准回归识别。每次 push 时 GitHub Actions 自动运行 lint、测试和 `--demo`，并把演示结果作为 artifact 上传。

## ⚠️ 说明与局限

- 样本为 198 名大学生的 **便利样本**，结论的外推性有限；
- 横截面数据只能揭示 **相关关系**，回归系数不宜直接解读为因果效应；
- 异质性分组中部分组样本量较小，组间差异均未通过交互项检验。

---

<div align="center">
<sub>本科毕业论文 · 如需引用或交流，欢迎在 Issues 中留言 ✉️</sub>
</div>
