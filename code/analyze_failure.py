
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

# 3. 创建 DuckDB 连接
con = duckdb.connect()

con.register("payment_df", df)

# 4. SQL：分析不同渠道的失败原因
sql = """
SELECT
    payment_channel,
    failure_reason,

    COUNT(*) AS failure_count,

    ROUND(
        COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER (
            PARTITION BY payment_channel
        ),
        2
    ) AS failure_reason_percentage

FROM payment_df

WHERE status = '失败'

GROUP BY
    payment_channel,
    failure_reason

ORDER BY
    payment_channel,
    failure_count DESC;
"""

# 5. 执行 SQL
result = con.execute(sql).df()

print("=" * 70)
print("不同支付渠道的失败原因分析")
print("=" * 70)

print(result.to_string(index=False))

# 6. 保存结果
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

result.to_csv(
    OUTPUT_DIR / "failure_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n分析结果已保存至 output/failure_analysis.csv")

con.close()
