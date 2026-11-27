
import pandas as pd
from pathlib import Path

# 1. 定位项目目录
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "payment_transactions.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# 2. 读取原始数据
df = pd.read_csv(RAW_FILE)

print("原始数据规模：", df.shape)

# 3. 统一交易时间格式
df["transaction_time"] = pd.to_datetime(
    df["transaction_time"],
    errors="coerce"
)

# 4. 删除完全重复的记录
before = len(df)
df = df.drop_duplicates()
print("删除完全重复记录：", before - len(df))

# 5. 删除重复交易编号
before = len(df)
df = df.drop_duplicates(
    subset=["transaction_id"],
    keep="first"
)
print("删除重复交易编号：", before - len(df))

# 6. 删除关键字段缺失的记录
before = len(df)

required_columns = [
    "transaction_id",
    "user_id",
    "transaction_time",
    "amount",
    "status"
]

df = df.dropna(subset=required_columns)

print("删除关键字段缺失记录：", before - len(df))

# 7. 保留合理的交易金额
before = len(df)

df = df[
    (df["amount"] > 0) &
    (df["amount"] <= 5000)
]

print("删除异常交易金额记录：", before - len(df))

# 8. 检查退款金额
df = df[
    (df["refund_amount"] >= 0) &
    (df["refund_amount"] <= df["amount"])
]

# 9. 创建时间分析字段
df["transaction_date"] = (
    df["transaction_time"].dt.date
)

df["transaction_hour"] = (
    df["transaction_time"].dt.hour
)

df["day_of_week"] = (
    df["transaction_time"].dt.dayofweek
)

weekday_mapping = {
    0: "星期一",
    1: "星期二",
    2: "星期三",
    3: "星期四",
    4: "星期五",
    5: "星期六",
    6: "星期日"
}

df["weekday_name"] = (
    df["day_of_week"].map(weekday_mapping)
)

df["month"] = (
    df["transaction_time"].dt.month
)

# 10. 创建成功交易金额
df["successful_amount"] = (
    df["amount"].where(df["status"] == "成功", 0)
)

# 11. 创建净交易金额
df["net_amount"] = (
    df["successful_amount"] - df["refund_amount"]
)

# 12. 创建交易是否成功标记
df["is_success"] = (
    df["status"] == "成功"
).astype(int)

# 13. 保存清洗后的数据
OUTPUT_FILE = (
    PROCESSED_DIR / "payment_transactions_clean.csv"
)

df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

# 14. 输出清洗结果
print("\n数据清洗完成！")
print("清洗后数据规模：", df.shape)
print("清洗后文件位置：", OUTPUT_FILE)

print("\n数据预览：")
print(df.head())

print("\n核心指标预览：")
print("交易总笔数：", len(df))
print("成功交易笔数：", df["is_success"].sum())
print(
    "支付成功率：",
    round(df["is_success"].mean() * 100, 2),
    "%"
)
print(
    "成功交易金额：",
    round(df["successful_amount"].sum(), 2)
)
print(
    "净交易金额：",
    round(df["net_amount"].sum(), 2)
)
