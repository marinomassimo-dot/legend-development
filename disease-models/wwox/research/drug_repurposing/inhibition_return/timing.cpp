// Coupled experiments at the original resting point. Read the calibrated drives.
// Rescale the inhibitory waveform and change its onset on identical trajectories.
#define main initial_grid
#include "veto.cpp"
#undef main
#include <fstream>
#include <sstream>
#include <string>
#ifdef IR_FINE
constexpr int NF=2,NS=25;
const double fraction[]={0,.61,1};
const double onset[]={-3,-2.95,-2.5,-2,0,.05,.5,1,3,3.05,3.5,4};
#else
constexpr int NF=6;
constexpr int NS=19; // one null, three timings by six strengths
const double fraction[]={0,.25,.47,.5,.61,.75,1};
const double onset[]={-3,0,3};
#endif
struct Coeff {double a[NS],b[NS],inh[NS],ex;};
int main(int argc,char**argv){
 if(argc!=6)return 1;
 ifstream table(argv[1]);string line;getline(table,line);
 int start=atoi(argv[2]),stop=atoi(argv[3]),n=atoi(argv[4]),seed=atoi(argv[5]);
 if(!table||stop<=start||n<=100)return 2;
 printf("profile\tcell\tlag\tfraction\trev\tp_weak\tp_strong\tn\n");
 const double dt=.05;
 while(getline(table,line)){
  istringstream row(line);
  int it,which,bg;
  double vt,old_lag,gp,tau,sig,corr,et,gain,E,defl,weak,strong;
  row>>it>>which>>bg>>vt>>old_lag>>gp>>tau>>sig>>corr>>et>>gain>>E>>defl>>weak>>strong;
  if(!row)return 3;
  if(it>=stop)break;
  if(it<start||bg||gain!=1||E!=-85)continue;
  const auto c=cells[which];double g=1000./c.R,C=c.tau*g,dist=vt-c.rest;
  vector<Coeff> coeff;
  for(double t=-8+dt*.5;t<32;t+=dt){
    Coeff z;z.ex=wave(t,.55,et);
    for(int s=0;s<NS;s++){
      z.inh[s]=s?gp*fraction[1+(s-1)%NF]*wave(t-onset[(s-1)/NF],.45,tau):0;
      z.a[s]=exp(-dt*(g+z.inh[s])/C);
      z.b[s]=(1-z.a[s])/(g+z.inh[s]);
    }
    coeff.push_back(z);
  }
  mt19937_64 rng(611093ULL+it*4079ULL+seed*27000011ULL);
  normal_distribution<double> gauss;
  double rho=exp(-dt/corr),sd=sig*sqrt(1-rho*rho);
  int count[NS][NE][2]={};
  for(int tr=0;tr<n;tr++){
    double shift[NS]={},response[NS]={},block[NS]={};
    double peak[NS][NE][2]={},noise=sig*gauss(rng);
    for(const Coeff& z:coeff){
      noise=rho*noise+sd*gauss(rng);
      for(int s=0;s<NS;s++){
         shift[s]=z.a[s]*shift[s]+z.b[s]*noise;
         response[s]=z.a[s]*response[s]+z.b[s]*z.ex;
         block[s]=z.a[s]*block[s]+z.b[s]*z.inh[s];
         double v=shift[s]+response[s]*weak,v2=shift[s]+response[s]*strong;
         for(int e=0;e<NE;e++){
           double h=block[s]*(rev[e]-c.rest);
           peak[s][e][0]=max(peak[s][e][0],v+h);
           peak[s][e][1]=max(peak[s][e][1],v2+h);
         }
      }
    }
    for(int s=0;s<NS;s++)for(int e=0;e<NE;e++)for(int j=0;j<2;j++)count[s][e][j]+=peak[s][e][j]>=dist;
  }
  for(int s=0;s<NS;s++)for(int e=0;e<NE;e++)
#ifdef IR_FINE
   printf("%d\t%d\t%.2f\t%.2f\t%.0f\t%.8f\t%.8f\t%d\n",it,which,s?onset[(s-1)/NF]:0,s?fraction[1+(s-1)%NF]:0,rev[e],1.*count[s][e][0]/n,1.*count[s][e][1]/n,n);
#else
   printf("%d\t%d\t%.1f\t%.2f\t%.0f\t%.8f\t%.8f\t%d\n",it,which,s?onset[(s-1)/NF]:0,s?fraction[1+(s-1)%NF]:0,rev[e],1.*count[s][e][0]/n,1.*count[s][e][1]/n,n);
#endif
  fflush(stdout);
 }
 return 0;
}
