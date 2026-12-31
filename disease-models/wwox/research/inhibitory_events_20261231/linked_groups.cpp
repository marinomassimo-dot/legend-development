// Count exactly linked 41-base words on either strand. Preselect using the central 31 bases.
#define main archived_scanner
#include "../evoked_recovery_20261229/terminal_mask.cpp"
#undef main
string rc(string s) {
    string r;
    for (auto it=s.rbegin();it!=s.rend();it++)r+="TGCA"[code(*it)];
    return r;
}
int main(int argc,char **argv){
    if(argc==6&&string(argv[1])=="mask"){
        load(argv[2]);
        subtract(argv[3],false);subtract(argv[4],false);unique_primary(argv[5]);
        ifstream in(argv[2]); string name,s;
        while(in>>name>>s)scan(s,[&](K k,K,size_t){
            auto a=db.at(k);
            bool splice=name.find(":splice")!=string::npos;
            bool intron=name.find(":intron")!=string::npos;
            if(a.id>=0 && genomic[k]==int(!splice) && a.seen==(!intron))
                cout<<name<<"\t"<<s<<"\n";
        });
        return 0;
    }
    if(argc!=4||string(argv[1])!="scan")return 2;
    ifstream in(argv[2]); string name,s;
    vector<pair<string,string>> expected;
    while(in>>name>>s){
        if(s.size()!=41)throw runtime_error("marker length");
        scan(s.substr(5,31),[&](K k,K f,size_t){
            if(!db.emplace(k,Marker{(int)sites.size(),f}).second)throw runtime_error("duplicated word");
            quick[bucket(k)]=1;
            sites.push_back({name,"GABBR1"});
            expected.emplace_back(s,rc(s));
        });
    }
    if(sites.empty())return 2;
    gzFile g=gzopen(argv[3],"rb");if(!g)throw runtime_error("input");
    gzbuffer(g,1<<20);long reads=0,bases=0;
    map<string,long> combos;
    while(true){
        string id=getlinegz(g);if(id.empty())break;
        string r=getlinegz(g),sep=getlinegz(g),q=getlinegz(g);
        if(id[0]!='@'||sep[0]!='+'||r.size()!=86||r.size()!=q.size())throw runtime_error("input length");
        reads++;bases+=r.size();
        map<int,int> hits;
        map<int,int> offsets;
        scan(r,[&](K k,K f,size_t j){
            if(j<5||j+36>r.size()||!quick[bucket(k)])return;
            auto p=db.find(k);if(p==db.end())return;
            int i=p->second.id;bool fw=(p->second.fwd==f);
            if(r.compare(j-5,41,fw?expected[i].first:expected[i].second))return;
            bool high=all_of(q.begin()+j-5,q.begin()+j+36,[](char x){return x>=53;});
            if(!offsets.emplace(i,fw?int(j)-5:50-int(j)).second)throw runtime_error("ambiguous start");
            hits[i]|=(high?2:0)|(fw?1:4);
        });
        if(!hits.empty()){
            string labels;
            for(auto h:hits){
                if(!labels.empty())labels+=",";
                labels+=sites.at(h.first).name.substr(7)+":"+to_string(offsets.at(h.first))+":"+to_string(h.second);
            }
            combos[labels]++;
        }
        for(auto h:hits){
            auto &a=sites.at(h.first);a.total++;a.high+=bool(h.second&2);a.plus+=bool(h.second&1);
        }
    }
    if(!reads||gzclose(g)!=Z_OK)throw runtime_error("stream");
    cout<<"TOTAL\t"<<reads<<"\t"<<bases<<"\t0\n";
    for(auto &v:combos)cout<<"GROUP\t"<<v.first<<"\t"<<v.second<<"\n";
    for(auto &a:sites)cout<<a.name<<"\t"<<a.total<<"\t"<<a.high<<"\t"<<a.plus<<"\n";
}
