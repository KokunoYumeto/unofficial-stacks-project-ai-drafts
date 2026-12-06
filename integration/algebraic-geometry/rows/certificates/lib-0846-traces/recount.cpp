// Recount the signed quartic CM traces from 425 signed parameters and integer bin edges.
// Compile with g++ -O3 -std=c++17 -fopenmp. Input is the original rank-free edge file.
// Output per curve: D, conductor, then the alternating integral sums and counts.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <map>
#include <memory>
#include <set>
#include <vector>

struct Prime { int p; int16_t a, b; };
struct Curve {
  int d, conductor;
  std::vector<int> edge, factors;
  std::array<int64_t,63> sums{},counts{};
};
int mod(int a,int l) { int m=a%l; return m<0?m+l:m; }
int powmod(int a,int e,int l) {
  long long b=mod(a,l),r=1;
  while(e){if(e&1)r=r*b%l;b=b*b%l;e>>=1;}
  return int(r);
}
std::pair<int,int> cmprod(std::pair<int,int> a,std::pair<int,int> b,int l) {
  return {mod(a.first*b.first-a.second*b.second,l),mod(a.first*b.second+a.second*b.first,l)};
}
int phase(int a,int b,int l,int root) {
  if(l%4==1) {
    int v[2]={mod(a+b*root,l),mod(a-b*root,l)},k[2];
    for(int j=0;j<2;++j){
      if(v[j]==0)return 0; // A bad prime if the CM argument is a split prime.
      int t=powmod(v[j],(l-1)/4,l);
      k[j]=t==1?0:t==root?1:t==l-1?2:3;
      assert(t==powmod(root,k[j],l));
    }
    return mod(k[0]-k[1],4);
  }
  std::pair<int,int> x={a,b},r={1,0};
  int exponent=(l*l-1)/4;
  while(exponent){if(exponent&1)r=cmprod(r,x,l);x=cmprod(x,x,l);exponent>>=1;}
  if(r.first==1)return 0;
  if(r.second==1)return 1;
  if(r.first==l-1)return 2;
  assert(r.second==l-1);
  return 3;
}
struct Local {
  int bound,l;
  std::vector<unsigned char> values;
  std::vector<int> ai,bi;
  Local(int modulus,int lim):bound(lim),l(modulus),values(l*l),ai(2*lim+1),bi(lim+1) {
    int root=0;
    if(l%4==1){while(root*root%l!=l-1)++root;}
    std::vector<int> slope(l);
    for(int b=0;b<l;++b)slope[b]=phase(1,b,l,root);
    int vertical=phase(0,1,l,root);
    for(int a=0;a<l;++a){
      int inv=a?powmod(a,l-2,l):0;
      for(int b=0;b<l;++b)values[a*l+b]=a?slope[(b*inv)%l]:vertical;
    }
    for(int a=-lim;a<=lim;++a)ai[a+lim]=mod(a,l)*l;
    for(int b=0;b<=lim;++b)bi[b]=b%l;
  }
  int at(int a,int b)const{return values[ai[a+bound]+bi[b]];}
};
int main() {
  int n,bins;
  std::cin>>n>>bins;
  assert(n==425 && bins==63);
  std::vector<Curve> curves(n);
  int ceiling=0;
  std::set<int> moduli;
  for(auto &c:curves){
    std::cin>>c.d>>c.conductor;
    c.edge.resize(bins+1);
    for(int &k:c.edge)std::cin>>k;
    ceiling=std::max(ceiling,c.edge.back()-1);
    int d=std::abs(c.d);
    if(d%2==0)d/=2;
    for(int q=3;q*q<=d;q+=2)if(d%q==0){c.factors.push_back(q);d/=q;assert(d%q!=0);}
    if(d>1)c.factors.push_back(d);
    for(int q:c.factors)moduli.insert(q);
  }
  std::vector<bool> composite(ceiling/2+1);
  for(int q=3;q*q<=ceiling;q+=2)if(!composite[q/2])
    for(int m=q*q;m<=ceiling;m+=2*q)composite[m/2]=true;
  int lim=std::sqrt(ceiling);
  while((lim+1)*(lim+1)<=ceiling)++lim;
  std::vector<Prime> primes;
  for(int u=1;u<=lim;u+=2)
    for(int v=2;u*u+v*v<=ceiling;v+=2){
      int p=u*u+v*v;
      if(!composite[p/2]){
        int a=(u+v)%4==1?u:-u;
        primes.push_back({p,int16_t(a),int16_t(v)});
      }
    }
  std::sort(primes.begin(),primes.end(),[](Prime a,Prime b){return a.p<b.p;});
  for(size_t i=1;i<primes.size();++i)assert(primes[i-1].p<primes[i].p);
  std::map<int,std::unique_ptr<Local>> tbl;
  for(int q:moduli)tbl[q]=std::make_unique<Local>(q,lim);
  #pragma omp parallel for schedule(dynamic)
  for(int i=0;i<n;++i){
    auto &c=curves[i];
    bool even=c.d%2==0;
    int odd=even?c.d/2:c.d;
    std::vector<const Local*> t;
    for(int q:c.factors)t.push_back(tbl.at(q).get());
    auto it=std::lower_bound(primes.begin(),primes.end(),c.edge[0],
                            [](Prime p,int value){return p.p<value;});
    for(int j=0;j<bins;++j)
      for(;it!=primes.end() && it->p<c.edge[j+1];++it){
        int p=it->p,a=it->a,b=it->b;
        if(p<=std::abs(c.d) && c.d%p==0)continue;
        int orient=((mod(odd,4)==3?2:0)-int(even))*(b/2);
        for(auto *local:t)orient+=local->at(a,b);
        const int trace[4]={2*a,2*b,-2*a,-2*b};
        c.sums[j]+=trace[mod(orient,4)]; ++c.counts[j];
      }
  }
  for(const auto &c:curves){
    std::cout<<c.d<<' '<<c.conductor;
    for(int j=0;j<bins;++j)std::cout<<' '<<c.sums[j]<<' '<<c.counts[j];
    std::cout<<'\n';
  }
  std::cerr<<"Upper inclusive search "<<ceiling<<", split primes "<<primes.size()<<"\n";
}
