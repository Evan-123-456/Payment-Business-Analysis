
import pandas as pd
from pathlib import Path
from datetime import datetime

# 项目路径
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
REPORT_DIR = OUTPUT_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# 读取六份分析结果
channel = pd.read_csv(OUTPUT_DIR / "channel_analysis.csv")
daily = pd.read_csv(OUTPUT_DIR / "daily_analysis.csv")
failure = pd.read_csv(OUTPUT_DIR / "failure_analysis.csv")
hourly = pd.read_csv(OUTPUT_DIR / "hourly_analysis.csv")
user = pd.read_csv(OUTPUT_DIR / "user_analysis.csv")
weekday = pd.read_csv(OUTPUT_DIR / "weekday_analysis.csv")

# 计算整体指标
total_transactions = int(channel["total_transactions"].sum())
successful_transactions = int(
    channel["successful_transactions"].sum()
)
total_users = 7987

success_rate = successful_transactions / total_transactions * 100
total_amount = channel["total_amount"].sum()
successful_amount = channel["successful_amount"].sum()
refund_amount = channel["refund_amount"].sum()
net_amount = channel["net_amount"].sum()

# 整理报告中的业务发现
best_channel = channel.loc[channel["success_rate"].idxmax()]
worst_channel = channel.loc[channel["success_rate"].idxmin()]
largest_channel = channel.loc[channel["total_transactions"].idxmax()]
largest_user_group = user.loc[user["user_count"].idxmax()]
highest_value_group = user.loc[
    user["avg_user_successful_amount"].idxmax()
]

# CSV 转 HTML 表格
def make_table(df):
    return df.to_html(
        index=False,
        border=0,
        classes="data-table",
        justify="center"
    )

# 图表
chart_files = [
    ("每日交易笔数趋势", "daily_transactions.png"),
    ("24小时交易分布", "hourly_transactions.png"),
    ("星期交易笔数对比", "weekday_transactions.png"),
    ("星期支付成功率", "weekday_success_rate.png")
]

chart_html = ""

for title, filename in chart_files:
    path = OUTPUT_DIR / "charts" / filename
    if path.exists():
        chart_html += f"""
        <section>
            <h3>{title}</h3>
            <img src="../charts/{filename}" width="90%">
        </section>
        """

# 报告正文
html = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>支付业务经营数据分析报告</title>
<style>
body {{
    font-family: "Microsoft YaHei", Arial, sans-serif;
    max-width: 1050px;
    margin: 40px auto;
    padding: 0 25px;
    color: #263238;
    line-height: 1.8;
}}
h1 {{ text-align: center; color: #17365D; }}
h2 {{
    color: #17365D;
    border-bottom: 2px solid #D9E2F3;
    padding-bottom: 8px;
    margin-top: 35px;
}}
h3 {{ color: #315B85; }}
.subtitle {{ text-align: center; color: #666; }}
.data-table {{
    border-collapse: collapse;
    width: 100%;
    margin: 15px 0 25px;
    font-size: 13px;
}}
.data-table th, .data-table td {{
    border: 1px solid #ddd;
    padding: 9px;
    text-align: center;
}}
.data-table th {{ background: #EAF0F8; }}
.metric {{
    display: inline-block;
    width: 21%;
    min-width: 150px;
    background: #F1F5FA;
    padding: 12px;
    margin: 5px;
    text-align: center;
}}
.metric strong {{ display: block; font-size: 22px; color: #17365D; }}
img {{ max-width: 100%; height: auto; }}
.note {{ color: #666; font-size: 13px; }}
@media print {{
    body {{ margin: 15px auto; }}
    h2 {{ page-break-after: avoid; }}
    img {{ page-break-inside: avoid; }}
}}
</style>
</head>

<body>

<h1>支付业务经营数据分析报告</h1>
<p class="subtitle">Payment Business Analysis Report</p >
<p class="subtitle">项目类型：模拟支付交易数据分析 | 分析工具：Python、Pandas、SQL、DuckDB</p >

<h2>一、项目背景与分析目标</h2>
<p>
本项目基于自行生成的模拟支付交易数据，构建支付业务经营分析流程。
通过数据质量检查、数据清洗、SQL统计和可视化分析，
研究整体交易表现、支付渠道差异、失败原因、用户交易行为及时间趋势。
</p >
<p>
项目目标是熟悉支付业务核心指标，发现模拟数据中的经营表现差异，
并形成可解释的数据分析结论。
</p >

<h2>二、数据概况与整体经营指标</h2>
<div class="metric">交易笔数<strong>{total_transactions:,}</strong></div>
<div class="metric">交易用户数<strong>{total_users:,}</strong></div>
<div class="metric">支付成功率<strong>{success_rate:.2f}%</strong></div>
<div class="metric">成功交易笔数<strong>{successful_transactions:,}</strong></div>

<table class="data-table">
<tr><th>指标</th><th>结果（元）</th></tr>
<tr><td>交易总金额</td><td>{total_amount:,.2f}</td></tr>
<tr><td>成功交易金额</td><td>{successful_amount:,.2f}</td></tr>
<tr><td>退款金额</td><td>{refund_amount:,.2f}</td></tr>
<tr><td>退款调整后净交易金额</td><td>{net_amount:,.2f}</td></tr>
</table>

<p class="note">
注：净交易金额为成功交易金额扣除退款金额，不代表支付平台营业收入或利润。
</p >

<h2>三、支付渠道经营表现</h2>
<p>
{largest_channel["payment_channel"]}是交易规模最大的渠道，
共有{int(largest_channel["total_transactions"]):,}笔交易；
{best_channel["payment_channel"]}成功率最高，
为{best_channel["success_rate"]:.2f}%；
{worst_channel["payment_channel"]}成功率最低，
为{worst_channel["success_rate"]:.2f}%。
网页支付渠道可作为进一步排查支付链路问题的优先方向。
</p >
{make_table(channel)}

<h2>四、支付失败原因分析</h2>
<p>
对不同支付渠道的失败原因进行分组统计，
比较余额不足、银行拒绝、网络异常和系统超时等原因的分布。
</p >
{make_table(failure)}

<h2>五、用户交易行为分析</h2>
<p>
根据用户交易笔数，将用户划分为单次、低频、中频和高频交易用户。
{largest_user_group["user_type"]}是人数最多的群体，
共有{int(largest_user_group["user_count"]):,}人；
{highest_value_group["user_type"]}的人均成功交易金额最高，
为{highest_value_group["avg_user_successful_amount"]:.2f}元。
</p >
{make_table(user)}

<h2>六、时间趋势分析</h2>
<h3>每日交易趋势</h3>
<p>统计每日交易笔数、成功率和交易金额，观察交易规模随日期的变化。</p >
{make_table(daily)}

<h3>每小时交易表现</h3>
{make_table(hourly)}

<h3>星期维度交易表现</h3>
{make_table(weekday)}

<h2>七、数据可视化</h2>
{chart_html}

<h2>八、业务发现与优化建议</h2>
<ol>
<li>网页支付成功率相对较低，建议进一步拆分失败原因、设备类型及支付链路环节，定位具体问题。</li>
<li>余额不足、银行拒绝、网络异常等失败原因可分别对应支付前提示、银行侧协同和网络稳定性排查。</li>
<li>中频用户人数较多，可进一步研究其交易场景和留存情况。</li>
<li>高频用户人均成功交易金额较高，可进一步分析其交易频次、金额和用户价值。</li>
<li>可持续监控每日交易规模、渠道成功率及退款情况，建立经营指标看板。</li>
</ol>

<h2>九、项目总结与局限性</h2>
<p>
本项目完成了模拟交易数据生成、数据质量检查、数据清洗、
SQL经营分析、用户分群、时间趋势分析和图表制作，
形成了较完整的支付业务数据分析流程。
</p >
<p>
由于数据为模拟生成，分析结论仅用于练习数据处理和业务分析方法。
模拟数据中的分布不能代表真实支付业务，也不能据此推断因果关系。
后续可通过更贴近真实业务的数据生成机制或真实脱敏数据，
进一步验证渠道差异和失败原因。
</p >

<p class="note">
报告生成时间：{datetime.now().strftime("%Y-%m-%d %H:%M")}
</p >

</body>
</html>
"""

# 保存报告
report_path = REPORT_DIR / "支付业务经营数据分析报告.html"
report_path.write_text(html, encoding="utf-8")

print("报告生成成功！")
print("报告位置：", report_path)
print("请使用浏览器打开 HTML 文件，再选择打印并另存为 PDF。")
