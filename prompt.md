# Build prompt — news-image-20261128

Build an entry for the make.fun bounty “Sum up 28 November's world news in one image”
(https://make.fun/bounty/news-image-20261128, $100, 50 places paid, entries close
30 November 2026 00:00 UTC).

## Research first

Research the world news of Saturday 28 November 2026 from live sources
(The Hindu top-news page, Dawn international, NDTV world news, Reuters, AP,
AFP, Al Jazeera and others). Verify every story's date and facts against its
source before drawing it. Where two sources disagree on a figure, verify and
use one figure — for the school explosion in Afghanistan's Kunar province the
latest updated toll is 10 killed, 110 injured (NDTV); the earlier official
count was at least 7 killed, 97 injured (The Hindu).

## The image

One PNG, 1024×1024, at most 1 MiB, drawn as a newspaper front page:

- Masthead naming the day: SATURDAY, 28 NOVEMBER 2026.
- 2 lead stories: Taiwan's local elections as China sends warplanes and
  attacks the Taipei candidate; Zelenskyy urging the US to pressure Russia
  and questioning Trump calling Putin “my friend”.
- 22 further stories in five regions: North America (Thanksgiving storm,
  American Airlines jets clipping wings at Reagan National, Puerto Rico
  “Day of National Outrage” protest, Quebec religious-symbols ban upheld),
  Europe (EU delays €45bn Ukraine loan to December, Serbia's students pick
  a presidential candidate, Belgium station IT outage, UK condemns Russia's
  “baseless” Nazi claims, Spain's snap election on living costs), Middle
  East (Netanyahu offers Eisenkot the premiership first, Israel–US AI cyber
  exercise, Houthis say a strike kills 11 mostly children in Taiz, Kuwait
  summons Iran's envoy after a deadly drone hit, US disables a ship at the
  Iran blockade), Asia-Pacific (Myanmar airstrikes kill at least 30, school
  blast in Afghanistan, Denmark's foreign minister in India, India frees
  164 trafficked for scam work, Kim vows more nuclear weapons, OpenAI
  countersues Apple), Africa (8 bodies on a migrant boat off the Canaries,
  13 Niger guards killed in Tillaberi).
- “Also today” strip with 4 more: ITLOS rejects Argentina's Falklands bid
  (18–3), Ukraine hits Russia's elite Rubicon drone unit, Uganda to pull
  troops from Congo's Lubero town, Costa Rica bars a UN rapporteur.

## The program

Write the generator entirely from scratch with Pillow; do not copy any
previous day's code. The program must be deterministic (no network, no
randomness, no timestamps) so two runs write byte-identical PNGs. `main.py`
is the entry point and writes `entry.png` (or `/output/entry.png` when that
directory exists). Verify two runs are byte-identical and the file is within
the size and dimension limits before finishing.
