#include <cstring>
// Count exact markers by read and feature. Canonical matching includes reverse complements.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <sstream>
#include <string>
#include <vector>
#include <map>
#include <unordered_map>
#include <zlib.h>
using namespace std;
using K=uint64_t;
struct Marker { int gene,j; bool reverse; int hits=0; bool unique=true; };
const K mask=(1ULL<<50)-1;
const int k=25;
unordered_map<K,Marker> probes;
map<string,int> names;
int id(const string&s){if(s=="-")return 0;auto it=names.emplace(s,int(names.size())+1);return it.first->second;}
int code[256];
const int bins=1<<25;
vector<unsigned char> filter0(bins,0);
int bin(K key){return int((key*11400714819323198485ull)>>(64-25));}
template<class F> void scan(const string&s,F visit,bool build=false){
    K a=0,b=0;int len=0;
    for(int i=0;i<int(s.size());++i){
        auto x=code[(unsigned char)s[i]];
        if(x<0){a=b=0;len=0;continue;}
        a=((a<<2)|x)&mask;b=(b>>2)|(K(3-x)<<48);
        if(++len<k)continue;
        K key=min(a,b);int index=bin(key);
        if(build)filter0[index]=1;
        if(filter0[index])visit(key,b<a,i-k+1);
    }
}
struct Sum {long long count=0,fwd=0,q20=0,five=0,twenty=0,distinct=0;array<int,128> starts{};};
int main(int argc,char**argv){
    if(argc!=4)throw runtime_error("count candidates.txt ref|reads input.gz");
    fill(code,code+256,-1);
    code['A']=0;code['C']=1;code['G']=2;code['T']=3;
    bool ref=string(argv[2])=="ref";
    ifstream in(argv[1]);string seq,g,j;
    while(in>>seq>>g>>j){
        if(seq.size()!=k)throw runtime_error("marker length");
        scan(seq,[&](K key,bool rev,int){
            auto a=probes.emplace(key,Marker{id(g),id(j),rev});
            if(!a.second)a.first->second.unique=false;
        },true);
    }
    if(!probes.size())throw runtime_error("no probes");
    gzFile fp=gzopen(argv[3],"rb");if(!fp)throw runtime_error("input");
    gzbuffer(fp,1<<20);char buf[8192];
    if(ref){
        string gene,s;
        auto consume=[&](){
            scan(s,[&](K key,bool rev,int){
                auto i=probes.find(key);if(i==probes.end())return;
                Marker&m=i->second;
                if(m.gene!=id(gene)||rev!=m.reverse)m.unique=false;
                m.hits++;
            });
        };
        while(gzgets(fp,buf,sizeof(buf))){
            if(buf[0]=='>'){
                if(!s.empty())consume();
                s.clear();gene="_unknown_";string token;istringstream x(buf);
                while(x>>token)if(token.rfind("gene_symbol:",0)==0){gene=token.substr(12);for(char&c:gene)c=toupper(c);break;}
            }else{s+=string(buf,strcspn(buf,"\r\n"));}
        }
        consume();
        if(!gzeof(fp)||gzclose(fp)!=Z_OK)throw runtime_error("reference truncated");
        in.clear();in.seekg(0);
        while(in>>seq>>g>>j)scan(seq,[&](K key,bool,int){
            const auto &m=probes.at(key);
            if(m.unique&&m.hits>0)cout<<seq<<' '<<g<<' '<<j<<'\n';
        });
        return 0;
    }
    long long n=0,amb=0,total=0;
    vector<Sum> sums(names.size()+1);
    vector<int> sites(names.size()+1),seenQ(names.size()+1);
    vector<pair<int,int>> hits;
    while(gzgets(fp,buf,sizeof(buf))){
        if(buf[0]!='@'||!gzgets(fp,buf,sizeof(buf)))throw runtime_error("fastq header");
        string s(buf,strcspn(buf,"\r\n"));
        if(!gzgets(fp,buf,sizeof(buf))||buf[0]!='+'||!gzgets(fp,buf,sizeof(buf))||strcspn(buf,"\r\n")!=s.size())throw runtime_error("fastq length");
        n++;total+=s.size();hits.clear();int gene=0;bool mixed=false,plus=false;
        scan(s,[&](K key,bool rev,int pos){
            auto i=probes.find(key);if(i==probes.end())return;auto &m=i->second;
            if(gene==0){gene=m.gene;plus=(rev==m.reverse);}
            if(m.gene!=gene||plus!=(rev==m.reverse))mixed=true;
            hits.emplace_back(m.gene,pos);
            if(m.j)hits.emplace_back(m.j,pos);
        });
        if(!gene)continue;
        if(mixed){amb++;continue;}
        for(auto [i,p]:hits){
            auto &a=sums[i];
            if(!(sites[i]++)){
                a.count++;a.fwd+=plus;
                int off=plus?p:int(s.size())-p-k;
                if(off>=0&&off<128&&!a.starts[off]++)a.distinct++;
            }
            if(sites[i]==5)a.five++;
            if(sites[i]==20)a.twenty++;
            if(!seenQ[i]&&*min_element(buf+p,buf+p+k)>=53){a.q20++;seenQ[i]=1;}
        }
        for(auto h:hits){sites[h.first]=0;seenQ[h.first]=0;}
    }
    if(!gzeof(fp)||gzclose(fp)!=Z_OK)throw runtime_error("truncated FASTQ");
    cout<<"feature\treads\tforward\tQ20\tfive_words\ttwenty_words\tstarts\n";
    for(auto &a:names){
        Sum&m=sums[a.second];
        cout<<a.first<<'\t'<<m.count<<'\t'<<m.fwd<<'\t'<<m.q20<<'\t'<<m.five<<'\t'<<m.twenty<<'\t'<<m.distinct<<'\n';
    }
    cerr<<"reads "<<n<<" bases "<<total<<" ambiguous "<<amb<<"\n";
}
