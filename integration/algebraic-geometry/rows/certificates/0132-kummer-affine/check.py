"""Enumerate the finite affine fixed-root proportions used in the support bound."""
from fractions import Fraction
from math import gcd

for modulus in (2, 3, 5, 7, 11, 15, 21, 30, 35, 42, 55, 66):
    units = [a for a in range(modulus) if gcd(a, modulus) == 1]
    pairs = [(a, b) for a in units for b in range(modulus)]
    fixed = sum(any((a*x+b-x) % modulus == 0 for x in range(modulus))
                for a,b in pairs)
    assert Fraction(fixed,len(pairs)) == Fraction(len(units),modulus)
print("All twelve finite affine enumerations give phi(N)/N.")
