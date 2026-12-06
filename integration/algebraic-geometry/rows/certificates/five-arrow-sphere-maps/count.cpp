// Enumerate labelled monoid tables with fixed identity 0, enforcing associativity.
#include <array>
#include <iostream>
#include <set>
#include <stdexcept>
using Table=std::array<int,25>;
int n;
long total,corner,band;
int pos(int a,int b){return 5*a+b;}
void visit(Table t){
    bool changed;
    do {
        changed=false;
        for(int a=0;a<n;a++) for(int b=0;b<n;b++) for(int c=0;c<n;c++){
            const int u=t[pos(a,b)],v=t[pos(b,c)];
            if(u<0 || v<0)continue;
            const int l=pos(u,c),r=pos(a,v);
            if(t[l]>=0 && t[r]>=0 && t[l]!=t[r])return;
            if(t[l]>=0 && t[r]<0){t[r]=t[l];changed=true;}
            if(t[r]>=0 && t[l]<0){t[l]=t[r];changed=true;}
        }
    }while(changed);
    for(int a=1;a<n;a++)for(int b=1;b<n;b++)if(t[pos(a,b)]<0){
        for(int v=0;v<n;v++){t[pos(a,b)]=v;visit(t);}
        return;
    }
    ++total;
    for(int e=0;e<n;e++)if(t[pos(e,e)]==e){
        std::set<int> left,right,h;
        for(int a=0;a<n;a++){
            left.insert(t[pos(e,a)]);right.insert(t[pos(a,e)]);
            h.insert(t[pos(t[pos(e,a)],e)]);
        }
        if(h!=left && h!=right)continue;
        bool group=true;
        for(int a:h){
            bool inverse=false;
            for(int b:h)if(t[pos(a,b)]==e && t[pos(b,a)]==e)inverse=true;
            if(!inverse)group=false;
        }
        if(group){++corner;return;}
    }
    // The complementary law is precisely the identity-adjoined rectangular 2x2 band.
    if(n!=5)throw std::logic_error("unexpected order");
    std::set<std::set<int>> row,col;
    for(int a=1;a<n;a++){
        if(t[pos(a,a)]!=a)throw std::logic_error("idempotent");
        std::set<int> r,c;
        for(int b=1;b<n;b++){r.insert(t[pos(a,b)]);c.insert(t[pos(b,a)]);}
        row.insert(r);col.insert(c);
    }
    if(row.size()!=2 || col.size()!=2)throw std::logic_error("rectangle dimensions");
    for(int a=1;a<n;a++)for(int b=1;b<n;b++)for(int c=1;c<n;c++)
        if(t[pos(t[pos(a,b)],c)]!=t[pos(a,c)] || t[pos(a,b)]==0)
            throw std::logic_error("rectangular band identity");
    ++band;
}
int main(){
    std::cout<<"order\tlabelled\tgroup_corner\trectangular_band\n";
    for(n=1;n<=5;n++){
        Table t;t.fill(-1);
        for(int a=0;a<n;a++)t[pos(a,0)]=t[pos(0,a)]=a;
        total=corner=band=0;visit(t);
        std::cout<<n<<"\t"<<total<<"\t"<<corner<<"\t"<<band<<"\n";
    }
}
