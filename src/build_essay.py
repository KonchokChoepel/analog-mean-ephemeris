import sys
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.styles import ParagraphStyle
from a3_draw import GOLD, fill, LIC
W,H=A4; M=46
TITLE='What the proof against Astrology might look like'
SUB='and its usefulness regardless'
paras=[
"Astrology makes a claim about time: that the stage of a cycle bears on the character of what happens within it. That is a claim about the world, and claims about the world can be counted. "
"Two things have always been missing: a fixed measure of every cycle, kept the same way by everyone, and a record of life written by someone who does not know which stage they are writing in.",
"The 36 Calendar Analog Ephemeris supplies the first. Eight cycles, singly and in every pair, are counted in whole days from fixed starts, each kept true by a printed rule that holds within a day of the sky across five thousand years. "
"Nothing is looked up and nothing is adjusted after printing: every day of every cycle follows from one ledger that anyone can rebuild with a pencil.",
"The Empirical Edition supplies the second. Its calendars match the standard edition day for day, but the cycles carry codes, not names, and the key is sealed before the first entry and held by someone else. "
"The keeper writes the day first, in plain facts — what happened, how much, how often — and copies the 36 dates last, so no entry is coloured by its stage. "
"Before anything begins, a plan is signed: what will be counted, against which stages, and what result will count.",
"The proof against Astrology would look like this. Year after year, keeper after keeper, each kind of event falls across the stages of every cycle in proportion to the days those stages hold: no more in one month than its days allow. "
"The marked days are like any other day. Whatever seems to surface in the first half of a record fails to return in the second, and the few chance excesses that thirty-six cycles are bound to throw up appear at exactly the rate chance predicts. "
"The keys are opened, and they open onto nothing. No argument, no ridicule: a stack of honest ledgers, each one null. That is what a disproof is.",
"The proof for Astrology would look the same, with a different tally: an excess that returns in the second half, in other hands, in the stages the plan named in advance. "
"The instrument does not care which way it falls. That indifference is its authority.",
"Its usefulness does not wait on the verdict. The calendars teach the arithmetic of the sky as the ancients practised it: whole days against cycles that are not whole, intercalation, corrections in tiers — Meton’s problem, Khayyam’s, Gregory’s, solved on every sheet. "
"The journal trains attention. A household that keeps it for a decade owns a dataset of its own life, dated to every cycle there is, and a habit of seeing plainly. "
"The method is open, the pages are free, and the result, whichever way it falls, belongs to whoever does the counting.",
"The question has been argued for two thousand years. It can be settled with a pencil, a page a day, and patience."]
def draw(c,fs):
    fill(c,GOLD); c.rect(M,H-M-78,W-2*M,78,stroke=0,fill=1); fill(c,(1,1,1))
    ts=19
    from reportlab.pdfbase.pdfmetrics import stringWidth as _sw
    while _sw(TITLE,'DejaVuSans-Bold',ts)>W-2*M-28: ts-=0.2
    c.setFont('DejaVuSans-Bold',ts); c.drawString(M+14,H-M-34,TITLE)
    c.setFont('DejaVuSans',12.5); c.drawString(M+14,H-M-56,SUB)
    c.setFont('DejaVuSans',8.5); c.drawRightString(W-M-14,H-M-70,'Aidan John Walsh · The 36 Calendar Analog Ephemeris'); fill(c,(0,0,0))
    st=ParagraphStyle('p',fontName='DejaVuSans',fontSize=fs,leading=fs*1.5,spaceAfter=fs*0.8,alignment=4)
    last=ParagraphStyle('l',parent=st,fontName='DejaVuSans-Bold')
    story=[Paragraph(t,st) for t in paras[:-1]]+[Paragraph(paras[-1],last)]
    f=Frame(M,M+14,W-2*M,H-2*M-100,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
    f.addFromList(story,c); return not story
def build(out):
    lo,hi=8,14
    for _ in range(14):
        m=(lo+hi)/2; c=canvas.Canvas('/dev/null',pagesize=A4)
        if draw(c,m): lo=m
        else: hi=m
    c=canvas.Canvas(out,pagesize=A4); c.setTitle(TITLE+', '+SUB); c.setAuthor('Aidan John Walsh')
    draw(c,lo); c.setFont('DejaVuSans',5); c.drawCentredString(W/2,M-6,LIC); c.save(); print(round(lo,2))
build(sys.argv[1])
