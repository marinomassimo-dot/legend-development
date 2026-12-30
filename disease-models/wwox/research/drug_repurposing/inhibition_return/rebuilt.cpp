// Calibrate an isolated response to the observed voltage scale. Pulses
// in the train interact via the membrane. No fit to native chloride.
#define main initial_grid
#include "veto.cpp"
#undef main
#include <fstream>
#include <sstream>
#include <map>
#include <string>
using namespace std;

struct Condition {const char* label;double e,tau;const double* amp;};
struct Coeff {double a,b,d;};
double fit(double response,double e,double g,double C){
 const double goal=response/(-53.2-e);
 vector<double> w;
 for(int k=0;k<1200;k++)w.push_back(wave((k+.5)*.05,.45,14.4));
 double lo=0,hi=100;
 for(int step=0;step<48;step++){
  double m=0,x=0,str=(lo+hi)*.5;
  for(double y:w){
   double q=y*str,b=exp(-.05*(q+g)/C);
   x=b*x+(1-b)*q/(q+g);
   m=max(m,x);
  }
  if(m<goal)lo=str;else hi=str;
  if(step==47&&abs(m-goal)>1e-8)exit(4);
 }
 return (hi+lo)/2;
}

#ifndef CONTACT_LIBRARY
int main(int argc,char**argv){
 if(argc!=8)return 1;
 ifstream table(argv[1]),reference(argv[2]);
 int start=atoi(argv[3]),stop=atoi(argv[4]),n=atoi(argv[5]),seed=atoi(argv[6]),mode=atoi(argv[7]);
 if(!table||!reference||stop<=start||n<=100||mode<0||mode>1)return 2;
 string line;getline(reference,line);
 map<int,array<double,2>> drives;
 while(getline(reference,line)){
  istringstream input(line);
  int it,which,l,a,s,n0;
  string model;
  double step,vt,v,ip;
  input>>it>>which>>l>>a>>s>>model>>n0>>step>>vt>>v>>ip;
  if(!input)return 3;
  if(it>=stop)break;
  if(l!=-3||a||model!="none"||it<start)continue;
  if(!s||s==2)drives[it][s/2]=ip;
 }
 // scaling_positions.tsv, PV to excitatory, short 250 ms, mV.
 double before[2][4]={{.478042,.311593,.255070,.204430},{.966737,.695944,.641753,.641520}};
 double after[2][4]={{.291217,.272986,.194472,.210421},{.746592,.671666,.532623,.737076}};
 double pre[3][4],a[3][4],b[3][4],off[4]={};
 const double e0=-67.013877,e=-62.375231,dt=.1,increment=1.2821482;
 auto add=[](double e,double v){return (8.314462618*310.15/96485.33212*1000)*log(exp(e/(8.314462618*310.15/96485.33212*1000))+v/135.);};
 for(int h=0;h<3;h++){
  double g=1000./cells[h].R,C=cells[h].tau*g;
  for(int j=0;j<4;j++){
   pre[h][j]=fit(before[mode][j],e0,g,C);
   a[h][j]=fit(after[mode][j],e0,g,C);
   b[h][j]=fit(after[mode][j],e,g,C);
  }
 }
 const int M=10;
 getline(table,line);
 printf("id\tcell\tprobe\tcontacts\tdrive\tarm\tn\tE\tpeak\tany\tpre\tby15\n");
 while(getline(table,line)){
  istringstream input(line);
  int it,h,bg;double vt,lg,gp,tau,sig,corr,et,gain,E;
  input>>it>>h>>bg>>vt>>lg>>gp>>tau>>sig>>corr>>et>>gain>>E;
  if(!input)return 3;
  if(it>=stop)break;
  if(it<start||bg||gain!=1||E!=-85)continue;
  if(!drives.count(it)||drives[it][0]<=0||drives[it][1]<=drives[it][0])return 5;
  auto c=cells[h];double g=1000./c.R,C=c.tau*g;
  double rho=exp(-dt/corr),sd=sig*sqrt(1-rho*rho);
  Condition row[M]={
    {"none",e0,14.4,off},{"base",e0,14.4,pre[h]},
    {"a",e0,14.4,a[h]},{"aLong",e0,23.6,a[h]},{"aLoad",add(e0,increment),23.6,a[h]},
    {"b",e,14.4,b[h]},{"bLong",e,23.6,b[h]},{"bLoad",add(e,increment),23.6,b[h]},
    {"fixed",e0,14.4,b[h]},{"both",e0,23.6,b[h]}};
  for(int probe:{1,4})for(int signal:{0,1}){
   double lead=8+(probe-1)*20;int ns=lround((lead+15)/dt);
   mt19937_64 rng(41171ULL+it*20231ULL+seed*27000011ULL);
   normal_distribution<double> gauss;
   vector<array<Coeff,M*3>> coeff(ns);
   for(int j=0;j<ns;j++){
    double t=(j+.5)*dt-lead,exc=drives[it][signal]*wave(t,.55,et);
    for(int k=0;k<M;k++){
     auto p=row[k];double q=0;
     for(int s=0;s<probe;s++)q+=p.amp[s]*wave(t+3+(probe-s-1)*20,.45,p.tau);
     for(int f=0;f<3;f++){
      double total=g+exc+q*(f==0?1:f==1?4:12);
      auto &d=coeff[j][k+f*M];
      d.a=exp(-dt*total/C);d.b=(1-d.a)/total;
      d.d=d.b*(g*c.rest+q*(f==0?1:f==1?4:12)*p.e);
     }
    }
   }
   int count[3*M]={},early[3*M]={};
   for(int u=0;u<n;u++){
    double v[3*M];int hit[3*M];fill_n(v,3*M,c.rest);fill_n(hit,3*M,ns);
    double noise=gauss(rng)*sig;
    for(int j=0;j<ns;j++){
     noise=rho*noise+sd*gauss(rng);
     for(int k=0;k<3*M;k++){
      auto d=coeff[j][k];
      v[k]=v[k]*d.a+d.b*noise+d.d;
      if(hit[k]==ns&&v[k]>=vt)hit[k]=j;
     }
    }
    for(int k=0;k<3*M;k++){
     count[k]+=(hit[k]<ns);
     early[k]+=((hit[k]+1)*dt<lead);
    }
   }
   int mult[3]={1,4,12};
   for(int f=0;f<3;f++)for(int k=0;k<M;k++){
    int q=f*M+k;
    printf("%d\t%d\t%d\t%d\t%d\t%s\t%d\t%.6f\t%.6f\t%.8f\t%.8f\t%.8f\n",
     it,h,probe,mult[f],signal,row[k].label,n,row[k].e,mult[f]*row[k].amp[probe-1],
     double(count[q])/n,double(early[q])/n,double(count[q]-early[q])/n);
   }
  }
  fflush(stdout);
 }
}

#endif
