// Illustrative threshold challenge, no reset before the first crossing.
// Units: nS, mV, pF, ms and pA. Only compare within each coupled trial.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;
struct Cell {double rest, threshold, R, tau;};
const Cell cells[]={{-79.25,-43.77,102.88,18.55},{-75.51,-40.3,143.26,18.79},{-73.62,-41.32,143.03,21.25}};
constexpr int NC=3, NE=4, NEQ=NC*(NE+1);
const double leak[]={1.,1.5,2.2};
const double rev[]={-85,-68,-53,-40};
double wave(double t,double a,double b){
 if(t<=0)return 0;
 double tp=log(b/a)/(1/a-1/b);
 return (exp(-t/b)-exp(-t/a))/(exp(-tp/b)-exp(-tp/a));
}
double quantile(vector<double> a,double q){
 sort(a.begin(),a.end());
 return a[(int)(q*a.size())];
}

int main(int argc,char**argv){
 if(argc!=6)return 1;
 int start=atoi(argv[1]),stop=atoi(argv[2]),n=atoi(argv[3]);
 double dt=atof(argv[4]);int seed=atoi(argv[5]);
 if(n<100 || dt<=0 || dt>.5)return 2;
 printf("profile\tcell\tbackground\tthreshold\tlag\tpeakG\tdecay\tnoise\tnoise_tau\tpulse_tau\tgain\treversal\tdeflection\tweak_drive\tstrong_drive\tweak0\tweakG\tstrong0\tstrongG\tfixed0\tfixedG\tfixed_strong0\tfixed_strongG\tn\n");
 for(int it=start;it<stop;++it){
  mt19937_64 rng(23112026ULL+it*100069ULL);
  auto u=[&](){return generate_canonical<double,53>(rng);};
  int which=it%3, potassium=(it/3)%2;
  Cell c=cells[which];double g=1000./c.R,C=c.tau*g,vt=c.threshold+6*(u()-.5);
  double lag=-4+13*u(),gp=2+24*u(),tau=4+16*u(),sig=16+69*u(),corr=1+5*u(),et=2+6*u();
  double rho=exp(-dt/corr),sd=sig*sqrt(1-rho*rho);
  double rest[NC];for(int j=0;j<NC;j++)rest[j]=(c.rest+(leak[j]-1)*(potassium?-95:c.rest))/leak[j];
  struct Step{double a[NC][2],b[NC][2],pulse,inh;};
  vector<Step> coeff;
  for(double t=-8+dt*.5;t<32;t+=dt){
    Step st;st.pulse=wave(t,.55,et);st.inh=gp*wave(t-lag,.45,tau);
    for(int j=0;j<NC;j++)for(int k=0;k<2;k++){
      double total=g*leak[j]+k*st.inh;
      st.a[j][k]=exp(-dt*total/C);st.b[j][k]=(1-st.a[j][k])/total;
    }
    coeff.push_back(st);
  }
  // With prescribed conductance, voltage before first spike is affine in
  // injected current. Compute the critical pulse on each noise trajectory.
  vector<array<double,NEQ>> trials(n+n/2);
  double defl[NC][NE]={};
  rng.seed(84611ULL+it*7919ULL+seed*27000011ULL);
  normal_distribution<double> gauss;
  for(int tr=-1;tr<(int)trials.size();tr++){
    double shift[NC][2]={},response[NC][2]={},block[NC]={};
    array<double,NEQ> cut;cut.fill(1e9);
    double noise=tr<0?0:gauss(rng)*sig;
    for(const Step& st:coeff){
      if(tr>=0)noise=rho*noise+sd*gauss(rng);
      for(int j=0;j<NC;j++){
        for(int k=0;k<2;k++){
          auto A=st.a[j][k],B=st.b[j][k];
          shift[j][k]=A*shift[j][k]+B*noise;
          response[j][k]=A*response[j][k]+B*st.pulse;
        }
        block[j]=st.a[j][1]*block[j]+st.b[j][1]*st.inh;
        if(tr<0)for(int e=0;e<NE;e++)defl[j][e]=max(defl[j][e],fabs(block[j]*(rev[e]-rest[j])));
        if(st.pulse==0){
          // A spike before the cue is a response error, never a successful veto.
          int idx=j*(NE+1);
          if(rest[j]+shift[j][0]>=vt)cut[idx]=0;
          for(int e=0;e<NE;e++)if(rest[j]+shift[j][1]+block[j]*(rev[e]-rest[j])>=vt)cut[idx+1+e]=0;
          continue;
        }
        int idx=j*(NE+1);double distance=vt-rest[j];
        cut[idx]=min(cut[idx],(distance-shift[j][0])/response[j][0]);
        for(int e=0;e<NE;e++){
          auto &v=cut[idx+1+e];
          v=min(v,(distance-shift[j][1]-block[j]*(rev[e]-rest[j]))/response[j][1]);
        }
      }
    }
    if(tr>=0)trials[tr]=cut;
  }
  double weak[NC],strong[NC];
  for(int j=0;j<NC;j++){
    vector<double> bank;
    for(int tr=n;tr<(int)trials.size();tr++)bank.push_back(trials[tr][j*(NE+1)]);
    weak[j]=quantile(bank,.50);strong[j]=quantile(bank,.95);
    for(int e=0;e<NE;e++){
      int yes[8]={};
      for(int tr=0;tr<n;tr++){
        auto &t=trials[tr];
        for(int k=0;k<2;k++){
          double threshold=t[j*(NE+1)+(k?e+1:0)];
          yes[k]+=threshold<=weak[j];yes[k+2]+=threshold<=strong[j];
          yes[k+4]+=threshold<=weak[0];yes[k+6]+=threshold<=strong[0];
        }
      }
      printf("%d\t%d\t%d\t%.5f\t%.5f\t%.5f\t%.5f\t%.5f\t%.5f\t%.5f\t%.2f\t%.1f\t%.6f\t%.5f\t%.5f",it,which,potassium,vt,lag,gp,tau,sig,corr,et,leak[j],rev[e],defl[j][e],weak[j],strong[j]);
      for(int m:yes)printf("\t%.7f",double(m)/n);
      printf("\t%d\n",n);
    }
  }
  fflush(stdout);
 }
 return 0;
}
