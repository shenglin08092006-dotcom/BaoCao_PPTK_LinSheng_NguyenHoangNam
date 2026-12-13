"""Bland-Altman và ICC."""
import numpy as np
import pingouin as pg
from scipy import stats


def bland_altman(ref, new):
    d = np.asarray(new) - np.asarray(ref)
    n, bias, sd = len(d), d.mean(), d.std(ddof=1)
    t = stats.t.ppf(0.975, n - 1)
    lo, hi = bias - 1.96 * sd, bias + 1.96 * sd
    se_loa = sd * np.sqrt(3 / n)  # xấp xỉ theo Bland và Altman (1986)
    mean = (np.asarray(new) + np.asarray(ref)) / 2
    fit = stats.linregress(mean, d)
    return {
        "n": int(n), "bias": float(bias), "sd": float(sd),
        "bias_ci": [float(bias - t * sd / np.sqrt(n)), float(bias + t * sd / np.sqrt(n))],
        "loa": [float(lo), float(hi)],
        "loa_low_ci": [float(lo - t * se_loa), float(lo + t * se_loa)],
        "loa_high_ci": [float(hi - t * se_loa), float(hi + t * se_loa)],
        "shapiro_p": float(stats.shapiro(d).pvalue),
        "slope": float(fit.slope),
        "slope_ci": [float(fit.slope - t * fit.stderr), float(fit.slope + t * fit.stderr)],
    }


def icc_absolute(df, ref, new):
    """ICC(A,1): hai chiều, đồng thuận tuyệt đối, một lần đo."""
    long = df.melt(id_vars="subject", value_vars=[ref, new], var_name="method", value_name="hr")
    table = pg.intraclass_corr(data=long, targets="subject", raters="method", ratings="hr")
    row = table[table["Type"].isin(["ICC2", "ICC(A,1)"])].iloc[0]
    ci = row[[c for c in table.columns if c.upper().startswith("CI95")][0]]
    return {"icc": float(row["ICC"]), "icc_ci": [float(ci[0]), float(ci[1])]}
