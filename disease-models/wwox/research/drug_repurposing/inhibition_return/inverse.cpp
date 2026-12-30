// Pre-event calibration and comparisons given identical voltage loss.
// Partial restoration labels refer to variables. No drug-response model.
#define main initial_grid
#include "veto.cpp"
#undef main
#include <fstream>
#include <sstream>
#include <string>
using namespace std;

struct Measure {
 int count=0,early=0,before5=0,before15=0;
 double latency=0;
 void add(double t) {
  if(t>32)return;
  count++;
  if(t<0){early++;return;}
  before5+=t<=5;before15+=t<=15;latency+=t;
 }
 void print(int n) const {
  printf("\t%.7f\t%.7f\t%.7f\t%.7f\t%.5f",double(count)/n,double(early)/n,double(before5)/n,double(before15)/n,
         count>early?latency/(count-early):-1.);
 }
};
struct Step {double a,b;};
double peak(const vector<double>& w,double strength,double g,double C,double dt){
 double b=0,m=0;
 for(double z:w){
   double q=z*strength;
   double a=exp(-dt*(q+g)/C);
   b=a*b+(1-a)*q/(q+g);
   m=max(m,b);
 }
 return m;
}
int main(int argc,char**argv){
 if(argc!=7)return 1;
 ifstream table(argv[1]);string line;getline(table,line);
 int start=atoi(argv[2]),stop=atoi(argv[3]),n=atoi(argv[4]),seed=atoi(argv[5]);double dt=atof(argv[6]);
 if(!table||stop<=start||n<=100||dt<=0||dt>.2)return 2;
 printf("id\tcell\tlag\tstate\tsignal\tmodel\tn\tstep\tthreshold\tstart\tcalib_nS\tgaba_nS\terev\tb\tb15\thalf\tamp53\tamp76\tany\tpre\tby5\tby15\tlatency\n");
 const double e0=-67.013877,ec=-62.375231,vh=-53.2,eb=vh+.61*(e0-vh);
 const char* names[]={"none","base","a","b","c","cE","cG"};
 while(getline(table,line)){
  istringstream row(line);
  int it,which,bg;
  double vt,old_lag,gp,tau,sig,corr,et,gain,E;
  row>>it>>which>>bg>>vt>>old_lag>>gp>>tau>>sig>>corr>>et>>gain>>E;
  if(!row)return 3;
  if(it>=stop)break;
  if(it<start||bg||gain!=1||E!=-85)continue;
  const auto c=cells[which];double g=1000./c.R,C=c.tau*g;
  const int ns=lround(40/dt),nc=n/2;
  vector<double> ex(ns),noise(ns),time(ns);
  double rho=exp(-dt/corr),sd=sig*sqrt(1-rho*rho);
  for(int j=0;j<ns;j++){
   double t=-8+(j+.5)*dt;
   time[j]=t+.5*dt;ex[j]=wave(t,.55,et);
  }
  mt19937_64 rng(231103ULL+it*104729ULL+seed*27000011ULL);
  normal_distribution<double> gauss;
  auto trace=[&](){
   double value=gauss(rng)*sig;
   for(double &x:noise){value=rho*value+sd*gauss(rng);x=value;}
  };
  // Common random numbers in calibration. Bisection over monotonic AP probability.
  vector<float> bank(ns*nc);
  for(int k=0;k<nc;k++){
   trace();copy(noise.begin(),noise.end(),bank.begin()+k*ns);
  }
  double drive[2][3];
  for(int a=0;a<2;a++){
   double rest=c.rest+5*a;
   for(int s=0;s<2;s++){
    double lo=0,hi=300;
    vector<Step> coeff(ns);
    for(int z=0;z<19;z++){
     double mid=(lo+hi)*.5;
     for(int j=0;j<ns;j++){
       double total=g+mid*ex[j],decay=exp(-dt*total/C);
       coeff[j]={decay,(1-decay)/total};
     }
     int nhit=0;
     for(int k=0;k<nc;k++){
       double v=rest;
       for(int j=0;j<ns;j++){
        v=coeff[j].a*v+coeff[j].b*(bank[j+k*ns]+g*rest);
        if(v>=vt){nhit++;break;}
       }
     }
     if(nhit<nc*(s?.95:.5))lo=mid;else hi=mid;
    }
    drive[a][s]=(lo+hi)/2;
    if(hi>299.999||lo<.001)return 4;
   }
   drive[a][2]=drive[a][1]*1.2;
  }
  vector<double> test(ns);
  for(int j=0;j<ns;j++)test[j]=wave(time[j]-.5*dt,.45,tau);
  double ref=peak(test,gp,g,C,dt);
  auto solve=[&](double z){
    double lo=0,hi=gp;
    for(int a=0;a<40;a++){
      double m=(hi+lo)/2;
      if(peak(test,m,g,C,dt)<z)lo=m;else hi=m;
    }
    return (hi+lo)/2;
  };
  double ga=solve(ref*.61),gc=solve(ref*.61*(e0-vh)/(ec-vh));
  double strengths[]={0,gp,ga,gp,gc,gc,gp};
  double revs[]={e0,e0,e0,eb,ec,e0,ec};
  for(double lag:{-3.,0.,3.}){
    for(int a=0;a<3;a++)for(int s=0;s<3;s++){
      // Original, depolarized fixed drive, depolarized recalibrated drive.
      double rest=c.rest+5*(a!=0),ip=drive[a==2][s];
      struct Coeff {double A[8],B[8],D[8];};
      vector<Coeff> q(ns);
      for(int j=0;j<ns;j++){
       double w=wave(time[j]-.5*dt-lag,.45,tau);
       for(int z=0;z<7;z++){
        double h=strengths[z]*w,total=g+h+ip*ex[j];
        q[j].A[z]=exp(-dt*total/C);
        q[j].B[z]=(1-q[j].A[z])/total;
        q[j].D[z]=q[j].B[z]*(g*rest+h*revs[z]);
       }
      }
      Measure m[7];
      rng.seed(444111ULL+it*9173ULL+seed*28000021ULL);gauss.reset();
      for(int k=0;k<n;k++){
       trace();
       double v[7],timehit[7];fill_n(v,7,rest);fill_n(timehit,7,99.);
       int left=7;
       for(int j=0;j<ns&&left;j++){
        auto &z=q[j];
        for(int p=0;p<7;p++){
          v[p]=v[p]*z.A[p]+noise[j]*z.B[p]+z.D[p];
          if(v[p]>=vt && timehit[p]>32){timehit[p]=time[j];left--;}
        }
       }
       for(int p=0;p<7;p++)m[p].add(timehit[p]);
      }
      for(int p=0;p<7;p++){
        double h=strengths[p],e=revs[p],b=peak(test,h,g,C,dt);
        printf("%d\t%d\t%.0f\t%d\t%d\t%s\t%d\t%.3f\t%.6f\t%.6f\t%.6f\t%.6f\t%.6f\t%.8f\t%.8f\t%.8f\t%.6f\t%.6f",
                it,which,lag,a,s,names[p],n,dt,vt,rest,ip,h,e,b,peak(test,h,g*1.5,C,dt),peak(test,h,.5*g,C,dt),b*(e-vh),b*(e+76));
        m[p].print(n);puts("");
      }
    }
  }
  fflush(stdout);
 }
 return 0;
}
