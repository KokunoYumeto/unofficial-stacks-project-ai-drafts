#include <cstdint>
#include <iostream>
#include <vector>
struct Actor { int chi,A,B; };
int main() {
  for (int q: {8,16}) {
    const int mask=q-1, h=q/2;
    std::vector<Actor> actors{{1,0,0}};
    for(int chi=0;chi<q;chi+=2) for(int A=0;A<q;++A)
      for(int B=0;B<q;++B) actors.push_back({chi,A,B});
    const int n=actors.size(), qq=q*q;
    std::vector<int> H(n*qq),col(n*q),row(n*q);
    for(int m=0;m<n;++m) {
      const auto a=actors[m];
      if((a.chi*a.B)%2) return 2;
      for(int j=0;j<q;++j) {
        col[m*q+j]=(a.chi*j+a.B)&mask;
        row[m*q+j]=(a.A+a.chi*j)&mask;
        const int carry=(a.chi*j+a.B)/q;
        for(int i=0;i<q;++i) {
          const int v=-a.A*a.B*j*i-(a.chi*a.B/2)*j*i*i+h*a.B*i*carry;
          H[m*qq+j*q+i]=static_cast<unsigned>(v)&mask;
        }
      }
    }
    std::uint64_t count=0;
    for(int r=0;r<n;++r) for(int s=0;s<n;++s) {
      const auto a=actors[r],b=actors[s];
      const int chi=(a.chi*b.chi)&mask;
      const int A=(a.A+a.chi*b.A)&mask;
      const int B=(b.B+b.chi*a.B)&mask;
      const int rs=(chi&1)?0:1+((chi/2)*q+A)*q+B;
      if(actors[rs].chi!=chi || actors[rs].A!=A || actors[rs].B!=B) return 3;
      for(int j=0;j<q;++j) {
        const int cj=col[r*q+j], rhs=j*a.A*b.B;
        for(int i=0;i<q;++i) {
          const int value=H[s*qq+cj*q+i]-H[s*qq+a.B*q+i]-H[rs*qq+j*q+i]
                         +H[r*qq+j*q+row[s*q+i]]-H[r*qq+j*q+b.A]-rhs*i;
          if((static_cast<unsigned>(value)&mask)!=0) {
            std::cout<<"FAIL "<<q<<" "<<r<<" "<<s<<" "<<j<<" "<<i<<" "<<value<<std::endl;
            return 1;
          }
          ++count;
        }
      }
    }
    std::cout<<"{\"q\":"<<q<<",\"actor_order\":"<<n
             <<",\"actor_pairs\":"<<std::uint64_t(n)*n
             <<",\"pointwise_identities\":"<<count<<",\"status\":\"PASS\"}"<<std::endl;
  }
}
