// Compile and run using replay.py. MPFI implements directed real intervals.
// The fallback declarations below use the MPFI 1.x / MPFR 4.x public ABI.
#include <iostream>
#include <iomanip>
#include <cmath>
#include <fstream>
#include <string>
#include <vector>
#include <array>
#include <stdexcept>
#include <gmp.h>
#if __has_include(<mpfi.h>)
#include <mpfi.h>
#else
constexpr int MPFR_RNDU=2, MPFR_RNDD=3;
extern "C" {
struct real_float { long prec; int sign; long exp; mp_limb_t *digits; };
struct real_interval {real_float left,right;};
typedef real_interval mpfi_t[1]; typedef real_interval* mpfi_ptr; typedef const real_interval* mpfi_srcptr;
void mpfi_init2(mpfi_ptr,long); void mpfi_clear(mpfi_ptr);int mpfi_set(mpfi_ptr,mpfi_srcptr);int mpfi_set_d(mpfi_ptr,double);int mpfi_interv_d(mpfi_ptr,double,double);int mpfi_set_q(mpfi_ptr,mpq_srcptr);double mpfi_get_d(mpfi_srcptr);double mpfr_get_d(const real_float*,int);
#define BIN(x) int mpfi_##x(mpfi_ptr,mpfi_srcptr,mpfi_srcptr)
#define UN(x) int mpfi_##x(mpfi_ptr,mpfi_srcptr)
BIN(add);BIN(sub);BIN(mul);BIN(div);UN(sqr);UN(sqrt);UN(log);UN(exp);UN(cos);UN(sin);UN(neg);
}
#endif
struct R{
 mpfi_t z;R(double x=0){mpfi_init2(z,100);mpfi_set_d(z,x);}R(double x,double y){mpfi_init2(z,100);mpfi_interv_d(z,x,y);}
 R(const R& x){mpfi_init2(z,100);mpfi_set(z,x.z);}R&operator=(const R&x){mpfi_set(z,x.z);return *this;}~R(){mpfi_clear(z);}
 double hi()const{return mpfr_get_d(&z->right,MPFR_RNDU);}double lo()const{return mpfr_get_d(&z->left,MPFR_RNDD);}double mid()const{return mpfi_get_d(z);}
};
R rat(std::string s){mpq_t a;mpq_init(a);if(mpq_set_str(a,s.c_str(),10))throw std::runtime_error("rational input");mpq_canonicalize(a);R r;mpfi_set_q(r.z,a);mpq_clear(a);return r;}
#define RBIN(op,f) R operator op(const R&a,const R&b){R r;mpfi_##f(r.z,a.z,b.z);return r;}
#define RUN(f) R f(const R&a){R r;mpfi_##f(r.z,a.z);return r;}
RBIN(+,add) RBIN(-,sub) RBIN(*,mul) RBIN(/,div) RUN(sqr) RUN(sqrt) RUN(log) RUN(exp) RUN(cos) RUN(sin) RUN(neg)
struct C{R x,y;C(R xx=0,R yy=0):x(xx),y(yy){}};
C operator+(const C&a,const C&b){return {a.x+b.x,a.y+b.y};}
C operator-(const C&a,const C&b){return {a.x-b.x,a.y-b.y};}
C operator*(const C&a,const C&b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};}
C operator*(const R&a,const C&b){return {a*b.x,a*b.y};}
C recip(const C&a){R den=sqr(a.x)+sqr(a.y);return {a.x/den,neg(a.y)/den};}
R norm(const C&a){return sqrt(sqr(a.x)+sqr(a.y));}
C ex(const C&a){return exp(a.x)*C(cos(a.y),sin(a.y));}
struct Jet{C v,d,e;}; // value, derivative, second derivative
Jet operator+(const Jet&a,const Jet&b){return {a.v+b.v,a.d+b.d,a.e+b.e};}
Jet operator*(const Jet&a,const Jet&b){return {a.v*b.v,a.v*b.d+a.d*b.v,a.e*b.v+R(2)*(a.d*b.d)+a.v*b.e};}
Jet scale(const R&r,const Jet&a){return {r*a.v,r*a.d,r*a.e};}
std::array<R,17> bern;
// N=64, M=16. The Fourier bound for B_32/32! gives
// 4*(60)_32/(6^32 * 29 * 64^29) < 8e-19 when |s|<=60, Re s>=-2.
// Apply Cauchy on a unit circle around each argument to bound the first
// and second derivative errors by 8e-19 and 16e-19. We pad each coordinate
// of all three jets by 2^-58, strictly greater than these bounds.
Jet zeta(C s,R a){
 if(!(a.lo()>=1 && a.hi()<=2 && s.x.lo()>=-1 && norm(s).hi()<59))throw std::runtime_error("remainder range");
 Jet sum;R L;C power;
 for(int i=0;i<=64;i++){L=log(a+R(i));power=ex(neg(L)*s);if(i!=64)sum=sum+Jet{power,neg(L)*power,sqr(L)*power};}
 C inv=recip(s-C(1)),inv2=inv*inv;
 Jet factor{inv, R(-1)*inv2,R(2)*(inv2*inv)};
 factor=scale(a+R(64),factor);factor.v=factor.v+C(0.5);
 R decay=R(1)/(a+R(64)),d2=sqr(decay); Jet poch{C(1),C(),C()};
 for(int j=1;j<32;j++){
  poch=poch*Jet{s+C(j-1),C(1),C()};
  if(j%2){factor=factor+scale(bern[(j+1)/2]*decay,poch);decay=decay*d2;}
 }
 sum=sum+Jet{power,neg(L)*power,sqr(L)*power}*factor;
 R pad(-std::ldexp(1.,-58),std::ldexp(1.,-58));C box(pad,pad);
 return {sum.v+box,sum.d+box,sum.e+box};
}
double point(C c,R a,R radius){auto j=zeta(c,a);R side(-radius.hi(),radius.hi());C box=c+C(side,side);auto k=zeta(box,a);R ratio=(norm(j.v)+R(.5)*sqr(radius)*norm(k.e))/(radius*norm(j.d));return ratio.hi();}
double uniform(C c,R a,R h,R radius){
 auto j=zeta(c,a);R side(-radius.hi(),radius.hi());R aa(a.lo()-h.hi(),a.hi()+h.hi()); // a,h are exact binary dyadics
 auto k=zeta(c+C(side,side),aa),u=zeta(c+C(1),aa);R T=norm(c*u.v),U=norm(u.v+c*u.d);
 // Use the true (unknown) derivative at the midpoint as the comparison slope.
 return ((norm(j.v)+h*T+radius*h*U+R(.5)*sqr(radius)*norm(k.e))/(radius*norm(j.d))).hi();
}
int main(int argc,char**argv){
 if(argc!=3)throw std::runtime_error("bern input and mesh");
 std::ifstream co(argv[1]);for(int k=1;k<=16;k++){std::string u;if(!(co>>u))throw std::runtime_error("bern");bern[k]=rat(u);}
 std::ifstream f(argv[2]);int path,step,n=0,per=0,prev=-1,next=0;double x,y,mx,my,nx,ny,rad,po,ue,xa,ya,xb,yb,maxr=0;std::string sx,sy;C last;int completed=0;
 while(f>>path>>step>>n>>x>>y>>mx>>my>>nx>>ny>>rad>>sx>>sy){
  if(n<=0||n>65536||(n&(n-1))||rad<=0)throw std::runtime_error("mesh");
  if(path!=prev){if(prev>=0&&next!=per)throw std::runtime_error("unfinished path");if(path!=prev+1||step!=0)throw std::runtime_error("order");next=0;prev=path;per=n;maxr=0;completed++;}
  if(n!=per||step!=next++)throw std::runtime_error("gap");if(step>0 && (x!=xa || y!=ya))throw std::runtime_error("shared endpoints"); xa=nx;ya=ny;
  R a=R(1.)+R(double(step)/n),h=R(.5/n),r(rad);C start(x,y),mid(mx,my),end(nx,ny);
  R small=R(std::ldexp(1.,-34)), target=rat("1/500000000000");
  R rr=(step==0?target:small);
  if(step==0)start=C(rat(sx),rat(sy));
  if(step==n-1)end=C(rat(sx),rat(sy));
  double rr2=step==n-1?target.hi():small.hi();
  if(!( (norm(mid-start)+rr).hi()<r.lo() && (norm(mid-end)+R(rr2)).hi()<r.lo()))throw std::runtime_error("containment");
  po=point(start,a,rr);ue=uniform(mid,a+h,h,r);double lastpoint=step==n-1?point(end,R(2),target):0;
  if(!(po<1&&ue<1&&lastpoint<1)){std::cerr<<path<<" "<<step<<" "<<po<<" "<<ue<<" "<<lastpoint<<std::endl;return 2;}
  maxr=std::max(maxr,ue);if(step==n-1)std::cout<<"path "<<path+1<<", intervals "<<n<<", maximum upper Rouché ratio "<<std::setprecision(9)<<maxr<<std::endl;
 }
 if(!f.eof()||completed!=5||next!=per)throw std::runtime_error("coverage");return 0;
}
