// Keep only reads containing an exact 27-mer in either orientation of a panel
// transcript. Temporary candidates only. This is not a transcript quantifier.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <string>
#include <iostream>
#include <unordered_set>
#include <zlib.h>
#include <cstring>
using namespace std;
constexpr int K=27;
constexpr uint64_t MASK=(1ULL<<(2*K))-1;
static int lut[256];
static unsigned char bloom[1<<23];
static unordered_set<uint64_t> motifs;
bool scan(const char* p,bool build){
 uint64_t fw=0,rc=0;int n=0;
 for(;*p && *p!='\n';p++){
  int x=lut[(unsigned char)*p];
  if(x>=4){fw=rc=n=0;continue;}
  fw=((fw<<2)|x)&MASK;
  if(build)rc=(rc>>2)|((uint64_t)(3-x)<<(2*(K-1)));
  if(++n<K)continue;
  unsigned z=(fw*11400714819323198485ULL)>>(64-23);
  if(build){
    bloom[z]=1;bloom[(rc*11400714819323198485ULL)>>(64-23)]=1;
    motifs.insert(fw);motifs.insert(rc);
  }else if(bloom[z] && motifs.count(fw))return true;
 }return false;
}
int main(int argc,char**argv){
 if(argc!=3)return 1;
 fill(lut,lut+256,4);lut['A']=0;lut['C']=1;lut['G']=2;lut['T']=3;
 string x,s;ifstream f(argv[1]);while(getline(f,x)){
  if(x[0]=='>'){scan(s.c_str(),true);s.clear();}else{s+=x;}
 }scan(s.c_str(),true);
 if(motifs.size()<100)return 2;
 gzFile in=gzdopen(0,"rb"),out=gzopen(argv[2],"wb1");
 if(!in||!out)return 3;
 gzbuffer(in,1024*1024);gzbuffer(out,1024*1024);
 char a[4096],b[4096],c[4096],d[4096];long total=0,matches=0;
 while(gzgets(in,a,4096)){
  if(*a!='@'||!gzgets(in,b,4096)||!gzgets(in,c,4096)||*c!='+'||!gzgets(in,d,4096)||strlen(b)!=strlen(d)||strlen(b)!=87)return 4;
  ++total;
  if(scan(b,false)){
   ++matches;
   if(gzputs(out,b)<=0||gzputs(out,d)<=0)return 5;
  }
 }
 if(!gzeof(in)||gzclose(in)!=Z_OK||gzclose(out)!=Z_OK)return 6;
 cout<<total<<" "<<matches<<endl;
}
