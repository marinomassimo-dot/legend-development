"""Generate a data chart of paired model predictions. No observed clinical effect."""
from verify import home,read
from statistics import mean
def render():
    data=read('matched')
    assert len(data)==108
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="510" viewBox="0 0 1000 510" role="img" aria-labelledby="title desc">',
    '<title id="title">Does active lifetime matter when the pause is 40% shorter?</title>',
    '<desc id="desc">The dots are the mean of six simulated worst-window gains. Horizontal marks span the individual numerical streams. Half weight is a hypothetical timing test. No measured treatment effect.</desc>',
    '<rect width="1000" height="510" fill="#fafafa"/>',
    '<g fill="#183147" font-family="Arial, sans-serif">']
    def text(x,y,s,size=15,anchor='start',bold=False,col='#183147'):
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{col}" font-weight="{700 if bold else 400}">{s}</text>')
    def line(x1,x2,y,y2,c='#d8dfe3',w=1):
        svg.append(f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>')
    text(32,40,'Does active lifetime matter when the pause is 40% shorter?',25,bold=True)
    text(32,70,'Modeled cargo change in percentage points at half timing weight. Same histories and fixed rules within rows.',16)
    text(32,116,'Slots I / E',15,bold=True)
    text(146,116,'ON time',15,bold=True)
    for k,x0,title,target,color in [('I',245,'Minimum I gain',2,'#006c62'),('E',632,'Maximum E gain',.5,'#8e4230')]:
        text(x0,116,title,17,bold=True,col=color)
        points=[100*float(z[k])for z in data if z['weight']=='0.5']
        lo=min(0,min(points)-.1);hi=max(target*1.35,max(points)+.1)
        X=lambda u:round(x0+260*(u-lo)/(hi-lo),2)
        line(X(0),X(0),136,390)
        line(X(target),X(target),136,390,'#698394',2)
        text(X(target),411,('≥ 2.00' if k=='I' else '≤ 0.50'),14,'middle',True)
        for group,n in enumerate(['48','64']):
            for j,on in enumerate(['1','0.7','0.6']):
                y=158+128*group+j*42
                if k=='I':
                    if not j:text(32,y+4,n+' / 18',16,bold=True)
                    text(146,y+4,['Intact','70%','60%'][j],15)
                v=[100*float(t[k]) for t in data if t['weight']=='0.5'and t['on']==on and t['i']==n]
                assert len(v)==6
                line(X(lo),X(hi),y,y,'#e1e9ed')
                line(X(min(v)),X(max(v)),y,y,color,4)
                svg.append(f'<circle cx="{X(mean(v))}" cy="{y}" r="5" fill="{color}"/>')
                text(x0+325,y+5,f'{mean(v):+.3f}',15,'end',True,color)
    line(32,967,266,266)
    text(32,451,'Dots show means of six simulation streams. Short bars show their range. Vertical lines mark illustrative cutoffs.',15)
    text(32,478,'I = inhibitory. E = excitatory. Active time and reserve are model inputs. No WWOX drug effect was measured.',15)
    svg.append('</g></svg>')
    (home/'timing.svg').write_text('\n'.join(svg)+'\n')
if __name__=='__main__':render()
