#include <bits/stdc++.h>
#include <zlib.h>
using namespace std;
struct Item {int id; string s; char orient;};
struct Count {long n=0,nq=0,longer=0,plus=0,minus=0;set<int> offsets;};
int main(){
 ifstream in("keys");string nm,s;vector<string> names;vector<Count> ct;
 unordered_map<uint64_t,Item> km;bool filter[65536]={};int dict[256];fill(dict,dict+256,-1);
 string abc="ACGT";for(int i=0;i<4;i++)dict[(int)abc[i]]=i;
 while(in>>nm>>s){
  int id=names.size();names.push_back(nm);ct.emplace_back();
  for(int j=0;j<2;j++){
   uint64_t k=0;
   for(int i=s.size()/2-16;i<(int)s.size()/2+16;i++){assert(dict[(int)s[i]]!=-1);k=k*4+dict[(int)s[i]];}
   assert(!km.count(k));km[k]={id,s,j?'-':'+'};filter[k&65535]=true;
   reverse(s.begin(),s.end());for(char& c:s)c=abc[3-dict[(int)c]];
  }
 }
 char buf[1024],seq[1024],q[1024];gzFile inq=gzdopen(0,"rb");gzbuffer(inq,1<<20);int n=0;
 while(gzgets(inq,buf,sizeof(buf))){
  if(buf[0]!='@'||!gzgets(inq,seq,sizeof(seq))||!gzgets(inq,buf,sizeof(buf))||buf[0]!='+'||!gzgets(inq,q,sizeof(q)))return 2;
  int L=strlen(seq)-1;if(L!=(int)strlen(q)-1)return 3;n++;
  uint64_t k=0;int len=0;
  for(int j=0;j<L;j++){
   int z=dict[(int)seq[j]];if(z<0){len=0; k=0;continue;}k=k*4+z;len++;
   if(len<32||!filter[k&65535])continue;auto p=km.find(k);if(p==km.end()) continue;
   auto& m=p->second;auto& c=ct[m.id];c.n++;
   if(*min_element(q+j-31,q+j+1)>=53)c.nq++;
   int pos=j-15; int mid=m.s.size()/2;
   if(pos>=24&&pos+24<=L&&!memcmp(seq+pos-24,m.s.data()+mid-24,48))c.longer++;
   if(m.orient=='+')c.plus++;else c.minus++;c.offsets.insert(m.orient=='+'?pos:L-pos);
  }
  if(n%5000000==0)cerr<<n<<"\n";
 }
 if(!gzeof(inq)||gzclose(inq)!=Z_OK)return 4;
 for(unsigned i=0;i<ct.size();i++){auto c=ct[i];cout<<names[i]<<"\t"<<n<<"\t"<<c.n<<"\t"<<c.nq<<"\t"<<c.longer<<"\t"<<c.plus<<"\t"<<c.minus<<"\t"<<c.offsets.size()<<"\n";}
}
