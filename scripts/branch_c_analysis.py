"""Branch C analysis for Day 27:
1. Per-camera parked vs moving median residual (px).
2. CUSUM changepoint detection on per-frame median residual (calibrated from clean sequence_02).
3. Linear regression residual_px = a * speed_ms + b per camera to separate time-sync (a > 0) vs calibration (b high, a ~ 0).

Usage:
  python scripts/branch_c_analysis.py --data data --seqs sequence_01 sequence_02 sequence_03 sequence_04
"""

import argparse
from pathlib import Path
import sys

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fusion_checks_l2 as fc


def per_frame_medians(ctx, cam):
    by_f = {}
    for r in ctx["residuals"]:
        if r["cam"] == cam:
            by_f.setdefault(r["frame"], []).append(r["px"])
    return {f: float(np.median(v)) for f, v in sorted(by_f.items())}


def cusum_changepoint(series_dict, mu0, k, h):
    """Upper one-sided CUSUM on sorted {frame: value}. Returns (alarm_frame, start_frame, max_s)."""
    s = 0.0
    max_s = 0.0
    last_zero = None
    alarm_frame = None
    start_frame = None
    for f, x in sorted(series_dict.items()):
        s = max(0.0, s + (x - mu0 - k))
        if s == 0.0 and alarm_frame is None:
            last_zero = f
        if s > max_s:
            max_s = s
        if alarm_frame is None and s > h:
            alarm_frame = f
            start_frame = 0 if last_zero is None else last_zero + 1
    return alarm_frame, start_frame, max_s


def regress_speed(ctx, cam):
    """Fit residual_px = a * speed_ms + b over all residuals on `cam`."""
    xs = np.array([ctx["speeds"][r["track_id"]] for r in ctx["residuals"] if r["cam"] == cam], dtype=float)
    ys = np.array([r["px"] for r in ctx["residuals"] if r["cam"] == cam], dtype=float)
    if len(xs) < 2 or np.std(xs) < 1e-6:
        return 0.0, float(np.median(ys)) if len(ys) else 0.0, 0.0
    a, b = np.polyfit(xs, ys, 1)
    y_hat = a * xs + b
    ss_res = float(np.sum((ys - y_hat) ** 2))
    ss_tot = float(np.sum((ys - np.mean(ys)) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 1e-9 else 0.0
    return float(a), float(b), float(r2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("data"))
    parser.add_argument("--thresholds", type=Path, default=Path("ket-qua/thresholds.yaml"))
    parser.add_argument("--clean-seq", default="sequence_02")
    parser.add_argument("--seqs", nargs="+", default=["sequence_01", "sequence_02", "sequence_03", "sequence_04"])
    args = parser.parse_args()

    th = {**fc.DEFAULTS, **(yaml.safe_load(args.thresholds.read_text(encoding="utf-8")) or {})} if args.thresholds.is_file() else fc.DEFAULTS
    ctxs = {s: fc.load_context(args.data / s, th) for s in args.seqs}

    # Calibrate CUSUM baseline (mu0, sigma0) from clean sequence
    clean_vals = []
    if args.clean_seq in ctxs:
        for cam in sorted(ctxs[args.clean_seq]["calib"]["intrinsic"]):
            clean_vals.extend(per_frame_medians(ctxs[args.clean_seq], cam).values())
    mu0 = float(np.mean(clean_vals)) if clean_vals else 2.0
    sigma0 = float(np.std(clean_vals)) if clean_vals else 0.8
    k = max(1.5 * sigma0, 1.5)
    h = max(5.0 * sigma0, 10.0)
    print(f"=== CUSUM Baseline (from {args.clean_seq}) ===")
    print(f"mu0 = {mu0:.2f} px, sigma0 = {sigma0:.2f} px -> k = {k:.2f} px, h = {h:.2f} px\n")

    print("=== Per-Camera Parked vs Moving, CUSUM & Linear Regression (px = a*v + b) ===")
    header = f"{'Seq':<12} {'Cam':<6} {'Parked(px)':>10} {'Moving(px)':>10} {'Gap(px)':>8} {'CUSUM_start':>11} {'CUSUM_max':>9} {'a(px/ms)':>9} {'b(px)':>7} {'R2':>6}  Diagnosis"
    print(header)
    print("-" * len(header))
    for s in args.seqs:
        ctx = ctxs[s]
        for cam in sorted(ctx["calib"]["intrinsic"]):
            sta = [r["px"] for r in ctx["residuals"] if r["cam"] == cam and not r["moving"]]
            mov = [r["px"] for r in ctx["residuals"] if r["cam"] == cam and r["moving"]]
            sta_m = float(np.median(sta)) if sta else float("nan")
            mov_m = float(np.median(mov)) if mov else float("nan")
            gap = mov_m - sta_m
            series = per_frame_medians(ctx, cam)
            alarm_f, start_f, max_s = cusum_changepoint(series, mu0, k, h)
            a, b, r2 = regress_speed(ctx, cam)
            if alarm_f is not None and sta_m > 6.0:
                diag = f"CALIBRATION (step @ f{start_f}, alarm f{alarm_f})"
            elif a > 0.35 and gap > 4.0:
                diag = f"TIME_SYNC (a={a:.2f} px/(m/s))"
            else:
                diag = "clean"
            c_str = f"f{start_f}" if start_f is not None else "-"
            print(f"{s:<12} {cam:<6} {sta_m:>10.2f} {mov_m:>10.2f} {gap:>8.2f} {c_str:>11} {max_s:>9.1f} {a:>9.3f} {b:>7.2f} {r2:>6.2f}  {diag}")


if __name__ == "__main__":
    main()
