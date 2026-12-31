// Simulated opportunities, not measured release or electrical currents.
// Timed requests and the same spontaneous history in all cargo variants.
// Empty probe branches with shared and independently resampled background.
#include <fstream>
#include <cstdint>
#include <vector>
#include <cmath>
#include <array>
#include <algorithm>
#include <cassert>
#include <iomanip>
#include <iostream>
using namespace std;
using U=uint64_t;
U mix(U x){
 x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
 x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);
}
double uni(U s){return ((mix(s)>>12)+.5)*0x1p-52;}
struct Stat{
 double s=0,s2=0;
 void add(double x){s+=x;s2+=x*x;}
 double se(int n)const{return sqrt(max(0.,(s2-s*s/n)/(n-1)/n));}
};
using Flux=array<double,18>; // three actions x two loading rates x two classes, shared fusions and age
struct Clock {
 vector<int> d[2];
 explicit Clock(string path){int on,t;ifstream f(path);while(f>>on>>t)d[on].push_back(t);assert(d[0].size()>0&&d[1].size()>0);}
 void calc(Flux &x, double age, int cls, U seed, int init)const{
   // Within each chosen state alternate according to empirical full completed episodes.
   // Class 0 is inhibitory. Class 1 is excitatory.
   double tau[2]={cls?26.5:36.3,cls?7.:25.};
   double u[3]={age,age,age};
   int start=6*cls;
   bool on=init;
   for(int j=0;u[0]>1e-10||u[1]>1e-10||u[2]>1e-10;j++,on=!on){
     auto &v=d[on];double t=v[mix(seed+j)%v.size()];
     for(int a=0;a<3;a++){
      if(u[a]<=1e-10)continue;
      double dt=min(u[a],t*(a?(on&&a==1?.7:.6):1.));
      double *q=&x[start+2*a];
      if(on){for(int k=0;k<2;k++)q[k]=1-(1-q[k])*exp(-dt/tau[k]);}
      else {double fac=exp(-dt/60.);q[0]*=fac;q[1]*=fac;}
      u[a]-=dt;
     }
   }
 }
};
struct Pool {
 int n;double last[64];int uses[64]={};U seed;
 const Clock *clock;double lag,sep;
 Pool(int size,U s,const Clock &c,double l,double a):n(size),seed(s),clock(&c),lag(l),sep(a){fill(last,last+64,-1e9);}
 Flux offer(double time,U random,bool observe=true){
   Flux x{};x[12]=1;int k=mix(random)%n,first=k;
   while(last[k]+1>time+1e-8){k=(k+1)%n;if(first==k)return x;}
   if(observe){
    x[13]=1;
    if(!uses[k]){fill_n(x.begin(),12,1.);x[14]=1;}
    else{
     double age=max(0.,time-last[k]-1);
     x[15]=1; x[16]=age;x[17]=(age<=lag);
     U stream=mix(seed^(U(k+1)<<40)^U(uses[k]));
     double z=uni(stream^0x987654321ULL);
     for(int cls=0;cls<2;cls++){
      const int init=z<(.5+(cls?1.:-1.)*.5*sep);
      clock->calc(x,max(0.,age-lag),cls,stream,init);
     }
    }
   }
   uses[k]++;last[k]=time;
   return x;
 }
};
void add(Flux &x,const Flux&y,double factor=1){for(size_t i=0;i<x.size();i++)x[i]+=y[i]*factor;}
struct Noise{
 double time,rate;U seed;int count=0;
 Noise(double start,double r,U s):time(start),rate(r),seed(s){next();}
 void next(){time+=rate>0?-log(uni(seed+count++))/rate:1e12;}
 void until(Pool &p,double stop,Flux *out){
  while(time<stop){
   auto t=p.offer(time,mix(seed+count+123000),out!=nullptr);
   if(out)add(*out,t);
   next();
  }
 }
};
struct Bin{
 Stat base[4],delta[8],op[6];
 void update(const Flux &x,double div){
  for(int c=0;c<2;c++)for(int k=0;k<2;k++){
   int j=2*c+k;double y=x[6*c+k];base[j].add(y/div);
   for(int a=0;a<2;a++)delta[2*j+a].add((x[6*c+2*a+2+k]-y)/div);
  }
  for(int j=0;j<6;j++)op[j].add(x[12+j]/div);
 }
};
void simulate(string label,const Clock& c,int n,int rate,int gap,double bg,double lag,double sep,int trials,U master){
 // 16 bouts, then a short weak probe from an identical end-of-bout prefix.
 // Control one shares the same noise realization, control two resamples its suffix.
 constexpr int NB=16,S=14;Bin b[S];int shots=20*rate;
 const int assess[4]={0,3,7,15};
 for(int i=0;i<trials;i++){
  U seed=mix(master+i);
  Pool p(n,seed,c,lag,sep);
  Noise ns(0,bg,mix(seed^0xae90123ULL));Flux spontaneous{};
  int sample=0;
  for(int j=0;j<NB;j++){
   bool take=j==assess[sample];
   Flux halves[2]={};
   for(int t=0;t<shots;t++){
    double now=(20+gap)*j+double(t)/rate;
    ns.until(p,now,&spontaneous);
    auto x=p.offer(now,mix(seed+shots*j+t+1),take);
    if(take)add(halves[2*t/shots],x);
   }
   if(take){for(int h=0;h<2;h++)b[2*sample+h].update(halves[h],shots/2);sample++;}
  }
  double start=15*(20+gap)+20;
  ns.until(p,start,&spontaneous); b[8].update(spontaneous,start);
  // A 1 s window counts the direct probe and any later spontaneous release.
  Pool empty=p,other=p; Noise common=ns,alternate(start,bg,mix(seed^0xb23adcULL));
  Flux cmd=p.offer(start,seed+0x831729ULL); b[9].update(cmd,1);
  Flux blank{},blank2{}; ns.until(p,start+1,&cmd);common.until(empty,start+1,&blank);alternate.until(other,start+1,&blank2);
  b[10].update(cmd,1);b[11].update(blank,1);
  Flux diff=cmd;add(diff,blank,-1);b[12].update(diff,1);
  diff=cmd;add(diff,blank2,-1);b[13].update(diff,1);
 }
 for(int h=0;h<S;h++)for(int j=0;j<4;j++)for(int a=0;a<2;a++){
  auto &z=b[h];auto &d=z.delta[2*j+a];auto &e=z.base[j];
  cout<<label<<'\t'<<n<<'\t'<<rate<<'\t'<<gap<<'\t'<<bg<<'\t'<<lag<<'\t'<<sep<<'\t'<<trials<<'\t'<<h<<'\t'<<j/2<<'\t'<<j%2<<'\t'<<a<<'\t'<<e.s/trials<<'\t'<<e.se(trials)<<'\t'<<d.s/trials<<'\t'<<d.se(trials);
  for(auto &t:z.op)cout<<'\t'<<t.s/trials;
  cout<<'\n';
 }
}
int main(int argc,char **argv){
 assert(argc==6);
 string label=argv[2]; Clock c(string(argv[1])+"/"+label+".txt");
 cout<<setprecision(10)<<"series\tpool\trate\tgap\tbg\tlag\tsep\tn\tbin\tcls\tclock\taction\tbase\tbase_se\tdelta\tse\trequests\tfusions\tfresh\treused\tage_sum\tlag_blocked\n";
 double bg,lag,sep;int n,rate,gap;
 while(cin>>n>>rate>>gap>>bg>>lag>>sep)simulate(label,c,n,rate,gap,bg,lag,sep,stoi(argv[3]),stoull(argv[4])+10000000ULL*stoi(argv[5]));
}
