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
            '<b>An optional addition.</b> Thirty further cycles, numbered 37 to 66, kept by the same rules as the 36 and counted on the same days. '
            'Nothing in the 36 changes. Three new single cycles, II, JJ and KK; then each of them paired with GG to AA, with each other, and with HH.',
            '<b>Start points.</b> II, JJ and KK each begin at sector d, at the start point of cycle BB; their pairs begin where the 36’s pairs do, '
            'at the midpoint of the two start points.',
            f'<b>Boxes.</b> A box holds as many months of cycle GG as keeps the year within {E.MAX_BOXES} boxes: one GG month, a GG season (three: cross off on day 1 of '
            'months 1, 4, 7 and 10 of cycle GG), a GG half-year (six: months 1 and 7) or a GG year (twelve).',
            '<b>Using it.</b> As the 36: set each sheet from its Lifetime Table, cross off one box a day (or at each box’s start) and write the entries first. '
            'The key to the three new codes is the last page of this set, to be sealed with the rest.']
    j = {b: E.JUPITERS[b] for b in E.OUTER}
    return [
        '<b>An optional addition.</b> The 36 calendars are complete: the visible planets carry the meanings. This pack adds a further perspective, the three planets beyond '
        'Saturn, counted by the same rules on the same days, as calendars 37 to 66. It corrects nothing in the 36.',
        f'<b>The year marker.</b> No cycle of the three, compressed, matches an existing calendar; each comes close to a whole number of Jupiter’s: Uranus {j["I"]} '
        f'({ratio("I"):+.1f}%), Neptune {j["J"]} ({ratio("J"):+.1f}%), Pluto {j["K"]} ({ratio("K"):+.1f}%). So all three take Jupiter’s marker: the year begins as the planet '
        'enters Cancer (heliocentric), and the heavy box is 15° Cancer. Each sheet counts the planet’s own mean cycle, so the marker never drifts. Every pair begins at its '
        'mean conjunction in the sign of the mutual exaltation, as in the 36, with 15° Cancer standing for the three.',
        f'<b>Boxes.</b> The slow sheets count New Moons. Out here a cycle runs to thousands of them, so a box holds as many as keeps the year within {E.MAX_BOXES} boxes: one New '
        'Moon; a season, three (cross off a box on the 1st of months 1, 4, 7 and 10 of the Moon sheet); a half-year, six (months 1 and 7); or a Moon year, twelve (the Moon '
        'sheet’s new year). Uranus counts seasons, Neptune and Pluto half-years, Neptune–Pluto Moon years.',
        '<b>In the sky.</b> Sun–Uranus, Sun–Neptune and Sun–Pluto print each planet’s distance from the Sun as seen from Earth, as the visible Sun pairs do; '
        '180 is opposition, when the planet is retrograde and best placed. The Moon meets all three on the 1st of the Moon pair’s month: like Saturn, they need no ☽ figure. '
        'Degrees as in the 36: (day − 1) ÷ days in the month × 30. The Heliomeridial Bridge takes the three to the Earth’s view.',
        '<b>Orbs.</b> Pluto’s orbit is the most oval: its true place stands up to 29° from its mean, so orbs on its sheets run to years. Its own year still begins at '
        'the true ingress, and its months follow the oval. Pluto’s mean motion is fitted to the Swiss Ephemeris over 2900 BCE to 2990 CE; Uranus and Neptune use Meeus.',
    ]

def intro(c, size):
    W, H = size; M = 30 if size == A4 else 40; k = 1.0 if size == A4 else 1.35
    band(c, M, H - M, W - 2*M, 54*k, 'THE INVISIBLE PLANET PACK', 'calendars 37–66' + ('' if E.EMP else ' · Uranus, Neptune, Pluto'),
         None, None, '' if E.EMP else '♅ ♆ ♇', tsize=20*k)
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
    lines = ['II  Uranus     JJ  Neptune     KK  Pluto  (the other letters as in the key to the 36)',
             'Start point of II, JJ and KK: entering sector d (Cancer), the start point of BB (Jupiter), whose cycle each comes close to a whole multiple of.',
             'Pairs begin at the mean conjunction in the sign of the two start points’ midpoint.']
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
    """the A4 black-and-white set: the introduction, the 30 calendars (and, empirical, the key on a sheet of its own)"""
    import tempfile, build_calendars as BC
    from pypdf import PdfReader, PdfWriter
    d = tempfile.mkdtemp(); i, cal = os.path.join(d, 'i.pdf'), os.path.join(d, 'c.pdf')
    c = canvas.Canvas(i, pagesize=A4); intro(c, A4); c.showPage()
    if E.EMP: key(c); c.showPage()
    c.save(); BC.build(cal)
    w = PdfWriter(); ip = PdfReader(i).pages
    w.add_page(ip[0]); w.add_blank_page(width=A4[0], height=A4[1])
    for p in PdfReader(cal).pages: w.add_page(p)
    if E.EMP:
        if len(w.pages) % 2: w.add_blank_page(width=A4[0], height=A4[1])
        w.add_page(ip[1]); w.add_blank_page(width=A4[0], height=A4[1])
    w.add_metadata({'/Title': 'The 36 Calendar Analog Ephemeris · The Invisible Planet Pack' + (' · Empirical Edition' if E.EMP else '') + ' · A4 black and white',
                    '/Author': 'Aidan John Walsh'})
    w.write(out)

if __name__ == '__main__':
    {'a3': build_a3, 'a4': build_a4}[sys.argv[1]](sys.argv[2])
