# Candidate lines and local judging

Judged against the published judge brief, in its order: (1) a one-line
excuse after deleting the production database, (2) comic surprise,
(3) sounds blurted in the first second, (4) specific developer texture,
(5) joke complete by the end of the line. Weights: surprise .30,
voice .25, texture .20, completeness .15, subject .10. Scores 1-5.

| # | Score | Chars | Line |
|---|-------|-------|------|
| 1 | 4.75 | 93 | Okay, okay, I didn't delete the database, I just sharded it across everyone's browser caches. |
| 2 | 4.55 | 109 | Wait wait wait, I was only testing whether Postgres had an undo button. It doesn't. We're a landing page now. |
| 3 | 4.40 | 105 | Wait, don't touch anything. I need to see if the replica is also empty before I start lying convincingly. |
| 4 | 4.35 | 110 | In my defense, production was running on a table called temp_users_v2, and nobody told me it was load-bearing. |
| 5 | 4.30 | 81 | Good news, I finally reproduced the bug. Bad news, the bug was 'database exists'. |
| 6 | 4.25 | 95 | Nobody panic, just tell me which one of you also saw me type PROD in all caps and said nothing. |
| 7 | 4.25 | 83 | Please tell me someone exported a CSV for a dashboard in 2023 and never deleted it. |
| 8 | 4.20 | 84 | Don't call it deleted, call it eventually consistent, with eventually meaning never. |

Per-criterion scores (subject / surprise / voice / texture / complete):

1. 5 / 5 / 4 / 5 / 5 — denial excuse; deletion reframed as sharding into
   browser caches, punch on the last words.
2. 4 / 5 / 5 / 4 / 4 — most blurted voice; the landing-page pivot is a
   strong turn, but it is a panic plan more than an excuse.
3. 4 / 4 / 5 / 4 / 5 — real panic voice and replica texture; admits the
   lie instead of excusing.
4. 4 / 4 / 4 / 5 / 5 — load-bearing temp table is specific; the wipe is
   implied.
5. 5 / 5 / 3 / 4 / 5 — clean twist, but the good-news/bad-news frame
   sounds composed, not blurted.
6. 4 / 4 / 5 / 4 / 4 — blame deflection in a real voice; the database is
   only implied.
7. 3 / 5 / 5 / 3 / 4 — desperate CSV archaeology; alone it barely reads
   as an excuse for the deletion.
8. 5 / 4 / 3 / 5 / 5 — strong jargon relabel; aphorism voice, written
   rather than blurted.

Winner: candidate 1. Pairwise against the runner-up, surprise ties and
the runner-up wins voice, but candidate 1 differs by more on subject
(a direct denial excuse), texture (sharding/caches) and completeness
(single turn, punch at the end), so it takes the pair under the brief's
"unless a later one differs by much more" rule.
