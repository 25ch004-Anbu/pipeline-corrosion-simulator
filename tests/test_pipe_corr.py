from pipe_corr.corrosion import asme_b31g_safe_pressure_mpa, de_waard_milliams_mm_yr


def test_temperature_and_wall_loss_trends():
    assert de_waard_milliams_mm_yr(70.0, 1.5) > de_waard_milliams_mm_yr(30.0, 1.5)
    p0 = asme_b31g_safe_pressure_mpa(358.0, 323.9, 9.5, 0.5, 120.0)["P_safe_MPa"]
    p1 = asme_b31g_safe_pressure_mpa(358.0, 323.9, 9.5, 5.0, 120.0)["P_safe_MPa"]
    assert p1 < p0
