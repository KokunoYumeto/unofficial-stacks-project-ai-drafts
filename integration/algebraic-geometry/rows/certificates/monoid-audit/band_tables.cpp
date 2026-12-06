// Count associative laws for each supplied rectangular-band actor multiset.
// Quotient each actor family by its full group of coordinate-preserving relabelings.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using Table = array<int,100>;
using Perm = array<int,10>;
struct Solver {
    int n,r,c,k,e,first;
    bool emit,positive;
    int left[10][10]{},right[10][10]{};
    vector<int> domain[100];
    vector<Perm> stabilizer;
    unsigned long long labelled=0, fixed_sum=0;

    Solver(int size,int rows,int cols,bool words,bool betti):n(size),r(rows),c(cols),k(n-r*c-1),e(r*c),first(e+1),emit(words),positive(betti) {}
    int pos(int a,int b)const{return n*a+b;}
    void initialize(Table& t) {
        t.fill(-1);
        for(int a=0;a<n;a++) {
            if(a<e){
                fill_n(left[a],r,a/c);
                fill_n(right[a],c,a%c);
            } else if(a==e) {
                iota(left[a],left[a]+r,0);
                iota(right[a],right[a]+c,0);
            } else {
                for(int i=0;i<r;i++) cin>>left[a][i];
                for(int j=0;j<c;j++) cin>>right[a][j];
            }
        }
        for(int a=0;a<n;a++)for(int b=0;b<n;b++) {
            auto cell=pos(a,b);
            if(a==e)t[cell]=b;
            else if(b==e)t[cell]=a;
            else if(a<e)t[cell]=c*(a/c)+right[b][a%c];
            else if(b<e)t[cell]=c*left[a][b/c]+b%c;
            else for(int z=0;z<n;z++) {
                bool ok=true;
                for(int i=0;i<r;i++) if(left[z][i]!=left[a][left[b][i]]) ok=false;
                for(int j=0;j<c;j++) if(right[z][j]!=right[b][right[a][j]]) ok=false;
                if(ok)domain[cell].push_back(z);
            }
        }
    }
    void group() {
        vector<int> p(r),q(c),h(k);
        iota(p.begin(),p.end(),0);iota(q.begin(),q.end(),0);iota(h.begin(),h.end(),first);
        do{do{do{
            Perm m{};bool ok=true;
            for(int i=0;i<r;i++) for(int j=0;j<c;j++)m[c*i+j]=c*p[i]+q[j];
            m[e]=e;
            for(int x=0;x<k;x++) {
                int a=first+x,b=h[x];m[a]=b;
                for(int i=0;i<r;i++)if(p[left[a][i]]!=left[b][p[i]])ok=false;
                for(int j=0;j<c;j++)if(q[right[a][j]]!=right[b][q[j]])ok=false;
            }
            if(ok)stabilizer.push_back(m);
        }while(next_permutation(h.begin(),h.end()));}while(next_permutation(q.begin(),q.end()));}while(next_permutation(p.begin(),p.end()));
    }
    bool assign(Table& t,int cell,int value)const{
        if(find(domain[cell].begin(),domain[cell].end(),value)==domain[cell].end())return false;
        t[cell]=value;return true;
    }
    void search(Table t) {
        bool changed;
        do {
            changed=false;
            for(int a=first;a<n;a++)for(int b=first;b<n;b++){
                int ab=t[pos(a,b)];
                if(ab<0)continue;
                for(int z=first;z<n;z++){
                    int bz=t[pos(b,z)];
                    if(bz<0)continue;
                    int i=pos(ab,z),j=pos(a,bz);
                    int u=t[i],v=t[j];
                    if(u==v)continue;
                    if(u<0) {if(!assign(t,i,v))return;}
                    else if(v<0) {if(!assign(t,j,u))return;}
                    else return;
                    changed=true;
                }
            }
        }while(changed);
        int best=-1;
        for(int a=first;a<n;a++)for(int b=first;b<n;b++){
            int i=pos(a,b);
            if(t[i]<0 && (best<0 || domain[i].size()<domain[best].size()))best=i;
        }
        if(best>=0){
            for(int value:domain[best]){
                t[best]=value;search(t);
            }
            return;
        }
        labelled++;
        bool least=true;
        for(const auto& pi:stabilizer) {
            if(emit && positive && least){
                Perm inverse{};
                for(int a=0;a<n;a++)inverse[pi[a]]=a;
                int comparison=0;
                for(int a=first;a<n && comparison==0;a++)for(int b=first;b<n;b++){
                    comparison=t[pos(a,b)]-pi[t[pos(inverse[a],inverse[b])]];
                    if(comparison)break;
                }
                if(comparison>0)least=false;
            }
            bool fixed=true;
            for(int a=first;a<n && fixed;a++)for(int b=first;b<n;b++) {
                if(pi[t[pos(a,b)]]!=t[pos(pi[a],pi[b])]){fixed=false;break;}
            }
            fixed_sum+=fixed;
        }
        if(emit && positive && least){
            cout<<"word "<<r<<" "<<c<<" ";
            for(int i=0;i<n*n;i++)cout<<t[i];
            cout<<"\n";
        }
    }
};
int main(int argc,char** argv) {
    bool words=argc==2 && string(argv[1])=="words";
    int n,r,c,positive;
    map<pair<int,int>,array<unsigned long long,3>> totals;
    while(cin>>n>>r>>c>>positive) {
        Solver sol(n,r,c,words,positive);Table law;sol.initialize(law);
        bool valid=true;
        for(int a=sol.first;a<n;a++)for(int b=sol.first;b<n;b++)
            if(sol.domain[sol.pos(a,b)].empty())valid=false;
        if(!valid)continue;
        sol.group();sol.search(law);
        assert(sol.fixed_sum%sol.stabilizer.size()==0);
        auto v=sol.fixed_sum/sol.stabilizer.size();
        auto& total=totals[{r,c}];
        total[0]+=v;total[1]+=positive*v;total[2]+=sol.labelled;
    }
    for(auto [shape,data]:totals)
        cout<<shape.first<<"x"<<shape.second<<" represented "<<data[0]<<" positive "<<data[1]<<" labelled_in_normalized_actor_representatives "<<data[2]<<"\n";
}
