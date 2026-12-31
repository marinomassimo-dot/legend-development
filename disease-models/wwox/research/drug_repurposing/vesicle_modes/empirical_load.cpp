// Same schedules as VM91. Four duration pairs, with two hybrid contrasts.
#define SHARED_INTERVAL
#define main unused_reuse_main
#include "reuse.cpp"
#undef main
constexpr int A=6;
struct Empirical{
    vector<int> d[4][2];
    double next(State &s,U seed,int action)const{
        int lane=action==0?0:action==1?1:action==2?int(s.on):action==3?int(!s.on):action-2;
        return d[lane][int(s.on)][mix(seed+s.draw++)%8192];
    }
};
struct TimedSlot{State state[A];double access=-1;unsigned uses=0;};
void test(const string& label,const Empirical& c,int pool,double rate,int gap,int policy,int n,U master){
    int shots=round(rate*seconds);
    double endtime=(trains*shots-1)/rate+(trains-1)*gap;
    Sum energy[A],expended[A],fuse[4],base[4][4],impact[4][4][A],tail[A];
    for(int sample=0;sample<n;sample++){
        U seed=mix(master+sample);vector<TimedSlot> slot(pool);
        double cargo[4][4][A]={},on[A]={},after[A]={};int events[4]={};
        auto advance=[&](int k,double now,int bin,bool finish){
            auto &u=slot[k];
            if(u.uses==0){
                if(!finish)for(int a=0;a<A;a++)for(int p=0;p<4;p++)cargo[bin][p][a]++;
                return;
            }
            double dt=max(0.,now-u.access);
            for(int a=0;a<A;a++){
                auto &s=u.state[a];U stream=mix(seed^(U(k+1)<<40));
                if(policy<2||u.uses==1){
                    s.on=policy%2;s.draw=0;
                    if(policy<2)stream=mix(stream+u.uses);
                    s.till=c.next(s,stream,a);
                }
                Cargo x;double age=dt;
                while(age>1e-10){
                    if(s.till<1e-10){
                        s.on=!s.on;s.till=c.next(s,stream,a);
                    }
                    double t=min(s.till,age);
                    if(s.on){on[a]+=t;if(finish)after[a]+=t;}
                    if(!finish)x.step(t,s.on);

                    s.till-=t;age-=t;
                }
                if(!finish)for(int p=0;p<4;p++)cargo[bin][p][a]+=x.val[p];
            }
        };
        for(int b=0;b<trains;b++)for(int j=0;j<shots;j++){
            int ix=b*shots+j;double now=double(ix)/rate+gap*b;
            int k=mix(seed+ix)%pool,first=k;
            while(slot[k].access>now+1e-8){k=(k+1)%pool;if(k==first)break;}
            if(slot[k].access>now+1e-8)continue;
            int h=b==0?0:(b!=trains-1?3:j<shots/2?1:2);
            events[h]++;advance(k,now,h,false);
            slot[k].access=now+1;slot[k].uses++;
        }
        // No final inventory or terminal expenditure accounting in this comparison.
        for(int a=0;a<A;a++){
            assert(on[a]>=0 && on[a]<=endtime*pool+1e-6);
            energy[a].add(on[a]);expended[a].add(on[a]-on[0]);tail[a].add(after[a]);
        }
        for(int h=0;h<3;h++){
            events[3]+=events[h];
            for(int p=0;p<4;p++)for(int a=0;a<A;a++)cargo[3][p][a]+=cargo[h][p][a];
        }
        for(int h=0;h<4;h++){
            int tries=h==0?shots:(h==3?shots*trains:shots/2);
            fuse[h].add(double(events[h])/tries);
            for(int p=0;p<4;p++){
                base[h][p].add(cargo[h][p][0]/tries);
                for(int a=1;a<A;a++)impact[h][p][a].add((cargo[h][p][a]-cargo[h][p][0])/tries);
            }
        }
    }
    for(int h=0;h<4;h++)for(int p=0;p<4;p++)for(int a=1;a<A;a++){
        auto &m=impact[h][p][a];
        cout<<label<<'\t'<<pool<<'\t'<<rate<<'\t'<<gap<<'\t'<<policy<<'\t'<<h<<'\t'<<p<<'\t'<<a<<'\t'<<n<<'\t'<<fuse[h].mean(n)<<'\t'<<base[h][p].mean(n)<<'\t'<<m.mean(n)<<'\t'<<m.se(n)<<'\n';
    }
}
int main(int argc,char**argv){
    assert(argc==3);int i=atoi(argv[1]);int repeats=atoi(argv[2]);assert(repeats>=2);
    string name;Empirical c;int b,t,lane;while(cin>>name>>b>>lane>>t){assert(t>0);c.d[lane][b].push_back(t);}
    for(auto &h:c.d)for(auto &row:h)assert(row.size()==8192);
    cout<<setprecision(10)<<"series\tpool\trequests_s\tgap\tpolicy\tstage\tclock\tchange\tn\tfusions\tbaseline\tgain\tSE\n";

    for(int pool:{8,24,64})for(double rate:{0.1,0.3,1.,3.,10.})for(int gap:{2,10,30,120})for(int policy:{0,1,2,3})
        test(name,c,pool,rate,gap,policy,repeats,843974000ULL+100000*i);
}
