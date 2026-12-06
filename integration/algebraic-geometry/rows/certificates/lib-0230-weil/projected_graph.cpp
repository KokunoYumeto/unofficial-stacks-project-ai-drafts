// The Python driver gives all eligible nonzero and zero classes modulo 2^64.
// A modular match would make the program fail; absence rules out an integral match.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_set>
#include <vector>
using Value = std::uint64_t;
using Classes = std::unordered_set<Value>;
struct Item { int d,x,y; Value value; };
bool positive(int x,int y) {return (x==2 && y==0)||(x==1&&y==-1)||(x==2&&y==1);}
int main() {
    Value target,value;
    std::cin>>target;
    int d,x,y;
    std::array<Classes,8> gen,zero;
    std::array<Classes,12> pos,neg;
    std::vector<Item> small;
    auto add=[&](int degree,int a,int b,Value v) {
        if(positive(a,b)) pos[degree].insert(v);
        if(positive(a+3,b)) neg[degree].insert(v);
    };
    while(std::cin>>d>>x>>y>>value) {
        if(x==0 && y==0) {gen[d].insert(value);continue;}
        add(d,x,y,value);
        if(d<=7 && x*x-x*y+y*y==1) small.push_back({d,x,y,value});
    }
    for(std::size_t i=0;i<small.size();++i) for(std::size_t j=i;j<small.size();++j) {
        const auto &a=small[i], &b=small[j];
        if(a.d+b.d<=11) add(a.d+b.d,a.x+b.x,a.y+b.y,a.value+b.value);
    }
    zero[0].insert(0);
    const std::array<std::size_t,8> counts={1,6,93,776,6066,48564,322050,2162952};
    for(int n=1;n<=7;++n) {
        for(int d=1;d<=n;++d) for(auto u:gen[d]) for(auto v:zero[n-d]) zero[n].insert(u+v);
        assert(zero[n].size()==counts[n]);
    }
    const std::array<std::size_t,4> positiveCounts={750,14364,184902,1898952};
    for(int n=8;n<=11;++n) {
        Classes possible;
        for(int d=4;d<=n;++d) for(auto u:pos[d]) for(auto v:zero[n-d]) possible.insert(u+v);
        assert(possible.size()==positiveCounts[n-8]);
        std::size_t tests=0;
        for(int d=4;d<=n;++d) for(auto u:neg[d]) for(auto v:zero[n-d]) {
            ++tests;
            if(possible.count(target+u+v)) {std::cerr<<"modular collision\n";return 1;}
        }
        std::cout<<"degree "<<2*n<<", positive "<<possible.size()<<", negative "<<tests<<", disjoint\n";
    }
}
