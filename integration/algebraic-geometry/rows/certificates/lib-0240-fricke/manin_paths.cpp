#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
// Kronecker(D,a) for positive a, with D an odd or even signed discriminant.
int character(int D,int a){int s=1;while(a%2==0){if(D%2==0)return 0;int r=(D%8+8)%8;if(r==3||r==5)s=-s;a/=2;}int n=a,x=(D%n+n)%n;while(x){while(x%2==0){x/=2;if(n%8==3||n%8==5)s=-s;}if(x%4==3&&n%4==3)s=-s;int old=x;x=n%x;n=old;}return n==1?s:0;}
int main(){int p,d;while(cin>>p>>d){int m=abs(d);vector<int>inv(p),v(p+1);for(int a=1;a<p;a++)for(int b=1;b<p;b++)if(a*b%p==1){inv[a]=b;break;}
 if(m==1)v[0]=1;
 for(int a=1;a<m;a++){int chi=character(d,a);if(!chi)continue;int u=a,w=m,bprev=1,bcurr=0,sign=-1;while(w){int q=u/w, rem=u%w,bnext=q*bcurr+bprev;int c=(sign*bnext%p+p)%p,e=bcurr%p;int i=e?c*inv[e]%p:p;v[i]-=chi;sign=-sign;bprev=bcurr;bcurr=bnext;u=w;w=rem;}}
 cout<<p<<' '<<d;for(int a:v)cout<<' '<<a;cout<<'\n';}}
