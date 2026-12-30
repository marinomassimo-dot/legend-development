// Evaluate each reversal with the same noise path by finding the
// minimum reversal for a first crossing. See reserve_design.md.
#define CONTACT_LIBRARY
#include "rebuilt.cpp"
struct Point{double a,b,d,inv;};
struct State{int contacts,length,signal;};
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
 double after[2][4]={{.291217,.272986,.194472,.210421},{.746592,.671666,.532623,.737076}};
 double b[3][4];
 const double e0=-67.013877,e=-62.375231,dt=.1,increment=1.2821482,rt=8.314462618*310.15/96485.33212*1000;
 for(int h=0;h<3;h++){
  double g=1000./cells[h].R,C=cells[h].tau*g;
  for(int j=0;j<4;j++)b[h][j]=fit(after[mode][j],e,g,C);
 }
 const int M=12;
 State row[M];int num=0;
 for(int mult:{1,4,12})for(int duration:{0,1})for(int signal:{0,1})row[num++]={mult,duration,signal};
 vector<double> volt;
 for(int level=0;level<=4;level++){
    double mix=e+(e0-e)*level/4.;
    for(int load=0;load<=8;load++)volt.push_back(rt*log(exp(mix/rt)+(increment*load/8)/135.));
 }
 vector<double> sorted_volt=volt; sort(sorted_volt.begin(),sorted_volt.end());
 getline(table,line);
 printf("id\tprobe\tcontacts\tlength\tdrive\tfraction\tload\tE\tn\tany\tpre\n");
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
  for(int probe:{1,4}){
   double lead=8+(probe-1)*20;int ns=lround((lead+15)/dt);
   mt19937_64 rng(41171ULL+it*20231ULL+seed*27000011ULL);
   normal_distribution<double> gauss;
   vector<array<Point,M>> z(ns);
   for(int k=0;k<M;k++){
    double slope=0;
    for(int j=0;j<ns;j++){
     double t=(j+.5)*dt-lead,exc=drives[it][row[k].signal]*wave(t,.55,et),q=0;
     for(int s=0;s<probe;s++)q+=b[h][s]*wave(t+3+(probe-s-1)*20,.45,row[k].length?23.6:14.4);
     q*=row[k].contacts;
     double total=g+exc+q;auto &d=z[j][k];
     d.a=exp(-dt*total/C);d.b=(1-d.a)/total;
     d.d=d.b*(g*c.rest+q*e);
     slope=slope*d.a+q*d.b;
     d.inv=slope>0?1/slope:0;
    }
   }
   int count[M][46]={},early[M][46]={};
   for(int u=0;u<n;u++){
    double v[M],best[M];fill_n(v,M,c.rest);fill_n(best,M,1e8);
    double noise=gauss(rng)*sig;
    for(int j=0;j<ns;j++){
     noise=rho*noise+sd*gauss(rng);
     for(int k=0;k<M;k++){
      auto d=z[j][k];
      v[k]=v[k]*d.a+d.b*noise+d.d;
      double req=d.inv?(vt-v[k])*d.inv:(v[k]>=vt?-1e8:1e8);
      best[k]=min(best[k],req);
     }
     if(j==lround(lead/dt)-2)for(int k=0;k<M;k++)
       early[k][lower_bound(sorted_volt.begin(),sorted_volt.end(),best[k]+e)-sorted_volt.begin()]++;
    }
    for(int k=0;k<M;k++)
      count[k][lower_bound(sorted_volt.begin(),sorted_volt.end(),best[k]+e)-sorted_volt.begin()]++;
   }
   for(int k=0;k<M;k++){
    for(int j=1;j<45;j++){count[k][j]+=count[k][j-1];early[k][j]+=early[k][j-1];}
    for(int j=0;j<45;j++){
      int at=lower_bound(sorted_volt.begin(),sorted_volt.end(),volt[j])-sorted_volt.begin();
      printf("%d\t%d\t%d\t%d\t%d\t%.3f\t%.3f\t%.6f\t%d\t%d\t%d\n",it,probe,row[k].contacts,row[k].length,row[k].signal,(j/9)*.25,(j%9)*.125,volt[j],n,count[k][at],early[k][at]);
    }
   }
  }
  fflush(stdout);
 }
}
