class: center, middle

## Evidence and Best Practices from Colorado Audits

### 7,905 contests in a decade

Neal McBurnett, Lori Mohr Stevens, John Caron, Mike Raisch

[EVT/WOTE 2026](https://centerforvoting.rice.edu/electronic-voting-technologies-workshop-trustworthy-elections-conference)

Rice University, Houston, Texas · December 7, 2026

.footnote[Draft version 6 · 2026-12-05 11:29 MST]

???
15 minutes in all: about 11 of talk, 4 for questions.

To display locally, run `view-presentation`.
To make a PDF: `decktape http://localhost:8000/#1 evt-wote-2026.pdf`
To publish, run: rsync -av --exclude '.git' --exclude 'neal-ignore' ../evt-wote-2026-colorado-audits "$DIR"/site/elections/ and deploy that site (its PLAN.md: generate_directory_manifest.py, then npx wrangler deploy)
To visit: google-chrome [https://neal.mcburnett.org/elections/evt-wote-2026-colorado-audits/](https://neal.mcburnett.org/elections/evt-wote-2026-colorado-audits/)

---
## Why this matters now

* LLMs, the Great Bug Uncovering, attack surge, and race to patch threaten elections too
* Thankfully we (mostly) have voter-verified paper ballots allow evidence-based elections!
* Help officials provide publicly-verifiable evidence

**Goals:**

* Document Colorado successes
* Move Colorado audits from
  * *trustworthy by officials* to
  * *verifiable by anyone*
* Surface best practices for the rest of the country

---
## How Colorado audits

* Every ballot is scanned centrally; the **cast vote record (CVR)** records every vote
* A public dice roll seeds a publicly verifiable random sample
* Audit boards review each sampled voter-verified ballot card and **report every mark on every contest**, without knowing how the system reported it
* The CORLA software compares the two interpretations, driving the targeted contests (only) to meet the risk limit, by expanding the selection in extra rounds as necessary

* The other contests are all audited *opportunistically*, but not guaranteed to meet a risk limit

Note: some data is still incomplete, some analysis is preliminary, these figures will be updated as we fill in the gaps

???
Targeted contests drive the sample size; the rest are compared "opportunistically".
An audit of a contest is not the same as a risk-limiting audit of it.

---
## A decade of auditing evidence

<img src="contests.svg" width="100%">

**7,905 contests** since 2019:
**576 targeted**, **7,329 opportunistic**

???
7,905 contests from 2019 through the 2026 general, as in Table 1; 981 of them in the 2026 general, and 400 in the 2024 state primary. The chart leaves out the 2020 and 2024 presidential primaries' 2 contests each (7,901 shown, 573 targeted). In 2024 CORLA audited the Democratic presidential primary only as 63 county contests, each on its own county's margin; we count it as one statewide contest, so it is opportunistic.
Presidential primaries: CORLA targeted only the plurality winner; the delegate allocation, the real outcome, was not audited, so these contests' outcomes are not risk-limited.
Targeted: the whole contest was a formal sampling target. A county portion of a multi-county contest, targeted on one county's margin, does not make the contest targeted.
Opportunistic: every other contest, audited on the cards drawn for the targets. Each gets an opportunistic risk level, which CORLA does not report.
Source: Table 1, from the rebuilt cross-election database (the 2024 primaries added 2026-12-04), which we may publish.

---
## Extensive and efficient auditing

* **1,510,722** contest comparisons; **975** discrepancies (0.065%)
* Discrepancy rates vary about twentyfold between elections
* Ten years: five contests went to round 3, one to round 4
* Causes: mostly audit boards' ballot retrieval or data-entry slips, occasional adjudication or vote interpretation differences

???
Discrepancies: o2/o1 overstatements and u1/u2 understatements, Kaplan-Markov typing matching CORLA's rule.
Mirror: [github.com/nealmcb/auditcenter](https://github.com/nealmcb/auditcenter), files kept since 2017 at the Audit Center's own paths.
Rounds: a target is what CORLA sizes a sample for, either a whole contest or a county portion of a multi-county contest sized on one county's margin. The five targets that reached round 3 were all whole contests: Otero County Clerk (2018 general, round 4), Proposition DD (2019, statewide), City of Colorado Springs Ballot Question 2C (2020 general), Kiowa County Treasurer (2022 general), Dove Creek Ambulance District Ballot Issue 6A (2024 general). Source: the Audit Center's round files, as mirrored at github.com/nealmcb/auditcenter.

---
## Sample sizes: every audit since 2017

<img src="sample-sizes.svg" width="100%">

???
Ballot cards examined in each statewide risk-limiting audit, all rounds. From 2019 on: distinct cards in CORLA's contest comparison export. 2017 and 2018: the county final reports' "Ballot Cards Audited" per round, summed (a card drawn in two rounds may count twice); the 2018 general has 59 counties' reports. The 2024 presidential and state primaries are not yet in our database; their figures come from the comparison files in the mirror (the presidential primary's round 2 file, scraped live; the state primary's file, recovered from the Wayback Machine). The state primary's audit finished in one round, so that file is complete: its Activity Report and county final reports agree. The 2020 presidential primary audited only its two statewide contests, with wide margins: 155 cards. Single-county IRV pilots (Boulder 2023, 2025) are left out. Source: cards-examined.csv, from our analysis's cards_examined module.

---
class: center

<img src="sample-sizes-by-county.svg" style="height:660px">

???
Too detailed to present; for readers of the deck. Open sample-sizes-by-county.svg on its own to zoom; hovering a cell shows the county's cards and, where we have its manifest, the share of its cards examined. Counties are ordered by their largest ballot manifest. Big cells are counties with their own narrow targeted contests that went to more rounds: for example El Paso in the 2020 general (1,195 cards over three rounds, City of Colorado Springs Ballot Question 2C) and Arapahoe in 2019 (1,901). The 2024 primary finished in one round; some counties examined almost nothing (Broomfield 1, Lake 1, Chaffee 2 cards, Las Animas none). Blank: the county is not in that audit's data (for example Gunnison in the 2020 general, Garfield before 2019). Same sources as the previous chart.

<!-- analysis tables: start (make_table_slides.py) -->
---
## Limitations of Colorado audits

We focus here on these:

* Most Cast-Vote Records are not usefully committed to before the random draw
  * Redacted to preserve ballot anonymity before being shared with the public
  * Public can't guarantee integrity of random selection
* Selection of contests by partisan official
* Humans don't check the comparison of the manual vote record with the cast vote record
* Unpublished, and unconvincing risk levels for many contests

---
## The 2026 pilots: verifiable observation

* **Redacted CVRs** from La Plata, Morgan and Weld
* Evidence **committed before the dice roll**:
  signed (Sigstore), timestamped (OpenTimestamps), published
* Observers checked each ballot read aloud against the CVR
* Targeted and style-based extra draws

<img src="morgan-observer-record.png" alt="Observer's printed record of Morgan ballot 103-74-21: Proposition 137 shown as No/Against in the CVR, with the observer's handwritten note that it was first read aloud as Yes" style="width: 85%">

???
Mike Raisch's record, Morgan board 1, page 5 of 12: the board first read Proposition 137 on
ballot 103-74-21 as Yes, then both members questioned it themselves and changed it to No before
submitting. The header ties the page to the committed extract (372402f1).

Checking a page live: on the observer server, a coordinator opens "Check a page" (/coord/check)
and an observer the check page on their own link; take a phone photo of the printed page, or type
the two short hashes from its header. It reads the QR code (the page's full hash) and every
printed line, compares them with the committed extract, and says MATCH, MATCH WITH UNREAD LINES
or MISMATCH, plus which evidence commitment covers the page (Bitcoin block, git commit). Command
line: corla-observer photo check PHOTO --workspace W. A public /check page exists but is off by
default during an audit, to keep the pages' content from the boards.

Recorded? Yes, by default: each check adds a photo.checked event to the observers' hash-chained
event log (verdict, counts, page and extract hashes, the photo's hash; never the ballot content),
and keeps the photo, metadata stripped, visible only to coordinators and the sender (the public
page keeps nothing; --no-record skips both). Committed? The event log is copied whole into each
evidence commitment, so checks made before a commitment are timestamped and signed with it; the
photos themselves are not published. In the 2026 general no checks were recorded live.

This page, checked afterwards (2026-12-05, not recorded): MATCH WITH UNREAD LINES, 104 lines
matched, 0 differ, 22 unread (ticks over the text); located by its short hashes, since the scan
cut off the QR code; committed in evidence version 6, Bitcoin block 976301.
The checker also calls this extract "superseded": the server rebuilt it on 11/18, after the
audit, once CORLA posted its selections. Same ballots, order and choices; only the header changed
from PREDICTED ORDER to AUDIT CENTER ORDER, so every page hash changed.

---
## What observers found

* 52 targeted contests: 50 met the risk limit in round 1, 2 in round 2
* In Weld, the redacted CVR matched CORLA's own CVR
  on every audited card: **5,980 of 5,980** choices
* Observers' records: uploaded live, but signed on their own devices,
  checkable without trusting our server software (*a model for CORLA itself?*)

???
Targeted contests from CORLA's round 2 contest.csv and results report; round 2 was Jackson County Assessor and Montezuma County Commissioner District 1. CORLA's 71 targets are these 52 targeted contests plus 19 county portions of multi-county contests, each sized on one county's margin; a county portion is a target but not a targeted contest, so the 19 are not counted here.
The Weld check uses CORLA's published round comparison file.
Write-up: [docs/CLI_OBSERVER_SI.md](https://github.com/nealmcb/corla-observer/blob/main/docs/CLI_OBSERVER_SI.md) in [github.com/nealmcb/corla-observer](https://github.com/nealmcb/corla-observer)

---
class: table-slide
## Uniform vs Style-based Sampling

* Card styles say which contests each card carries
* Uniform sampling is inefficient for many contests
* Jefferson County, 2020, House District 27 contest, Titone won by **1,892 votes**, 3%

| | Uniform | Style-based |
|---|---:|---:|
| Cards sampled from | all 381,834 county cards | the 63,531 that carry HD 27 (17%) |
| Margin as a share of those cards | 0.50% | 3.0% |
| Cards needed for a 3% risk limit | ~1,470 | ~240 |

???
Votes: Brianna Titone 29,566, Vicki Pyne 27,674, Cory Schaeffer 3,468; margin 1,892. The race is on 63,531 of Jefferson County's 381,834 cards (CORLA's card counts). The diluted margin is the margin over the cards sampled from: over all the county's cards, as uniform sampling must use, 0.50%; over the cards carrying the race, as style-based sampling can, 2.98%. Cards needed at 3% with no discrepancies, Kaplan-Markov as CORLA estimates it: n = ln(0.03) / ln(1 − m / (2 × 1.03905)), giving 1,469 and 243. In the real audit the race was audited opportunistically on the 229 Jefferson cards drawn for other targets: risk 58%.

---
### Style-based sampling: same work, less risk

<img src="risk-bands.svg" width="88%">

???
Uniform, as audited: CORLA's 2020 general audit, all rounds; 8,306 distinct cards examined. Risk levels are our analysis's for all 560 contested contests, at the last round, with the discrepancies found: targeted contests as CORLA sized them, the rest opportunistic risk levels (Kaplan-Markov, gamma 1.03905). Contests not targeted get only the cards that happen to land on them, spread by county size, and their margins are diluted over all the cards in their counties.

Style-based: our analysis's model (stylish_all_contests, "Pass B", 3%), simulated from the 2020 CVRs of 59 counties with CORLA's 2020 seed. The state samples John Caron's strawman contests at 3% (175: statewide, legislative, judicial, regional; 3,797 cards); each county then spends up to 100 cards on its other contests, stopping early once all are at or under 3% (4,318 cards spent of 6,300). Total 8,115. Shown at Colorado's historical discrepancy rates; with zero discrepancies: 396, 46, 84, 34. The three contests Colorado would recount get the risk the cards landing on them give: Arapahoe County Commissioner District 3 (165 votes) 99%, District Attorney 18th Judicial District (1,418 votes) 76%, Glenn Ridge Estates PID Ballot Issue 6D (a tie) 100%.

John Caron's rlauxe comparison (his slide of 2026-12-04): CORLA's 66 2020 targets need 6,432 cards uniformly against 4,246 style-based in round 1 (8,006 against 4,443 in round 2), with simulated errors at the 2020 rate.

---
class: table-slide
## Style-based audits of legislative contests (draft for John to check)

| Colorado general election | 2020 | 2022 | 2024 | 2026 |
|---|---:|---:|---:|---:|
| Contested House and Senate contests | 77 | 76 | 75 | 74 |
| Targeted | 5 | 1 | 1 | 4 |
| Risk level at or below 3% | 59 | 36 | 18 | 32 |
| Cards examined, all contests | 8,306 | 6,454 | 4,897 | 5,553 |
| Est. cards for all at 3%, style-based | ≤ 4,100 | ≤ 6,400 | ≤ 5,200\* | ≤ 3,900 |

* Diluted margin over the contest's own cards: 2024 House District 1
  (10,071 votes), 0.68% → 26.4%, so ~1,064 → ~26 cards
* rlauxe's 2024 simulation: targets, statewide and most legislative contests in 4,792 cards
* Needs card styles in the ballot manifest

\*Not counting two House contests in recount range

???
Draft for John Caron to check, revise or reject. Every number below is from 2020, 2022, 2024 or 2026 general-election data as stated; estimates are labelled.

Counts and risk levels: our analysis's cross-election database, which we may publish (true_contests, risk_calculations at each contest's latest round, ballot_comparisons). "Contested" leaves out uncontested contests (no margin): 6 in 2020, 6 in 2022, 8 in 2024, 12 in 2026. "Targeted" means the whole contest was a formal target (coverage_status 'targeted'): 2020 House Districts 30, 44 and 46 and Senate Districts 19 and 27; 2022 Senate District 30; 2024 House District 10; 2026 House District 52 and Senate Districts 3, 20, 24. Every other legislative contest was audited opportunistically, on cards drawn for other targets, and has an opportunistic risk level computed from all cards examined in its counties, downsampled to the lowest county sampling rate. Median risk level of the contested legislative contests: 0.1% (2020), 4.2% (2022), 14.2% (2024), 4.9% (2026). Cards examined: distinct cards in the comparison files (2024's 4,897 matches rlauxe's uniform count). 2026 figures are from round 2 data, computed 2026-11-22.

Cross-check, 2024: John's rlauxe-based risk levels (not yet published) cover 67 of the 75 contested legislative contests; 14 of them at or below 3%, median 26%. They are higher than ours because rlauxe's n leaves out cards drawn for the statewide targets, which our analysis now counts.

Estimated cards (an estimate, not an rlauxe run): no-discrepancy Kaplan-Markov sample size n = ln(0.03) / ln(1 − m / (2 × 1.03905)), the formula behind CORLA's own estimates (it reproduces the estMvrs column of risks-via-kotlin.csv). Style-based diluted margin m = margin in votes / contest_ballot_card_count (CORLA's count of cards carrying the contest), not the count of all cards in the contest's counties. The slide shows the upper end of a range: from the larger of the House sum and the Senate sum (House districts do not overlap, and Senate samples can reuse House-sampled cards) up to the sum of both. Ranges: 2020, 2,449 to 4,066; 2022, 4,773 to 6,377; 2024, 3,555 to 5,186 (without the two recount-range contests); 2026, 3,184 to 3,903. Discrepancies would raise these numbers; the other targets' samples would still be needed, and would overlap these. The numbers come from a script of ours, not yet published.

2024 recount-range contests (margin at most 0.5% of the winner's votes): House District 16, 20,640 to 20,633 (7 votes; diluted margin 0.016% over its 44,231 cards, about 46,000 cards); House District 19, 28,417 to 28,294 (123 votes; 0.20%, about 3,600 cards). With them the 2024 upper figure is about 54,800.

House District 1 (2024, two counties): 10,071 votes; diluted margin 0.68% over the 1,472,050 cards in its counties, 26.4% over its own 38,105 cards. Our analysis counts 360 cards examined for it, giving an opportunistic risk level of 31%.

rlauxe simulation: https://github.com/JohnLCaron/rlauxe/blob/main/docs/cases/CorlaCounty2024.md ("Targeted contests plus important contests"; plot at https://johnlcaron.github.io/rlauxe/docs/cases/Corla24Dist/Corla24Dist-TargetPlus.html). Consistent sampling with card-style data, on CVRs simulated from county vote totals and card styles seen in the sampled cards: the targeted contests, all statewide contests, and contests whose names begin "State" or "Representative" needing fewer than 150 cards, in 4,792 cards, against 4,897 examined with uniform sampling. By the estimate above, 64 of the 75 contested 2024 legislative contests need fewer than 150 cards.

Prerequisite: a trusted upper bound on the cards carrying each contest, from card styles in the ballot manifest (the same rlauxe document, "CVRs vs Card Styles"). CORLA manifests do not carry card styles today.

---
## Best practices and what's next

* **Commit** the audit's inputs publicly before the seed
* **Redact automatically** (anonymize_cvr) and publish no small counts
* **Style-based RLAs**: cover more contests with less work
* **Independent observers** with verifiable records

???
anonymize_cvr 0.4.0: precinct redaction by default, rare contests and rare ballot types redacted.

---
class: table-slide
## Thanks

* Matt Crane (Clerks Association, former Arapahoe Clerk)
* Pilot county clerks Tiffany Lee (La Plata), Carly Koppes (Weld), Kevin Strauch (Morgan)
* Colorado Department of State
* Philip Stark

[github.com/nealmcb/corla-observer](https://github.com/nealmcb/corla-observer)
[github.com/nealmcb/anonymize_cvr](https://github.com/nealmcb/anonymize_cvr)
[github.com/nealmcb/auditcenter](https://github.com/nealmcb/auditcenter)

[sites.google.com/view/auditenhancement](https://sites.google.com/view/auditenhancement)

---
class: table-slide, wide
### Table 1

| Election | Total contests | Targeted | Opportunistic | Single-county | Partial multi-county | Statewide |
|---|---:|---:|---:|---:|---:|---:|
| 2019 | 576 | 52 | 524 | 457 | 117 | 2 |
| 2020 (general) | 652 | 60 | 592 | 510 | 142 | 0 |
| 2020 (presidential) | 2 | 2 | 0 | 0 | 0 | 2 |
| 2020 (primary) | 372 | 34 | 338 | 282 | 87 | 3 |
| 2021 | 666 | 54 | 612 | 537 | 127 | 2 |
| 2022 (general) | 961 | 43 | 918 | 801 | 135 | 25 |
| 2022 (primary) | 651 | 38 | 613 | 543 | 96 | 12 |
| 2023 | 661 | 43 | 618 | 511 | 148 | 2 |
| 2024 (general) | 721 | 63 | 658 | 555 | 142 | 24 |
| 2024 (presidential) | 2 | 1 | 1 | 0 | 0 | 2 |
| 2024 (primary) | 400 | 46 | 354 | 278 | 120 | 2 |
| 2025 | 640 | 62 | 578 | 515 | 124 | 1 |
| 2026 (general) | 981 | 52 | 929 | 814 | 141 | 26 |
| 2026 (primary) | 620 | 26 | 594 | 512 | 97 | 11 |
| **Total** | **7,905** | **576** | **7,329** | **6,315** | **1,476** | **114** |

???
Caption: Targeted and opportunistic contests by election, and by county span.

Presidential primaries: CORLA targeted only the plurality winner; the delegate allocation, the real outcome, was not audited, so these contests' outcomes are not risk-limited.

Across the full survey (the table), **576 of 7,905 contests (7.3%) were targeted, and the other 7,329 (92.7%) were audited opportunistically**. Targeted contests are consistently a small minority of the total — never more than about 12% (setting aside the 2020 and 2024 presidential primaries, with two contests each), and 4 to 5% in the 2022 general and the 2026 primary and general, where the number of small down-ballot contests grows faster than the number of contests formally selected to drive sampling.

---
class: table-slide, wide
### Table 1, earlier version: of which no comparison row

| Election | Total contests | Targeted | Opportunistic | of which no comparison row | Single-county | Partial multi-county | Statewide |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2019 | 576 | 52 | 524 | 22 | 457 | 117 | 2 |
| 2020 (general) | 652 | 60 | 592 | 66 | 510 | 142 | 0 |
| 2020 (presidential) | 2 | 2 | 0 | 0 | 0 | 0 | 2 |
| 2020 (primary) | 372 | 34 | 338 | 17 | 282 | 87 | 3 |
| 2021 | 666 | 54 | 612 | 21 | 537 | 127 | 2 |
| 2022 (general) | 961 | 43 | 918 | 37 | 801 | 135 | 25 |
| 2022 (primary) | 651 | 38 | 613 | 1 | 543 | 96 | 12 |
| 2023 | 661 | 43 | 618 | 69 | 511 | 148 | 2 |
| 2024 (general) | 721 | 63 | 658 | 59 | 555 | 142 | 24 |
| 2024 (presidential) | 2 | 1 | 1 | 0 | 0 | 0 | 2 |
| 2024 (primary) | 400 | 46 | 354 | 6 | 278 | 120 | 2 |
| 2025 | 640 | 62 | 578 | 30 | 515 | 124 | 1 |
| 2026 (general) | 981 | 52 | 929 | 53 | 814 | 141 | 26 |
| 2026 (primary) | 620 | 26 | 594 | 1 | 512 | 97 | 11 |
| **Total** | **7,905** | **576** | **7,329** | **382** | **6,315** | **1,476** | **114** |

???
Caption: Targeted and opportunistic contests by election, and by county span. "Of which no comparison row" is the part of the opportunistic count that no row of CORLA's comparison export names.

Contests by election (2019 through the 2026 general), from the analysis repository's talk_tables module (commit 0dba215 onward, the 2024 primaries included). This version splits out the opportunistic contests that no row of CORLA's comparison export names; every one of them still has an opportunistic risk level.

---
class: table-slide
### Table 2: Selection reproduction data: probably drop this slide

| Election | County-level targets | Statewide targets |
|---|---:|---:|
| 2019 | 63/63 | 1/1 |
| 2020 (general) | 63/63 | 3/3 |
| 2020 (presidential) | 0/0 | 2/2 |
| 2020 (primary) | 88/88 | 1/1 |
| 2021 | 63/64 | 1/1 |
| 2022 (primary) | 80/80 | 2/2 |
| 2022 (general) | 63/63 | 6/6 |
| 2023 | 63/63 | 1/1 |
| 2024 (general) | 63/63 | 2/2 |
| 2024 (presidential) | 62/63 | 1/1 |
| 2024 (primary) | 70/70 | 2/2 |
| 2025 | 73/73 | 2/2 |
| 2026 (primary) | 112/112 | 1/1 |
| 2026 (general) | 66/66 | 5/5 |

???
Caption: Selection-reproduction results by election.

Across the fourteen election instances where the necessary files exist (the earliest three instances predate the file formats this check requires), **956 of 958 checkable targets — 99.8% — reproduce the audit software's own official selection exactly: zero ballots missing, zero extra**, for every target but two. Results by election appear in the table. This table counts targets, not deduplicated contests as in Table 1 — a single county-level contest name run independently by, say, twenty counties contributes twenty targets here, so the two tables' totals are not meant to be compared directly.

The 2024 primaries (added 2026-12-04) are checked in the analysis's draw pool, with manifests completed from CORLA's own batch comparison file: the public Broomfield and Montezuma manifests for the state primary each lack the final batch of the manifest CORLA used, and 35 counties have no public manifest for the presidential primary. Larimer's manifest order (its tabulators interleaved batch by batch) cannot be recovered from that file, so its Democratic presidential target is the one not reproduced, and 4 of the 42 statewide Republican draws are placed only to Larimer, not to the card.

---
class: table-slide, wide
### Table 4: Discrepancy types

| Election | o2 | o1 | u1 | u2 | Total | Examined | Rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2018 general | 6 | 3 | 0 | 3 | 12 | 164,796 | 0.0073% |
| 2019 | 26 | 12 | 10 | 20 | 68 | 58,659 | 0.1159% |
| 2020 (general) | 59 | 69 | 85 | 47 | 260 | 234,333 | 0.1110% |
| 2020 (presidential) | 0 | 0 | 0 | 0 | 0 | 155 | 0.0000% |
| 2020 (primary) | 16 | 4 | 4 | 16 | 40 | 61,546 | 0.0650% |
| 2021 | 5 | 11 | 10 | 6 | 32 | 60,597 | 0.0528% |
| 2022 (general) | 54 | 39 | 36 | 24 | 153 | 233,223 | 0.0656% |
| 2022 (primary) | 6 | 8 | 5 | 7 | 26 | 118,827 | 0.0219% |
| 2023 | 5 | 3 | 9 | 2 | 19 | 35,486 | 0.0535% |
| 2024 (general) | 48 | 51 | 71 | 55 | 225 | 149,272 | 0.1507% |
| 2024 (presidential) | 0 | 1 | 1 | 0 | 2 | 3,346 | 0.0598% |
| 2024 (primary) | 4 | 2 | 2 | 2 | 10 | 58,877 | 0.0170% |
| 2025 | 4 | 6 | 3 | 4 | 17 | 47,706 | 0.0356% |
| 2026 (general) | 44 | 22 | 19 | 19 | 104 | 191,363 | 0.0543% |
| 2026 (primary) | 5 | 0 | 0 | 2 | 7 | 92,536 | 0.0076% |
| **Overall** | **282** | **231** | **255** | **207** | **975** | **1,510,722** | **0.0645%** |
| Overall rate | 0.0187% | 0.0153% | 0.0169% | 0.0137% | — | — | 0.0645% |

???
Caption: Two- and one-vote overstatement (o2/o1) and one- and two-vote understatement (u1/u2) discrepancy counts and rates by election; Total counts typed discrepancies only. The 2017 coordinated election and the 2018 primary have no comparison data; Table~\ref{tab:county-discrepancy-totals} gives CORLA's county totals for them.

Across every election with ballot-level comparison data (2018 general, aggregate counts for its targeted contests only, plus every "contest CSV"-era election, fifteen instances in all), **975 genuine, typed discrepancies were found across 1,510,722 examined contest-ballot comparisons, an overall rate of 0.065%** — broken down by Kaplan-Markov type and by election in the table.

---
class: table-slide
### Table 5: CORLA's untyped county totals, 2017 and the 2018 primary

| Election | Counties | Cards audited | Audited contests | Other contests | Total |
|---|---:|---:|---:|---:|---:|
| 2017 coordinated | 50 | 3,104 | 20 | 45 | 65 |
| 2018 (primary) | 58 | 7,971 | 17 | 74 | 91 |

???
Caption: Discrepancies in the 2017 coordinated election and the 2018 primary as CORLA's state audit reports count them, summed over each county's latest Round Summary block: ballot cards audited, and discrepancies in the county's audited contests and in its other contests. The counts are untyped and count a ballot card once in each group, so they are not comparable with the rates of Table~\ref{tab:discrepancy-typing-by-election}.

From our analysis: For the 2017 coordinated election and the 2018 primary, CORLA's state audit reports give only untyped county totals (the table): 65 discrepancies on 3,104 ballot cards audited in 50 counties in 2017, and 91 on 7,971 cards in 58 counties in the 2018 primary. CORLA's unit is not ours. For the 2022 general, which has both records, the state report's 7 discrepancies in audited contests and 52 in other contests are exactly the numbers of audited ballot cards with at least one genuine discrepancy in an audited contest and in any other contest; the same holds for the 2023 coordinated election and the 2026 primary. CORLA thus counts a card once in each group, however many of its contests disagree, where we count every contest: the 2022 general's 59 by CORLA's count are 186 genuine discrepancies (153 typed) by ours.

---
class: table-slide
### Table 6 (low importance): Secretary of State discrepancy reports, two transcriptions compared: to be reviewed, not included

| Election | Independently re-derived | Previously published | Gap |
|---|---:|---:|---:|
| 2020 (primary) | 119 | 122 | −3 |
| 2020 (general) | 276 | 280 | −4 |
| 2021 | 38 | 44 | −6 |
| 2022 (primary) | 86 | 93 | −7 |
| 2023 | 22 | 22 | exact |
| 2024 | 235 | 235 | exact |
| 2025 | 22 | 22 | exact |
| 2026 (primary) | 16 | 16 | exact |
| **Total** | **814** | **834** | **−20** |

???
Caption: Reconciliation of the independently re-derived discrepancy-report row counts against an earlier published tally of the same eight elections.

From our analysis: A from-scratch re-derivation of the same underlying Secretary of State reports, performed independently of an earlier published tally of the same eight elections, reproduces four of the eight exactly but comes up 20 rows short across the other four (814 versus 834 total, a 2.4% gap):

<!-- analysis tables: end -->

---
## More material

* Note big risks of internet ballots, limited to print-disabled voters
