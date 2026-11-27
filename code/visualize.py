
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. 设置项目路径
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
CHART_DIR = OUTPUT_DIR / "charts"
CHART_DIR.mkdir(exist_ok=True)

# 2. 设置中文字体
plt.rcParams["font.sans-serif"] = [
    "Microsoft YaHei", "SimHei", "Arial"
]
plt.rcParams["axes.unicode_minus"] = False

# 3. 读取分析结果
daily = pd.read_csv(OUTPUT_DIR / "daily_analysis.csv")
hourly = pd.read_csv(OUTPUT_DIR / "hourly_analysis.csv")
weekday = pd.read_csv(OUTPUT_DIR / "weekday_analysis.csv")

daily["trade_date"] = pd.to_datetime(daily["trade_date"])
daily = daily.sort_values("trade_date")

# 图表1：每日交易笔数趋势
plt.figure(figsize=(12, 5))
plt.plot(
    daily["trade_date"],
    daily["transaction_count"],
    marker="o",
    markersize=3
)
plt.title("每日支付交易笔数趋势")
plt.xlabel("日期")
plt.ylabel("交易笔数")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(CHART_DIR / "daily_transactions.png", dpi=300)
plt.close()

# 图表2：每小时交易笔数
plt.figure(figsize=(10, 5))
plt.bar(
    hourly["transaction_hour"],
    hourly["transaction_count"]
)
plt.title("24小时支付交易分布")
plt.xlabel("小时")
plt.ylabel("交易笔数")
plt.xticks(range(24))
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(CHART_DIR / "hourly_transactions.png", dpi=300)
plt.close()

# 图表3：每星期交易笔数
plt.figure(figsize=(9, 5))
plt.bar(
    weekday["weekday_name"],
    weekday["transaction_count"]
)
plt.title("不同星期的支付交易笔数")
plt.xlabel("星期")
plt.ylabel("交易笔数")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(CHART_DIR / "weekday_transactions.png", dpi=300)
plt.close()

# 图表4：不同星期支付成功率
plt.figure(figsize=(9, 5))
plt.plot(
    weekday["weekday_name"],
    weekday["success_rate"],
    marker="o"
)
plt.title("不同星期的支付成功率")
plt.xlabel("星期")
plt.ylabel("成功率（%）")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(CHART_DIR / "weekday_success_rate.png", dpi=300)
plt.close()

print("全部图表制作完成！")
print("图表保存位置：", CHART_DIR)
