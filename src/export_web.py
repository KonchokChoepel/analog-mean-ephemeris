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
MOON_K0 = (E.MOON_BACK - 1) * 12  # engine Moon-month index 0 is the Moon sheet's earliest year, month 1


def months_at(s, jd):
    """the month-length rule, sized by the orbit at jd (engine2.apsidal_months)"""
    return E.apsidal_months(s['code'][0], s['des']['d'], s['des']['p'], jd)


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


def dist_by_sign(b):
    """the pack's bodies: mean distance from the Sun (AU) in each heliocentric sign, sampled along the orbit (for the view from Earth)"""
    acc = [[] for _ in range(12)]; P = float(E.period_days(b + b)); t0 = E.EPOCH_JD
    for k in range(1440):
        jd = t0 + P * k / 1440
        if b in E.CENT: lon, r = E.cent_lon(b, jd, True)
        else:
            e0, e1, w0, w1 = E.ORBIT[b]; tt = E.T(jd); e = e0 + e1 * tt; w = (w0 + w1 * tt) % 360
            lon = E.true_lon(b, jd); nu = np.radians(lon - w); r = E.RADIUS[b] * (1 - e * e) / (1 + e * np.cos(nu))
        acc[int(lon // 30) % 12].append(float(r))
    return [round(sum(v) / len(v), 2) if v else None for v in acc]


def main(out):
    sheets = []
    for s in E.all_sheets():
        st = s['start']
        bl = s['boxl'] or 1                                     # New Moons per box (the invisible pack: 1, 3, 6 or 12)
        base = (st['k'] - MOON_K0 // bl) if s['slow'] else st['date'].toordinal()
        segs = segments(s)
        y_ep = Lg.Ledger(s).year_of(dt.date(2025, 12, 8))
        held = [m for y, m in segs if y <= y_ep][-1]
        assert held == list(s['months']), (s['code'], 'printed months must hold at the epoch')
        extra = dict(dist=dist_by_sign(s['code'][0]), gl=E.GLYPH[s['code'][0]]) if E.PACK else {}
        sheets.append(dict(**extra, no=s['no'], code=s['code'], title=s['title'], slow=s['slow'], bl=s['boxl'],
                           mid=(E.midpoint(s['code']) if s['code'][0] != s['code'][1] else float(E.EXALT[s['code'][0]])),
                           base=base, a0=st['hour'] - 1, d=s['des']['d'], s=s['des']['s'],
                           tiers=[[int(N), int(c)] for N, c in s['des']['tiers']], segs=segs,
                           signs=([str(n[0] if isinstance(n, (list, tuple)) else n).split(' · ')[-1]
                                   for n in E.month_names(s['code'])] if s['code'][0] == s['code'][1] else None)))
    # the sky figures printed on the sheets (mean orbits): distance from the Sun, the Moon figure, eclipse seasons
    sky = dict(rate={b: E.rate(b) for b in E.MEAN if b != 'H'}, radius=E.RADIUS, limit=E.ECLIPSE_LIMIT, still=list(E.NO_MOONSHIFT),
               pairs={E.SUNPAIR[b]: dict(b=b, P=float(sh['period']) / sh['cycles'], ahead=E.SUNPAIR[b] in ('FD', 'ED'))
                      for b in E.SUNPAIR for sh in E.all_sheets() if sh['code'] == E.SUNPAIR[b]},
               nodes=float(E.sheet('DH')['period']))
    json.dump(dict(folv=6911, lo=LO, hi=HI, sky=sky, sheets=sheets), open(out, 'w'), separators=(',', ':'))


if __name__ == '__main__':
    main(*sys.argv[1:])
