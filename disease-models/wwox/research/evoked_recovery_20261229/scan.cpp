// Targeted, strand-independent, exact 31 nt matches. Compile with g++ -O3 -std=c++17 scan.cpp -lz -o scan.
#include <fstream>
#include <map>
#include <iostream>
#include <unordered_map>
#include <vector>
#include <string>
#include <zlib.h>
#include <cstdint>
#include <stdexcept>
#include <algorithm>
using namespace std;
using K=uint64_t;
struct Item { string name, gene; long total=0, high=0, plus=0; };
struct Marker { int id; K fwd; bool seen=false; };
vector<Item> sites;
unordered_map<K,Marker> db;
vector<char> quick(1<<22);
int code(char x) {
    switch (x) {case 'A':case 'a':return 0; case 'C':case 'c':return 1; case 'G':case 'g':return 2; case 'T':case 't':return 3; default:return -1;}
}
template<class F> void scan(const string& seq,F fn) {
    K f=0,r=0;int len=0;
    for (size_t j=0;j<seq.size();j++) {
        int b=code(seq[j]);
        if (b<0) {len=0; r=f=0; continue;}
        f=((f<<2)|b)&((1ULL<<62)-1);
        r=(r>>2)|(K(3-b)<<60);
        if (++len>=31) fn(min(f,r),f,j-30);
    }
}
unsigned bucket(K k){return (k^(k>>22)^(k>>44))&((1<<22)-1);}
void load(const char *p){
    ifstream in(p); string name,s;
    while(in>>name>>s){
        if (s.size()!=31) throw runtime_error("tag length");
        if(sites.empty()||sites.back().name!=name)sites.push_back({name,name.substr(0,name.find(':'))});
        int i=int(sites.size())-1;
        scan(s,[&](K k,K f,size_t){
            auto pair=db.emplace(k,Marker{i,f});
            if(!pair.second && (pair.first->second.id!=i || pair.first->second.fwd!=f))pair.first->second.id=-1;
            quick[bucket(k)]=1;
        });
    }
    if(!db.size())throw runtime_error("empty markers");
}
void subtract(const char* path,bool genomic){
    gzFile g=gzopen(path,"rb");if(!g)throw runtime_error(path);
    string gene,tail; char buf[16384]; long lines=0;
    while(gzgets(g,buf,sizeof buf)){
        string t(buf);if(t.empty() || t.back()!='\n')throw runtime_error("reference line");
        t.pop_back();lines++;
        if(t[0]=='>'){
            tail.clear(); auto a=t.find(" gene_symbol:");
            gene=(a==string::npos)?"":t.substr(a+13,t.find(' ',a+13)-(a+13));
            continue;
        }
        tail+=t;
        scan(tail,[&](K k,K,size_t){
            if(!quick[bucket(k)])return;
            auto p=db.find(k);
            if(p==db.end()||p->second.id<0)return;
            if(genomic||sites.at(p->second.id).gene!=gene)p->second.id=-1;
            else p->second.seen=true;
        });
        if(tail.size()>30)tail.erase(0,tail.size()-30);
    }
    if(gzclose(g)!=Z_OK||!lines)throw runtime_error("reference integrity");
}
string getlinegz(gzFile g){
    char b[4096]; if(!gzgets(g,b,sizeof b))return "";
    string s(b);if(s.back()!='\n')throw runtime_error("long or incomplete record");
    s.pop_back();return s;
}
void count_reads(const char* path){
    gzFile g=gzopen(path,"rb");if(!g)throw runtime_error(path);
    gzbuffer(g,1<<20);
    long reads=0,bases=0,conflict=0;
    map<string,pair<long,long>> perGene;
    while(true){
        string name=getlinegz(g); if(name.empty())break;
        string s=getlinegz(g),sep=getlinegz(g),q=getlinegz(g);
        if(name[0]!='@'||sep[0]!='+'||!s.size()||s.size()!=q.size())throw runtime_error("invalid record");
        reads++; bases+=s.size();
        map<int,int> hits;
        scan(s,[&](K k,K f,size_t j){
            if(!quick[bucket(k)])return;
            auto p=db.find(k); if(p==db.end() || p->second.id<0)return;
            bool high=all_of(q.begin()+j,q.begin()+j+31,[](char x){return x>=53;});
            hits[p->second.id]|=(high?2:0)|(p->second.fwd==f?1:4);
        });
        if(hits.empty())continue;
        string gene=sites.at(hits.begin()->first).gene;
        bool mixed=false,high=false;
        for(auto h:hits){mixed|=sites.at(h.first).gene!=gene;high|=bool(h.second&2);}
        if(mixed){conflict++;continue;}
        perGene[gene].first++;
        perGene[gene].second+=high;
        for(auto h:hits){
            auto &a=sites.at(h.first);a.total++;a.high+=bool(h.second&2);a.plus+=bool(h.second&1);
        }
    }
    if(!reads||gzclose(g)!=Z_OK)throw runtime_error("read integrity");
    cout<<"TOTAL\t"<<reads<<"\t"<<bases<<"\t"<<conflict<<"\n";
    for(auto g:perGene)cout<<g.first<<"\t"<<g.second.first<<"\t"<<g.second.second<<"\tNA\n";
    for(auto &a:sites)cout<<a.name<<"\t"<<a.total<<"\t"<<a.high<<"\t"<<a.plus<<"\n";
}
#ifndef PANEL_LIBRARY
int main(int argc,char **argv){
    if((argc==6 && string(argv[1])=="filter") || (argc==4 && string(argv[1])=="transcripts")){
        load(argv[2]);subtract(argv[3],false);
        if(argc==6){subtract(argv[4],false);subtract(argv[5],true);}
        ifstream in(argv[2]);string name,s;
        while(in>>name>>s)scan(s,[&](K k,K,size_t){
            auto a=db.at(k); if(a.id>=0 && a.seen)cout<<name<<"\t"<<s<<"\n";
        });
    }else if(argc==4 && string(argv[1])=="scan"){
        load(argv[2]);count_reads(argv[3]);
    }else return 2;
}
#endif
