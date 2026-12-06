// FINMON_CP2: complete labelled monoid search, followed by ordinary isomorphism.
// Newly authored independent implementation, GPT-6 Astra Pro, 2026-11-25.
// Identity is 0. No homology or minimal-ideal pruning is used.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <vector>
using Table=std::array<int8_t,64>;
int order;
uint64_t visited=0,complete=0,rejected=0;
std::map<std::string,uint64_t> representatives;

bool consistency(Table& a) {
    // Each update is one consequence of (xy)z=x(yz), with xy,yz known.
    // No equation involving identity can impose anything further.
    for(bool changed=true;changed;) {
        changed=false;
        for(int x=1;x<order;++x) for(int y=1;y<order;++y)
        for(int z=1;z<order;++z) {
            int xy=a[x*order+y],yz=a[y*order+z];
            if(xy<0||yz<0) continue;
            int lhs=xy*order+z,rhs=x*order+yz;
            if(a[lhs]>=0&&a[rhs]>=0) {if(a[lhs]!=a[rhs])return false;}
            else if(a[lhs]>=0) {a[rhs]=a[lhs];changed=true;}
            else if(a[rhs]>=0) {a[lhs]=a[rhs];changed=true;}
        }
    }
    return true;
}

std::string ordinary_key(const Table& a) {
    // Intrinsic element invariants only partition permitted relabellings.
    std::vector<std::array<int,9>> color(order);
    for(int x=0;x<order;++x) {
        unsigned left=0,right=0;int fl=0,fr=0,commuting=0;
        for(int y=0;y<order;++y) {
            left|=1u<<a[y*order+x];right|=1u<<a[x*order+y];
            fl+=(a[x*order+y]==y);fr+=(a[y*order+x]==y);
            commuting+=(a[x*order+y]==a[y*order+x]);
        }
        std::vector<int> occurrence(order,-1);int power=x,steps=0;
        while(occurrence[power]<0){occurrence[power]=steps++;power=a[power*order+x];}
        color[x]={x!=0,int(a[x*order+x]==x),__builtin_popcount(left),
                  __builtin_popcount(right),fl,fr,commuting,
                  occurrence[power],steps-occurrence[power]};
    }
    std::vector<int> labels(order);std::iota(labels.begin(),labels.end(),0);
    std::stable_sort(labels.begin(),labels.end(),[&](int x,int y){return color[x]<color[y];});
    std::vector<std::pair<int,int>> blocks;
    for(int first=0;first<order;){int last=first+1;while(last<order&&color[labels[first]]==color[labels[last]])++last;blocks.emplace_back(first,last);first=last;}
    std::string best;
    auto evaluate=[&](){
        std::vector<int> inverse(order);for(int i=0;i<order;++i)inverse[labels[i]]=i;
        std::string word(order*order,'0');
        for(int i=0;i<order;++i)for(int j=0;j<order;++j)
            word[i*order+j]=char('0'+inverse[a[labels[i]*order+labels[j]]]);
        if(best.empty()||word<best)best=std::move(word);
    };
    auto permute=[&](auto&&self,size_t block)->void{
        if(block==blocks.size()){evaluate();return;}
        auto [first,last]=blocks[block];std::sort(labels.begin()+first,labels.begin()+last);
        do{self(self,block+1);}while(std::next_permutation(labels.begin()+first,labels.begin()+last));
    };
    permute(permute,0);return best;
}

void enumerate(Table a) {
    ++visited;
    if(!consistency(a)){++rejected;return;}
    int unknown=-1;
    // Deterministic row-major branching, with every element tried.
    for(int i=1;i<order&&unknown<0;++i)for(int j=1;j<order;++j)
        if(a[i*order+j]<0){unknown=i*order+j;break;}
    if(unknown<0){++complete;++representatives[ordinary_key(a)];return;}
    for(int value=0;value<order;++value){auto next=a;next[unknown]=value;enumerate(next);}
}

int main(int argc,char**argv) {
    if(argc!=4){std::cerr<<"usage: monoid_census ORDER PARTITION OUTPUT\n";return 2;}
    order=std::stoi(argv[1]);int partition=std::stoi(argv[2]);
    if(order<1||order>7||partition>=order||partition< -1||(order==1&&partition>=0))return 2;
    auto start=std::chrono::steady_clock::now();Table a;a.fill(-1);
    for(int x=0;x<order;++x)a[x]=a[x*order]=x;
    if(partition>=0)a[order+1]=partition;
    enumerate(a);
    std::ofstream out(argv[3]);out<<"table\tlabelled_multiplicity\n";
    for(auto& [key,multiplicity]:representatives)out<<key<<'\t'<<multiplicity<<'\n';
    out.flush();if(!out)return 3;
    std::cout<<"{\"order\":"<<order<<",\"partition\":"<<partition
             <<",\"nodes\":"<<visited<<",\"inconsistent\":"<<rejected
             <<",\"labelled_tables\":"<<complete<<",\"ordinary_classes_in_partition\":"<<representatives.size()
             <<",\"seconds\":"<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"}\n";
}
