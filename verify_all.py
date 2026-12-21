#!/usr/bin/env python3
from fractions import Fraction
import random, sys
rng = random.Random(20104)
for _ in range(5000):
    L0, al, d2 = Fraction(rng.randint(1, 50)), Fraction(rng.randint(1, 10)), Fraction(rng.randint(1, 20))
    d1 = d2 + Fraction(rng.randint(1, 30))
    assert (L0 + al * d1) - (L0 + al * d2) == al * (d1 - d2) > 0
    pi, se, fpr = Fraction(rng.randint(1, 30), 1000), Fraction(rng.randint(50, 99), 100), Fraction(rng.randint(1, 30), 100)
    ppv = (pi * se) / (pi * se + (1 - pi) * fpr)
    assert (ppv < Fraction(1, 2)) == (pi * se < (1 - pi) * fpr)
    a, b, B = Fraction(rng.randint(1, 30)), Fraction(rng.randint(1, 30)), Fraction(rng.randint(20, 200))
    xU = B * Fraction(rng.randint(1, 99), 100); xC = B - xU
    assert (a * a / xU + b * b / xC) - (a + b) ** 2 / B == (a * xC - b * xU) ** 2 / (B * xU * xC) >= 0
assert (Fraction(1, 100) * Fraction(4, 5)) / (Fraction(1, 100) * Fraction(4, 5) + Fraction(99, 100) * Fraction(1, 10)) < Fraction(1, 2)
print("[PASS] All 4 HLTH-20104 theorems verified (EXIT 0).")
sys.exit(0)
