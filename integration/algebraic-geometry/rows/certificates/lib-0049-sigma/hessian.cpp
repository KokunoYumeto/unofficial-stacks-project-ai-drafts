// c++ -O2 -std=c++17 hessian.cpp -o /tmp/sigma49-hessian
// F_p[z]/Phi_7 and its truncated Frobenius neighbourhood, three coordinates.
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
int p,q,half,sz;
vector<int> logarithm,exponential,add3,negative;
vector<array<int,3>> products;
int polyproduct(int a,int b) {
    array<int,7> v{};int ai=a;
    for(int i=0;i<6;i++,ai/=p){int bj=b;for(int j=0;j<6;j++,bj/=p)v[(i+j)%7]+=(ai%p)*(bj%p);}
    int r=0;for(int i=5;i>=0;i--)r=r*p+((v[i]-v[6])%p+p)%p;return r;
}
void field(int prime){
    p=prime;half=p*p*p;q=half*half;sz=half;
    for(int gen=p+1;gen<q;gen++){
        logarithm.assign(q,-1);exponential.assign(2*q,1);int x=1,i=0;
        while(logarithm[x]<0){logarithm[x]=i;exponential[i++]=x;x=polyproduct(x,gen);}
        if(i==q-1){for(int k=q-1;k<2*q;k++)exponential[k]=exponential[k-q+1];break;}
    }
    negative.resize(q);add3.resize(half*half);
    for(int a=0;a<half;a++)for(int b=0;b<half;b++){
        int n=0,i=a,j=b,v=1;for(int k=0;k<3;k++,i/=p,j/=p,v*=p)n+=v*((i%p+j%p)%p);
        add3[a*half+b]=n;
    }
    for(int a=0;a<q;a++){int s=0,k=a;for(int v=1;v<q;v*=p,k/=p)s+=v*((p-k%p)%p);negative[a]=s;}
    products.clear();
    for(int a=0;a<sz;a++)for(int b=0;b<sz;b++){
        int i=a,j=b;bool allowed=true;
        for(int k=0;k<3;k++,i/=p,j/=p)if(i%p+j%p>=p)allowed=false;
        if(allowed)products.push_back({a,b,a+b});
    }
}
int plusf(int x,int y){return add3[(x%half)*half+(y%half)]+half*add3[(x/half)*half+(y/half)];}
int timesf(int x,int y){return (!x||!y)?0:exponential[logarithm[x]+logarithm[y]];}
int inversef(int x){assert(x);return exponential[q-1-logarithm[x]];}
struct Ring {
    vector<int> a;
    Ring(int c=0):a(sz,0){a[0]=c;}
    Ring operator+(const Ring& b)const{Ring r;for(int i=0;i<sz;i++)r.a[i]=plusf(a[i],b.a[i]);return r;}
    Ring operator-()const{Ring r;for(int i=0;i<sz;i++)r.a[i]=negative[a[i]];return r;}
    Ring operator-(const Ring& b)const{return *this+(-b);}
    Ring operator*(const Ring& b)const{
        Ring r;for(auto e:products)if(a[e[0]]&&b.a[e[1]])r.a[e[2]]=plusf(r.a[e[2]],timesf(a[e[0]],b.a[e[1]]));
        return r;
    }
    Ring pow(int e)const{Ring t=*this,r(1);while(e){if(e%2)r=r*t;t=t*t;e/=2;}return r;}
    Ring inv()const{Ring u(inversef(a[0])),n=Ring(1)-u*(*this),s(1);for(int i=0;i<3*(p-1);i++)s=Ring(1)+n*s;return s*u;}
    Ring operator/(const Ring& b)const{return *this*b.inv();}
    Ring partial(int j)const{int step=j==0?1:j==1?p:p*p;Ring r;
        for(int s=0;s<sz;s++)if((s/step)%p)r.a[s-step]=timesf(a[s],(s/step)%p);
        return r;}
};
void compute(int prime,int direction,int expected){
    field(prime);Ring z(p),u2(inversef(2)),u4(inversef(4%p)),one(1);
    array<Ring,3> x,y,xx,fieldvec;
    for(int j=0;j<3;j++){
        y[j].a[j==0?1:j==1?p:p*p]=1;
        // Square-root chart x^7=z^(7r)(1+y^2). Binomial(1/7,r) for 0<=2r<p.
        Ring unit=one,term=one;int binom=1;
        for(int n=1;2*n<p;n++){binom=timesf(binom,timesf(plusf(inversef(7%p),negative[(n-1)%p]),inversef(n)));term=term*y[j]*y[j];unit=unit+Ring(binom)*term;}
        x[j]=z.pow(2*j+1)*unit;xx[j]=x[j]*x[j];assert(x[j].pow(7).a==(one+y[j]*y[j]).a);
    }
    for(int j=0;j<3;j++){
        int k=(j+1)%3,l=(j+2)%3;
        Ring numerator=direction==0?x[k]*x[l]:-(x[k]+x[l]);
        fieldvec[j]=Ring(7%p)*u2*x[j].pow(6)*numerator/((x[j]-x[k])*(x[j]-x[l]));
    }
    auto D=[&](const Ring& a){Ring r;for(int j=0;j<3;j++)r=r+fieldvec[j]*a.partial(j);return r;};
    Ring w13=x[0]*x[1]*x[2]*u4,w23=-(x[0]*x[1]+x[0]*x[2]+x[1]*x[2])*u4,w33=(x[0]+x[1]+x[2])*u4;
    auto rhs=[&](int j,int k){
        Ring v=(x[j].pow(3)*x[k].pow(3)*(x[j]+x[k])-Ring(2)-Ring(2)*y[j]*y[k])*u4/(x[j]-x[k]).pow(2);
        return v-w13*(xx[j]+xx[k])-w23*(x[j]*xx[k]+xx[j]*x[k])-w33*xx[j]*xx[k];};
    Ring r=rhs(0,1),t1=(rhs(0,2)-r)/(x[2]-x[1]),t2=(rhs(1,2)-r)/(x[2]-x[0]);
    Ring w22=(t1-t2)/(x[0]-x[1]),w12=t1-x[0]*w22,w11=r-(x[0]+x[1])*w12-x[0]*x[1]*w22;
    Ring h=direction==0?w11:w22;
    for(int n=0;n<p*p*p-1;n++)h=D(h);
    int value=negative[h.a[0]];cout<<"p="<<p<<" derivative "<<p*p*p+1<<" = "<<value<<" (constant in F_(p^6))\n";assert(value==expected);
}
int main(){compute(3,0,2);compute(5,1,1);}
