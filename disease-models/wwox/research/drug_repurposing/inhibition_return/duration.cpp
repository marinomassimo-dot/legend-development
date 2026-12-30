// Time dependence at equal input, fixed chloride within each readout.
// Units ms mV pA pF nS and mM. Synaptic waveform is a proxy.
#define main initial_grid
#include "veto.cpp"
#undef main
#include <fstream>
#include <sstream>
#include <map>
#include <string>
using namespace std;
struct Params {
 double weak,strong;
};
struct Row { double decay,scale,erev,tonic;const double* sweeps; const char *label; };
struct Tally {
 int any=0,early=0,in5=0,in15=0;
 void add(double t){
  any+=t<=15.000001;
  early+=t<0;
  in5+=t>=0 && t<=5.000001;
  in15+=t>=0 && t<=15.000001;
 }
};
double area(double t){
 double r=.45; double p=log(t/r)/(1/r-1/t);
 return (t-r)/(exp(-p/t)-exp(-p/r));
}
double eion(double cl,double ph){
 return 8.314462618*310.15/96485.33212*1000*log((cl+3*pow(10.,ph))/135);
}
int main(int argc,char **argv){
 if(argc!=9)return 1;
 ifstream table(argv[1]),reference(argv[2]);
 int start=atoi(argv[3]),stop=atoi(argv[4]),n=atoi(argv[5]),seed=atoi(argv[6]);double dt=atof(argv[7]);
 int unit=atoi(argv[8]); // 0 for primary, 1 for the alternative voltage fit
 if(!table||!reference||stop<=start||n<=100||dt<=0||dt>.2)return 2;
 string line;
 getline(reference,line);
 map<int,Params> drives;
 while(getline(reference,line)){
  istringstream input(line);
  int it,which,l,a,s,n0;
  string model;
  double step,vt,v,ip;
  input>>it>>which>>l>>a>>s>>model>>n0>>step>>vt>>v>>ip;
  if(!input)return 3;
  if(it>=stop)break;
  if(l!=-3||a||model!="none"||it<start)continue;
  if(s==0)drives[it].weak=ip;
  if(s==2)drives[it].strong=ip;
 }
 double early[]={.845067,.462414,.420676,.304291},late[]={.514641,.415418,.358180,.322851};
 if(unit){
   double alt1[]={1.632220,1.397359,1.145533,1.156672};
   double alt2[]={1.350192,1.058989,.958843,1.345889};
   copy(alt1,alt1+4,early);copy(alt2,alt2+4,late);
 }
 const double norm=early[0];
 for(int j=0;j<4;j++){early[j]/=norm;late[j]/=norm;}
 const double shortD=14.4,longD=23.6,ratio=area(longD)/area(shortD);
 const double e0=eion(8,0),e=eion(10.2,-.017),eplus=eion(8+2.2*ratio,-.017);
 // Additional tonic sensitivity uses illustrative 0.60 and 1.12 nS, not inferred conductances.
 const Row row[]={
  {shortD,0,e0,0,early,"none"},{shortD,1,e0,0,early,"pre"},
  {shortD,1,e,0,late,"return"},{longD,1,e,0,late,"length"},
  {longD,1,eplus,0,late,"load"},{longD,1/ratio,e,0,late,"area"},
  {shortD,1,e0,0,late,"restored"},{longD,1,e0,0,late,"together"},
  {shortD,1,e,0,early,"stable"},{longD,1,eplus,0,early,"stableload"},
  {shortD,.5,e,0,late,"half"},{longD,.5,eplus,0,late,"halfload"},
  {shortD,1,e,.60,late,"tonic0"},{longD,1,eplus,1.12,late,"tonic1"},
  {shortD,0,e,.60,late,"tonic0only"},{longD,0,eplus,1.12,late,"tonic1only"}
 };
 const int M=sizeof(row)/sizeof(*row);
 struct Step {double A[M],B[M],D[M];};
 getline(table,line);
 printf("id\tcell\tprobe\tlag\tdrive\tarm\tn\tdt\tE\tpeak\tareaRatio\tany\tpre\tby5\tby15\n");
 while(getline(table,line)){
  istringstream input(line);
  int it,which,bg;
  double vt,old_lag,gp,tau,sig,corr,et,gain,E;
  input>>it>>which>>bg>>vt>>old_lag>>gp>>tau>>sig>>corr>>et>>gain>>E;
  if(!input)return 4;
  if(it>=stop)break;
  if(it<start||bg||gain!=1||E!=-85)continue;
  if(!drives.count(it)||drives[it].weak<=0||drives[it].strong<drives[it].weak)return 5;
  auto c=cells[which];double g=1000./c.R,C=c.tau*g;
  double rho=exp(-dt/corr),sd=sig*sqrt(1-rho*rho);
  for(int probe:{1,4}){
   double before=8+(probe-1)*20;
   int ns=lround((before+15)/dt);
   for(int lag:{-3,0})for(int signal:{0,1}){
    double ip=signal?drives[it].strong:drives[it].weak;
    vector<Step> coeff(ns);
    for(int j=0;j<ns;j++){
     double time=(j+.5)*dt-before;
     double exc=ip*wave(time,.55,et);
     for(int k=0;k<M;k++){
      auto p=row[k];double h=p.tonic;
      for(int a=0;a<probe;a++)h+=gp*p.scale*p.sweeps[a]*wave(time-lag+(probe-a-1)*20,.45,p.decay);
      double tot=g+h+exc;
      auto &d=coeff[j];d.A[k]=exp(-dt*tot/C);d.B[k]=(1-d.A[k])/tot;
      d.D[k]=d.B[k]*(g*c.rest+h*p.erev);
     }
    }
    mt19937_64 rng(41171ULL+it*20231ULL+seed*27000011ULL);
    normal_distribution<double> gauss;
    Tally m[M];
    for(int trial=0;trial<n;trial++){
     double v[M];int hit[M];
     for(int k=0;k<M;k++){
      v[k]=(c.rest*g+row[k].tonic*row[k].erev)/(g+row[k].tonic);
      hit[k]=ns;
     }
     double noise=gauss(rng)*sig;
     for(int j=0;j<ns;j++){
      noise=rho*noise+sd*gauss(rng);
      auto &z=coeff[j];
      for(int k=0;k<M;k++){
       v[k]=v[k]*z.A[k]+noise*z.B[k]+z.D[k];
       hit[k]=(v[k]>=vt && hit[k]==ns)?j:hit[k];
      }
     }
     for(int k=0;k<M;k++)if(hit[k]<ns)m[k].add((hit[k]+1)*dt-before);
    }
    for(int k=0;k<M;k++)printf("%d\t%d\t%d\t%d\t%d\t%s\t%d\t%.3f\t%.6f\t%.6f\t%.6f\t%.8f\t%.8f\t%.8f\t%.8f\n",it,which,probe,lag,signal,row[k].label,n,dt,row[k].erev,gp*row[k].scale*row[k].sweeps[probe-1],ratio,double(m[k].any)/n,double(m[k].early)/n,double(m[k].in5)/n,double(m[k].in15)/n);
   }
  }
  fflush(stdout);
 }
}
