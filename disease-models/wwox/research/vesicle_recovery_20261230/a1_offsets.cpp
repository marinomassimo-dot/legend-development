// Emit only counts across overlapping positions on an already approved public set.
#define PANEL_LIBRARY
#include "../evoked_recovery_20261229/scan.cpp"
int main(int argc,char** argv){
    if(argc!=4 || string(argv[1])!="scan")return 2;
    load(argv[2]);
    gzFile g=gzopen(argv[3],"rb");if(!g)return 3;
    gzbuffer(g,1<<20);
    long reads=0,bases=0;
    map<pair<K,K>,long> summary;
    while(true){
        string name=getlinegz(g); if(name.empty())break;
        string s=getlinegz(g),sep=getlinegz(g),q=getlinegz(g);
        if(name[0]!='@'||sep[0]!='+'||s.size()!=86||s.size()!=q.size())throw runtime_error("invalid record");
        reads++;bases+=s.size();
        K all=0,high=0;
        scan(s,[&](K k,K,size_t j){
            if(!quick[bucket(k)])return;
            auto p=db.find(k); if(p==db.end()||p->second.id<0)return;
            K flag=1ULL<<stoi(sites.at(p->second.id).name);
            all|=flag;
            if(all_of(q.begin()+j,q.begin()+j+31,[](char x){return x>=53;}))high|=flag;
        });
        if(all)summary[{all,high}]++;
    }
    if(!reads||gzclose(g)!=Z_OK)throw runtime_error("read integrity");
    cout<<"TOTAL\t"<<reads<<"\t"<<bases<<'\n';
    for(auto item:summary)cout<<item.first.first<<"\t"<<item.first.second<<"\t"<<item.second<<'\n';
}
