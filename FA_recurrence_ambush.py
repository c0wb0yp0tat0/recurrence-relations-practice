"""
FA_recurrence_ambush.py — FIBONACCI-AMBUSH leg extension (2026-12-29).

ADDED BY LEG-B / FIBONACCI-AMBUSH on OUR fork
c0wb0yp0tat0/recurrence-relations-practice. NOT part of the original practice
suite. MIT licence: see LICENSE; the original notice is kept verbatim and
applies to this addition too. Original suite by Kamrun Nahar (iknahar), 2026.

Run: python FA_recurrence_ambush.py

WHY THIS FILE EXISTS: F(n)=F(n-1)+F(n-2) IS a recurrence, and this fork holds
its algebra — characteristic equation, closed form, STABILITY, AR models,
reserves. The Fibonacci ambush's necessary conditions are exactly the
stationarity/stability machinery of this fork, with the sign of the verdict
flipped: an ambush is INTENTIONALLY non-stationary (gain phi > 1), so the
stability test is the "does the momentum still compound?" instrument, and the
bounded storage is what makes a real wheel stationary at a ceiling.

Computed outputs come from this fork's own functions (imported, never
reimplemented; module names begin with digits so importlib is used). Their
modules print on import, so stdout is suppressed during import to keep this
file's output line-by-line matchable.
"""

from __future__ import annotations

import contextlib
import importlib
import io
import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    stability = importlib.import_module("04_stability")
    ar_models = importlib.import_module("05_ar_models")
    dynamic = importlib.import_module("08_dynamic_programming")

is_stable = stability.is_stable
ar2_stationary = ar_models.ar2_stationary
fib_memo = dynamic.fib_memo

PHI = (1 + 5 ** 0.5) / 2


def banner(title: str) -> None:
    print()
    print("=" * 62)
    print("  " + title)
    print("=" * 62)


def main() -> dict:
    banner("1  THE AMBUSH AS A RECURRENCE (F(n)=F(n-1)+F(n-2))")
    f = [fib_memo(i) for i in range(1, 21)]
    print(f"  first 20 terms: {f}")
    print(f"  F(20)/F(19) = {f[-1] / f[-2]:.9f}; phi = {PHI:.9f}")
    roots = np.roots([1, -1, -1])
    print(f"  characteristic roots (lambda^2 - lambda - 1 = 0): "
          f"{roots[0]:.9f}, {roots[1]:.9f}")
    print(f"  dominant gain g = {max(abs(r) for r in roots):.9f} > 1 "
          f"-> the ambush compounds by design")
    checks = all(sum(f[:k]) == f[k + 1] - 1 for k in range(1, 19))
    print(f"  no-waste identity sum(F[:k]) == F(k+1)-1: {checks}")
    print("  the new term IS the accumulated sum of every prior term")

    banner("2  STABILITY = the stored-momentum condition (fork's is_stable)")
    cases = [("Fibonacci ambush [1, 1]", [1.0, 1.0]),
             ("leaky ambush [0.5, 0.5]", [0.5, 0.5]),
             ("stationary AR(2) [0.5, 0.3]", [0.5, 0.3]),
             ("sign-flip [0.5, -0.9]", [0.5, -0.9]),
             ("fork's unstable [10/3, -1]", [10 / 3, -1.0])]
    for label, coeffs in cases:
        stable, roots_abs = is_stable(coeffs)
        print(f"  {label:<32} stable={str(stable):<5} |roots| = {roots_abs}")
    print("  stable == |roots| < 1 == the momentum settles (no ambush)")
    print("  unstable == gain > 1 == momentum compounds OR blows up")

    banner("3  AR STATIONARITY = bounded storage for the momentum")
    for phi1, phi2 in ((0.5, 0.3), (1.0, 1.0), (1.2, -0.5), (1.5, 0.3)):
        inside, outside, lam, z = ar2_stationary(phi1, phi2)
        print(f"  AR(2) phi1={phi1:<5} phi2={phi2:<5} "
              f"stationary(inside)={str(inside):<5} outside={str(outside):<5} "
              f"roots={lam}")
    print("  Fibonacci is AR(2) with phi1=phi2=1: NOT stationary")
    print("  (the flywheel's own math, deliberately outside the storage window)")

    banner("4  WHAT BREAKS IT (the four falsifiers, measured on recurrences)")
    # waste: gain g'=(1-c)*phi
    for leak in (0.0, 1 - 1 / PHI, 0.5):
        x = [1.0, 1.0]
        for _ in range(18):
            x.append((1 - leak) * (x[-1] + x[-2]))
        print(f"  waste c={leak:.6f} -> g'={(1-leak)*PHI:.6f}, "
              f"x(20)={x[-1]:.6f}, ratio={x[-1]/x[-2]:.6f}")
    # sign-flip
    x = [1.0, 1.0]
    for _ in range(8):
        x.append(-(x[-1] + x[-2]) / 2)
    print(f"  sign-flip b=-0.5 first terms: {[round(v, 4) for v in x[:10]]}")
    # cadence loss: x(n+1)=0.8*x(n)+kick, kick stops at 6
    r, v = 0.8, 1.0
    vals = []
    for n in range(1, 13):
        v = r * v + (1.0 if n <= 6 else 0.0)
        vals.append(v)
    print(f"  cadence loss (kick stops at n=6): "
          f"{' '.join(f'{q:.3f}' for q in vals)}")
    print(f"  after the kick: x(6+j)=0.8^j*x(6); 0.8^6={r**6:.6f}")
    # storage saturation
    s_max, level = 1000.0, 0.0
    for _ in range(40):
        level = min(s_max, 0.9 * level + 500)
    print(f"  storage saturation S_MAX={s_max:.0f}, r=0.9: "
          f"level={level:.1f} (fixed point, gain 0)")
    banner("done. FA extension: the ambush is a recurrence with phi > 1.")
    return {"phi": PHI, "gain": float(max(abs(x) for x in np.roots([1, -1, -1]))),
            "saturated_level": level}


if __name__ == "__main__":
    main()
