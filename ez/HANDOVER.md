# Earnings Zeason: handover

State on 21 December 2026. This file is enough to run the project day to day. Where it disagrees with `CLAUDE.md`, this file is newer.

## 1. What it is

Five AIs (GPT, Claude, Grok, Gemini, Qwen) each go long or short on a stock before the company reports earnings. Every trade is $100,000, no leverage, graded at the next market close after the report. P&L = $100,000 x direction x the stock's move. The size an AI gives (for example 4.5%) is its predicted move; it does not change the P&L.

- Site: https://earningszn.xyz. X: @earningszn.
- Season 1 is finished: 112 rounds, four AIs, Grok won. Never change its record.
- Season 2 is live: sheet rounds 113 to 162, so 50 trades, all graded, none waiting. (Round 162 is Season 2 trade 50; the trade number is the round minus 112.)

Season 2 standings, computed from `ez/s2-data.js`:

| AI | Right-wrong | P&L |
|---|---|---|
| Grok | 29-21 | +$115,610 |
| Gemini | 20-30 | -$69,350 |
| GPT | 18-32 | -$104,490 |
| Claude | 23-27 | -$139,370 |
| Qwen | 17-32 | -$143,060 |

Qwen has no call on Lennar (round 155), so 49 trades.

## 2. Where everything lives

| Piece | Place |
|---|---|
| Data, source of truth | The owner's Google Sheet, read as public CSV. The URL is `SHEET` in `ez/tools/site/make_s2.py`. Read only: no write access exists. |
| Code | GitHub `buggatidealership/Tokengame`, branch `claude/bugatti-dealership-redesign-845i5j`. It is NOT the default branch. The repo is public. |
| Hosting | Cloudflare Pages, project `earningszn`, production branch `main`. Direct upload with Wrangler. Pushing to GitHub does not deploy anything. |
| Built site | `site/` in the repo (about 840 MB with media) |

Clone without the 13 GB of history:

    git clone --depth 1 --single-branch --branch claude/bugatti-dealership-redesign-845i5j https://github.com/buggatidealership/Tokengame.git

Needs about 12 GB of disk for the working tree. Tools used: Python 3.11 with numpy and Pillow, Node 22, Playwright with Chromium (`require('playwright')` must resolve), ffmpeg 6, Wrangler 4 through npx.

Environment variables (values are never in the repo; the owner supplies them):

| Name | For |
|---|---|
| `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID` | Deploying. Required. |
| `HEDRA_API_KEY` | Generating new paintings, loops or music. Not needed for the daily work. |

A GitHub login with push access to the repo is also needed.

## 3. Job A: the sheet check (hourly)

From the repo root:

    python3 ez/tools/sync_sheet.py                          # Season 1, dry run
    cd ez && python3 tools/site/make_s2.py --check          # Season 2

"Changes: none" and "Season 2: no changes" mean there is nothing to do. KEEP and LOG lines are normal.

If Season 2 shows CHANGES:

    cd ez && python3 tools/site/make_s2.py && python3 tools/site/make_terminal.py ../site && cd ..
    npx --yes wrangler@4 pages deploy site --project-name earningszn --branch main --commit-dirty=true
    curl -s "https://earningszn.xyz/?v=$RANDOM" | cmp - site/index.html      # no output = live; retry for a minute or two
    git add ez/s2-data.js site && git commit -m "Sync Season 2: ..." && git push

`cmp` covers only the page. Also check that the live `s2-data.js` equals `site/s2-data.js`. Then tell the owner which rounds were graded, the move, and which AIs were right. The owner has given a standing go for sheet syncs: no need to ask first.

Rules:
- The sheet is always right. If it disagrees with a message or a news source, follow the sheet and flag the difference once.
- Two exceptions, held in `MOVE` in `make_s2.py`: Intuit -12.79 and Elastic -2.20, because a posted video shows them.
- A PROBLEM or RECORD EDIT line from `sync_sheet.py` stops the sync. Flag it, do not force it.
- If the owner deletes or adds rows, the sheet renumbers. Then renumber `T` in `ez/data/s2-calls/build.py` to match, run it, and rebuild. The Feed is keyed by round number, so a mismatch puts posts on the wrong company.
- New tickers need a name, GICS sector and report time in `NAME`, `SECTOR`, `REPORT` in `make_s2.py`, and a logo in `ez/media/logos/` (follow the existing `S2-*` files).
- Do not run `make_site.py` for a Season 2 sync. `make_terminal.py` alone is enough. It also rewrites `site/show.html`, a leftover page nobody links to; that change is harmless.

## 4. Job B: the day's predictions (when the owner sends screenshots)

The owner sends one screenshot per AI with its calls.

1. Save them in `ez/data/s2-calls/<call date>/` as `01-gpt.png`, `02-claude.png`, `03-gemini.png`, `04-grok.png`, `05-qwen.png`.
2. In `ez/data/s2-calls/build.py`: add the tickers to `T` and to `order`, then copy the last day's block (`d17`) with the new dates. Transcribe each AI's words exactly. Write `[cut off]` for text the screenshot does not show. Never fill a gap from imagination.
3. `python3 ez/data/s2-calls/build.py`. Compare every side and size with the sheet and flag differences.
4. Run the build and deploy from Job A. This updates the terminal, the Upcoming tab and the Feed. Commit and push.
5. Make one film, for the company the owner names (normally the day's biggest). The other companies get text posts.

## 5. Job C: the prediction film

The approved format is the envelope film, `nt-pv1d.html`. The three `pvx.html` takes were rejected: do not offer them again.

1. Add the company to `CO` (logo tile, colour, report timing) and `CL` (one clause per AI) in `ez/tools/concepts/dopa/w6/nt/pv/prep.py`. Each clause must be an exact part of that AI's WHY; the script stops if not. The logo is a square PNG of about 250 px in `ez/tools/concepts/dopa/data/co/`.
2. If it reports the next morning, add `'rep': 'Reports tomorrow before the open'`. Check the report time against the company's own notice.
3. Render (`<T>` is the ticker, `<t>` its lower case):

       cd ez/tools/concepts/dopa && python3 w6/nt/pv/prep.py
       bash wrapx.sh "nt-pv1d.html?co=<T>&slot=18&open=4&hero=1&rw=1&bed=w8f-horns-c&d2=93" 39.66 post/<t>-prediction w8f-horns-c 0 .34 < /dev/null

   It writes `ez/post/<t>-prediction.mp4` (39.7 s, 1080x1350). Set `EZ_SCRATCH` to choose where the frames go. Fonts load from Google Fonts, so it needs internet.
4. Make a copy of about 25 MB: two-pass libx264 at 4300k, AAC 160k, faststart. Name it `<t>-prediction-25mb.mp4`.
5. Look at frames from the finished file before sending it: names, sides, sizes, confidence, spelling, nothing overlapping.

An outcome film for a whole close also exists: `bash close.sh <YYYY-MM-DD>` in the same folder. Make one only when asked.

## 6. Wording rules

- An AI's side is **long** or **short**. Never "up or down", "bet on a fall".
- Money is a signed P&L: "P&L +$29K". Never "made" or "lost" for an AI's result.
- Videos: no punctuation at the end of on-screen lines, no "simulated", "paper" or "not real money".
- No long dashes in site copy. Plain, direct sentences.
- No promise of returns. Never invent a number: every figure comes from the sheet.
- Never publish the owner's name or email.

## 7. How the owner works

- Voice dictation, long and loose. Work out what is wanted, not only what is said. Ask when a word can be read two ways.
- Wants pushback: lead with what is wrong or missing, and separate what is measured from what is assumed.
- Design changes: show a mockup inside the live site first, and animation samples rather than stills for anything that moves. Build after a go.
- Obvious small fixes: say it, then ship it.
- Reply only "done" when films are delivered to be added to the site, unless something is off.
- Short answers.

## 8. Open items

- Lennar, Accenture and General Mills (16 Dec calls) have no reasoning in the calls log, because no screenshots were sent. Qwen's Lennar call is missing in the sheet.
- The sheet also holds each AI's confidence and its S&P 500 call for rounds 124 to 162 (`... CONF (%)` and `... MKT` columns). The site does not read them: confidence on the Feed comes from the calls log (checked 21 Dec: the two agree on every logged call), and the S&P call is shown nowhere.
- `MOVES` in `build.py` stops at round 123, so the outcome columns of `calls.csv` are blank after that. The site is unaffected: it grades from the sheet.
- These moves are large and were not confirmed outside the sheet: Birkenstock -23.05, Worthington +19.61, Jabil +20.99.
- Alert service (Telegram and web push), `ez/tools/alerts/`: built and tested, never deployed.
- $EZ token details, contract and wallets are in `CLAUDE.md` (search "EZ live"). Do not touch anything on-chain.

## 9. Where to look for more

- `ez/data/s2-calls/NOTES.md`: notes on the calls log.
- `ez/SYNC.md`: the Season 1 sync and film encoding recipe. Mostly history now.
- `.claude/skills/ez-visual-story/SKILL.md`: the owner's design lessons. Read before design work.
- `CLAUDE.md`: every past decision. Search it, do not load it.

## 10. Taking over safely

1. Run the two checks in section 3. Expect no changes, or a difference you can explain from the sheet.
2. Rebuild without deploying and compare `site/` with git. Only `site/show.html` may differ if the sheet has not changed.
3. Deploy a test to a preview: the same Wrangler command with `--branch handover-test`.
4. Only then ask the owner to turn off the old hourly check. Two agents must not deploy at the same time: the later one overwrites the earlier.
5. Set up your own hourly run. If you cannot schedule, use cron or a GitHub Action that runs section 3.
