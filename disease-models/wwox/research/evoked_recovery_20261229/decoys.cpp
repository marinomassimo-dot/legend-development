// Build the panel and include all first-order transcript competitors.
#define PANEL_LIBRARY
#include "scan.cpp"
#include <unordered_set>
#include <sstream>
template<class F> void visit(const char* path,F fn) {
    gzFile g=gzopen(path,"rb");if(!g)throw runtime_error(path);
    string h,s,txt;
    while(!(txt=getlinegz(g)).empty()){
        if(txt[0]=='>'){
            if(!h.empty())fn(h,s);
            h=txt;s.clear();
        }else s+=txt;
    }
    if(!h.empty())fn(h,s);
    if(gzclose(g)!=Z_OK || h.empty())throw runtime_error("reference error");
}
int main(int argc,char** argv){
    if(argc!=4)return 1;
    unordered_set<string> genes;
    string name;
    ifstream in(argv[1]);
    while(in>>name)genes.insert(name);
    if(!genes.size())return 2;
    unordered_set<K> words;
    unordered_set<string> panel;
    for(int i=2;i<4;i++)visit(argv[i],[&](const string& h,const string& s){
        auto a=h.find(" gene_symbol:");
        if(a==string::npos || !genes.count(h.substr(a+13,h.find(' ',a+13)-(a+13))))return;
        scan(s,[&](K k,K,size_t){words.insert(k);quick[bucket(k)]=1;});
        panel.insert(h);
    });
    long kept=0,total=0,nbase=0;
    for(int i=2;i<4;i++)visit(argv[i],[&](const string& h,const string& s){
        bool use=panel.count(h);
        total++;
        if(!use)scan(s,[&](K k,K,size_t){if(!use&&quick[bucket(k)]&&words.count(k))use=true;});
        if(!use)return;
        kept++;nbase+=s.size();
        cout<<h<<"\n";
        for(size_t j=0;j<s.size();j+=70)cout<<s.substr(j,70)<<"\n";
    });
    cerr<<total<<" total, "<<panel.size()<<" primary, "<<kept<<" kept, "<<nbase<<" bases\n";
    return (kept<1);
}
