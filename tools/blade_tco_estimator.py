#!/usr/bin/env python3
"""Open Industrial Knife Changeover & TCO Estimator (MIT License)."""
import argparse


def estimate_tco(unit_eur: float, blades_per_month: float, life_mult: float, unit_savings_pct: float, downtime_min: float, downtime_eur_hr: float) -> dict:
    annual_qty_old = blades_per_month * 12.0
    annual_blade_old = annual_qty_old * unit_eur
    annual_qty_new = annual_qty_old / max(0.5, life_mult)
    annual_blade_new = annual_qty_new * unit_eur * (1.0 - unit_savings_pct / 100.0)
    blade_savings = annual_blade_old - annual_blade_new
    hrs_old = annual_qty_old * (downtime_min / 60.0)
    hrs_new = annual_qty_new * (downtime_min / 60.0)
    hrs_saved = max(0.0, hrs_old - hrs_new)
    downtime_savings = hrs_saved * downtime_eur_hr
    return {
        "annual_blade_savings_eur": round(blade_savings, 2),
        "annual_downtime_hours_saved": round(hrs_saved, 2),
        "annual_downtime_savings_eur": round(downtime_savings, 2),
        "total_estimated_annual_savings_eur": round(blade_savings + downtime_savings, 2),
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Estimate annual industrial blade & changeover downtime savings.")
    p.add_argument("--unit-eur", type=float, default=85.0)
    p.add_argument("--blades-month", type=float, default=20.0)
    p.add_argument("--life-mult", type=float, default=2.0)
    p.add_argument("--unit-savings-pct", type=float, default=25.0)
    p.add_argument("--downtime-min", type=float, default=20.0)
    p.add_argument("--downtime-eur-hr", type=float, default=180.0)
    a = p.parse_args()
    res = estimate_tco(a.unit_eur, a.blades_month, a.life_mult, a.unit_savings_pct, a.downtime_min, a.downtime_eur_hr)
    for k, v in res.items():
        print(f"{k}: {v}")
