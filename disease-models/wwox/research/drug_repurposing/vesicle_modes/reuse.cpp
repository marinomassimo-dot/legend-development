// Shared release histories. No action-potential-to-fusion model. Unobserved timing choices are stress scenarios.
#include <iostream>
#include <vector>
#include <cmath>
#include <algorithm>
#include <random>
#include <iomanip>
#include <cassert>
#include <string>
using namespace std;
struct State {double till=0; bool on=false; unsigned draw=0;};
using U=uint64_t;
U mix(U x){
    x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
    x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);
}
struct Clock {
    vector<int> d[2];
    double next(State &s, U seed, int change) const{
        const auto &a=d[int(s.on)];
        const double t=a[mix(seed+s.draw++)%a.size()];
        if(s.on||!change)return t;
        if(change==1)return t*.6;
        return min(t,30.)+.6*max(0.,t-30.);
    }
};
struct Cargo {
    double val[4]={};
    void step(double dt,bool on){
        // E / I optical, E / I fast-E stress. Common first-order OFF loss set separately.
        const double tau[4]={26.5,36.3,7,25};
        if(on){for(int k=0;k<4;k++)val[k]=1-(1-val[k])*exp(-dt/tau[k]);}
        else {double q=exp(-dt/60.);for(double &v:val)v*=q;}
    }
};
struct Sum{
    double x=0,x2=0;
    void add(double y){x+=y;x2+=y*y;}
    double mean(int n)const{return x/n;}
    double se(int n)const{return sqrt(max(0.,(x2-x*x/n)/(n-1)/n));}
};
struct Unit{
    State state[3];
    double access=-1;
    unsigned uses=0;
};
#ifdef EXTRA_TRAINS
constexpr int trains=16;
#else
constexpr int trains=4;
#endif
#ifdef SHARED_INTERVAL
constexpr int seconds=20;
#else
constexpr int shots=60;
#endif
void scenario(const string& label,const Clock &c,int N,int pool,double rate,int gap,int policy,double delay,int ntrial, U master) {
#ifdef SHARED_INTERVAL
    int shots=round(rate*seconds);
    assert(shots>=2&&shots%2==0);
    int early=shots/2;
#else
    int early=10;
#endif
    // policies 0 and 1 reset to OFF or ON at re-entry. 2 and 3 resume the mode from the previous fusion,
    // initialized OFF or ON. During retrieval the clock is frozen. A full initial reserve is common to all arms.
    Sum fuse[3],newuse[3],base[3][4],impact[3][4][3][2];
    for(int sample=0;sample<ntrial;sample++){
        U seed=mix(master+sample);vector<Unit> slot(pool);
        double output[3][4][3][3]={};int fresh[3]={},fused[3]={};
        for(int b=0;b<trains;b++)for(int j=0;j<shots;j++){
            int ix=b*shots+j;
            double now=double(ix)/rate+gap*b;
            int k=mix(seed+ix)%pool;
#ifdef OLDEST
            k=ix%pool;
#endif
            int start=k;
            while(slot[k].access>now+1e-8){
                k=(k+1)%pool;if(k==start)break;
            }
            if(slot[k].access>now+1e-8)continue;
            Unit &u=slot[k];
            int stage=b==0?0:(b!=trains-1?-1:j<early?1:2);
            if(stage>=0){fused[stage]++;fresh[stage]+=!u.uses;}
            if(u.uses==0){
                if(stage>=0)for(int a=0;a<3;a++)for(int p=0;p<4;p++)for(int l=0;l<3;l++)output[stage][p][l][a]++;
            }else{
                for(int a=0;a<3;a++){
                    auto &s=u.state[a];U stream=mix(seed^(U(k+1)<<40));
                    if(policy<2||u.uses==1){
                        s.on=policy%2;s.draw=0;
                        if(policy<2)stream=mix(stream+u.uses);
                        s.till=c.next(s,stream,a);
                    }
                    Cargo x;double age=max(0.,now-u.access);
                    while(age>1e-10){
                        if(s.till<1e-10){s.on=!s.on;s.till=c.next(s,stream,a);}
                        double t=min(s.till,age);
                        if(stage>=0)x.step(t,s.on);
                        s.till-=t;age-=t;
                    }
                    if(stage>=0)for(int p=0;p<4;p++){
                        double q=x.val[p];assert(q>=0&&q<=1);
                        output[stage][p][0][a]+=q;
                        output[stage][p][1][a]+=q>=.10;
                        output[stage][p][2][a]+=q>=.50;
                    }
                }
            }
            u.uses++;u.access=now+delay;
        }
        for(int h=0;h<3;h++){
            int tries=h==0?shots:(h==1?early:shots-early);
            fuse[h].add(double(fused[h])/tries);newuse[h].add(double(fresh[h])/tries);
            for(int p=0;p<4;p++){
                base[h][p].add(output[h][p][0][0]/tries);
                for(int a=1;a<3;a++)for(int l=0;l<3;l++)
                    impact[h][p][l][a-1].add((output[h][p][l][a]-output[h][p][l][0])/tries);
            }
        }
    }
    for(int h=0;h<3;h++)for(int p=0;p<4;p++)for(int a=0;a<2;a++){
        cout<<label<<'\t'<<N<<'\t'<<pool<<'\t'<<rate<<'\t'<<gap<<'\t'<<policy<<'\t'<<delay<<'\t'<<ntrial<<'\t'<<h<<'\t'<<p<<'\t'<<a<<'\t'<<fuse[h].mean(ntrial)<<'\t'<<newuse[h].mean(ntrial)<<'\t'<<base[h][p].mean(ntrial);
        for(int l=0;l<3;l++)cout<<'\t'<<impact[h][p][l][a].mean(ntrial)<<'\t'<<impact[h][p][l][a].se(ntrial);
        cout<<'\n';
    }
}
int main(int argc,char**argv){
    assert(argc==3);int i=atoi(argv[1]);int repeats=atoi(argv[2]);assert(repeats>=2);
    string name;Clock c;int b,t;while(cin>>name>>b>>t){assert(t>0);c.d[b].push_back(t);}
    assert(!c.d[0].empty()&&!c.d[1].empty());
    cout<<setprecision(10)<<"series\tindex\tpool\trequests_s\tgap\tpolicy\tdelay\tn\tstage\tclock\tchange\tfusions\tfresh\tbaseline\tgain\tSE\tpass10\tSE10\tpass50\tSE50\n";
#ifdef SHARED_INTERVAL
    for(int pool:{8,24,64})for(double rate:{0.1,0.3,1.,3.,10.})for(int gap:{2,10,30,120})for(int policy:{0,1,2,3})for(double delay:{1.}){
#else
    for(int pool:{8,24,64})for(int rate:{1,3,10})for(int gap:{2,10,30,120})for(int policy:{0,1,2,3})for(double delay:{.3,1.,1.8}){
#endif
        scenario(name,c,i,pool,rate,gap,policy,delay,repeats,72401000ULL+100000*i);
    }
    return 0;
}
