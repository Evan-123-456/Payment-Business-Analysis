
import pandas as pd
import numpy as np
from pathlib import Path

# 1. 固定随机种子，确保数据可以重复生成
np.random.seed(42)

# 2. 创建项目目录
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# 3. 设置数据规模
N = 50000

# 4. 生成基础交易信息
users = [f"U{i:05d}" for i in range(1, 8001)]
merchants = [f"M{i:04d}" for i in range(1, 501)]

channels = ["APP", "扫码支付", "网页支付", "小程序"]
channel_probs = [0.40, 0.30, 0.15, 0.15]

methods = ["银行卡", "余额支付", "信用支付"]
method_probs = [0.45, 0.30, 0.25]

provinces = [
    "浙江", "广东", "江苏", "上海", "北京",
    "四川", "山东", "湖北", "福建", "河南"
]

province_probs = [
    0.15, 0.16, 0.12, 0.10, 0.09,
    0.09, 0.08, 0.07, 0.07, 0.07
]

devices = ["iOS", "Android", "Windows", "其他"]
device_probs = [0.30, 0.48, 0.17, 0.05]

# 5. 生成交易时间：最近90天
end_date = pd.Timestamp.today().normalize()
start_date = end_date - pd.Timedelta(days=89)

random_seconds = np.random.randint(
    0, 90 * 24 * 60 * 60, N
)

transaction_time = (
    start_date + pd.to_timedelta(random_seconds, unit="s")
)

# 6. 生成交易金额
amount = np.round(
    np.random.lognormal(mean=3.5, sigma=1.0, size=N),
    2
)

amount = np.clip(amount, 1, 5000)

# 7. 生成渠道、设备等信息
payment_channel = np.random.choice(
    channels, N, p=channel_probs
)

payment_method = np.random.choice(
    methods, N, p=method_probs
)

province = np.random.choice(
    provinces, N, p=province_probs
)

device_type = np.random.choice(
    devices, N, p=device_probs
)

user_id = np.random.choice(users, N)
merchant_id = np.random.choice(merchants, N)

# 8. 设置不同渠道的支付成功概率
channel_success_rate = {
    "APP": 0.965,
    "扫码支付": 0.955,
    "网页支付": 0.925,
    "小程序": 0.945
}

base_prob = np.array([
    channel_success_rate[c] for c in payment_channel
])

# 模拟大额交易成功率略低的现象
amount_penalty = np.where(amount > 1000, 0.025, 0)

success_prob = np.clip(
    base_prob - amount_penalty, 0.50, 0.99
)

is_success = np.random.random(N) < success_prob

status = np.where(is_success, "成功", "失败")

# 9. 生成失败原因
failure_reasons = [
    "余额不足",
    "网络异常",
    "银行拒绝",
    "系统超时"
]

failure_reason = np.full(N, None, dtype=object)

failed_indices = np.where(~is_success)[0]

failure_reason[failed_indices] = np.random.choice(
    failure_reasons,
    size=len(failed_indices),
    p=[0.30, 0.25, 0.25, 0.20]
)

# 10. 模拟退款：仅成功交易可能产生退款
refund_amount = np.zeros(N)

refund_indices = np.where(
    is_success & (np.random.random(N) < 0.035)
)[0]

refund_amount[refund_indices] = np.round(
    amount[refund_indices] *
    np.random.uniform(0.2, 1.0, len(refund_indices)),
    2
)

# 11. 建立数据表
df = pd.DataFrame({
    "transaction_id": [
        f"T{i:06d}" for i in range(1, N + 1)
    ],
    "user_id": user_id,
    "merchant_id": merchant_id,
    "transaction_time": transaction_time,
    "amount": amount,
    "payment_method": payment_method,
    "payment_channel": payment_channel,
    "province": province,
    "device_type": device_type,
    "status": status,
    "failure_reason": failure_reason,
    "refund_amount": refund_amount
})

# 12. 保存数据
output_file = RAW_DIR / "payment_transactions.csv"

df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

# 13. 输出数据基本信息
print("数据集生成成功！")
print("文件位置：", output_file)
print("数据规模：", df.shape)
print("\n前5行数据：")
print(df.head())

print("\n交易状态分布：")
print(df["status"].value_counts())

print("\n数据基本信息：")
print(df.info())
