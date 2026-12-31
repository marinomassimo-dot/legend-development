// Multi-clock sensitivity. Draw a vesicle with n intact pumps, then use its first n clocks.
// The same trajectory drives all comparison arms, receptor classes and leak assumptions.
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <string>
#include <cassert>
#include <iomanip>
using namespace std;
using U=uint64_t;
U mix(U x){
 x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
 x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);
}
vector<int> timeset[2];
constexpr int nt=8,nph=4,nh=7;
constexpr double tau[2]={26.5,36.3},obs[nh]={6,15,30,60,120,180,300};
struct Sum{
 double s=0,q=0;
 void add(double x){s+=x;q+=x*x;}
 double mean(int n){return s/n;}
 double se(int n){return sqrt(max(0.,q-s*s/n)/(n-1)/n);}
};
struct State{
 bool on;
 double until;
 unsigned id=0;
 U rng;
 double duration(int act){
    auto &list=timeset[int(on)];
    double t=list[mix(rng+id++)%list.size()];
    return !on?(act==1?.6*t:act==2?.6*t:t):(act==2?.7*t:t);
 }
};
struct Path{
 double active[nh]={},cargo[nh][nph][2]={};
};
void run(const string &src,U seed,int n,int origin,int sync){
 // Policy 0 fresh OFF. Policy 1 fresh ON. Policy 2 random established process, residual draw from pre clocks.
 // At random start, perturbation acts at the next new transition. Existing episode unchanged.
 Sum out[nt][3][nh][nph][2][6];
 for(int s=0;s<n;s++){
    U base=mix(seed+s);
    int high=nt;
    for(int k=1;k<=high;k++){
        Path m[3];
        for(int a=0;a<3;a++){
            State ps[nt];
            int oncount=0;
            for(int j=0;j<k;j++){
                State &p=ps[j];
                p.rng=mix(base+(sync?0:j));
                if(origin==2){
                    static double tot[2]={};
                    if(!tot[0]){
                        for(int v:{0,1})for(int d:timeset[v])tot[v]+=d;
                    }
                    double z=(double(mix(p.rng+1234567)>>11)/9007199254740992.)*(tot[0]+tot[1]);
                    p.on=z>=tot[0];
                    if(p.on)z-=tot[0];
                    for(int t:timeset[int(p.on)]){z-=t;if(z<0)break;}
                    p.until=max(0.,-z);
                }else{p.on=origin;p.until=p.duration(a);}
                oncount+=int(p.on);
            }
            double cargo[nph][2]={},active=0,now=0;
            for(int h=0;h<nh;h++){
                while(now<obs[h]){
                    double end=obs[h];
                    for(int j=0;j<k;j++)end=min(end,ps[j].until);
                    double dt=max(0.,end-now);
                    active+=oncount*dt;
                    for(int l=0;l<nph;l++)for(int c=0;c<2;c++){
                        // 0 additive, 1 capped, 2 and 3 concurrent loss at a rate per OFF copy.
                        double f=(l==1?min(1,oncount):oncount)/tau[c];
                        double loss=l<2?double(!oncount)/60.:(k-oncount)/(l==2?60.:15.);
                        double v=f+loss;
                        if(v>0)cargo[l][c]+=(f/v-cargo[l][c])*(-expm1(-dt*v));
                    }
                    now=end;
                    for(int j=0;j<k;j++){
                        State &p=ps[j];
                        if(p.until<=now){
                            p.on=!p.on; oncount+=p.on?1:-1;
                            p.until=now+p.duration(a);
                        }
                    }
                }
                m[a].active[h]=active;
                for(int l=0;l<nph;l++)for(int c=0;c<2;c++)m[a].cargo[h][l][c]=cargo[l][c];
            }
        }
        for(int a=0;a<3;a++)for(int h=0;h<nh;h++)for(int l=0;l<nph;l++)for(int c=0;c<2;c++){
            auto &o=out[k-1][a][h][l][c];
            double y=m[a].cargo[h][l][c],g=y-m[0].cargo[h][l][c];
            o[0].add(y);o[1].add(g);o[2].add(m[a].active[h]);
            o[3].add(y>0);o[4].add(g< -1e-10);o[5].add(g>1e-10);
        }
    }
 }
 for(int k=1;k<=nt;k++)for(int a=0;a<3;a++)for(int h=0;h<nh;h++)for(int l=0;l<nph;l++)for(int c=0;c<2;c++){
    auto &o=out[k-1][a][h][l][c];
    cout<<src<<'\t'<<origin<<'\t'<<sync<<'\t'<<k<<'\t'<<a<<'\t'<<obs[h]<<'\t'<<l<<'\t'<<c;
    for(auto &b:o)cout<<'\t'<<b.mean(n)<<'\t'<<b.se(n);
    cout<<'\n';
 }
}
int main(int argc,char **argv){
 assert(argc==4);
 int n=stoi(argv[1]);int arm=stoi(argv[2]);int start=stoi(argv[3]);
 string src; int mode,t;while(cin>>src>>mode>>t){assert(t>0);timeset[mode].push_back(t);}
 assert(!timeset[0].empty()&&!timeset[1].empty());
 cout<<setprecision(11)<<"series\torigin\tsync\tcopies\taction\thorizon\tleak\tkind\tcargo\tse\tgain\tsg\tactive\tsa\tpositive\tsp\tharm\tsh\timproved\tsi\n";
 for(int sync:{0,1})run(src,7147314781ULL+arm*10000000ULL,n,start,sync);
}
