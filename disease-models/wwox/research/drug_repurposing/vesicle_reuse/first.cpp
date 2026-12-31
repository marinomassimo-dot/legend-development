// First recycled excitatory offer at its actual age, with paired counterfactual durations.
#include <cstdint>
#include <fstream>
#include <vector>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <map>
#include <tuple>
#include <cassert>
using namespace std;
using U=uint64_t;
U mix(U x){
 x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
 x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);
}
struct Stat{double s=0,s2=0;void add(double x){s+=x;s2+=x*x;} double se(int n){return sqrt(max(0.,(s2-s*s/n)/(n-1)/n));}};
struct Result{Stat base,delta,restart,diff,lose;};
struct Source {
 vector<int> d[2];
 Source(string path){int on,t;ifstream f(path);while(f>>on>>t)d[on].push_back(t);assert(d[0].size()>0&&d[1].size()>0);}
 double interval(bool on,U i)const{return d[on][mix(i)%d[on].size()];}
 double run(double age,double tau,int initial,int act,U seed,bool &seen)const{
   bool on=initial;double x=0;seen=false;
   for(int j=0;age>1e-10;j++,on=!on){
     double t=interval(on,seed+j);
     if(!on && act==0)t*=.6;
     if(!on && act==1)t=min(t,30.)+.6*max(0.,t-30.);
     double dt=min(t,age);
     if(on){seen=true;x=1-(1-x)*exp(-dt/tau);}
     else x*=exp(-dt/60.);
     age-=dt;
   }
   return x;
 }
};
int main(int argc,char **argv){
 assert(argc==4);
 int n=stoi(argv[2]);U master=stoull(argv[3]); string root=argv[1];
 cout<<setprecision(10)<<"id\tseries\tage\tbase\tdelta\tse\tactive\tadded_active\tloss_fraction\n";
 for(string series:{"Baf","Con","Diph","SidK"}){
  Source c(root+"/"+series+".txt");
  ifstream f(root+"/held.txt");
  int id,pool,gap,p,clock,action,bout; double rate;
  map<tuple<int,int,int,int>,Result> m;
  while(f>>id>>rate>>pool>>gap>>p>>clock>>action>>bout){
   int shots=round(rate*20);
   assert(bout==pool/shots+1);
   double age=pool/rate+(bout-1)*gap-1;
   auto key=make_tuple(int(round(age*3)),p%2,clock,action);
   if(!m.count(key)){
    Result &r=m[key];
    for(int i=0;i<n;i++){
      U seed=mix(master+i);
      bool b=false,e=false;double tau=clock?7:26.5;
      double x=c.run(age,tau,p%2,-1,seed,b),y=c.run(age,tau,p%2,action,seed,e);
      r.base.add(x);r.delta.add(y-x);r.restart.add(b);r.diff.add(int(e)-int(b));r.lose.add(y+1e-10<x);
    }
   }
   auto &r=m[key];
   cout<<id<<'\t'<<series<<'\t'<<age<<'\t'<<r.base.s/n<<'\t'<<r.delta.s/n<<'\t'<<r.delta.se(n)<<'\t'<<r.restart.s/n<<'\t'<<r.diff.s/n<<'\t'<<r.lose.s/n<<'\n';
  }
 }
}
