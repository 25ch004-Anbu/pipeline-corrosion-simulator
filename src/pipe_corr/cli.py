from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from pipe_corr.corrosion import asme_b31g_safe_pressure_mpa, de_waard_milliams_mm_yr


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ts = np.linspace(20, 90, 50)
    cr0 = [de_waard_milliams_mm_yr(float(t), 1.5, 0.0) for t in ts]
    cr85 = [de_waard_milliams_mm_yr(float(t), 1.5, 0.85) for t in ts]
    years = np.linspace(0, 15, 60)
    rate = de_waard_milliams_mm_yr(50.0, 1.5, 0.85)
    p_safe = [asme_b31g_safe_pressure_mpa(358.0, 323.9, 9.5, min(rate * float(y), 7.5), 120.0)["P_safe_MPa"] for y in years]
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=180)
    axes[0].plot(ts, cr0, lw=2, color="#dc2626", label="Uninhibited")
    axes[0].plot(ts, cr85, lw=2, color="#16a34a", label="85% Inhibitor")
    axes[0].set(xlabel="Temperature (°C)", ylabel="Corrosion Rate (mm/yr)", title="De Waard-Milliams CO₂ Rate (1.5 bar)")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)
    axes[1].plot(years, p_safe, lw=2, color="#2563eb", label="ASME B31G P_safe")
    axes[1].axhline(10.0, color="#dc2626", ls="--", label="Operating 10 MPa")
    axes[1].set(xlabel="Operating Years", ylabel="Safe Pressure (MPa)", title="Remaining Strength Trajectory")
    axes[1].legend(fontsize=8)
    axes[1].grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    summary = {"project_id": "F-04", "data_origin": "published_empirical_standards", "cr_50C_uninhibited": de_waard_milliams_mm_yr(50.0, 1.5, 0.0), "cr_50C_inhibited": rate, "b31g_yr10": asme_b31g_safe_pressure_mpa(358.0, 323.9, 9.5, rate * 10.0, 120.0)}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# F-04 Verification Report\n\n- **CO₂ rate @ 50°C, 1.5 bar:** {summary['cr_50C_uninhibited']:.2f} mm/yr (uninhibited) vs {rate:.2f} mm/yr (85% inhibited)\n- **B31G P_safe at year 10:** {summary['b31g_yr10']['P_safe_MPa']:.2f} MPa\n", encoding="utf-8")


if __name__ == "__main__":
    main()
