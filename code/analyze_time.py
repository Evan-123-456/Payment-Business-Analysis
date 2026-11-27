
import pandas as pd
import duckdb
from pathlib import Path

# 1. 定位项目目录
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    BASE_DIR / "data" / "processed" /
    "payment_transactions_clean.csv"
)

OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# 2. 读取数据
df = pd.read_csv(DATA_FILE)

# 3. 创建数据库连接
con = duckdb.connect()
con.register("payment_df", df)

# 4. 每日交易趋势
daily_sql = """
SELECT
    CAST(transaction_date AS DATE) AS trade_date,
    COUNT(*) AS transaction_count,
    SUM(CASE WHEN status = '成功' THEN 1 ELSE 0 END)
        AS successful_transactions,
    ROUND(AVG(is_success) * 100, 2) AS success_rate,
    ROUND(SUM(amount), 2) AS total_amount,
    ROUND(SUM(successful_amount), 2) AS successful_amount,
    ROUND(SUM(net_amount), 2) AS net_amount
FROM payment_df
GROUP BY CAST(transaction_date AS DATE)
ORDER BY trade_date;
"""

daily_result = con.execute(daily_sql).df()

# 5. 每小时交易趋势
hourly_sql = """
SELECT
    transaction_hour,
    COUNT(*) AS transaction_count,
    ROUND(AVG(is_success) * 100, 2) AS success_rate,
    ROUND(SUM(amount), 2) AS total_amount
FROM payment_df
GROUP BY transaction_hour
ORDER BY transaction_hour;
"""

hourly_result = con.execute(hourly_sql).df()

# 6. 每星期交易表现
weekday_sql = """
SELECT
    day_of_week,
    weekday_name,
    COUNT(*) AS transaction_count,
    ROUND(AVG(is_success) * 100, 2) AS success_rate,
    ROUND(SUM(amount), 2) AS total_amount,
    ROUND(SUM(successful_amount), 2) AS successful_amount
FROM payment_df
GROUP BY day_of_week, weekday_name
ORDER BY day_of_week;
"""

weekday_result = con.execute(weekday_sql).df()

# 7. 输出结果
print("\\n========== 每日交易趋势 ==========")
print(daily_result.to_string(index=False))

print("\\n========== 每小时交易趋势 ==========")
print(hourly_result.to_string(index=False))

print("\\n========== 每星期交易表现 ==========")
print(weekday_result.to_string(index=False))

# 8. 保存结果
daily_result.to_csv(
    OUTPUT_DIR / "daily_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

hourly_result.to_csv(
    OUTPUT_DIR / "hourly_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

weekday_result.to_csv(
    OUTPUT_DIR / "weekday_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\\n时间趋势分析完成！")
print("三个分析结果已保存到 output 文件夹。")

con.close()
