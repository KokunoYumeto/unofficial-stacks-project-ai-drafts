"""Character Hodge tables computed by integer Koszul-Riemann-Roch on E^6."""
from math import comb
import json


def euler(a, i):
    # The coefficient of y^i in (1+y)^6(1-O(-a))^2/(1+y O(-a))^2.
    value = 0
    for j in range(i + 1):
        for s in range(3):
            value += comb(6, i-j) * (-1)**(j+s) * (j+1) * comb(2,s) * (a*(j+s))**6
    return value


def tables(a):
    c = a**6
    chi = [euler(a,i) for i in range(5)]
    assert chi == [k*c for k in (62,-832,1812,-832,62)]
    assert all(k % 3 == 0 for k in chi)
    four = [[[0 for j in range(5)] for i in range(5)] for char in range(3)]
    for char, h in enumerate(four):
        for i in range(5):
            for j in range(5):
                if (i-j) % 3 != char or i+j == 4:
                    continue
                h[i][j] = comb(6,i)*comb(6,j) if i+j<4 else comb(6,4-i)*comb(6,4-j)
            h[i][4-i] = (-1)**(4-i)*(chi[i]//3-sum((-1)**j*v for j,v in enumerate(h[i])))
    assert all(four[k][i][j] == four[-k][j][i] == four[-k][4-i][4-j] >= 0
               for k in range(3) for i in range(5) for j in range(5))
    mid = [four[1][i][4-i]+four[2][i][4-i] for i in range(5)]
    h40,h31,h22 = 124*c//3-9,1664*c//3+96,1208*c+150
    assert mid == [h40,h31,h22,h31,h40]
    assert sum(mid) == 2400*c+324
    assert [sum(four[k][i][4-i] for i in range(5)) for k in (1,2)] == [1200*c+162]*2
    H = mid[3]+2*mid[4]
    negative = mid[1]+mid[3] - 2*comb(6,2)
    assert (H,negative)==(1912*c//3+78,3328*c//3+162)
    assert negative-2*H == -30-4*h40
    return dict(a=a, full_Hodge=mid, Betti_negative=negative, positive_exponent_sum=H)


if __name__ == '__main__':
    rows=[tables(9*t) for t in range(1,154,2)]
    print(json.dumps(dict(tables=len(rows), test_interval=[1,153], odd_t=True,
                          first=rows[0],last=rows[-1],ambient_algebraic=[240,30]),
                     sort_keys=True,indent=2))
