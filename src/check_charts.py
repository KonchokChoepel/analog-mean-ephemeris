"""The 2,500-chart test: cast charts by hand from the printed sheets at random moments, 1950-2080, in
random time zones (each civil day beginning at 18:00 local), and compare with the Swiss Ephemeris.

Each body's heliocentric degree is read off its own sheet by the printed rule, the share of the month
gone, (day - 1) / days in the month x 30 (the Nodes count down: day / days x 30); the planets go through
the Heliomeridial Bridge, the Moon through the Heliomeridial Chart's Moon tables.

  python3 check_charts.py PATH/TO/heliomeridial/src      (needs pyswisseph, matplotlib)
"""
import os, sys, math, random, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
AE, HM = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (HERE, sys.argv[1])
RULE = sys.argv[3] if len(sys.argv) > 3 else 'less1'
MOON = 'tables'
SUNRULE = sys.argv[5] if len(sys.argv) > 5 else 'prop'
sys.path[:0] = [AE, HM]
import swisseph as swe
import engine2 as E, ledger as Lg
from heliomeridial_bridge import lookup as bridge
import heliomeridial_chart as C
F = swe.FLG_MOSEPH
def wrap(x): return (x + 180) % 360 - 180
S = {s['code']: s for s in E.all_sheets()}
class Led(Lg.Ledger):
    """the printed ledger, run backwards past year 1 with the same rules (years 0, -1, ...)"""
    def __init__(self, s, back=dt.date(1945,1,1)):
        super().__init__(s, until=dt.date(2090,1,1))
        d = s['des']; A = s['start']['hour'] - 1; base = s['start']['k'] if self.slow else s['start']['date'].toordinal()
        y = 0; pre = []; ph = []
        while True:
            A -= E.year_hours(d, y); u = base + A//24
            pre.append(u); ph.append(A % 24 + 1)
            date = self.bdate(u) if self.slow else dt.date.fromordinal(u)
            if date < back: break
            y -= 1
        self.starts = pre[::-1] + self.starts; self.hours = ph[::-1] + self.hours
LED = {c: Led(S[c]) for c in ('DD','FF','EE','CC','BB','AA','HH','GD')}
SIGN0 = {b: E.EXALT[b] // 30 for b in 'FECBAH'}
def read(code, civ):
    y, box, m, day, ic = LED[code].locate(civ)
    ml = LED[code].months[m-1] + (1 if ic else 0)
    return m, day, ml
def share(day, ml):
    return ((day - 1) if RULE == 'less1' else (day - 0.5)) / ml * 30
def sheet_deg(b, civ):
    m, day, ml = read(b+b, civ)
    if b == 'D': return 30*((m-1) % 12) + (day - 1 if SUNRULE == 'deg' else (day-1)/ml*30)
    if b == 'H': return 30*((SIGN0['H'] - (m-1)) % 12) + 30 - share(day, ml)
    return 30*((SIGN0[b] + m - 1) % 12) + share(day, ml)
SWE = {'F': swe.MERCURY, 'E': swe.VENUS, 'C': swe.MARS, 'B': swe.JUPITER, 'A': swe.SATURN}
NAME = {'F':'Mercury','E':'Venus','C':'Mars','B':'Jupiter','A':'Saturn'}
random.seed(2500)
N = 2500
helio = {b: [] for b in 'DFECBAH'}; right = {k: 0 for k in 'DGFECBAH'}; allr = 0
for _ in range(N):
    Y0 = int(__import__('os').environ.get('Y0', 1950)); day = dt.date(Y0,1,1) + dt.timedelta(days=random.randrange((dt.date(2080,12,31)-dt.date(Y0,1,1)).days))
    zone = random.randint(-10, 12); clock = random.uniform(0, 24)
    civ = day + dt.timedelta(days=1) if clock >= 18 else day
    h = (clock - 18) % 24
    ut = clock - zone
    jd = swe.julday(day.year, day.month, day.day, 0) + ut/24
    ok = True
    sun_t = swe.calc_ut(jd, swe.SUN, F)[0][0]
    sd = sheet_deg('D', civ); helio['D'].append(wrap(sd - sun_t)); r = int(sd//30) == int(sun_t//30); right['D'] += r; ok &= r
    earth = (sd + 180) % 360
    for b in 'FECBA':
        hel_t = swe.calc_ut(jd, SWE[b], F | swe.FLG_HELCTR)[0][0]; geo_t = swe.calc_ut(jd, SWE[b], F)[0][0]
        hs = sheet_deg(b, civ) % 360; helio[b].append(wrap(hs - hel_t))
        sep = (round(hs) - earth) % 360
        g = (round(hs) + round(bridge(NAME[b], sep, int(round(hs) % 360 // 30)))) % 360
        r = int(g//30) == int(geo_t//30); right[b] += r; ok &= r
    nd = sheet_deg('H', civ) % 360; node_t = swe.calc_ut(jd, swe.MEAN_NODE, F)[0][0]
    helio['H'].append(wrap(nd - node_t)); r = int(nd//30) == int(node_t//30); right['H'] += r; ok &= r
    moon, _ = C.moon_by_hand(round(sd) % 360, day, clock, zone)   # the Moon tables' own counts, as printed
    moon_t = swe.calc_ut(jd, swe.MOON, F)[0][0]
    r = int(moon % 360 // 30) == int(moon_t // 30); right['G'] += r; ok &= r
    allr += ok
import statistics as st
print(f"rule: {RULE}, Moon: {MOON}, Sun: {SUNRULE}")
print("body      mean helio err   |err| median   right sign")
nm = dict(D='Sun', G='Moon', F='Mercury', E='Venus', C='Mars', B='Jupiter', A='Saturn', H='Node')
for b in 'DGFECBAH':
    if b in helio:
        e = helio[b]; print(f"{nm[b]:8s}  {st.mean(e):+7.2f}°        {st.median(abs(x) for x in e):5.2f}°      {100*right[b]/N:5.1f}%")
    else: print(f"{nm[b]:8s}  {'':24s}         {100*right[b]/N:5.1f}%")
print(f"all eight right: {100*allr/N:.1f}%")
