"""Verify the curve-to-threefold section counts using the two normalized cover algebras."""
from functools import lru_cache

@lru_cache(None)
def surface_sections(exponent):
    total = 0
    for character in range(21):
        relative_power = 2 * (exponent - character) // 21
        assert exponent >= 422 and relative_power >= 1
        base_power = exponent + 20 * character
        total += (relative_power + 1) * (2 * base_power - 420 + 210 * relative_power)
    return total

def threefold_sections(exponent):
    total = 0
    for character in range(5):
        relative_power = 2 * (exponent - character) // 5
        for degree in range(relative_power + 1):
            total += surface_sections(exponent + 4 * character + 10 * degree)
    return total

def threefold_rr_times_three(exponent):
    return 2728 * exponent**3 - 13632 * exponent**2 + 6230 * exponent + 9492

for exponent in range(422, 446):
    sections = threefold_sections(exponent)
    assert 3 * sections == threefold_rr_times_three(exponent)
    if exponent in (422, 423, 424, 425, 445):
        print(exponent, sections)
numbers = [threefold_sections(exponent) for exponent in range(422,430)]
for _ in range(3):
    numbers = [right - left for left, right in zip(numbers, numbers[1:])]
surface_square = 4*20 + 4*2
expected_cube = (8*4 + 12*2 + 6) * surface_square
assert set(numbers) == {expected_cube} == {5456}
print("Intersection check", expected_cube)
