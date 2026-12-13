"""Sinh báo cáo cuối và sổ tuyên bố từ reports/results.json."""
import json

from paths import EXPORTED, REPORT, ROOT


def f(x):
    return f"{x:.2f}"


def ci(v):
    return f"{f(v[0])} đến {f(v[1])}"


def build():
    r = json.loads((REPORT / "results.json").read_text(encoding="utf-8"))
    limit = r["limit_bpm"]
    inside = r["loa_low_ci"][0] >= -limit and r["loa_high_ci"][1] <= limit
    verdict = "nằm trong" if inside else "vượt ra ngoài"
    prop = "không loại trừ độ dốc bằng 0" if r["slope_ci"][0] <= 0 <= r["slope_ci"][1] else "không chứa 0, gợi ý sai lệch tỷ lệ"
    text = f"""# Báo cáo cuối (VÍ DỤ, dữ liệu tổng hợp)

## Tóm tắt
Trên {r['n']} đối tượng mô phỏng, cảm biến đeo lệch trung bình {f(r['bias'])} nhịp/phút so với ECG (khoảng tin cậy 95%: {ci(r['bias_ci'])}). Giới hạn đồng thuận 95% từ {ci(r['loa'])} nhịp/phút.

## Đặt vấn đề
Cần biết cảm biến đeo có thể thay ECG khi đo nhịp tim lúc nghỉ hay không. Tương quan cao không chứng minh đồng thuận (Bland và Altman, 1986).

## Phương pháp
Dữ liệu tổng hợp, mỗi đối tượng một cặp số đo. Loại {r['n_duplicates']} bản ghi trùng và {r['n_implausible']} bản ghi ngoài khoảng 30–220 nhịp/phút. Phân tích Bland–Altman và ICC(A,1) (Koo và Li, 2016). Ngưỡng chấp nhận định trước cho mục đích giảng dạy: ±{limit} nhịp/phút.

## Kết quả
- Độ chệch: {f(r['bias'])} ({ci(r['bias_ci'])}) nhịp/phút.
- Giới hạn dưới: {f(r['loa'][0])} ({ci(r['loa_low_ci'])}).
- Giới hạn trên: {f(r['loa'][1])} ({ci(r['loa_high_ci'])}).
- ICC(A,1): {f(r['icc'])} ({ci(r['icc_ci'])}).
- Độ dốc của hiệu theo trung bình: {r['slope']:.3f} (khoảng tin cậy 95%: {r['slope_ci'][0]:.3f} đến {r['slope_ci'][1]:.3f}); khoảng này {prop}.
- Kiểm định Shapiro–Wilk cho hiệu: p = {r['shapiro_p']:.3f}.

Hình: `figures/bland_altman.png`.

## Bàn luận
Khoảng tin cậy ngoài cùng của giới hạn đồng thuận {verdict} ngưỡng ±{limit} nhịp/phút. Kết luận chỉ minh hoạ phương pháp: dữ liệu mô phỏng, chỉ đo lúc nghỉ, một cặp mỗi người, không suy rộng cho thiết bị thật.

## Tài liệu tham khảo
- Bland JM, Altman DG. Lancet. 1986. doi: 10.1016/S0140-6736(86)90837-8
- Koo TK, Li MY. J Chiropr Med. 2016. doi: 10.1016/j.jcm.2016.02.012
"""
    (REPORT / "final_report.md").write_text(text, encoding="utf-8")
    if EXPORTED:  # gói case study không kèm sổ tuyên bố
        return
    claims = [
        ("C01", f"Độ chệch trung bình {f(r['bias'])} nhịp/phút", f"KTC95% {ci(r['bias_ci'])}"),
        ("C02", f"Giới hạn đồng thuận 95% từ {ci(r['loa'])} nhịp/phút", f"KTC95% dưới {ci(r['loa_low_ci'])}; trên {ci(r['loa_high_ci'])}"),
        ("C03", f"ICC(A,1) bằng {f(r['icc'])}", f"KTC95% {ci(r['icc_ci'])}"),
    ]
    rows = ["claim_id,claim,evidence_path,effect_or_ci_or_level,p_value,author,reviewer"]
    rows += [f'{i},"{c}",reports/results.json,"{e}",,TV1,TV2' for i, c, e in claims]
    (ROOT / "claims/claim_register.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")
