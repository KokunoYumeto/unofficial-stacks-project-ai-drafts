// Recompute the finite integer contraction and outward logarithmic bins.
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
#include <algorithm>
using i64=std::int64_t;
using wide=__int128;
constexpr i64 Q=i64(1)<<46;
struct Gaussian { i64 x,y; };
wide sq(i64 x){return wide(x)*x;}
i64 mag1(Gaussian z){return std::abs(z.x)+std::abs(z.y);}
i64 isqrt(wide z){
    i64 k=static_cast<i64>(std::sqrt(static_cast<long double>(z)));
    while(sq(k)>z) --k;
    while(sq(k+1)<=z) ++k;
    return k;
}
int main(int argc,char** argv){
    if(argc<3 || argc>4) throw std::runtime_error("Usage: theta_contract grid|boxes inputs.txt");
    const int precision=argc==4?std::stoi(argv[3]):12;
    if(precision<12 || precision>20) throw std::runtime_error("invalid precision");
    const i64 bottom=i64(1)<<precision;
    const bool moments=std::string(argv[1])=="moments";
    const bool grid=std::string(argv[1])=="grid";
    std::ifstream f(argv[2]);
    std::vector<Gaussian> curr(64);
    std::array<std::array<Gaussian,1024>,3> axes;
    auto read=[&](Gaussian &z){if(!(f>>z.x>>z.y)) throw std::runtime_error("short input");};
    for(auto& z:curr) read(z);
    for(auto& axis:axes) for(auto& z:axis) read(z);
    std::vector<i64> bins(moments?4*bottom+1:2*bottom+1);
    i64 min_u=std::numeric_limits<i64>::max(), exponent_sum=0, error=2;
    size_t outer=1, length=64;
    for(auto& axis:axes){
        i64 ma=0,mb=0;
        for(auto z:curr) ma=std::max(ma,mag1(z));
        for(auto z:axis) mb=std::max(mb,mag1(z));
        if(ma>=(i64(1)<<55) || mb>=(i64(1)<<55)) throw std::runtime_error("input range");
        error=2+(4*(wide(error)*mb+wide(2)*ma+2*error)+Q-1)/Q;
        length/=4;
        std::vector<Gaussian> next(length==1?0:outer*256*length);
        for(size_t b=0;b<outer;++b) for(size_t a=0;a<256;++a) for(size_t j=0;j<length;++j){
            wide x=0,y=0;
            for(size_t k=0;k<4;++k){
                auto z=curr[(b*4+k)*length+j], t=axis[a*4+k];
                x+=wide(z.x)*t.x-wide(z.y)*t.y;
                y+=wide(z.x)*t.y+wide(z.y)*t.x;
            }
            Gaussian ans{static_cast<i64>(x/Q),static_cast<i64>(y/Q)};
            if(length>1){next[(b*256+a)*length+j]=ans; continue;}
            if(moments){
                const wide power=sq(ans.x)+sq(ans.y);
                const i64 bin=static_cast<i64>((power*bottom)/(wide(Q)*Q));
                if(bin<0 || bin>=i64(bins.size())) throw std::runtime_error("moment bin out of range");
                ++bins[bin];continue;
            }
            i64 u=grid?isqrt(sq(ans.x)+sq(ans.y))-error:ans.x+error;
            if(u<=0) throw std::runtime_error("nonpositive enclosure");
            min_u=std::min(min_u,u);
            int d=63-__builtin_clzll(u);
            const wide one=wide(1)<<d;
            i64 bin=static_cast<i64>((wide(bottom)*u+(grid?0:one-1))/one);
            if(bin<bottom || bin>2*bottom) throw std::runtime_error("invalid logarithm bin");
            ++bins[bin];exponent_sum+=d-precision-46;
        }
        std::cout<<"error "<<error<<'\n';
        outer*=256;curr=std::move(next);
    }
    std::cout<<"minimum "<<min_u<<"\nA "<<exponent_sum<<'\n';
    for(size_t j=moments?0:bottom;j<bins.size();++j) if(bins[j]) std::cout<<j<<' '<<bins[j]<<'\n';
}
