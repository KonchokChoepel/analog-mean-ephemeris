"""Export the rules of all 36 calendars for the web calibration page (docs/calendars.html).

  python3 export_web.py OUT.json

The page computes every ledger from these rules, so it reaches any year. Each sheet carries
its year-1 anchor (day or Moon month, and hour), its year in whole days or Moon months, its
hour step and correction tiers, and its months. A planet's months follow the calendar's own
month-length rule: they are re-sized from the orbit as its apsides move, so a date in 3000 BCE
falls in that era's months, while the printed span keeps the printed months unchanged.
"""
import sys, json, datetime as dt
import numpy as np
import engine2 as E, ledger as Lg

LO, HI = -5000, 3000              # astronomical years covered (5001 BCE .. 3000 CE)
MOON_K0 = 419 * 12               # engine Moon-month index 0 is the Moon sheet's year -419, month 1


def months_at(s, jd):
    """the month-length rule: 30-degree transits sized by the orbit at jd (as ledger.months_hold_until)"""
    b = s['code'][0]; tt = E.T(jd)
    e0, e1, w0, w1 = E.ORBIT[b]; e = e0 + e1 * tt; w = (w0 + w1 * tt) % 360
    start = (E.EXALT[b] // 30) * 30
    th = np.radians(start + 30 * np.arange(13)); nu = th - np.radians(w)
    Ea = np.arctan2(np.sqrt(1 - e * e) * np.sin(nu), e + np.cos(nu)); M = Ea - e * np.sin(Ea)
    dM = np.diff(np.unwrap(M)); dM = np.where(dM < 0, dM + 2 * np.pi, dM)
    return [int(x) for x in E.cumround(dM / (2 * np.pi) * s['des']['d'])]


def year_span(s):
    """own years covering LO..HI"""
    P = float(s['period']); y_ep = Lg.Ledger(s).year_of(dt.date(2025, 12, 8))
    days = lambda Y: (Y - 2025) * 365.2422
    return y_ep + int(days(LO) / P) - 3, y_ep + int(days(HI) / P) + 3, y_ep


def segments(s):
    """[[first own year, months], ...]: the months in force from that year on"""
    code = s['code']
    if code[0] != code[1] or code[0] not in E.ORBIT:
        return [[-10 ** 9, list(s['months'])]]
    y_lo, y_hi, y_ep = year_span(s); P = float(s['period'])
    segs = []
    for y in range(y_lo, y_hi + 1):
        m = months_at(s, E.EPOCH_JD + (y - y_ep) * P)
        if not segs or segs[-1][1] != m: segs.append([y, m])
    segs[0][0] = -10 ** 9
    return segs


def main(out):
    sheets = []
    for s in E.all_sheets():
        st = s['start']
        base = (st['k'] - MOON_K0) if s['slow'] else st['date'].toordinal()
        segs = segments(s)
        y_ep = Lg.Ledger(s).year_of(dt.date(2025, 12, 8))
        held = [m for y, m in segs if y <= y_ep][-1]
        assert held == list(s['months']), (s['code'], 'printed months must hold at the epoch')
        sheets.append(dict(no=s['no'], code=s['code'], title=s['title'], slow=s['slow'],
                           mid=(E.midpoint(s['code']) if s['code'][0] != s['code'][1] else float(E.EXALT[s['code'][0]])),
                           base=base, a0=st['hour'] - 1, d=s['des']['d'], s=s['des']['s'],
                           tiers=[[int(N), int(c)] for N, c in s['des']['tiers']], segs=segs,
                           signs=([str(n[0] if isinstance(n, (list, tuple)) else n).split(' · ')[-1]
                                   for n in E.month_names(s['code'])] if s['code'][0] == s['code'][1] else None)))
    # the sky figures printed on the sheets (mean orbits): distance from the Sun, the Moon figure, eclipse seasons
    sky = dict(rate={b: E.rate(b) for b in 'GFEDCBA'}, radius=E.RADIUS, limit=E.ECLIPSE_LIMIT,
               pairs={E.SUNPAIR[b]: dict(b=b, P=float(sh['period']) / sh['cycles'], ahead=E.SUNPAIR[b] in ('FD', 'ED'))
                      for b in E.SUNPAIR for sh in E.all_sheets() if sh['code'] == E.SUNPAIR[b]},
               nodes=float([x for x in E.all_sheets() if x['code'] == 'DH'][0]['period']))
    json.dump(dict(folv=6911, lo=LO, hi=HI, sky=sky, sheets=sheets), open(out, 'w'), separators=(',', ':'))


if __name__ == '__main__':
    main(*sys.argv[1:])
