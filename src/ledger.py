"""The year ledger of every sheet, and everything cut from it: date -> box, year starts, month starts."""
import math, datetime as dt, bisect
import engine2 as E

def nm_date(k): return dt.date.fromordinal(E.moon_month_starts()[k])
def lun_index(date): return E.moon_box(date.toordinal())
def box_word(s,plural=False):
    """what one box is on a slow sheet"""
    m=s.get('boxl',1) or 1
    if E.EMP: w={1:'GG month',3:'GG season',6:'GG half-year',12:'GG year'}[m]
    else: w={1:'New Moon',3:'season',6:'half-year',12:'Moon year'}[m]
    return w+('s' if plural else '')
def box_phrase(s):
    """'one New Moon', 'three New Moons, a season', ..."""
    m=s.get('boxl',1) or 1
    if E.EMP: return {1:'one month of cycle GG',3:'three months of cycle GG, a GG season',6:'six months of cycle GG, a GG half-year',12:'twelve months of cycle GG, a GG year'}[m]
    return {1:'one New Moon',3:'three New Moons, a season',6:'six New Moons, a half-year',12:'twelve New Moons, a Moon year'}[m]
def cross_off(s,gg=None):
    """when to cross off a box on a slow sheet"""
    m=s.get('boxl',1) or 1; ref=f' ({gg})' if gg else ''
    if E.EMP:
        return {1:'cross off a box on day 1 of every month of cycle GG',3:'cross off a box on day 1 of months 1, 4, 7 and 10 of cycle GG',
                6:'cross off a box on day 1 of months 1 and 7 of cycle GG',12:'cross off a box on day 1 of every year of cycle GG'}[m]
    return {1:f'cross off a box on the 1st of every month of the Moon sheet{ref}',3:f'cross off a box on the 1st of months 1, 4, 7 and 10 of the Moon sheet{ref}',
            6:f'cross off a box on the 1st of months 1 and 7 of the Moon sheet{ref}',12:f'cross off a box on the Moon sheet’s new year{ref}'}[m]

class Ledger:
    def __init__(self,s,until=dt.date(2140,1,1)):
        self.s=s; d=s['des']; self.d=d['d']; self.slow=s['slow']; self.m=s.get('boxl',1) or 1
        self.months=s['months']; self.cum=[0]
        for m in self.months: self.cum.append(self.cum[-1]+m)
        st=s['start']; A=st['hour']-1
        if self.slow:
            base=st['k']
        else:
            base=st['date'].toordinal()
        self.starts=[]; self.hours=[]; y=1
        while True:
            u=base+A//24
            self.starts.append(u); self.hours.append(A%24+1)
            date=self.bdate(u) if self.slow else dt.date.fromordinal(u)
            if date>until: break
            A+=E.year_hours(d,y); y+=1
    def bdate(self,u): return nm_date(u*self.m)
    def start_date(self,y):
        u=self.starts[y-1]; return self.bdate(u) if self.slow else dt.date.fromordinal(u)
    def unit_of(self,date): return lun_index(date)//self.m if self.slow else date.toordinal()
    def locate(self,date):
        """-> (own year, box in year, month, day-in-month, intercalary?)"""
        u=self.unit_of(date); i=bisect.bisect_right(self.starts,u)-1
        y=i+1; box=u-self.starts[i]+1; L=self.starts[i+1]-self.starts[i]
        assert 1<=box<=L and L in (self.d,self.d+1),(self.s['code'],date,box,L)
        if box==self.d+1:
            return y,box,len(self.months),self.months[-1]+1,True
        m=bisect.bisect_left(self.cum,box)   # month index 1-based
        return y,box,m,box-self.cum[m-1],False
    def is_tier_year(self,y): return any(y%N==0 for N,c in self.s['des']['tiers'])
    def month_start_dates(self,y):
        """real date on which each month of own year y begins"""
        out=[]
        for m in range(len(self.months)):
            u=self.starts[y-1]+self.cum[m]
            out.append(self.bdate(u) if self.slow else dt.date.fromordinal(u))
        return out
    def year_of(self,date): return self.locate(date)[0]
    def box_starts_in_year(self,Y):
        """slow sheets: (date, new-year?) for every box start in Gregorian year Y"""
        k=lun_index(dt.date(Y,1,1))//self.m; out=[]
        while True:
            k+=1; d=self.bdate(k)
            if d.year>Y: break
            out.append((d,k in self.starts))
        return out
    def year_starts_in(self,Y):
        out=[]
        for i,u in enumerate(self.starts):
            d=self.start_date(i+1)
            if d.year==Y: out.append((d,self.hours[i],i+1))
            if d.year>Y: break
        return out

# Folvasin year: the Solar sheet's own year count; year 1 of the Sun sheet (true equinox 2025) is 6912
_SUN=None
def sun_ledger():
    global _SUN
    if _SUN is None: _SUN=Ledger(E.sheet('DD'))
    return _SUN
def folvasin(date):
    L=sun_ledger()
    if date>=L.start_date(1): return 6911+L.year_of(date)
    s=L.s; d=s['des']; A=s['start']['hour']-1; base=s['start']['date'].toordinal(); y=0
    while True:                                # run the Solar ledger backwards (years 0, -1, ...)
        A-=E.year_hours(d,y)
        if base+A//24<=date.toordinal(): return 6911+y
        y-=1

def months_hold_until(s,maxy=20000):
    """first own year in which the apsidal month lengths would change (single planets only)"""
    code=s['code']; b=code[0]
    if code[0]!=code[1] or b not in E.ORBIT: return None
    base=s['months']; P=s['period']; d=s['des']['d']; p=s['des']['p']
    # reference: the months are computed for the epoch; find the first own year after it in which they change
    y0=sun_ledger().year_of(dt.date(2025,12,8)) if code=='DD' else Ledger(s).year_of(dt.date(2025,12,8))
    def at(n): return E.apsidal_months(b,d,p,E.EPOCH_JD+n*P)
    n=0
    while n<maxy:
        if at(n)!=base: return y0+n
        n+=1 if n<300 else 5
    return None
