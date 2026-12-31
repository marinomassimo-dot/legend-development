#define SHARED_INTERVAL
#define main unused_reuse_main
#include "reuse.cpp"
#undef main
struct Window{State s[3];double access=-1;unsigned uses=0;};
void test(string tag,const Clock &c,int pool,double rate,int gap,int policy,int N,U master){
    const int L=34;
    Sum diff[L][4][3],fresh[L],base[L][4],fused[L];int shots=round(rate*20);
    for(int id=0;id<N;id++){
        double mat[L][4][3]={};int newuse[L]={},asked[L]={};
        U seed=mix(master+id);vector<Window> slot(pool);
        for(int b=0;b<16;b++)for(int j=0;j<shots;j++){
            int h=b*2+(j>=shots/2);
            int ix=b*shots+j;double now=double(ix)/rate+gap*b;
            int k=mix(seed+ix)%pool,first=k;
            while(slot[k].access>now+1e-8){k=(k+1)%pool;if(k==first)break;}
            if(slot[k].access>now+1e-8)continue;
            asked[h]++;
            auto &u=slot[k];
            if(!u.uses){
                newuse[h]++;
                for(int p=0;p<4;p++)for(int a=0;a<3;a++)mat[h][p][a]++;
            }else{
                for(int a=0;a<3;a++){
                    auto &s=u.s[a];U stream=mix(seed^(U(k+1)<<40));
                    double fac=a==1?.7:(a==2?.6:1.);
                    auto draw=[&](){return c.next(s,mix(stream+u.uses),a!=0)*(s.on?fac:1.);};
                    // Retention after the first retrieval is shared across actions.
                    const int keep[7]={0,1,5,10,25,50,100};
                    auto coin=mix(stream^mix(900000031ULL+u.uses))%100;
                    if(u.uses==1 || int(coin)>=keep[policy/2]){
                        s.on=policy%2;s.draw=0;
                        s.till=draw();
                    }
                    Cargo x;double age=max(0.,now-u.access);
                    while(age>1e-10){
                        if(s.till<1e-10){s.on=!s.on;s.till=draw();}
                        double t=min(s.till,age);x.step(t,s.on);
                        s.till-=t;age-=t;
                    }
                    for(int p=0;p<4;p++)mat[h][p][a]+=x.val[p];
                }
            }
            u.uses++;u.access=now+1;
        }
        for(int h=0;h<L;h++){
            double n=h==32?shots*4:h==33?shots*16:shots/2;
            if(h>=32)for(int j=0;j<(h==32?8:32);j++){
                newuse[h]+=newuse[j];asked[h]+=asked[j];
                for(int p=0;p<4;p++)for(int a=0;a<3;a++)mat[h][p][a]+=mat[j][p][a];
            }
            fresh[h].add(newuse[h]/n);fused[h].add(asked[h]/n);
            for(int p=0;p<4;p++){
                base[h][p].add(mat[h][p][0]/n);
                for(int a=1;a<3;a++)diff[h][p][a].add((mat[h][p][a]-mat[h][p][0])/n);
            }
        }
    }
    for(int h=0;h<L;h++)for(int p=0;p<4;p++)for(int a=1;a<3;a++){
        auto &m=diff[h][p][a];
        cout<<tag<<'\t'<<pool<<'\t'<<rate<<'\t'<<gap<<'\t'<<policy<<'\t'<<h<<'\t'<<p<<'\t'<<a+1<<'\t'<<N<<'\t'<<fused[h].mean(N)<<'\t'<<fresh[h].mean(N)<<'\t'<<base[h][p].mean(N)<<'\t'<<m.mean(N)<<'\t'<<m.se(N)<<'\n';
    }
}
int main(int argc,char**argv){
    assert(argc==3);int i=atoi(argv[1]);int repeats=atoi(argv[2]);
    string name;Clock c;int b,t,n;cin>>n;
    for(int j=0;j<n;j++){cin>>name>>b>>t;assert(t>0);c.d[b].push_back(t);}
    assert(!c.d[0].empty()&&!c.d[1].empty());
    cout<<setprecision(10)<<"series\tpool\trequests_s\tgap\tpolicy\tstage\tclock\tchange\tn\tfusions\tfresh\tbaseline\tgain\tSE\n";
    int pool,gap,policy;double rate;
    while(cin>>pool>>rate>>gap>>policy)test(name,c,pool,rate,gap,policy,repeats,972209103ULL+100000*i);
}
