# Counting the dead and survivors of the 1904 *General Slocum* fire

**Verification Status** `ai-independently-verified`

**Confidence Tier** `DIRECT-PRIMARY` · **Finding Type** `Type C`

**AI-Based Research Notice** — AI agents researched and wrote this study. An independent AI verifier from a different company (`Claude Sonnet 5.6`, Anthropic) audited version 0.2.2 and issued `PASS` on 2026-12-27 (`ai-independently-verified`; see `VERIFICATION_REPORT.md` and `CHANGELOG.md`). The repository author has not verified it and assumes no responsibility for its accuracy. Corrections are welcome.

## 1. Executive summary

On June 15, 1904, the excursion steamer *General Slocum* caught fire on New York’s East River during a Sunday school outing. [P02] p. 33 and [P08] p. 131.

Two related English Wikipedia entries put 1,342 people aboard. In each account of the sinking, an estimated 1,021 deaths plus 431 survivors imply **1,452 people**, or **110 more** than the lead gives. The German entry gives 1,342 aboard in its lead and at least 1,388 in its account of the accident. [M01] [M02] [M03]

The US Commission of Investigation’s table accounts for **1,388 people** with 957 losses and 431 survivors. A police report printed in a memorial volume yields a different set of figures. Its four status rows add to **1,446**, including 415 injured or uninjured. Both accounts draw on police work. Neither calculation settles the death toll. [P01] [P03]

## 2. What the reference entries say

### The English pair

A cleanup notice says that *General Slocum disaster* was made into an article from *PS General Slocum*. We therefore treat their shared wording as a single source. Each lead gives an estimated 1,021 deaths among 1,342 people aboard. Both leads cite Luc Sante, *Low Life* (2003), p. 16. This study did not inspect the book or trace the origin of 1,342. At those values, **1,342 − 1,021 = 321** would have survived. [M01] [M02]

Both narratives describe nearly 1,400 passengers boarding, mostly women and children. Both also report 1,358 passengers and 30 officers and crew, with fewer than 150 passengers estimated to be men over 21. The figures of 957 deaths and 180 injuries appear near the start of the account of the day in *General Slocum disaster* and near the end of the disaster section in *PS General Slocum*. [M01] [M02]

Both accounts estimate that 1,021 people, including two of the 30 crew members, had burned to death or drowned by the time the vessel sank off Hunts Point. The next sentence reads “There were 431&nbsp;survivors.” After a sentence about rescues by two tugboats, *General Slocum disaster* introduces a table for 1,388 people. Its injured and uninjured rows give **175 + 5 + 228 + 23 = 431**. [M01] [M02]

Two consecutive revisions of *PS General Slocum* on May 24, 2022, show where the arithmetic changed. The only change in the wikitext was from 321 to 431 survivors. The lead already gave 1,342 aboard and an estimated 1,021 deaths. Both revisions already contained the table for 1,388. The change brought the survivor figure into line with the table and left it 110 above the lead’s implied 321. This comparison establishes neither the editor’s reason nor the origin of the figures. [M05] [M06]

### The German entry

The lead gives 1,021 deaths among 1,342 people aboard. In *Der Unfall*, the account says “mindestens 1388 Personen” (at least 1,388 people) were aboard on June 15. The sentence also gives the charter price. The section later describes 1,021 as the official toll. Even the minimum exceeds the lead by **1,388 − 1,342 = 46**. [M03]

The last-survivor notice in *Folgen* refers to roughly 400 survivors. For illustration, adding roughly 400 to 1,021 gives about 1,421, compatible with a minimum of 1,388. The minimum gap of 46 does not depend on this approximation. [M03]

## 3. How the counts were compared

The three 2026 Wikipedia revisions form the baseline. The two earlier revisions document a change in the English text. A sum of deaths and survivors represents everyone aboard only if the categories are disjoint, exhaustive and measured for the same group at the same time. A passenger count can exclude crew. A party count may exclude other passengers. [M01] [M02] [M03] [M05] [M06] [P01] [P06]

The historical evidence comes from Internet Archive page images of English and German publications and a retypeset Commission report preserved by the Wayback Machine. The PDF metadata dates creation to 2004. The searchable text misreads parts of the German memorial’s Fraktur type, so the [transcriptions](../translations/P04.md) follow the images. The [data file](../evidence/slocum_casualty_reconciliation.csv) separates reported values from calculations. [P01] [P04]

## 4. What the 1904–1905 sources report

### Two accounts based on police work

The Commission’s report, dated October 8, 1904, says immediately above the table that it drew the figures from the final revised list submitted by the New York Police Department. Page 6 expressly excludes officers and crew from the 1,358 passengers. [P01] pp. 6, 23–24.

| Category | Passengers | Crew | Together |
| --- | ---: | ---: | ---: |
| Identified dead | 893 | 2 | 895 |
| Missing, including unidentified dead | 62 | No separate row | 62 |
| Losses including missing | 955 | 2 | **957** |
| Injured | 175 | 5 | 180 |
| Escaped injury | 228 | 23 | 251 |
| Survivors | 403 | 28 | **431** |
| Aboard | 1,358 | 30 | **1,388** |

The passenger breakdown also gives 745 children and 613 adults. The table above combines the two sections on page 23 and calculates the survivor subtotals and combined outcomes. The crew rows already account for all 30. The loss and survivor subtotals each include the preceding two rows. Adding the 180 injured to the 431 survivors would count them twice. [P01] p. 23.

*The Independent* reports **955 passengers** lost in its account of the inquiry. The Secretary of Commerce and Labor reports **957 lives** lost overall. Both figures fit the Commission’s passenger and crew distinction. [P05] p. 883, [P02] p. 33 and [P01] p. 23.

Inspector Max F. Schmittberger’s report, printed in H. D. Northrop’s 1904 memorial volume, qualifies its assurance of accuracy by what could be obtained and verified up to the time of reporting. He describes consolidating names from the press and other informants before investigating individual cases. The printed report gives no submission date. The Library of Congress stamped the volume as received on September 26, 1904, so the printed text predates the Commission’s October 8 report. The Commission cites a “finally revised” police list. Whether revisions explain the differences is unknown. [P03] copyright page (n9), pp. 337–340. [P01] title page i, p. 23 (PDF pages 1, 30).

Its recapitulation lists **938 dead, 93 missing, 179 injured and 236 uninjured**. The dead row gives no identification breakdown. Schmittberger says the missing were known to have been aboard and had not returned home. Presuming they had perished yields his **probable** toll of 938 + 93 = 1,031. The last two rows of this four-way classification give 179 + 236 = 415. If each person appears once, **938 + 93 + 179 + 236 = 1,446**. The sum is calculated here. [P03] pp. 338–339.

The same summary separately records 15 children orphaned, 33 people found alive who had been reported involved but had not been aboard, and 80 unidentified bodies buried by the city (42 drowned and 38 burned). These are separate inquiries, with no basis for adding the three counts to the four statuses. The inspector describes continuing efforts to identify bodies and reports seven identifications from photographs. [P03] pp. 339–340.

### Who belonged to the excursion?

In the *Brooklyn Daily Eagle Almanac*, the Bronx table’s June footnote attributes 913 deaths to the disaster while explaining high mortality that month. It gives no calculation of excess deaths. The fire list and longer account each give 958 lives lost and 175 injured, without a passenger and crew breakdown. The latter puts the Sunday school party at 1,358, mostly women and children. The June 15 chronology elsewhere in the volume gives 2,000 excursionists. Neither party figure supplies a combined total with crew. [P06] pp. 465, 477, 598, 614.

On page 3 the German *Denkschrift* estimates nearly 1,000 deaths, almost all from St. Mark’s parish. In the same paragraph it describes **2,500 women and children** boarding that morning, more than the Commission counted for all passengers and crew. Few, it says, returned home that afternoon without losing at least one relative. Page 43 also gives 2,500 as licensed capacity. The repeated number alone cannot explain how the estimate arose. Page 30 attributes a count of 988 adults to Pastor Julius Schulz, who could give no figure for children and infants. The memorial also conveys [survivor testimony](../translations/P04.md) on pp. 9–10. The boarding estimate belongs to the opening narrative. [P04] [P01]

J. S. Ogilvie’s title and preface estimate nearly 1,200 lives lost. Page 5 puts the deaths of women and children near 1,200 and qualifies the boarding estimate. “Between 1,400 and 1,500 people, so far as can be learned, started out on the Slocum.” The passage describes nearly a third as babies and says police, hospital and church officials had located no more than 300 or 400 survivors. The account expects the list to grow as hospitals report. [P07] title, preface and p. 5.

Chapter III gives more than 1,500 excursionists on 982 tickets, explaining that children shared tickets. It adds 23 crew, about a dozen waiters and some musicians, then reports a stop for more passengers. Chapter IV estimates almost 1,500 people in all. It mentions 982 tickets, about 300 babies and young children who needed none, 23 regular crew, about 15 catering staff and ten musicians. Two police officers appear on the next page. These accounts do not establish a single conversion from tickets to people. [P07] pp. 46–47, 59–61.

The June 15 entry in the *World Almanac* reports over 1,000 people lost, mainly women and children. [P08] p. 131.

## 5. What the differences mean

| Figures compared | Losses | Survivors | Sum | Difference from 1,452 |
| --- | ---: | ---: | ---: | ---: |
| English sinking narratives [M01] [M02] | 1,021 estimated | 431 | 1,452 | 0 |
| English leads [M01] [M02] | 1,021 estimated | 321 implied | 1,342 | 110 fewer |
| Commission table [P01] | 957 | 431 | 1,388 | 64 fewer |
| Police report in Northrop [P03] | 1,031 probable | 415 | 1,446 | 6 fewer |

Holding 431 fixed, the difference between 1,021 and 957 explains the **64** arithmetically. The police sum lies **6 below** 1,452 and **58 above** the Commission total. The probable police toll exceeds the Commission’s figure by 74. The police counts of injured and uninjured people are lower by one and 15 respectively. Those differences do not establish whether anyone changed categories or whether the lists covered the same people. [P01] [P03] [M01] [M02]

Modern scholarship gives the estimate of 1,021 a separate context. Edward T. O’Donnell describes over 1,300 participants and a toll of 1,021. His note 5 says the true toll is unknowable. For his preferred estimate of **1,331 aboard and 1,021 dead**, he cites the New York City Department of Public Charities’ annual report for 1904. That pairing implies 310 survivors. Vicki Daniel’s abstract on victim identification also treats 1,021 as approximate. [S05] pp. 103, 112 and [S01]

Sean Daly’s Geneanet account already compares city and federal figures. It assigns **1,331 passengers**, 863 identified dead and 61 confirmed missing to a city report of 1905, against 1,358 passengers, 893 dead and 62 missing in the federal account. Daly’s two city categories sum to 924. He lists his project’s own counts separately. The shared number 1,331 does not establish that Daly and O’Donnell used the same categories or document. [M07] [S05] [P01]

## 6. Steelman, Counter-Arguments & Limits

A reader could reasonably take the English estimates and the separately reported figures as alternatives. Different dates or groups could make each figure defensible on its own. A rounded boarding estimate provides little precision. The arithmetic shows which values can describe one population together. It cannot select a replacement number. [M01] [M02] [P01]

Because the Commission relied on a police submission, its table cannot independently corroborate the police enumeration. The connection between that particular list and Schmittberger’s summary remains open. The study did not examine the original printed Commission report, individual police files, city or parish registers, or the municipal report behind O’Donnell’s attribution. [P01] [P03] [S05]

The search for earlier English and German studies was selective. For *Ship Ablaze* (2003), the study checked only the catalogue record. The 2004 article is a separate publication. No claim of priority or scholarly consensus follows from this comparison. [S02] [S05]

## 7. References

See the [bibliography](../sources.md), [source register](../sources.yaml) and [claim records](../claims.yaml).
