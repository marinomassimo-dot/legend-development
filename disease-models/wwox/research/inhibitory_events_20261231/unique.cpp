// Exon windows need exactly one primary genome occurrence. Flanks must also
// be absent from annotated cDNA and noncoding transcripts.
#define main archived_scanner
#include "../evoked_recovery_20261229/terminal_mask.cpp"
#undef main
int main(int argc,char **argv){
    if(argc!=5)return 2;
    load(argv[1]);
    subtract(argv[2],false);
    subtract(argv[3],false);
    unique_primary(argv[4]);
    ifstream in(argv[1]);string name,s;
    while(in>>name>>s)scan(s,[&](K k,K,size_t){
        auto a=db.at(k);
        if(a.id>=0 && genomic[k]==1 && a.seen==(name.find(":intron")==string::npos))
            cout<<name<<"\t"<<s<<"\n";
    });
}
