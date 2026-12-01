"""Independent check of the Invisible Planet Pack's meetings tables.

Recounts every sheet's box from the printed rules alone (verify_a3.count: year starts, hour step,
tiers, months; no ledger code), reads both degrees by the printed rule, finds every meeting again,
and compares the result with the text printed on the backs of the A3 pack.

  AME_PACK=invisible python3 verify_meetings.py PACK_A3.pdf
"""
import sys, re, subprocess, datetime as dt
import engine2 as E
import verify_a3 as V
import meetings as MT

assert E.PACK, 'set AME_PACK=invisible'
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
SH = {}
def sh(code):
    if code not in SH: SH[code] = E.sheet(code)
    return SH[code]

def degree(code, date):
    """the box from the printed rules alone (verify_a3.count), then the month-length rule for that year"""
    s = sh(code); y, box, ic = V.count(s, date, box_only=True)
    m, dd, ml = MT.month_day(s, y, box, ic); b = code[0]
    if b == 'D': return (30 * (m - 1) + 30 * (dd - 1) / ml) % 360
    s0 = E.EXALT[b] // 30
    if b == 'H': return (30 * ((s0 - (m - 1)) % 12) + 30 * (0 if ic else ml - dd + 1) / ml) % 360
    return (30 * ((s0 + m - 1) % 12) + 30 * (dd - 1) / ml) % 360

def recount(x, v, start, end):
    out = []; d = start - dt.timedelta(days=1); prev = (degree(x + x, d) - degree(v + v, d)) % 360
    while True:
        d += dt.timedelta(days=1)
        if d >= end: return out
        cur = (degree(x + x, d) - degree(v + v, d)) % 360
        for a in MT.ANGLES:
            p, q = E.wrap(prev - a), E.wrap(cur - a)
            if abs(p) < 60 and abs(q) < 60 and ((p < 0 <= q) or (p > 0 >= q)) and p != 0: out.append((d, a))
        prev = cur

def main(pdf):
    bad = n = 0
    for s in E.all_sheets():
        x = s['code'][0]; page = 2 + 2 * (s['no'] - 36)
        txt = re.sub(r'\s+', ' ', subprocess.run(['pdftotext', '-f', str(page), '-l', str(page), pdf, '-'], capture_output=True, text=True).stdout)
        eng = MT.table(x)
        for v in MT.VISIBLE:
            win = MT.FAST_WINDOW if v in MT.FAST else MT.SLOW_WINDOW
            ind = recount(x, v, *win); n += len(ind)
            if ind != eng[v]: bad += 1; print('ENGINE DIFFERS', s['code'], v, len(ind), len(eng[v]))
            for d, a in ind:
                dd = f"{d.day} {MON[d.month-1]} {d.year if v not in MT.FAST else str(d.year)[2:]}"
                if dd not in txt: bad += 1; print('NOT PRINTED', s['code'], v, dd, a)
    print(f'meetings recounted from the printed rules: {n}, problems: {bad}')
    return bad

if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1]) else 0)
