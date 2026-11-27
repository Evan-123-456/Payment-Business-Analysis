
import pandas as pd
import duckdb
from pathlib import Path

# 1. 定位数据文件
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    BASE_DIR / "data" / "processed" /
    "payment_transactions_clean.csv"
)

# 2. 读取数据
df = pd.read_csv(DATA_FILE)

# 3. 创建数据库连接
con = duckdb.connect()

# 4. 注册数据表
con.register("payment_df", df)

# 5. SQL：支付渠道经营表现分析
sql = """
SELECT
    payment_channel,

    COUNT(*) AS total_transactions,

    SUM(
        CASE WHEN status = '成功'
        THEN 1 ELSE 0 END
    ) AS successful_transactions,

    ROUND(
        AVG(is_success) * 100, 2
    ) AS success_rate,

    ROUND(
        SUM(amount), 2
    ) AS total_amount,

    ROUND(
        SUM(successful_amount), 2
    ) AS successful_amount,

    ROUND(
        SUM(refund_amount), 2
    ) AS refund_amount,

    ROUND(
        SUM(net_amount), 2
    ) AS net_amount

FROM payment_df

GROUP BY payment_channel

ORDER BY total_transactions DESC;
"""

# 6. 执行查询
result = con.execute(sql).df()

# 7. 输出结果
print("=" * 70)
print("支付渠道经营表现分析")
print("=" * 70)

print(result.to_string(index=False))

# 8. 保存结果
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

result.to_csv(
    OUTPUT_DIR / "channel_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n分析结果已保存至 output/channel_analysis.csv")

con.close()
