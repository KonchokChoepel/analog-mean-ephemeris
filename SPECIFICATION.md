# Specification

The rules every sheet is built from. `src/engine2.py` implements them; `calendars.csv` lists the result for all 36 sheets.

## Frame, clock, epoch

- Tropical zodiac throughout. Periods are mean tropical periods (Meeus / Simon et al. mean elements, of date). True positions, where needed, come from the Swiss Ephemeris (Moshier).
- Single planets are counted heliocentrically (the barycentric hypothesis). Retrogrades and stations do not appear in a mean cycle; they live inside the orb.
- A day begins at 18:00 by your own clock, everywhere, and takes the date of the day it ends in. Every printed time is symbolic. Hours are numbered 1–24 from 18:00.
- Epoch: the heliocentric Saturn–Neptune conjunction of 8 Dec 2025. Folvasin Year 0 is the March equinox of 4888 BCE; the Solar year that began at the March equinox of 2025 is 6912.

## The 36 sheets

Order: Moon, Mercury, Venus, Sun, Mars, Jupiter, Saturn, then the Nodes (1–8); then the 28 pairs in the same order, the faster body first (9–36). Codes: A Saturn, B Jupiter, C Mars, D Sun, E Venus, F Mercury, G Moon, H Nodes; a single body doubles its letter (GG … HH).

## Year markers

- A single body’s year begins as it enters the sign of its exaltation (true, heliocentric for the planets; the true March equinox for the Sun; the mean Nodes entering Gemini, backwards).
- The Moon’s year is twelve lunations from the New Moon with the Sun in Taurus.
- A pair’s year begins at its last mean conjunction in the sign of its **mutual exaltation**, the midpoint of the two exaltations taken along the shorter arc.
- The Moon’s pairs count twelve conjunctions as one year; Mercury–Sun counts three cycles (36 houses).
- Moon–Mercury and Moon–Venus are counted as seen from Earth, where both planets keep close to the Sun: twelve lunations, beginning with the month in which the Moon meets the planet in the mutual-exaltation sign.
- Year 1 of every sheet is the last such event before the epoch.

## Whole days and the rotating new year

1. Period ÷ day (or ÷ lunation on a slow sheet) = short year (whole units) + leftover hours.
2. The leftover hours set the **factor**, a whole-number factor of 24 (Hour-Step Table: 0–1 → 1, 2 → 2, 3 → 3, 4 → 4, 5–6 → 6, 7–9 → 8, 10–13 → 12, 14–16 → 16 (factor 8), 17–18 → 18 (6), 19–20 → 20 (4), 21 → 21 (3), 22 → 22 (2), 23 → 23 (1); under ½ h: step 0, factor 1; 23½ h or more: step 24, factor 24).
3. Each year starts *step* hours later than the last. If the start hour passes 24, take away 24: the year just ended is long (the intercalary day, the split last box).
4. Up to three correction tiers: every N own years, add or take away the factor. The N are chosen to keep the printed year start nearest the mean cycle over 40 000 own years, each tier at least four times the interval of the one before.
5. Before Year 1 the tiers count backwards from Year 1: the N-th year back (Year 1 − N, 1 − 2N, …) carries the correction, so Year 0 is an ordinary year and the ledger runs back as true as it runs forward.

## Months

- Single planets: the twelve 30° signs from the exaltation sign, each sized by the time the body takes to cross it (Kepler, elements at the epoch), each boundary on the whole day (or New Moon) nearest the mean cycle; the twelfth month takes what is left of the short year, and in a long year the intercalary box completes it. Every body therefore keeps pace with its mean cycle all year, as the pairs do, instead of running ahead until the intercalary box.
- The Moon, the Nodes and every pair: equal months, each boundary placed at the whole day nearest the mean cycle (the year starting, on average, half-way through box 1). Lunar months alternate 30, 29, …
- The Nodes’ months run backwards (Gemini, Taurus, Aries …) and their days count down.
- Pair months are houses of the slower body that the faster one transits (counted forward from the visible planet in a Node pair), each marked with a sign counted from the mutual-exaltation sign in house 1: a fixed label, not the sign where the pair stands, which moves on with every conjunction.
- The heavy box in month 1 is the whole day in which the body reaches its exaltation degree (a pair: the midpoint), on average.

## The sky as seen from Earth

The sheets count mean cycles; these rules turn them into the visible sky.

- **Degrees:** on every sheet a body’s degree is the share of its month already gone, (day − 1) ÷ days in the month × 30; in a 30-day month, simply the day less one. The year begins, on average, half-way through box 1, so the day less one is the body’s place through the whole of that day. The Nodes’ days count down, so there it is the day ÷ days in the month × 30.
- **Sun:** the Sun sheet’s month is the Sun’s sign; its degree by the rule above.
- **Moon:** on Moon–Sun the 1st is the New Moon and the Full Moon falls near the 15th; the Moon stands about 12° east of the Sun per day since the 1st. Moon–Sun keeps her phase; for her degree, to about 1°, the Moon tables of the [Heliomeridial Chart](https://github.com/KonchokChoepel/heliomeridial) (page 2) keep their own New Moon and perigee counts.
- **Planets:** each Sun–planet sheet (Mercury, Venus, Mars, Jupiter, Saturn) prints, bottom left of every box, the planet’s mean distance from the Sun as seen from Earth, from circular mean orbits: g = atan2(a sin θ, a cos θ + 1), θ the mean separation planet − Sun, a the mean orbital radius in AU. E = east (evening sky), W = west (morning sky), 180 = opposition; under about 12° the planet is lost in the Sun’s glare. The planet in the sky = the Sun’s degree ± g. Two planets meet in the sky when their figures read the same on the same side.
- **The Moon’s meetings:** each Moon–planet sheet has the meeting on the 1st (for Mercury and Venus, whose months are lunations, the 1st is the New Moon; for Mars, Jupiter and Saturn, the mean meeting). The ☽ figure, bottom right of the same Sun–planet box, moves it by whole days: g ÷ (Moon − Sun motion) for Mercury and Venus, (g − θ) ÷ (Moon − planet motion) for the outer planets. Saturn’s figure is always 0 and is not printed.
- **Eclipses:** on Sun–Nodes the ◐ boxes are the days when the mean Sun stands within 18° of either Node: every eclipse falls in one.

Checked against the real sky for 2026–2035, read straight off the printed sheets: the Moon’s meetings fell within a day of the printed day for Venus every month, Saturn 98 in 100, Mercury 97, Jupiter 96, Mars 95, never more than two days out; all 45 eclipses fell in ◐ boxes.

## Slow sheets

Cycles over 1000 days (Jupiter, Saturn, the Nodes, Jupiter–Saturn, Jupiter–Nodes, Saturn–Nodes) count one box per lunation. A box begins on the 1st of a month of the Moon sheet; the Moon sheet’s ledger is run back and forward for this. One slow-sheet hour is a 24th of a lunation.

## The invisible planet pack (optional)

Nine bodies beyond Saturn’s reach, as calendars 37–45: Uranus (I), Neptune (J) and Pluto (K), and the six centaurs astrologers use, Chiron (L), Chariklo (P), Asbolus (Q), Pholus (M), Nessus (N) and Hylonome (R). An addition, not a correction: the 36 are complete without them. Same rules, same days.

- **Meetings, not pairs:** a pair calendar counts what two own sheets already show, the difference of their degrees. So each own sheet’s back lists its meetings with the visible bodies instead: the box in which the two sheets, each read by the one rule, stand 0°, 90°, 180° or 270° apart. The Sun, Mercury, Venus and Mars over the Date Finder’s two years; Jupiter, Saturn and the Nodes over a hundred. Each sheet’s months follow the month-length rule year by year, as everywhere. The Moon meets each body once a month, when her place reaches its degree.
- **Year markers:** Uranus, Neptune and Pluto each come close to a whole number of Jupiter’s cycles (tropical: Uranus 7, +0.9%; Neptune 14, −1.4%; Pluto 21, −1.8%), so they take Jupiter’s marker: the year begins as each enters Cancer (true, heliocentric), heavy box 15° Cancer. The centaurs travel between Saturn and the outer planets and take the mutual exaltation of the two: the year begins as each enters Virgo, heavy box 3° Virgo.
- **Boxes:** a slow sheet’s box holds the smallest of 1, 3, 6 or 12 New Moons (a New Moon, a season, a half-year, a Moon year of the Moon sheet) that keeps its year within 600 boxes. Uranus and every centaur count seasons, Neptune and Pluto half-years.
- **Orbits:** Meeus for Uranus and Neptune; Pluto’s mean motion fitted to the Swiss Ephemeris (Moshier) over 2900 BCE–2990 CE. The centaurs: JPL Small-Body Database orbits of 2026, timed on their tilted, oval paths; Saturn, Uranus and Neptune keep reshaping them, so their sheets hold from 1950 to 2125 (Chiron within 3½°, Pholus within 1½° of the Swiss Ephemeris) and are then to be measured again.
- **In the sky:** the Heliomeridial Bridge takes all nine to the Earth’s view by one table of distances. Checked: the meetings fall within 3½ days of the true aspect for the Sun, Mercury, Venus and Mars, and within about 1° (the worst 7°, Asbolus near perihelion) for Jupiter, Saturn and the Nodes.

## Orb and wobble

- Orb: the largest distance, in days, between the real event and the sheet’s day, from the equations of centre of the bodies involved (for Moon–Mercury and Moon–Venus, from the planet’s greatest distance from the Sun).
- Wobble: the largest distance, in hours, between the printed year start and the exact mean cycle.

## Journal

Event first: write what happened before looking at the sheets; then fill in each body’s month and day. Planetary hours are fixed, hour 13 (06:00) belonging to the day’s ruler.
