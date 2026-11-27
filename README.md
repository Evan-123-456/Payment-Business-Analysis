# 支付业务经营数据分析项目

**Payment Business Analysis**

## 一、项目简介

本项目基于 Python 自行生成的 50,000
条模拟支付交易数据，搭建支付业务数据分析流程，围绕整体交易表现、支付渠道经营情况、支付失败原因、用户交易行为及时间趋势开展分析。

通过数据清洗、SQL
统计、用户分群和数据可视化，识别不同支付渠道的表现差异，并提出针对性的业务优化建议。

> **数据说明：**
> 本项目使用自行生成的模拟数据，不代表任何真实企业或支付平台的实际经营数据。

## 二、项目目标

1.  掌握支付业务核心经营指标的计算方法。
2.  分析不同支付渠道的交易规模和支付成功率。
3.  识别主要支付失败原因及渠道差异。
4.  根据交易频次划分用户群体，分析用户交易特征。
5.  从日期、小时和星期维度分析交易趋势。
6.  形成完整的数据分析报告。

## 三、技术栈

-   Python
-   Pandas
-   SQL
-   DuckDB
-   Matplotlib
-   CSV 数据处理与可视化

## 四、项目数据

-   模拟交易记录：50,000 条
-   交易用户：7,987 人
-   支付渠道：APP、扫码支付、网页支付、小程序
-   数据时间范围：2026-08-30 至 2026-11-27

## 五、分析内容与核心发现

### 1. 整体经营指标

  指标                                结果
  ---------------------- -----------------
  总交易笔数                     50,000 笔
  成功交易笔数                   47,653 笔
  整体支付成功率                    95.31%
  交易总金额               2,719,553.51 元
  成功交易金额             2,586,400.33 元
  退款金额                    60,243.31 元
  退款调整后净交易金额     2,526,157.02 元

注：净交易金额为成功交易金额扣除退款金额，不代表支付平台营业收入或利润。

### 2. 支付渠道分析

-   APP 渠道交易规模最大，共 19,996 笔。
-   APP 支付成功率最高，为 96.56%。
-   网页支付成功率最低，为 92.19%。
-   网页支付可作为进一步排查支付链路问题的优先方向。

### 3. 支付失败原因分析

对余额不足、银行拒绝、网络异常和系统超时等失败原因进行分组统计，比较不同渠道的失败原因分布，为支付体验优化提供分析依据。

### 4. 用户分群分析

根据用户交易频次划分单次、低频、中频和高频用户：

-   中频用户人数最多，共 4,280 人。
-   高频用户人均成功交易金额最高，约 630.75 元。
-   可进一步研究不同用户群体的交易场景和留存情况。

### 5. 时间趋势分析

从每日、每小时和星期三个维度分析交易笔数、交易金额及支付成功率，并通过图表展示交易表现。当前模拟数据未必呈现显著的时间高峰，不将随机波动解释为真实业务规律。

## 六、项目目录结构

``` text
Payment_Business_Analysis/
├── data/
│   ├── raw/
│   │   └── payment_transactions.csv
│   └── processed/
│       └── payment_transactions_clean.csv
├── code/
│   ├── generate_data.py
│   ├── check_data.py
│   ├── clean_data.py
│   ├── analyze_sql.py
│   ├── analyze_channel.py
│   ├── analyze_failure.py
│   ├── analyze_user.py
│   ├── analyze_time.py
│   ├── visualize.py
│   └── generate_report.py
├── output/
│   ├── channel_analysis.csv
│   ├── daily_analysis.csv
│   ├── failure_analysis.csv
│   ├── hourly_analysis.csv
│   ├── user_analysis.csv
│   ├── weekday_analysis.csv
│   ├── charts/
│   └── reports/
│       ├── 支付业务经营数据分析报告.html
│       └── 支付业务经营数据分析报告.pdf
├── payment_analysis.duckdb
└── README.md
```

## 七、项目运行方法

### 1. 安装依赖

``` bash
pip install pandas numpy duckdb matplotlib
```

### 2. 进入代码目录

``` bash
cd code
```

### 3. 按顺序运行脚本

``` bash
python generate_data.py
python check_data.py
python clean_data.py
python analyze_sql.py
python analyze_channel.py
python analyze_failure.py
python analyze_user.py
python analyze_time.py
python visualize.py
python generate_report.py
```

运行完成后，可在 `output` 文件夹中查看分析结果，在 `output/reports`
文件夹中查看 HTML 和 PDF 分析报告。

## 八、项目成果

1.  完成 50,000 条模拟支付交易数据的生成、质量检查和清洗。
2.  构建 DuckDB 数据库并完成多维度 SQL 统计分析。
3.  完成支付渠道、失败原因、用户分群和时间趋势分析。
4.  生成四张数据可视化图表。
5.  输出 HTML 和 PDF 经营数据分析报告。

## 九、项目局限性

本项目数据为模拟生成，分析结果主要用于展示数据处理和分析方法。模拟数据中的分布不代表真实支付业务，不能据此推断现实业务中的因果关系。后续可引入真实脱敏业务数据，进一步验证分析结论。
