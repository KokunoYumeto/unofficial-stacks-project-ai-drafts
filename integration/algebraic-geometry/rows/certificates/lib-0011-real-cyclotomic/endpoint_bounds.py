"""Outward interval checks of the degree, discriminant and one-prime analytic endpoints."""
import json
from mpmath import iv
iv.dps=50
val=iv.mpf
L,E=iv.log,iv.exp

def G(n):
    X=val('8.60748926')*n-val('53.43710220')
    rho=(-1+(7*n-val('23.5'))/X)/(2*L(X))
    return E(val('.2998843')*n-val('11.619226')+rho)/L(X)

def J(n,q):
    X=q*L(10)
    return 3723*X/40000-val('.51272449')*n-val('6.10117427')-L(L(X))+(-1+(7*n-val('23.5'))/X)/(2*L(X))

def main():
    out={}
    for n,h,q in [(45,1,142),(47,2,151),(50,4,161)]:
        assert G(n-1)<h<G(n) and J(n-1,q)>L(h)>J(n-1,q-1)
        out[h]={'degree_prior':str(G(n-1)),'degree_excluded':str(G(n)),'discriminant_margin':str(J(n-1,q)-L(h))}
    gates={}
    for p,split,c in [(251,503,11),(271,541,12)]:
        n=(p-1)//2
        C=iv.pi/2+iv.euler+L(8*iv.pi)-(n-1)*L(p)/n
        I=val(4052)/(125*c*c) if p==251 else val(712875462917)/3603629250000
        prime=sum(2*L(split)*E(-(j*L(split)/c)**2)/(val(split)**(val(j)/2)) for j in range(1,2 if p==251 else 3))
        B=C-I+prime
        bound=2*c*iv.sqrt(iv.pi)*E(val(c)**2/16)/(n*B)
        assert bound<(23158 if p==251 else val(12771904)/161)
        gates[p]={'B_lower_expression':str(B),'class_number_upper_expression':str(bound)}
    print(json.dumps({'relative':out,'one_prime':gates},indent=2))
if __name__=='__main__':main()
