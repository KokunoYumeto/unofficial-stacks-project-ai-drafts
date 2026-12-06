"""Verify the four-slot switch and independent factor flips on the actual tensor cube."""
import numpy as np

V = 8
identity = np.eye(V * V, dtype=np.int64)
binary_pairing = np.array([[0,1],[-1,0]], dtype=np.int64)
pairing = np.kron(np.kron(binary_pairing, binary_pairing), binary_pairing)
lower = np.kron(pairing, pairing)
assert np.array_equal(lower @ lower, identity)
flips = []
for bit in (1,2,4):
    swap = np.zeros_like(identity)
    for x in range(V):
        for y in range(V):
            change = (x ^ y) & bit
            swap[(x ^ change)*V + (y ^ change), x*V+y] = 1
    flips.append(swap)
turned = []
for i in range(3):
    j, k = (i+1) % 3, (i+2) % 3
    eight_projector = (identity-flips[i]) @ (identity+flips[j]) @ (identity+flips[k])
    assert np.trace(eight_projector) == 8*9
    tensor = (lower @ eight_projector).reshape(V,V,V,V)
    operator = lower @ tensor.transpose(0,2,1,3).reshape(V*V,V*V)
    expected = (identity-2*flips[j]) @ (identity-2*flips[k])
    assert np.array_equal(operator, expected)
    assert not np.any((operator-identity) @ (operator+3*identity) @ (operator-9*identity))
    turned.append(operator)
for i in range(3):
    j, k = (i+1) % 3, (i+2) % 3
    assert np.array_equal(4*flips[i] @ turned[i], 5*turned[i] - turned[j] @ turned[k])
print("All three 64-by-64 factor-switch identities verified over the integers.")
