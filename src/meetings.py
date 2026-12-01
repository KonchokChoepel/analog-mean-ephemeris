"""Meetings: when a body of the Invisible Planet Pack meets each visible body, read off the printed sheets.

A meeting is the box (the calendar day) in which the difference between the two sheets' degrees reaches
0, 90, 180 or 270: conjunction, square, opposition, square. Each degree is read by the one rule of every
sheet, (day - 1) / days in the month x 30 (the Nodes count down: day / days x 30). So a meetings table says
nothing the two sheets do not: it saves the subtraction, day after day.
"""
import datetime as dt
import engine2 as E, ledger as Lg

VISIBLE = ('D', 'F', 'E', 'C', 'B', 'A', 'H')          # Sun, Mercury, Venus, Mars, Jupiter, Saturn, Nodes
FAST = ('D', 'F', 'E', 'C')
ANGLES = (0, 90, 180, 270)
FAST_WINDOW = (dt.date(2026, 11, 1), dt.date(2028, 11, 1))     # the Date Finder's 24 months
SLOW_WINDOW = (dt.date(2026, 1, 1), dt.date(2126, 1, 1))       # the Lifetime Table's hundred years

_L = {}
def ledger(code):
    if code not in _L: _L[code] = Lg.Ledger(E.sheet(code), until=dt.date(2140, 1, 1))
    return _L[code]

_SEG = {}
def months_in(s, y):
    """the month-length rule for own year y: the months the sheet holds in that year (they move with the apsides;
    the back of each sheet says when, and the calibration page follows the same rule)"""
    code = s['code']
    if code not in _SEG:
        import export_web
        _SEG[code] = export_web.segments(s)
    return [m for yy, m in _SEG[code] if yy <= y][-1]

def month_day(s, y, box, ic):
    ms = months_in(s, y)
    if ic: return len(ms), ms[-1] + 1, ms[-1] + 1
    m = 1; acc = 0
    while box > acc + ms[m - 1]: acc += ms[m - 1]; m += 1
    return m, box - acc, ms[m - 1]

def degree(code, date):
    """a single body's degree on its own sheet, for the box dated `date`"""
    L = ledger(code); s = L.s
    y, box, _, _, ic = L.locate(date)
    m, day, ml = month_day(s, y, box, ic)
    b = code[0]
    if b == 'D': s0 = 0
    else: s0 = E.EXALT[b] // 30
    if b == 'H':                                     # backwards, the days counting down
        down = 0 if ic else ml - day + 1
        return (30 * ((s0 - (m - 1)) % 12) + 30 * down / ml) % 360
    return (30 * ((s0 + m - 1) % 12) + 30 * (day - 1) / ml) % 360

def meetings(x, v, start, end):
    """[(date, angle)]: the boxes in which x - v (sheet degrees) reaches each angle, start <= date < end"""
    out = []; d = start - dt.timedelta(days=1)
    prev = (degree(x + x, d) - degree(v + v, d)) % 360
    while True:
        d += dt.timedelta(days=1)
        if d >= end: break
        cur = (degree(x + x, d) - degree(v + v, d)) % 360
        for a in ANGLES:
            p, q = E.wrap(prev - a), E.wrap(cur - a)
            if abs(p) < 60 and abs(q) < 60 and ((p < 0 <= q) or (p > 0 >= q)) and not (p == 0):
                out.append((d, a))
        prev = cur
    return out

def table(x):
    """{visible body: [(date, angle)]}: the fast four over the Date Finder's window, the slow three over a hundred years"""
    return {v: meetings(x, v, *(FAST_WINDOW if v in FAST else SLOW_WINDOW)) for v in VISIBLE}

if __name__ == '__main__':
    import sys
    for x in E.OUTER + E.CENTS:
        t = table(x)
        print(E.NAMES[x], {E.NAMES[v]: len(t[v]) for v in VISIBLE})
