"""Dylan rules v1 (PREREGISTRATION_v1.md): liquidity sweeps first, own liquidation heat map, crowd-mood filter. UNPROVEN."""
import json,math
from bisect import bisect_right,bisect_left
H,D=3600,86400
STEP=.001
class Heat:
    """Estimated liquidations still waiting at each price. A model from open interest, not observed positions."""
    def __init__(s,bars,oi):
        s.snap={};px={b[0]:b for b in bars};book={1:{},-1:{}};scale=1.0;prev=None
        k=lambda p:int(math.log(p)/STEP)
        for t,o,*_ in oi:                       # OI stamped t belongs to the candle that closed at t
            b=px.get(t-H)
            if b is None or not o: continue
            lo,hi=k(b[3]),k(b[2])
            for q in [q for q in book[1] if q>=lo]: del book[1][q]
            for q in [q for q in book[-1] if q<=hi]: del book[-1][q]
            if prev:
                if o<prev: scale*=o/prev
                else:
                    n=(o-prev)*b[4]/2/4/scale
                    for lev in(10,25,50,100):
                        a=k(b[4]*(1-1/lev+.005));z=k(b[4]*(1+1/lev-.005))
                        book[1][a]=book[1].get(a,0)+n;book[-1][z]=book[-1].get(z,0)+n
            prev=o
            if t%D==10*H:
                c=k(b[4]);s.snap[t]=(c,{q:v for q,v in book[1].items() if q>c-90},{q:v for q,v in book[-1].items() if q<c+90})
    def ratio(s,t,side,lo,hi):
        x=s.snap.get(t)
        if not x: return None
        c,L,S=x;book=L if side>0 else S;k=lambda p:int(math.log(p)/STEP)
        a,z=k(lo),k(hi);near=[abs(c-q) for q in()]
        tot=sum(v for q,v in book.items() if 5<=abs(q-c)<=80)/76
        return (sum(v for q,v in book.items() if a<=q<=z)/(z-a+1))/tot if tot>0 else None
class Mood:
    """Positive = crowd is fearful or short (contrarian bullish); negative = crowd is greedy or long."""
    def __init__(s,fund,met,fng):
        s.f=fund;s.ft=[r[0] for r in fund];s.m=[r for r in met if r[2]];s.mt=[r[0] for r in s.m];s.g=fng;s.gt=[r[0] for r in fng]
    @staticmethod
    def z(x,ref):
        if len(ref)<30: return None
        m=sum(ref)/len(ref);sd=math.sqrt(sum((a-m)**2 for a in ref)/len(ref));return max(-3,min(3,(x-m)/sd)) if sd else 0
    def at(s,t):
        out=[];i=bisect_right(s.ft,t)
        if i>=270: v=[r[1] for r in s.f[i-270:i]];out.append(-s.z(sum(v[-9:])/9,[sum(v[j:j+9])/9 for j in range(0,262)]))
        i=bisect_right(s.mt,t);j=bisect_left(s.mt,t-90*D)
        if i-j>500 and t-s.mt[i-1]<2*D: out.append(-s.z(s.m[i-1][2],[r[2] for r in s.m[j:i:8]]))
        i=bisect_right(s.gt,t)
        if i: out.append((50-s.g[i-1][1])/25)
        return sum(out)/len(out) if len(out)>=2 else None
def zones(bars,i,d3):
    """bars[:i] are closed. Returns zones for the next 24h."""
    w=bars[i-168:i];p=bars[i-1][4];out=[]
    for s in(1,-1):
        g=(lambda b:b[3]) if s>0 else (lambda b:b[2]);pick=min if s>0 else max
        for name,n in(('3-day',72),('7-day',168)):
            x=pick(g(b) for b in w[-n:])
            if not any(z['kind']=='sweep' and z['side']==s and z['line']==x for z in out):
                a,b=x*(1-s*.012),x*(1-s*.001);out.append(dict(kind='sweep',why=f'sweep of the {name} '+('low' if s>0 else 'high'),side=s,line=x,lo=min(a,b),hi=max(a,b)))
        for q in d3[-10:]:
            _,o,h,l,c,_=q;tip=l if s>0 else h;base=min(o,c) if s>0 else max(o,c);wick=s*(base-tip)
            if wick>=.03*p and wick>abs(c-o):
                later=[b for b in bars[max(0,i-800):i] if b[0]>=q[0]+3*D]
                if all(s*(g(b)-tip)>0 for b in later):
                    m=tip+s*wick/2
                    if s*(p-m)>0: out.append(dict(kind='wick',why='3-day wick fill',side=s,line=None,lo=min(tip,m),hi=max(tip,m)))
        lo=min(range(168),key=lambda j:w[j][3]);hi=max(range(168),key=lambda j:w[j][2]);L,Hh=w[lo][3],w[hi][2]
        if (s>0)==(lo<hi):
            f=(lambda r:Hh-r*(Hh-L)) if s>0 else (lambda r:L+r*(Hh-L));a,b=f(.618),f(.786)
            if s*(p-a)>0: out.append(dict(kind='fib',why='0.618 to 0.786 of the 7-day leg',side=s,line=None,lo=min(a,b),hi=max(a,b)))
    return out
def signals(bars,start,heat=None,mood=None):
    from dylan_rules import resample
    D3=resample(bars,3*D);dt=[x[0] for x in D3];out=[];act=[]
    for i in range(800,len(bars)):
        t,o,h,l,c,_=bars[i]
        if t<start: continue
        if t%D==10*H or not act and t%D==10*H:
            d3=D3[:bisect_right(dt,t-3*D)];w=bars[i-168:i]
            act=[dict(z,t0=t,on=False,ext=None,rng=(min(b[3] for b in w),max(b[2] for b in w)),heat=heat.ratio(t,z['side'],z['lo'],z['hi']) if heat else None) for z in zones(bars,i,d3)]
        for z in list(act):
            s=z['side'];near=z['hi'] if s>0 else z['lo'];far=z['lo'] if s>0 else z['hi'];x=l if s>0 else h
            if not z['on']:
                if s*(near-x)<0: continue
                z['on']=True;z['ext']=x
            z['ext']=min(z['ext'],x) if s>0 else max(z['ext'],x)
            if s*(far*(1-s*.01)-c)>0: act.remove(z);continue
            ok=s*(c-z['line'])>0 if z['kind']=='sweep' else s*(c-(bars[i-1][2] if s>0 else bars[i-1][3]))>0
            if not ok: continue
            stop=z['ext']*(1-s*.003);r=s*(c-stop)/c
            if not 0<r<=.03: continue
            opp=z['rng'][1] if s>0 else z['rng'][0]
            fin=opp if s*(opp-c)/c>1.5*r else c*(1+s*3*r)
            out.append(dict(i=i,t=t+H,side=s,ref=c,stop=stop,first=0,final=fin,swept=z['kind']=='sweep',score=0,adx=0,kind=z['kind'],why=z['why'],heat=z['heat'],mood=mood.at(t+H) if mood else None,ranging=True));act.remove(z)
    return out
