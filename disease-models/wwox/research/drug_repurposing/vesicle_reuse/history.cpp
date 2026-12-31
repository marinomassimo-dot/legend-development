// Build from the same clock, without modifying the original simulation.
#define main unused_legacy_entry
#include "paired.cpp"
#undef main
namespace hist {
constexpr int W=14,K=8;
int group(double t){
 if(t<0)return 6;
 return (t>2+1e-8)+(t>5+1e-8)+(t>10+1e-8)+(t>20+1e-8)+(t>40+1e-8);
}
struct Cell{
 double count=0,x[2][12]={};
};
struct Acc{
 Cell cell[2][K];double requests=0;
 void add(const Acc &z,double f){
   requests+=z.requests*f;
   for(int h=0;h<2;h++)for(int k=0;k<K;k++){
     Cell& a=cell[h][k];auto& b=z.cell[h][k];a.count+=f*b.count;
     for(int j=0;j<2;j++)for(int p=0;p<12;p++)a.x[j][p]+=f*b.x[j][p];
   }
 }
};
struct T{
 int n;double last[64],prev[64];int uses[64]={};U seed;
 const Clock *clock;double lag,wait;
 T(int n_,U s,const Clock& c,double l,bool block):n(n_),seed(s),clock(&c),lag(l),wait(1+(block?l:0)){
  fill(last,last+64,-1e9);fill(prev,prev+64,-1.);
 }
 void offer(double time,U random,Acc *o,Acc *also=nullptr){
   if(o)o->requests++;
   if(also)also->requests++;
   int k=mix(random)%n,first=k;
   while(last[k]+wait>time+1e-8){k=(k+1)%n;if(first==k)return;}
   double period=uses[k]?time-last[k]:-1;
   if(o){
     int which[2]={uses[k]?group(prev[k]):7,uses[k]?group(period):7};
     Flux x[2]={};
     if(!uses[k])for(auto &a:x)fill_n(a.begin(),12,1.);
     else{
       U stream=mix(seed^(U(k+1)<<40)^U(uses[k]));
       double age=max(0.,period-1-lag);
       for(int a=0;a<2;a++)for(int cls=0;cls<2;cls++)clock->calc(x[a],age,cls,stream,a);
     }
     for(Acc *out:{o,also})if(out){
       for(int h=0;h<2;h++){
         auto &u=out->cell[h][which[h]];u.count++;
         for(int a=0;a<2;a++)for(int j=0;j<12;j++)u.x[a][j]+=x[a][j];
       }
     }
   }
   prev[k]=period;uses[k]++;last[k]=time;
 }
};
void until(Noise& a,T& p,double stop,Acc *out){
 while(a.time<stop){p.offer(a.time,mix(a.seed+a.count+123000),out);a.next();}
}
void run(string label,Clock &c,int n,int rate,int gap,double bg,double lag,int block,int trials,U master){
 Acc b[W],resampled;int shots=20*rate;const int assess[4]={0,3,7,15};
 double start=15*(20+gap)+20;
 for(int i=0;i<trials;i++){
  U seed=mix(master+i);
  T p(n,seed,c,lag,block);
  Noise ns(0,bg,mix(seed^0xae90123ULL));
  int sample=0;
  for(int j=0;j<16;j++){
   bool take=j==assess[sample];
   for(int t=0;t<shots;t++){
    double now=(20+gap)*j+double(t)/rate;
    until(ns,p,now,&b[8]);
    p.offer(now,mix(seed+shots*j+t+1),take?&b[2*sample+2*t/shots]:nullptr);
   }
   if(take)sample++;
  }
  until(ns,p,start,&b[8]);
  T empty=p,other=p;Noise common=ns,alternate(start,bg,mix(seed^0xb23adcULL));
  p.offer(start,seed+0x831729ULL,&b[9],&b[10]);
  until(ns,p,start+1,&b[10]);until(common,empty,start+1,&b[11]);until(alternate,other,start+1,&resampled);
 }
 b[12].add(b[10],1);b[12].add(b[11],-1);
 b[13].add(b[10],1);b[13].add(resampled,-1);
 for(int i=0;i<W;i++){
  double div=trials*(i<8?shots/2:i==8?start:1.);
  for(int h=0;h<2;h++)for(int j=0;j<K;j++){
   auto &t=b[i].cell[h][j];
   cout<<label<<' '<<i<<' '<<h<<' '<<j<<' '<<b[i].requests/div<<' '<<t.count/div;
   for(auto &a:t.x)for(double q:a)cout<<' '<<q/div;
   cout<<'\n';
  }
 }
}
}
int main(int argc,char **argv){
 assert(argc==10);
 cout<<setprecision(12);
 int j=0;
 for(string label:{"Baf","Con","Diph","SidK"}){
  Clock c(string(argv[1])+"/"+label+".txt");
  hist::run(label,c,stoi(argv[2]),stoi(argv[3]),stoi(argv[4]),stod(argv[5]),stod(argv[6]),stoi(argv[7]),stoi(argv[8]),stoull(argv[9])+10000000ULL*j++);
 }
}
