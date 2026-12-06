// Independent replay over actual ordered Fermat character lines with distinct slot indices.
// Each nibble holds twice a slope. Three entries sum to at most six.
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    std::vector<int> units;
    for (int j=1; j<24; ++j)
        if (std::gcd(j,24)==1) units.push_back(j);
    for (int p:units) {
        std::vector<std::uint32_t> columns;
        for (int a=1;a<24;++a) for (int b=1;b<24;++b) {
            const int c=(48-a-b)%24;
            if (!c) continue;
            std::uint32_t column=0;
            for (int k=0;k<8;++k){
                int j=units[k], u=(p*j)%24;
                const auto high=[=](int t){return (t*a)%24+(t*b)%24+(t*c)%24==48;};
                column |= std::uint32_t(high(j)+high(u))<<(4*k);
            }
            columns.push_back(column);
        }
        if (columns.size()!=506) return 1;
        std::array<long long,4> counts{0,0,0,0};
        for (std::size_t i=0;i<columns.size();++i)
        for (std::size_t j=i+1;j<columns.size();++j) {
            const auto pair=columns[i]+columns[j];
            for (std::size_t k=j+1;k<columns.size();++k) {
                const auto sum=pair+columns[k];
                bool effective=((sum+0x66666666u)&0x88888888u)==0x88888888u;
                bool balanced=pair==0x22222222u || columns[j]+columns[k]==0x22222222u || columns[i]+columns[k]==0x22222222u;
                bool two=(sum&15u)==4;
                counts[0]+=effective;counts[1]+=effective&&two;
                counts[2]+=balanced;counts[3]+=balanced&&two;
            }
        }
        std::cout<<p;
        for(auto c: counts) std::cout<<' '<<c;
        std::cout<<'\n';
    }
}
