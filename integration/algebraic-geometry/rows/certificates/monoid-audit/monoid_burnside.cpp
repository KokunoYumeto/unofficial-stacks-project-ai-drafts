// Count monoids under all identity-fixing permutations and optional opposition.
// Usage: compile as C++17, then run with an order in 1..7.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using Law = array<signed char,49>;
using Perm = array<int,7>;
struct FixedLaws {
    int n; Perm p; bool reverse; int next_cell[49]{}; long long count=0;
    bool assign(Law& t,int cell,int v)const{
        for(;;){
            if(t[cell]>=0)return t[cell]==v;
            t[cell]=v;
            cell=next_cell[cell];v=p[v];
        }
    }
    void visit(Law t){
        bool changed;
        do{
            changed=false;
            for(int a=1;a<n;a++)for(int b=1;b<n;b++) {
                int ab=t[a*n+b];
                if(ab<0)continue;
                for(int c=1;c<n;c++){
                    int bc=t[b*n+c];
                    if(bc<0)continue;
                    int i=ab*n+c,j=a*n+bc;
                    int u=t[i],v=t[j];
                    if(u==v)continue;
                    if(u<0){if(!assign(t,i,v))return;}
                    else if(v<0){if(!assign(t,j,u))return;}
                    else return;
                    changed=true;
                }
            }
        }while(changed);
        int x=0;while(x<n*n&&t[x]>=0)x++;
        if(x==n*n){count++;return;}
        for(int y=0;y<n;y++){
            Law u=t;
            if(assign(u,x,y))visit(u);
        }
    }
    long long run(){
        Law t;t.fill(-1);
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){
            next_cell[n*i+j]=reverse?p[j]*n+p[i]:p[i]*n+p[j];
        }
        for(int i=0;i<n;i++)t[i]=t[n*i]=i;
        visit(t);return count;
    }
};
int main(int argc,char**argv){
    if(argc!=2)return 1;
    int n=atoi(argv[1]);assert(n>=1&&n<=7);
    Perm p{}; iota(p.begin(),p.end(),0);
    map<vector<int>,pair<int,Perm>> conjugacy;
    do{
        array<bool,7> seen{};vector<int> lengths;
        for(int i=1;i<n;i++)if(!seen[i]){
            int j=i,d=0;
            do{seen[j]=true;j=p[j];d++;}while(j!=i);
            lengths.push_back(d);
        }
        sort(lengths.begin(),lengths.end());
        auto& cls=conjugacy[lengths];cls.first++;cls.second=p;
    }while(next_permutation(p.begin()+1,p.begin()+n));
    long long ordinary=0,opposite=0,group_order=0;
    for(auto [type,cls]:conjugacy){
        auto [weight,s]=cls;
        auto F=FixedLaws{n,s,false}.run(), A=FixedLaws{n,s,true}.run();
        cout<<"cycle";for(auto d:type)cout<<" "<<d;
        cout<<": "<<weight<<" "<<F<<" "<<A<<endl;
        ordinary+=weight*F;opposite+=weight*A;group_order+=weight;
    }
    assert(ordinary%group_order==0 && (ordinary+opposite)%(2*group_order)==0);
    cout<<n<<" ordinary "<<ordinary/group_order<<" including_opposition "<<(ordinary+opposite)/(2*group_order)<<endl;
}
