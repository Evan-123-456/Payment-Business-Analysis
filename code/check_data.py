
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = (
    BASE_DIR / "data" / "raw" /
    "payment_transactions.csv"
)

df = pd.read_csv(file_path)

print("一、数据维度")
print(df.shape)

print("\n二、字段名称")
print(df.columns.tolist())

print("\n三、缺失值统计")
print(df.isnull().sum())

print("\n四、重复交易编号")
print(df["transaction_id"].duplicated().sum())

print("\n五、交易状态分布")
print(df["status"].value_counts())

print("\n六、交易金额统计")
print(df["amount"].describe())

print("\n七、交易时间范围")
print(df["transaction_time"].min())
print(df["transaction_time"].max())
