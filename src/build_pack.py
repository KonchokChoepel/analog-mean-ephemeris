"""The Invisible Planet Pack: Uranus, Neptune and Pluto, an optional addition to the 36 calendars.

  AME_PACK=invisible python3 build_pack.py a3 OUT.pdf          the A3 pack: introduction, then 30 calendars, front and back
  AME_PACK=invisible python3 build_pack.py a4 OUT.pdf          the A4 black-and-white set: introduction, then the 30 calendars
  (with AME_EDITION=empirical as well: the same calendars, codes only, and the key on a sheet of its own)
"""
import sys, os
assert os.environ.get('AME_PACK') == 'invisible', 'set AME_PACK=invisible'
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A3, A4, landscape
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors
import engine2 as E, ledger as Lg
import a3_sheets as SH
from a3_draw import *

def bx(s):
    if not s['slow']: return 'day'
    return Lg.box_word(s)

def rows():
    out = []
    for s in E.all_sheets():
        st = s['start']; d = st['date']
        y1 = f"{d.day} {SH.MON[d.month-1]} {d.year}" + (' G' if d.year < 1583 else '')
        out.append([str(s['no']), s['code'], f"{s['glyphs']} {s['title']}".strip(), bx(s), str(s['des']['d']), y1,
                    ('' if E.EMP else (f"± {s['orb']:.0f} d" if s['orb'] < 400 else f"± {s['orb']/365.2422:.0f} y"))])
    return out

def ratio(b):
    return 100 * (float(E.period_days(b + b)) / (E.JUPITERS[b] * float(E.period_days('BB'))) - 1)

def intro_text():
    if E.EMP:
        return [
            '<b>An optional addition.</b> Nine further single cycles, 37 to 45, kept by the same rules as the 36 and counted on the same days. Nothing in the 36 changes.',
            '<b>Start points.</b> II, JJ and KK begin at sector d, the start point of BB; LL to RR at the midpoint of the start points of AA and of II, JJ or KK, 3° into sector f.',
            f'<b>Boxes.</b> A box holds as many months of cycle GG as keeps the year within {E.MAX_BOXES} boxes: here a GG season (three: cross off on day 1 of '
            'months 1, 4, 7 and 10 of cycle GG) or a GG half-year (six: months 1 and 7).',
            '<b>Meetings, not pairs.</b> Instead of a pair calendar with each of the 36, the back of each sheet lists the day its degree and each other cycle’s stand 0, 90, 180 '
            'or 270 apart, read off the printed sheets. The key to the new codes is the last page of this set, to be sealed with the rest.']
    j = {b: E.JUPITERS[b] for b in E.OUTER}
    return [
        '<b>An optional addition.</b> The 36 calendars are complete: the visible planets carry the meanings. This pack adds a further perspective, nine bodies beyond '
        'Saturn’s reach, counted by the same rules on the same days, as calendars 37 to 45: Uranus, Neptune and Pluto, and the six centaurs astrologers use, '
        'Chiron, Chariklo, Asbolus, Pholus, Nessus and Hylonome. It corrects nothing in the 36.',
        '<b>Meetings, not pairs.</b> A pair calendar counts what two own sheets already show: subtract one degree from the other. So instead of dozens more calendars, '
        'the back of each sheet lists every meeting with the visible bodies, the day the two sheets stand 0° (☌), 90° (□) or 180° (☍) apart: the Sun, Mercury, Venus and Mars '
        'over the Date Finder’s two years, Jupiter, Saturn and the Nodes over a hundred. The Moon meets each one once a month, when her place reaches its degree.',
        f'<b>Year markers.</b> Uranus, Neptune and Pluto each come close to a whole number of Jupiter’s cycles, {j["I"]} ({ratio("I"):+.1f}%), {j["J"]} ({ratio("J"):+.1f}%) and '
        f'{j["K"]} ({ratio("K"):+.1f}%), so they take Jupiter’s marker: the year begins as each enters Cancer, the heavy box at 15°. The centaurs travel between Saturn and '
        'the outer planets, and take the mutual exaltation of the two: the year begins as each enters Virgo, the heavy box at 3° Virgo.',
        f'<b>Boxes.</b> The slow sheets count New Moons; out here a box holds as many as keeps the year within {E.MAX_BOXES} boxes: a season, three (cross off a box on the 1st of '
        'months 1, 4, 7 and 10 of the Moon sheet), or a half-year, six (months 1 and 7). Degrees as in the 36: (day − 1) ÷ days in the month × 30. '
        'The Heliomeridial Bridge takes every one of the nine to the Earth’s view.',
        '<b>Orbits.</b> Uranus and Neptune: Meeus. Pluto: fitted to the Swiss Ephemeris over 2900 BCE to 2990 CE; its true place stands up to 29° from its mean. '
        'The centaurs: JPL’s orbits of 2026, timed on their tilted, oval paths. Saturn, Uranus and Neptune keep reshaping them, so their sheets hold from 1950 to 2125 '
        '(Chiron within 3½° of the Swiss Ephemeris) and are then to be measured again.',
    ]

def intro(c, size):
    W, H = size; M = 30 if size == A4 else 40; k = 1.0 if size == A4 else 1.35
    band(c, M, H - M, W - 2*M, 54*k, 'THE INVISIBLE PLANET PACK', 'calendars 37–45' + ('' if E.EMP else ' · Uranus, Neptune, Pluto and the centaurs'),
         None, None, '' if E.EMP else '♅ ♆ ♇ ⚷', tsize=20*k)
    y = H - M - 54*k - 14
    for t in intro_text():
        y -= para(c, t, M, y, W - 2*M, size=8.6*k, leading=11.6*k) + 7*k
    y -= 4
    head = ['No.', 'Code', 'Calendar' if not E.EMP else 'Cycle', 'One box', 'Short year', 'Year 1 began', '' if E.EMP else 'Orb']
    data = [head] + rows()
    cw = [x * (W - 2*M) for x in (0.06, 0.07, 0.30, 0.14, 0.11, 0.20, 0.12)]
    t = Table(data, colWidths=cw, rowHeights=[11.2*k] * len(data))
    t.setStyle(TableStyle([('FONT', (0, 0), (-1, -1), 'DejaVuSans', 7.2*k), ('FONT', (0, 0), (-1, 0), 'DejaVuSans-Bold', 7.2*k),
                           ('LINEBELOW', (0, 0), (-1, 0), 0.6, colors.black), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                           ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 1),
                           ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.Color(0.95, 0.95, 0.95)])]))
    _, h = t.wrap(W - 2*M, H); t.drawOn(c, M, y - h); y -= h + 6
    para(c, ('G = Gregorian date (the calendar of the sheets, run back before 1582). ' if not E.EMP else '') +
         'A day begins at 18:00 by your own clock, everywhere. © 2026 Aidan John Walsh · CC BY-SA 4.0 · github.com/KonchokChoepel/analog-mean-ephemeris',
         M, M + 14, W - 2*M, size=6.4*k)

def key(c):
    """empirical edition: what the three new codes stand for, on a page of its own"""
    W, H = A4; M = 40
    c.setFont('DejaVuSans-Bold', 14); c.drawString(M, H - M - 10, 'SEALED KEY · invisible pack · open only when the analysis is written down')
    y = H - M - 40
    lines = ['II Uranus · JJ Neptune · KK Pluto · LL Chiron · PP Chariklo · QQ Asbolus · MM Pholus · NN Nessus · RR Hylonome (the other letters as in the key to the 36)',
             'Start point of II, JJ and KK: entering sector d (Cancer), the start point of BB (Jupiter), whose cycle each comes close to a whole multiple of.',
             'Start point of the centaurs: entering sector f (Virgo); 3° Virgo is the mutual exaltation of Saturn (AA) and the outer planets.',
             'Meetings: conjunction 0, square 90 and 270, opposition 180.']
    for l in lines:
        y -= para(c, l, M, y, W - 2*M, size=10) + 8

def build_a3(out):
    c = canvas.Canvas(out, pagesize=A3)
    c.setTitle('The 36 Calendar Analog Ephemeris · The Invisible Planet Pack' + (' · Empirical Edition' if E.EMP else '')); c.setAuthor('Aidan John Walsh')
    c.setPageSize(A3); intro(c, A3); c.showPage(); c.setPageSize(A3); c.showPage()
    for s in E.all_sheets():
        c.setPageSize(landscape(A3)); SH.front(c, s); c.showPage()
        c.setPageSize(landscape(A3)); SH.back(c, s); c.showPage()
    if E.EMP:
        c.setPageSize(A4); key(c); c.showPage(); c.setPageSize(A4); c.showPage()
    c.save()

def build_a4(out):
    """the A4 black-and-white set: the introduction, then each calendar with its meetings beneath (empirical: the key on a sheet of its own)"""
    import build_calendars as BC
    c = canvas.Canvas(out, pagesize=A4)
    c.setTitle('The 36 Calendar Analog Ephemeris · The Invisible Planet Pack' + (' · Empirical Edition' if E.EMP else '') + ' · A4 black and white')
    c.setAuthor('Aidan John Walsh')
    intro(c, A4); c.showPage(); c.showPage()
    W, H = A4; M = BC.M
    for s in E.all_sheets():
        hh = BC.half_h()
        BC.sheet(c, s, H - M, hh)
        c.setDash(3, 3); c.setLineWidth(0.5); y = H - M - hh - BC.GAP / 2; c.line(M, y, W - M, y); c.setDash()
        y = H - M - hh - BC.GAP
        c.setFont('DejaVuSans-Bold', 9); c.drawString(M, y - 10, ('MEETINGS · ' + s['code']) if E.EMP else f"MEETINGS · {s['glyphs']} {s['title']}")
        c.setLineWidth(0.8); c.line(M, y - 14, W - M, y - 14)
        SH.meetings_block(c, s, M, y - 20, W - 2*M, hh - 26)
        c.setFont('DejaVuSans', 5.8); c.drawCentredString(W/2, M - 13, '© 2026 Aidan John Walsh · CC BY-SA 4.0 · github.com/KonchokChoepel/analog-mean-ephemeris')
        c.showPage()
    if E.EMP:
        c.showPage(); key(c); c.showPage(); c.showPage()
    c.save()

if __name__ == '__main__':
    {'a3': build_a3, 'a4': build_a4}[sys.argv[1]](sys.argv[2])
