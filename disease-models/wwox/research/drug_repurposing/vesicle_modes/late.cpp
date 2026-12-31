// Compare the same residual pause shortening against shortening only newly initiated pauses.
#define SHARED_INTERVAL
#define main unused_reuse_main
#include "reuse.cpp"
#undef main
constexpr int A=5;
struct LateSlot{State state[A];double access=-1;unsigned uses=0;bool eligible=false;};
void test(const string& label,const Clock& c,int pool,double rate,int gap,int policy,int n,U master){
    int shots=round(rate*seconds);
    double cut=double((trains-1)*shots-1)/rate+(trains-2)*gap;
    double end=double(trains*shots-1)/rate+(trains-1)*gap;
    Sum eligible,ready,used,asked[2],fuse[2],ref[2][4],impact[2][4][A],contrast[2][4];
    for(int sample=0;sample<n;sample++){
        U seed=mix(master+sample);vector<LateSlot> slot(pool);
        double cargo[2][4][A]={};int events[2]={},usedOnce=0,available=0,idle=0,usedIdle[2]={};
        auto advance=[&](int k,double now,int bin){
            auto &u=slot[k];
            if(u.uses==0){
                if(bin>=0)for(int a=0;a<A;a++)for(int p=0;p<4;p++)cargo[bin][p][a]++;
                return;
            }
            // A slot only crosses the decision point once. A vesicle still in retrieval is ineligible there.
            bool crosses=now>cut&&u.access<=cut;
            if(bin>=0){usedOnce+=u.access<=cut+1.;available+=crosses;}
            for(int a=0;a<(now<=cut?2:A);a++){
                auto &s=u.state[a];U stream=mix(seed^(U(k+1)<<40));
                if(policy<2||u.uses==1){
                    s.on=policy%2;s.draw=0;
                    if(policy<2)stream=mix(stream+u.uses);
                    s.till=c.next(s,stream,a==1||((a==2||a==3)&&u.access>cut));
                }
                Cargo x;
                auto part=[&](double age,bool reduce){
                    while(age>1e-10){
                        if(s.till<1e-10){s.on=!s.on;s.till=c.next(s,stream,reduce);}
                        double t=min(s.till,age);
                        if(bin>=0)x.step(t,s.on);
                        s.till-=t;age-=t;
                    }
                };
                if(crosses){
                    part(cut-u.access,a==1);
                    // An event exactly at cut is assigned to the new starts.
                    if(!s.on&&s.till>1e-10){
                        if(a==2||a==4)s.till*=.6;
                        if(a==0 && bin>=0){idle++;u.eligible=true;}
                    }
                }
                part(max(0.,now-(crosses?cut:u.access)),a==1||((a==2||a==3)&&now>cut));
                if(bin>=0)for(int p=0;p<4;p++)cargo[bin][p][a]+=x.val[p];
            }
            if(now<=cut)for(int a=2;a<A;a++)u.state[a]=u.state[0];
            if(bin>=0)usedIdle[bin]+=u.eligible;
        };
        for(int b=0;b<trains;b++)for(int j=0;j<shots;j++){
            int ix=b*shots+j;double now=double(ix)/rate+gap*b;
            int k=mix(seed+ix)%pool,first=k;
            while(slot[k].access>now+1e-8){k=(k+1)%pool;if(k==first)break;}
            if(slot[k].access>now+1e-8)continue;
            int h=b==trains-1?int(j>=shots/2):-1;
            if(h>=0)events[h]++;
            advance(k,now,h);
            slot[k].access=now+1;slot[k].uses++;
        }
        // Unqueried slots have no released cargo. Include them in the at-cut opportunity count.
        for(int k=0;k<pool;k++){
            auto &u=slot[k];if(!u.uses||u.access>cut+1.)continue;
            usedOnce++;
            if(u.access>cut)continue;
            available++;
            State s=u.state[0];U stream=mix(seed^(U(k+1)<<40));
            if(policy<2||u.uses==1){
                s.on=policy%2;s.draw=0;if(policy<2)stream=mix(stream+u.uses);s.till=c.next(s,stream,0);
            }
            double age=cut-u.access;
            while(age>1e-10){
                if(s.till<1e-10){s.on=!s.on;s.till=c.next(s,stream,0);}
                double t=min(s.till,age);s.till-=t;age-=t;
            }
            idle+=!s.on&&s.till>1e-10;
        }
        assert(idle<=available&&available<=usedOnce&&usedOnce<=pool&&end>cut);
        eligible.add(double(idle)/pool);ready.add(double(available)/pool);used.add(double(usedOnce)/pool);
        for(int h=0;h<2;h++){
            int tries=shots/2;
            fuse[h].add(double(events[h])/tries);asked[h].add(double(usedIdle[h])/tries);
            for(int p=0;p<4;p++){
                ref[h][p].add(cargo[h][p][0]/tries);
                for(int a=1;a<A;a++)impact[h][p][a].add((cargo[h][p][a]-cargo[h][p][0])/tries);
                contrast[h][p].add((cargo[h][p][2]-cargo[h][p][3])/tries);
            }
        }
    }
    for(int h=0;h<2;h++)for(int p=0;p<4;p++)for(int a=1;a<A;a++){
        auto &m=impact[h][p][a];
        cout<<label<<'\t'<<pool<<'\t'<<rate<<'\t'<<gap<<'\t'<<policy<<'\t'<<h+1<<'\t'<<p<<'\t'<<a<<'\t'<<n<<'\t'<<fuse[h].mean(n)<<'\t'<<ref[h][p].mean(n)<<'\t'<<m.mean(n)<<'\t'<<m.se(n)<<'\t'<<used.mean(n)<<'\t'<<ready.mean(n)<<'\t'<<eligible.mean(n)<<'\t'<<asked[h].mean(n)<<'\t'<<contrast[h][p].se(n)<<'\n';
    }
}
int main(int argc,char**argv){
    assert(argc==3);int i=atoi(argv[1]);int repeats=atoi(argv[2]);assert(repeats>=2);
    string name;Clock c;int b,t;while(cin>>name>>b>>t){assert(t>0);c.d[b].push_back(t);}
    assert(!c.d[0].empty()&&!c.d[1].empty());
    cout<<setprecision(10)<<"series\tpool\trequests_s\tgap\tpolicy\tstage\tclock\tchange\tn\tfusions\tbaseline\tgain\tSE\tused\tretrieved\teligible\trequested\tse_pair\n";
    for(int pool:{8,24,64})for(double rate:{0.1,0.3,1.,3.,10.})for(int gap:{2,10,30,120})for(int policy:{0,1,2,3})
        test(name,c,pool,rate,gap,policy,repeats,72401000ULL+100000*i);
}
