// Independent minimal-ideal and balanced-tensor check of the fresh source cover.
// Uses no producer routines. Canonicalizes by every identity-fixing permutation.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
void require(bool b,const string&s){if(!b)throw runtime_error(s);}
struct Data{int n,g,r,c,b2;vector<int>ideal;};
Data inspect(const string&t){int n=0;while(n*n<(int)t.size())++n;require(n*n==(int)t.size(),"square table");auto m=[&](int a,int b){return t[a*n+b]-'0';};for(int a=0;a<n;++a){require(m(0,a)==a&&m(a,0)==a,"identity");for(int b=0;b<n;++b){require(m(a,b)>=0&&m(a,b)<n,"closure");for(int z=0;z<n;++z)require(m(m(a,b),z)==m(a,m(b,z)),"associativity");}}
 vector<int>I;for(int x=0;x<n;++x){set<int>S;for(int a=0;a<n;++a)for(int b=0;b<n;++b)S.insert(m(m(a,x),b));if(I.empty()||S.size()<I.size())I.assign(S.begin(),S.end());}
 int e=-1;for(int x:I)if(m(x,x)==x){e=x;break;}require(e>=0,"minimal idempotent");set<int>GG,LL,RR;for(int x=0;x<n;++x){GG.insert(m(m(e,x),e));LL.insert(m(x,e));RR.insert(m(e,x));}int g=GG.size();for(int x:GG){bool inv=false;for(int y:GG)if(m(x,y)==e&&m(y,x)==e)inv=true;require(inv,"local group");}require(LL.size()%g==0&&RR.size()%g==0,"divisibility");int r=LL.size()/g,c=RR.size()/g;require((int)I.size()==r*c*g,"Rees size");Data d{n,g,r,c,0,I};if(r==1||c==1)return d;require(g==1,"nontrivial minimal group impossible in this order scope");
 vector<int>A(LL.begin(),LL.end()),B(RR.begin(),RR.end());auto ea=find(A.begin(),A.end(),e);iter_swap(A.begin(),ea);auto eb=find(B.begin(),B.end(),e);iter_swap(B.begin(),eb);require((r-1)*(c-1)<=2,"tensor dimension");int dim=(r-1)*(c-1);vector<array<int,2>> rels;
 for(int x=0;x<n;++x){vector<vector<int>>vl(r-1,vector<int>(r-1)),wr(c-1,vector<int>(c-1));for(int i=1;i<r;++i){int p=find(A.begin(),A.end(),m(x,A[i]))-A.begin(),q=find(A.begin(),A.end(),m(x,A[0]))-A.begin();require(p<r&&q<r,"row action");if(p)vl[p-1][i-1]++;if(q)vl[q-1][i-1]--;}
 for(int j=1;j<c;++j){int p=find(B.begin(),B.end(),m(B[j],x))-B.begin(),q=find(B.begin(),B.end(),m(B[0],x))-B.begin();require(p<c&&q<c,"column action");if(p)wr[p-1][j-1]++;if(q)wr[q-1][j-1]--;}
 for(int i=0;i<r-1;++i)for(int j=0;j<c-1;++j){array<int,2>v{};for(int h=0;h<c-1;++h)v[i*(c-1)+h]+=wr[h][j];for(int h=0;h<r-1;++h)v[h*(c-1)+j]-=vl[h][i];rels.push_back(v);}}
 int rank=0;array<int,2>first{};for(auto v:rels)if(v[0]||v[1]){if(!rank){first=v;rank=1;}else if(dim==2&&first[0]*v[1]-first[1]*v[0])rank=2;}d.b2=dim-rank;return d;}
string canonical(const string&t,int n){vector<int>order(n),inverse(n);iota(order.begin(),order.end(),0);string best(n*n,char(127));do{for(int i=0;i<n;++i)inverse[order[i]]=i;string z(n*n,'0');for(int a=0;a<n;++a)for(int b=0;b<n;++b)z[a*n+b]='0'+inverse[t[order[a]*n+order[b]]-'0'];best=min(best,z);}while(next_permutation(order.begin()+1,order.end()));return best;}
int main(int argc,char**argv){require(argc==3,"usage: check_positive_corners CENSUS_DIR SOURCE_DIR");string census=argv[1],source=argv[2];array<set<string>,9>positive;array<int,9>allcounts{},poscounts{};uint64_t eq=0;ofstream out(source+"/checked_canonical.tsv");out<<"order\tminimal_rows\tminimal_columns\tH2_Q\tcanonical_table\n";
 for(int n=5;n<=8;++n)for(auto shape:vector<pair<int,int>>{{2,2},{2,3},{3,2}}){auto[r,c]=shape;if(r*c>=n)continue;string path=source+"/r"+to_string(r)+"_c"+to_string(c)+"_n"+to_string(n)+".all.tsv";ifstream in(path);require(bool(in),"family file "+path);string line;set<string>seen;while(getline(in,line)){stringstream s(line);int nn,rr,cc,b;string t;s>>nn>>rr>>cc>>b>>t;require(nn==n&&rr==r&&cc==c,"row metadata");Data d=inspect(t);eq+=(uint64_t)n*n*n;require(d.r==r&&d.c==c&&d.g==1&&d.b2==b,"independent exact tensor/bar homology agreement");string key=canonical(t,n);require(seen.insert(key).second,"ordinary-isomorphism duplicate");++allcounts[n];if(b){require(positive[n].insert(key).second,"cross-shape positive duplicate");++poscounts[n];}out<<n<<'\t'<<r<<'\t'<<c<<'\t'<<b<<'\t'<<key<<'\n';}}
 for(int n=5;n<=7;++n){ifstream in(census+"/monoids_"+to_string(n)+"_ordinary.tsv");require(bool(in),"full census file");string line;getline(in,line);set<string>expected;while(getline(in,line)){string t=line.substr(0,line.find('\t'));Data d=inspect(t);eq+=(uint64_t)n*n*n;if(d.b2)expected.insert(canonical(t,n));}require(expected==positive[n],"exact ordinary-census positive set equality");}
 cout<<"{\"status\":\"PASS\",\"associativity_equations\":"<<eq<<",\"source_classes\":[";for(int n=5;n<=8;++n){if(n>5)cout<<',';cout<<allcounts[n];}cout<<"],\"exact_positive_H2_Q_counts\":[";for(int n=5;n<=8;++n){if(n>5)cout<<',';cout<<poscounts[n];}cout<<"],\"full_census_positive_set_equality_orders\":[5,6,7],\"method\":\"Literal minimal ideal and local group; exact two-dimensional balanced tensor ranks; unrestricted permutations\"}\n";}
