// Transcript assignment sensitivity. Retain aggregate counts only.
// Build with c++ -O3 -std=c++17 expression_check.cpp -lz -o expression_check
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstring>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <zlib.h>

using namespace std;
using K = uint64_t;
const vector<string> genes = {
    "NPY","NPY1R","NPY2R","NPY5R","POU3F4","TAF9B","ZNF597","GAD1","GAD2",
    "SLC32A1","SST","PVALB","KCNC1","KCNC2","WWOX","SARM1","NMNAT2","CD38",
    "SLC25A51","SLC25A52","SLC25A53","NAMPT","NMRK1","NADK2","NADK","SIRT3",
    "MPC1","MPC2","SLC16A7","CKB","SLC6A8","CKMT1A","CKMT1B",
    "SYN1","SYT1","SNAP25","MAP2","SLC7A11","SLC1A1","GSS","NPTX2","ACHE",
    "SLC17A7","FOXG1","DLX1","DLX2","LHX6","PROX1","RELN","MKI67","CHGA"
};
constexpr int bits=25;
constexpr K mask=(K(1)<<62)-1;
array<unsigned char,1<<bits> maybe{};
int convert_base[256];
unordered_map<K,int> catalog;
K key(K a) { return (a*11400714819323198485ull)>>(64-bits); }

struct Stream {
    gzFile input;
    explicit Stream(const char* path) {
        input=gzopen(path,"rb");
        if(!input) throw runtime_error("missing input");
        gzbuffer(input,1<<20);
    }
    bool line(char* dst,int size) {
        if(!gzgets(input,dst,size)) {
            if(!gzeof(input)) throw runtime_error("decompression failed");
            return false;
        }
        int n=strlen(dst);
        if(n==size-1 && dst[n-1]!='\n') throw runtime_error("line too long");
        while(n && (dst[n-1]=='\n'||dst[n-1]=='\r')) dst[--n]=0;
        return true;
    }
    ~Stream(){gzclose(input);}
};

template<class Callback>
void words(const char* seq,const char* q,Callback callback) {
    K f=0,r=0;
    int length=0;
    for(int i=0;seq[i];++i) {
        int base=convert_base[static_cast<unsigned char>(seq[i])];
        if(base<0 || (q && q[i]<53)) { length=0; f=r=0; continue; }
        f=((f<<2)|K(base))&mask;
        r=(r>>2)|(K(3-base)<<60);
        if(++length>=31) callback(min(f,r),i);
    }
}

void index_file(const char* name,bool collect) {
    Stream input(name);
    string bases;
    int gene=-1;
    auto digest = [&]() {
        if(!collect || gene>=0) words(bases.c_str(),nullptr,[&](K word,int) {
            if(collect) {
                catalog[word]=gene;
                maybe[key(word)]=1;
            } else if(maybe[key(word)]) {
                auto p=catalog.find(word);
                if(p!=catalog.end() && p->second!=gene) p->second=-1;
            }
        });
        bases.clear();
    };
    char line[65536];
    while(input.line(line,sizeof line)) {
        if(line[0]!='>') { bases+=line; continue; }
        digest();
        gene=-1;
        string header(line);
        auto at=header.find(" gene_symbol:");
        if(at!=string::npos) {
            auto begin=at+13;
            auto sym=header.substr(begin,header.find(' ',begin)-begin);
            auto it=find(genes.begin(),genes.end(),sym);
            if(it!=genes.end()) gene=int(it-genes.begin());
        }
    }
    digest();
}

struct Counts {
    long any=0,strict=0,repeat=0;
    unordered_map<K,long> start;
    unordered_set<K> covered;
};

int main(int argc,char** argv) try {
    if(argc!=4) throw runtime_error("expected release-99 cDNA, ncRNA and one verified FASTQ");
    fill_n(convert_base,256,-1);
    for(int i=0;i<4;i++) convert_base[int("ACGT"[i])]=i;
    for(bool collect : {true,false}) for(int i=1;i<=2;++i) index_file(argv[i],collect);
    vector<long> count(genes.size());
    maybe.fill(0);
    for(auto const& p:catalog) if(p.second>=0) { count[p.second]++;maybe[key(p.first)]=1; }
    if(count[0]<100 || count[15]<100) throw runtime_error("check reference labels");
    Stream reads(argv[3]);
    vector<Counts> total(genes.size());
    char header[1024],seq[1024],qual[1024],plus[1024];
    long n=0,ambiguous=0;
    while(reads.line(header,sizeof header)) {
        if(!reads.line(seq,sizeof seq)||!reads.line(plus,sizeof plus)||!reads.line(qual,sizeof qual)
            ||header[0]!='@'||plus[0]!='+'||strlen(seq)!=86||strlen(qual)!=86)
            throw runtime_error("unexpected record");
        ++n;
        int gene=-1,last=-1,run=0,longest=0,num=0;
        K first=0,seen[86];
        words(seq,qual,[&](K word,int pos) {
            if(!maybe[key(word)]) return;
            auto p=catalog.find(word);
            if(p==catalog.end() || p->second<0) return;
            if(gene==-1) { gene=p->second;first=word; }
            if(gene!=p->second) { gene=-2;return; }
            seen[num++]=word;
            run=pos==last+1?run+1:1;
            longest=max(longest,run);
            last=pos;
        });
        if(gene==-2) ++ambiguous;
        if(gene<0) continue;
        auto& y=total[gene];
        ++y.any;
        if(longest>=21) {
            ++y.strict;
            y.repeat=max(y.repeat,++y.start[first]);
            for(int j=0;j<num;++j)y.covered.insert(seen[j]);
        }
    }
    cout<<"gene\treads\tpanel_ambiguous\tunique_windows\tany31\tspan51\tdistinct_first\tmost_frequent_first\tcovered_windows\n";
    for(size_t i=0;i<genes.size();i++) {
        auto& y=total[i];
        cout<<genes[i]<<'\t'<<n<<'\t'<<ambiguous<<'\t'<<count[i]<<'\t'<<y.any<<'\t'<<y.strict<<'\t'
            <<y.start.size()<<'\t'<<y.repeat<<'\t'<<y.covered.size()<<'\n';
    }
    return 0;
} catch(const exception& e) { cerr<<e.what()<<'\n';return 1; }
