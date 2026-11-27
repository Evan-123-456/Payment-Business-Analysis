
import pandas as pd
import duckdb
from pathlib import Path

# 1. 定位清洗后的数据
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    BASE_DIR / "data" / "processed" /
    "payment_transactions_clean.csv"
)

# 2. 读取数据
df = pd.read_csv(DATA_FILE)

# 3. 创建 DuckDB 数据库
DB_FILE = BASE_DIR / "payment_analysis.duckdb"
con = duckdb.connect(str(DB_FILE))

# 4. 将数据载入数据库
con.register("payment_df", df)

con.execute("""
CREATE OR REPLACE TABLE payment_transactions AS
SELECT * FROM payment_df
""")

# 5. SQL：整体经营指标分析
sql = """
SELECT
    COUNT(*) AS total_transactions,

    COUNT(DISTINCT user_id) AS total_users,

    SUM(amount) AS total_transaction_amount,

    SUM(
        CASE
            WHEN status = '成功' THEN amount
            ELSE 0
        END
    ) AS successful_transaction_amount,

    SUM(
        CASE
            WHEN status = '成功' THEN 1
            ELSE 0
        END
    ) AS successful_transactions,

    ROUND(
        AVG(is_success) * 100,
        2
    ) AS payment_success_rate,

    SUM(refund_amount) AS total_refund_amount,

    SUM(net_amount) AS net_transaction_amount

FROM payment_transactions;
"""

# 6. 执行 SQL
result = con.execute(sql).df()

print("支付业务整体经营指标")
print("=" * 60)
print(result.T)

# 7. 关闭数据库连接
con.close()
