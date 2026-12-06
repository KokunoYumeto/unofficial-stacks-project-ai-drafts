#include <array>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <map>
#include <vector>
struct Sym {int c,a,b;};
int main() {
    std::map<uint32_t,std::array<int,2>> counts;
    int a_ok=0,b_ok=0;
    for (int enc=0;enc<(1<<18);++enc) {
        int p[8]={}, code=enc;
        for (int i=2;i<8;i++) {p[i]=code%8;code/=8;}
        std::vector<Sym> group;
        uint32_t mask=0; int bit=0;
        for (int c=1;c<8;c+=2) for (int a=0;a<8;a++,bit++) {
            int b=(p[(a+c)%8]-p[a]+8)%8;
            bool ok=true;
            for (int i=0;i<8;i++) if ((p[(a+c*i)%8]-p[a]-p[i]-b*i)%8!=0) {ok=false;break;}
            if (ok) {group.push_back({c,a,b}); mask|=(uint32_t(1)<<bit);}
        }
        bool first=false,second=false;
        for (int c=0;c<8 && !first;c++) for (int b=0;b<8 && !first;b++) {
            bool good=true;
            for (const auto &g:group) {
                for (int i=0;i<8;i++) {
                    int j=(g.a+g.c*i)%8;
                    if ((p[j]-p[i]-c*(j*j-i*i)-b*(j-i))%8!=0) {good=false;break;}
                }
                if (!good) break;
            }
            first=good;
        }
        if (!first) for (int u=1;u<8 && !second;u+=2) for (int z=0;z<8 && !second;z++) {
            bool good=true;
            for (const auto &g:group) if ((g.b-u*(g.c*g.a+4*(g.c>=5))-(1-g.c)*z)%8!=0) {good=false;break;}
            second=good;
        }
        if (!first && !second) return 1;
        counts[mask][first?0:1]++;
        a_ok+=first;b_ok+=second;
    }
    for(auto &entry:counts) std::cout<<std::hex<<std::setw(8)<<std::setfill('0')<<entry.first<<std::dec<<"\t"<<entry.second[0]<<"\t"<<entry.second[1]<<"\n";
    std::cerr<<"masks="<<counts.size()<<" quadratic="<<a_ok<<" fourth_graph="<<b_ok<<"\n";
    return !(counts.size()==30 && a_ok==261120 && b_ok==1024);
}
