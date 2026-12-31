// Sensitivity of an event-level response at fixed release opportunity.
#define SHARED_INTERVAL
#define main unused_reuse_main
#include "reuse.cpp"
#undef main
void converge(const string& label,const Clock &c,int N,int pool,double rate,int gap,int policy,double delay,int ntrial, U master) {
#ifdef SHARED_INTERVAL
    int shots=round(rate*seconds);
    assert(shots>=2&&shots%2==0);
    int early=shots/2;
#else
    int early=10;
#endif
    // policies 0 and 1 reset to OFF or ON at re-entry. 2 and 3 resume the mode from the previous fusion,
    // initialized OFF or ON. During retrieval the clock is frozen. A full initial reserve is common to all arms.
    assert(ntrial%8==0);
    Sum impact[3][3][4][4];
    // Merge eight independent histories in a block. All visits use the same release schedule.
    struct Visit{double y[4][2]={};};
    vector<Visit> group(8*2*shots);
    for(int sample=0;sample<ntrial;sample++){
        int id=sample%8;
        if(!id)fill(group.begin(),group.end(),Visit{});
        U seed=mix(master+sample);vector<Unit> slot(pool);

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
            int event=8*(j+(b>0?shots:0));
            if(u.uses==0){
                if(stage>=0)for(int a=0;a<2;a++)for(int p=0;p<4;p++)group[event+id].y[p][a]=1;
            }else{
                for(int a=0;a<2;a++){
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
                        group[event+id].y[p][a]=q;
                    }
                }
            }
            u.uses++;u.access=now+delay;
        }
        if(id!=7)continue;
        int idx=0;
        for(int g:{1,4,8}){
            for(int start=0;start<8;start+=g){
                double out[3][4][4]={};
                for(int j=0;j<shots*2;j++){
                    int h=(j<shots?0:(j<shots+early?1:2));
                    for(int p=0;p<4;p++){
                        double x=0,y=0;
                        for(int k=0;k<g;k++){
                            auto &v=group[8*j+start+k].y[p];
                            x+=v[0];y+=v[1];
                        }
                        out[h][p][0]+=(y-x)/g;
                        int l=0;
                        for(double k:{1.,.1,.01})
                            out[h][p][++l]+=(1+k/g)*k*(y-x)/((k+x)*(k+y));
                    }
                }
                for(int h=0;h<3;h++)for(int p=0;p<4;p++)for(int l=0;l<4;l++)
                    impact[idx][h][p][l].add(out[h][p][l]/(h==0?shots:early));
            }
            idx++;
        }
    }
    int idx=0;
    for(int g:{1,4,8}){
        for(int h=0;h<3;h++)for(int p=0;p<4;p++){
            int n=ntrial/g;
            cout<<label<<'\t'<<N<<'\t'<<pool<<'\t'<<rate<<'\t'<<gap<<'\t'<<policy<<'\t'<<g<<'\t'<<n<<'\t'<<h<<'\t'<<p;
            for(int l=0;l<4;l++){
                auto &a=impact[idx][h][p][l];
                cout<<'\t'<<a.mean(n)<<'\t'<<a.se(n);
            }
            cout<<'\n';
        }
        idx++;
    }
}
int main(int argc,char**argv){
    assert(argc==3);int i=atoi(argv[1]);int repeats=atoi(argv[2]);assert(repeats>=2);
    string name;Clock c;int b,t;while(cin>>name>>b>>t){assert(t>0);c.d[b].push_back(t);}
    assert(!c.d[0].empty()&&!c.d[1].empty());
    cout<<setprecision(10)<<"series\tindex\tpool\trequests_s\tgap\tpolicy\twidth\tn\tstage\tclock\tgain\tSE\tunit\tunitSE\ttenth\ttenthSE\thundredth\thundredthSE\n";
#ifdef SHARED_INTERVAL
    for(int pool:{8,24,64})for(double rate:{0.1,0.3,1.,3.,10.})for(int gap:{2,10,30,120})for(int policy:{0,1,2,3})for(double delay:{1.}){
#else
    for(int pool:{8,24,64})for(int rate:{1,3,10})for(int gap:{2,10,30,120})for(int policy:{0,1,2,3})for(double delay:{.3,1.,1.8}){
#endif
        converge(name,c,i,pool,rate,gap,policy,delay,repeats,200113000ULL+100000*i);
    }
    return 0;
}
