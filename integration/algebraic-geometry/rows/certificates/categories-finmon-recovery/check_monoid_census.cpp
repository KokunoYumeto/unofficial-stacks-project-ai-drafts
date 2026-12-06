// Independent literal/orbit checker: full identity-fixing permutations,
// without the producer's element-color canonicalization or DFS.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
void require(bool b,const char*msg){if(!b)throw std::runtime_error(msg);}
struct Orbit{std::string key,opkey;uint64_t automorphisms=0;};
Orbit orbit(const std::string&t,int n){
    Orbit r;std::vector<int> p(n),inverse(n);std::iota(p.begin(),p.end(),0);
    do{
        for(int i=0;i<n;++i)inverse[p[i]]=i;
        std::string v(n*n,'0'),w(n*n,'0');
        for(int i=0;i<n;++i)for(int j=0;j<n;++j){
            v[i*n+j]=char('0'+inverse[t[p[i]*n+p[j]]-'0']);
            w[j*n+i]=v[i*n+j];
        }
        if(v==t)++r.automorphisms;
        if(r.key.empty()||v<r.key)r.key=v;
        if(r.opkey.empty()||w<r.opkey)r.opkey=w;
    }while(std::next_permutation(p.begin()+1,p.end()));
    return r;
}
int main(int argc,char**argv){
    if(argc!=4){std::cerr<<"usage: check_monoid_census ORDER INPUT CHECKED_OUTPUT\n";return 2;}
    int n=std::stoi(argv[1]);require(n>=1&&n<=7,"order");
    std::ifstream in(argv[2]);require(bool(in),"input");std::string line;std::getline(in,line);
    require(line=="table\tlabelled_multiplicity","header");
    uint64_t factorial=1,assoc=0,labelled=0,selfop=0;for(int i=2;i<n;++i)factorial*=i;
    std::map<std::string,uint64_t> ordinary;std::set<std::string> unoriented;
    while(std::getline(in,line)){
        auto sep=line.find('\t');require(sep==size_t(n*n),"row size");
        std::string t=line.substr(0,sep);uint64_t multiplicity=std::stoull(line.substr(sep+1));
        for(char c:t)require(c>='0'&&c<'0'+n,"element range");
        for(int x=0;x<n;++x){
            require(t[x]=='0'+x&&t[x*n]=='0'+x,"identity");
            for(int y=0;y<n;++y)for(int z=0;z<n;++z){
                require(t[(t[x*n+y]-'0')*n+z]==t[x*n+t[y*n+z]-'0'],"associativity");++assoc;
            }
        }
        Orbit r=orbit(t,n);require(r.automorphisms>0&&factorial%r.automorphisms==0,"automorphisms");
        require(multiplicity==factorial/r.automorphisms,"orbit multiplicity");
        require(ordinary.emplace(r.key,multiplicity).second,"duplicate isomorphism class");
        unoriented.insert(std::min(r.key,r.opkey));selfop+=(r.key==r.opkey);labelled+=multiplicity;
    }
    require(in.eof(),"read error");
    const int expected[]={0,1,2,7,35,228,2237,31559};
    const int expected_unoriented[]={0,1,2,6,27,156,1373,17730};
    require(ordinary.size()==size_t(expected[n]),"published ordinary count mismatch");
    require(unoriented.size()==size_t(expected_unoriented[n]),"published opposition count mismatch");
    std::ofstream out(argv[3]);out<<"table\tlabelled_multiplicity\n";
    for(auto& [key,multiplicity]:ordinary)out<<key<<'\t'<<multiplicity<<'\n';
    require(bool(out),"write error");
    std::cout<<"{\"status\":\"PASS\",\"order\":"<<n<<",\"ordinary_classes\":"<<ordinary.size()
             <<",\"iso_anti_classes\":"<<unoriented.size()<<",\"self_opposite_classes\":"<<selfop
             <<",\"labelled_tables\":"<<labelled<<",\"associativity_equations\":"<<assoc<<"}\n";
}
