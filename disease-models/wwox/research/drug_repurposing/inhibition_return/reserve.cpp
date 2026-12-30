// Affine reconstruction of the IR8 firing contrast for a continuum of E values.
// Use the same input trajectories. Output cumulative counts only.
#define main initial_grid
#include "veto.cpp"
#undef main
#include <fstream>
#include <sstream>
#include <map>
#include <string>
using namespace std;

double erev(double delta){
 return 8.314462618*310.15/96485.33212*1000*log((10.2+delta+3*pow(10.,-.017))/135);
}
int main(int argc,char **argv){
 if(argc!=9)return 1;
 ifstream table(argv[1]),reference(argv[2]);
 int start=atoi(argv[3]),stop=atoi(argv[4]),n=atoi(argv[5]),seed=atoi(argv[6]);double dt=atof(argv[7]);
 int unit=atoi(argv[8]);
 if(!table||!reference||stop<=start||n<=100||dt<=0||dt>.2)return 2;
 string line;
 getline(reference,line);
 map<int,array<double,2>> drives;
 while(getline(reference,line)){
  istringstream input(line);
  int it,which,l,a,s,n0;
  string model;
  double step,vt,v,ip;
  input>>it>>which>>l>>a>>s>>model>>n0>>step>>vt>>v>>ip;
  if(!input)return 3;
  if(it>=stop)break;
  if(l!=-3||a||s==1||model!="none"||it<start)continue;
  drives[it][s/2]=ip;
 }
 double late[]={.514641,.415418,.358180,.322851};
 if(unit){
   double alt[]={1.350192,1.058989,.958843,1.345889};
   copy(alt,alt+4,late);
 }
 for(double& h:late)h/=unit?1.632220:.845067;
 auto area=[](double t){
  double rise=.45; double peak=log(t/rise)/(1/rise-1/t);
  return (t-rise)/(exp(-peak/t)-exp(-peak/rise));
 };
 vector<double> extra={2.2*(area(23.6)/area(14.4)-1)};
 for(int j=0;j<=200;j++)extra.push_back(j*.01);
 sort(extra.begin(),extra.end());
 vector<double> volt;
 for(double z:extra)volt.push_back(erev(z));
 struct Coeff{double a,b,d,inv;};
 getline(table,line);
 printf("id\tprobe\tlag\tdrive\tdelta\tE\tn\tany\tpre\n");
 while(getline(table,line)){
  istringstream input(line);
  int it,which,bg;
  double vt,old_lag,gp,tau,sig,corr,et,gain,E;
  input>>it>>which>>bg>>vt>>old_lag>>gp>>tau>>sig>>corr>>et>>gain>>E;
  if(!input)return 4;
  if(it>=stop)break;
  if(it<start||bg||gain!=1||E!=-85)continue;
  if(!drives.count(it)||drives[it][0]<=0||drives[it][1]<drives[it][0])return 5;
  auto c=cells[which];double g=1000./c.R,C=c.tau*g;
  double rho=exp(-dt/corr),sd=sig*sqrt(1-rho*rho);
  for(int probe:{1,4}){
   double before=8+(probe-1)*20;
   int ns=lround((before+15)/dt);
   vector<Coeff> q[4];
   for(int t=0;t<4;t++){
    int lag=t/2==0?-3:0;
    double ip=drives[it][t%2],b=0;
    for(int j=0;j<ns;j++){
     double time=(j+.5)*dt-before;
     double exc=ip*wave(time,.55,et);
     double h=0;
     for(int a=0;a<probe;a++)h+=gp*late[a]*wave(time-lag+(probe-a-1)*20,.45,23.6);
     double total=g+h+exc;
     double decay=exp(-dt*total/C);
     double coeff=(1-decay)/total;
     b=b*decay+h*coeff;
     q[t].push_back({decay,coeff,coeff*(g*c.rest+h*erev(0)),b>0?1/b:0});
    }
   }
   mt19937_64 rng(41171ULL+it*20231ULL+seed*27000011ULL);
   normal_distribution<double> gauss;
   vector<int> all[4],pre[4];
   for(int t=0;t<4;t++){all[t].resize(volt.size()+1);pre[t].resize(volt.size()+1);}
   for(int i=0;i<n;i++){
    double y[4],best[4];
    fill_n(y,4,c.rest);fill_n(best,4,1e8);
    double noise=gauss(rng)*sig;
    for(int j=0;j<ns;j++){
      noise=rho*noise+sd*gauss(rng);
      for(int t=0;t<4;t++){
       auto z=q[t][j];
       y[t]=y[t]*z.a+noise*z.b+z.d;
       double d=z.inv?(vt-y[t])*z.inv:(y[t]>=vt?-1e8:1e8);
       best[t]=min(best[t],d);
      }
      if(j==lround(before/dt)-2)for(int t=0;t<4;t++)pre[t][lower_bound(volt.begin(),volt.end(),best[t]+erev(0))-volt.begin()]++;
    }
    for(int t=0;t<4;t++)all[t][lower_bound(volt.begin(),volt.end(),best[t]+erev(0))-volt.begin()]++;
   }
   for(int t=0;t<4;t++){
     int hit=0,bad=0;
     for(int j=0;j<(int)volt.size();j++){
      hit+=all[t][j];bad+=pre[t][j];
      printf("%d\t%d\t%d\t%d\t%.8f\t%.8f\t%d\t%d\t%d\n",it,probe,t/2==0?-3:0,t%2,extra[j],volt[j],n,hit,bad);
     }
   }
  }
  fflush(stdout);
 }
}
