"""Sinh dữ liệu TỔNG HỢP: nhịp tim từ cảm biến đeo và ECG tham chiếu. Không phải dữ liệu người thật."""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 60
true = rng.normal(75, 11, n)
ecg = true + rng.normal(0, 0.8, n)
wear = true + 1.2 + rng.normal(0, 2.8, n)
df = pd.DataFrame({"subject": [f"S{i:03d}" for i in range(1, n + 1)], "hr_ecg": ecg.round(1), "hr_wearable": wear.round(1)})
# cài lỗi có chủ đích để thực hành làm sạch
bad = pd.DataFrame({"subject": ["S061", "S062"], "hr_ecg": [72.0, 80.5], "hr_wearable": [0.0, 300.0]})
df = pd.concat([df, df.iloc[[3, 17]], bad], ignore_index=True)
out = Path(__file__).resolve().parents[1] / "raw"
out.mkdir(parents=True, exist_ok=True)
df.to_csv(out / "hr_raw.csv", index=False)
