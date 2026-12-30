// Select reads from either strand against the union of carrier and competitor words.
#define PANEL_LIBRARY
#include "scan.cpp"
#include <unordered_set>
int main(int argc,char **argv){
    if(argc!=4)return 2;
    ifstream in(argv[1]);
    unordered_set<K> words;string t;
    while(getline(in,t))scan(t,[&](K k,K,size_t){words.insert(k);quick[bucket(k)]=1;});
    if(!words.size())throw runtime_error("reference");
    gzFile input=gzopen(argv[2],"rb");if(!input)throw runtime_error("input");
    gzbuffer(input,1<<20);
    ofstream out(argv[3]);
    long total=0,kept=0;
    while(true){
        string h=getlinegz(input);
        if(h.empty())break;
        string s=getlinegz(input),a=getlinegz(input),q=getlinegz(input);
        if(h[0]!='@'||a[0]!='+'||q.size()!=86||s.size()!=86)throw runtime_error("record");
        bool hit=false;
        scan(s,[&](K k,K,size_t){if(!hit&&quick[bucket(k)]&&words.count(k))hit=true;});
        if(hit){out<<h<<'\n'<<s<<'\n'<<a<<'\n'<<q<<'\n';kept++;}
        total++;
    }
    out.close();
    if(!out||gzclose(input)!=Z_OK||!kept)throw runtime_error("read or write failed");
    cout<<total<<" "<<kept<<" "<<words.size()<<endl;
}
