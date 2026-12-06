// c++ -O3 -std=c++17 pfaffian.cpp -o /tmp/verify-pfaffian && /tmp/verify-pfaffian > pfaffian-witnesses.tsv
// Finite exact leading-coefficient certificates for all nonempty coefficient supports.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using Weight=unsigned __int128;
constexpr uint64_t zero=UINT64_MAX, unknown=UINT64_MAX-1;
struct Entry { Weight weight=0; uint64_t coefficient=zero; };
struct Trial {
    int p, serial=0; uint64_t states=0; unsigned support=0;
    uint32_t rng=197722;
    std::vector<Entry> memo; std::vector<unsigned> stamp;
    std::vector<int> order; std::array<std::array<int,23>,23> colour{},mid{};
    std::array<Weight,23> weights{};
    explicit Trial(int prime):p(prime),memo(1u<<(p-1)), stamp(memo.size()),order(p) {
        for(int i=1;i<p;i++) for(int j=1;j<p;j++){
            int diff=(i-j+p)%p;
            colour[i][j]=std::min(diff,p-diff);
            mid[i][j]=((i+j)*((p+1)/2))%p;
        }
    }
    uint32_t draw(){
        rng^=rng<<13; rng^=rng>>17; rng^=rng<<5; return rng;
    }
    static uint64_t combine(uint64_t a,uint64_t b){
        if(a==zero)return b;
        if(b==zero)return a;
        if(a==unknown||b==unknown)return unknown;
        return a==b?zero:unknown;
    }
    Entry visit(unsigned mask){
        if(!mask)return {1,0}; // Offset all structural weights by one; zero denotes no matching.
        if(stamp[mask]==unsigned(serial))return memo[mask];
        stamp[mask]=serial;states++;
        int i=__builtin_ctz(mask)+1;
        unsigned rest=mask&(mask-1);
        Entry best;
        for(unsigned js=rest;js;js&=js-1){
            int j=__builtin_ctz(js)+1;
            int a=colour[i][j]-1;
            if(!(support>>a&1))continue;
            Entry term=visit(rest^(1u<<(j-1)));
            if(!term.weight)continue;
            term.weight+=weights[mid[i][j]];
            if(term.coefficient!=zero&&term.coefficient!=unknown)term.coefficient+=uint64_t(1)<<(4*a);
            if(term.weight>best.weight)best=term;
            else if(term.weight==best.weight)best.coefficient=combine(term.coefficient,best.coefficient);
        }
        return memo[mask]=best;
    }
    void run(int expected_attempts,uint64_t expected_states){
        for(support=1;support<(1u<<((p-1)/2));support++){
            std::iota(order.begin(),order.end(),0);
            unsigned tries=0;
            while(true){
                if(++tries>3)throw "more than three attempts";
                serial++;
                for(int j=p-1;j>=1;j--){int k=draw()%(j+1);std::swap(order[j],order[k]);}
                for(int j=0;j<p;j++)weights[j]=Weight(1)<<(4*order[j]);
                Entry out=visit((1u<<(p-1))-1);
                if(out.weight && out.coefficient!=unknown && out.coefficient!=zero){
                    Weight packed=out.weight-1;
                    std::cout<<p<<'\t'<<support<<'\t'<<tries<<'\t'<<std::hex<<out.coefficient<<std::dec<<'\t';
                    for(int j=0;j<p;j++){if(j)std::cout<<',';std::cout<<unsigned((packed>>(4*order[j]))&15);}
                    std::cout<<'\n';break;
                }
            }
        }
        std::cerr<<p<<' '<<serial<<' '<<states<<'\n';
        if(serial!=expected_attempts||states!=expected_states)throw "proof count mismatch";
    }
};
int main(){
    std::cout<<"prime\tsupport_mask\torders_tried\tc_exponents_hex_nibbles\ty_exponents\n";
    const int primes[]={3,5,7,11,13,17,19,23}, attempts[]={1,3,7,31,63,255,513,2059};
    const uint64_t states[]={1,9,55,1722,9513,289032,1592092,47497850};
    for(int i=0;i<8;i++)Trial(primes[i]).run(attempts[i],states[i]);
}
