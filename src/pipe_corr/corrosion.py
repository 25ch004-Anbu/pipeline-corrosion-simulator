"""De Waard-Milliams CO2 corrosion rate and ASME B31G remaining strength."""
from __future__ import annotations

import numpy as np


def de_waard_milliams_mm_yr(temp_c: float, p_co2_bar: float, inhibitor_eff: float = 0.0) -> float:
    t_k = temp_c + 273.15
    log_v = 5.8 - 1710.0 / t_k + 0.67 * np.log10(max(p_co2_bar, 1e-4))
    return float((10.0 ** log_v) * (1.0 - inhibitor_eff))


def asme_b31g_safe_pressure_mpa(
    smys_mpa: float, d_mm: float, t_mm: float, pit_depth_mm: float, flaw_len_mm: float, design_factor: float = 0.72
) -> dict[str, float]:
    d_t = pit_depth_mm / t_mm
    z = (flaw_len_mm**2) / (d_mm * t_mm)
    maop = 2.0 * smys_mpa * t_mm * design_factor / d_mm
    if d_t < 0.1:
        p_safe = maop
    elif z <= 20.0:
        m = np.sqrt(1.0 + 0.8 * z)
        p_safe = 1.1 * maop * (1.0 - (2.0 / 3.0) * d_t) / (1.0 - (2.0 / 3.0) * d_t / m)
    else:
        p_safe = 1.1 * maop * (1.0 - d_t)
    return {"MAOP_MPa": float(maop), "P_safe_MPa": float(min(p_safe, maop)), "wall_loss_frac": float(d_t), "Z_param": float(z)}
