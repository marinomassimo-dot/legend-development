// Pre-filter exact markers against competing genes and all primary chromosomes.
// Terms can overlap, so assign each marker to one token and then count reads per logical panel.
#define PANEL_LIBRARY
#include "scan.cpp"
#include <set>
unordered_map<K,set<int>> owners;
map<K,string> words;
unordered_map<K,int> genomic;
void unique_primary(const char* path) {
    gzFile g=gzopen(path,"rb");if(!g)throw runtime_error(path);
    string tail; char buf[16384]; long lines=0;
    while(gzgets(g,buf,sizeof buf)){
        string t(buf);if(t.empty() || t.back()!='\n')throw runtime_error("reference line");
        t.pop_back();lines++;
        if(t[0]=='>'){tail.clear();continue;}
        tail+=t;
        scan(tail,[&](K k,K,size_t){
            if(quick[bucket(k)]&&db.find(k)!=db.end())genomic[k]++;
        });
        if(tail.size()>30)tail.erase(0,tail.size()-30);
    }
    if(gzclose(g)!=Z_OK||!lines)throw runtime_error("genome");
}
void multi(const char* path){
    ifstream in(path);
    map<string,int> code;
    string name,s;
    while(in>>name>>s){
        if(s.size()!=31)throw runtime_error("tag length");
        if(!code.count(name)){code[name]=sites.size();sites.push_back({name,"SLC4A8"});}
        int i=code[name];
        scan(s,[&](K k,K f,size_t){
            auto pair=db.emplace(k,Marker{i,f});
            if(!pair.second && pair.first->second.fwd!=f) pair.first->second.id=-1;
            quick[bucket(k)]=1;words[k]=s;owners[k].insert(i);
        });
    }
    if(!db.size())throw runtime_error("no terms");
}
void term_counts(const char* path){
    gzFile g=gzopen(path,"rb");if(!g)throw runtime_error(path);
    gzbuffer(g,1<<20);
    long reads=0,bases=0,both=0;
    while(true){
        string name=getlinegz(g);if(name.empty())break;
        string s=getlinegz(g),sep=getlinegz(g),q=getlinegz(g);
        if(name[0]!='@'||sep[0]!='+'||!s.size()||s.size()!=q.size())throw runtime_error("invalid record");
        reads++;bases+=s.size();
        map<int,int> hits;
        scan(s,[&](K k,K f,size_t j){
            if(!quick[bucket(k)])return;
            auto p=db.find(k); if(p==db.end()||p->second.id<0)return;
            bool high=all_of(q.begin()+j,q.begin()+j+31,[](char x){return x>=53;});
            for(int i:owners.at(k))hits[i]|=(high?2:0)|(p->second.fwd==f?1:4);
        });
        bool l=false,h=false;
        for(auto a:hits){
            auto &t=sites.at(a.first);
            l|=t.name.find(":long")!=string::npos;
            h|=t.name.find(":short")!=string::npos;
        }
        if(l&&h){both++;continue;}
        for(auto a:hits){
            auto &t=sites.at(a.first);
            t.total++;t.high+=bool(a.second&2);t.plus+=bool(a.second&1);
        }
    }
    if(!reads||gzclose(g)!=Z_OK)throw runtime_error("input");
    cout<<"TOTAL\t"<<reads<<"\t"<<bases<<"\t"<<both<<"\n";
    for(auto &t:sites)cout<<t.name<<"\t"<<t.total<<"\t"<<t.high<<"\t"<<t.plus<<"\n";
}
int main(int argc,char **argv){
    if(argc==6&&string(argv[1])=="mask"){
        multi(argv[2]);subtract(argv[3],false);subtract(argv[4],false);unique_primary(argv[5]);
        for(auto &kw:words){
            K k=kw.first;
            if(db.at(k).id<0)continue;
            for(int i:owners.at(k)){
                auto &name=sites.at(i).name;
                bool spliced=(name=="SLC4A8:long_boundary"||name.find(":long_junction")!=string::npos);
                if(spliced ? genomic[k]!=0 : genomic[k]>1)continue;
                cout<<name<<"\t"<<kw.second<<"\n";
            }
        }
    }else if(argc==4&&string(argv[1])=="scan"){
        multi(argv[2]);term_counts(argv[3]);
    }else return 2;
}
