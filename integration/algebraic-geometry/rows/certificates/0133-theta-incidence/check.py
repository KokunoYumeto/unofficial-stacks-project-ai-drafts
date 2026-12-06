"""Check the exact finite incidence estimate for the genus-two pencil in A.81."""

extension = 64
field_size = 2**(2*extension)
bound = 10 * extension**3
bad_bound = 4 + sum(n**4 - 1 for n in range(3, bound, 2))
assert bound == 2621440
assert 4 + bound**5 < field_size
assert field_size - bad_bound == 340282354541538070615576657943687331836
print("Lower bound on good pencil parameters:", field_size - bad_bound)
