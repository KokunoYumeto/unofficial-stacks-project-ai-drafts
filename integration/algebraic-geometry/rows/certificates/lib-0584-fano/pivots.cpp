// Leftmost independent vectors in a lexicographically ordered integer list.
#include <algorithm>
#include <cstdint>
#include <vector>
template<unsigned P>
static int independent(const int8_t *input,int rows,int cols,int *indices){
    std::vector<std::vector<uint8_t>> basis(cols);
    std::vector<uint8_t> v(cols);
    int count=0;
    for(int row=0;row<rows;++row){
        for(int j=0;j<cols;++j)v[j]=(input[row*cols+j]+P)%P;
        for(int j=0;j<cols;++j){
            const int a=v[j];
            if(!a)continue;
            if(basis[j].empty()){
                int inv=1;while(a*inv%P!=1)++inv;
                basis[j].resize(P*cols);
                for(unsigned u=1;u<P;u++)
                    for(int l=j;l<cols;++l)
                        basis[j][u*cols+l]=(P-u)*inv*v[l]%P;
                indices[count++]=row;
                break;
            }
            const uint8_t *mul=basis[j].data()+a*cols;
            for(int l=j;l<cols;++l){
                unsigned sum=v[l]+mul[l];
                v[l]=sum>=P?sum-P:sum;
            }
        }
    }
    return count;
}
extern "C" int pivots(int p,const int8_t *data,int rows,int cols,int *idx){
    switch(p){case 2:return independent<2>(data,rows,cols,idx);
    case 3:return independent<3>(data,rows,cols,idx);case 5:return independent<5>(data,rows,cols,idx);
    case 7:return independent<7>(data,rows,cols,idx);case 11:return independent<11>(data,rows,cols,idx);}
    return -1;
}
