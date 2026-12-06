// Convert identity-first FINMON words to the independent band-audit convention.
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
struct Change { array<int,10> f{},inv{}; };
int main() {
 int n,r,c,b2,lastN=-1,lastR=-1,lastC=-1;string w; vector<Change> perms;
 map<string,vector<int>> cache;
 while(cin>>n>>r>>c>>b2>>w) {
  int e=r*c, first=e+1;
  if(lastN!=n||lastR!=r||lastC!=c){
   lastN=n;lastR=r;lastC=c;perms.clear();cache.clear();
   vector<int>a(r),b(c),d(n-first);
   iota(a.begin(),a.end(),0);iota(b.begin(),b.end(),0);iota(d.begin(),d.end(),first);
   do{do{do{Change p;p.f[0]=e;
    for(int i=0;i<r;i++)for(int j=0;j<c;j++)p.f[1+c*i+j]=c*a[i]+b[j];
    for(int i=first;i<n;i++)p.f[i]=d[i-first];
    for(int i=0;i<n;i++)p.inv[p.f[i]]=i;
    perms.push_back(p);
   }while(next_permutation(d.begin(),d.end()));}while(next_permutation(b.begin(),b.end()));}while(next_permutation(a.begin(),a.end()));
  }
  auto table=[&](int a,int b){return w[n*a+b]-'0';};
  auto actor=[&](const Change&p){
   string v;
   for(int k=first;k<n;k++){
    int a=p.inv[k];
    for(int i=0;i<r;i++)v+=char('0'+p.f[table(a,p.inv[c*i])]/c);
    for(int j=0;j<c;j++)v+=char('0'+p.f[table(p.inv[j],a)]%c);
   }
   return v;
  };
  string key=actor(perms.front());auto it=cache.find(key);
  if(it==cache.end()){
   vector<int> good;string least;
   for(int k=0;k<int(perms.size());k++){auto v=actor(perms[k]);if(good.empty()||v<least){least=v;good.clear();}if(v==least)good.push_back(k);}
   it=cache.emplace(key,move(good)).first;
  }
  int winner=-1;string least;
  for(int k:it->second){auto &p=perms[k];string block;
   for(int i=first;i<n;i++)for(int j=first;j<n;j++)block+=char('0'+p.f[table(p.inv[i],p.inv[j])]);
   if(winner<0||block<least){winner=k;least=block;}
  }
  auto&p=perms[winner];
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)cout<<p.f[table(p.inv[i],p.inv[j])];
  cout<<'\n';
 }
}
