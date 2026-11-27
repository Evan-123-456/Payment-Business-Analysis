
import pandas as pd
import duckdb
from pathlib import Path

# 1. 定位项目目录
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

# 4. 用户交易行为分析
sql = """
WITH user_summary AS (

    SELECT
        user_id,

        COUNT(*) AS transaction_count,

        SUM(
            CASE WHEN status = '成功'
            THEN 1 ELSE 0 END
        ) AS successful_count,

        SUM(successful_amount) AS successful_amount,

        SUM(net_amount) AS net_amount

    FROM payment_df

    GROUP BY user_id
)

SELECT
    CASE
        WHEN transaction_count = 1 THEN '单次交易用户'
        WHEN transaction_count BETWEEN 2 AND 5 THEN '低频交易用户'
        WHEN transaction_count BETWEEN 6 AND 10 THEN '中频交易用户'
        ELSE '高频交易用户'
    END AS user_type,

    COUNT(*) AS user_count,

    ROUND(
        AVG(transaction_count), 2
    ) AS avg_transactions,

    ROUND(
        SUM(successful_amount), 2
    ) AS total_successful_amount,

    ROUND(
        AVG(successful_amount), 2
    ) AS avg_user_successful_amount

FROM user_summary

GROUP BY user_type

ORDER BY user_count DESC;
"""

# 5. 执行 SQL
result = con.execute(sql).df()

print("=" * 70)
print("用户交易行为分析")
print("=" * 70)

print(result.to_string(index=False))

# 6. 保存分析结果
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

result.to_csv(
    OUTPUT_DIR / "user_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n分析结果已保存至 output/user_analysis.csv")

con.close()
