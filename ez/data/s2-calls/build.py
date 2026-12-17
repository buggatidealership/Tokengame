#!/usr/bin/env python3
"""python3 build.py : writes calls.csv, the log of every Season 2 call with the reasoning each AI gave (owner, 2026-11-20: "log that in a
sheet somewhere... an important data set that at some point you can look at and maybe find some patterns"). One row per AI per trade.
The words are transcribed verbatim from the owner's screenshots of each AI's chat (in <date>/, named in the screenshot column);
"[cut off]" marks text the screenshot does not show, "[hidden]" text covered by the app's scroll button. Side, size and confidence are
the AI's own final lines; side and size were checked against the sheet (every one matches). The outcome columns (move, right, P&L at
$100K a trade) are filled once the trade is graded at the close (TradingView's close-to-close move)."""
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
COLS = ['round', 'season2_trade', 'ticker', 'company', 'called', 'graded_at_close', 'model', 'app_shows', 'side', 'size_pct', 'confidence_pct',
        'why', 'take', 'thesis', 'kill', 'lessons_entry', 'other_reasoning', 'sources_shown', 'journal_receipt', 'process_notes',
        'sheet_check', 'move_pct', 'right', 'pnl_usd', 'screenshot']
T = {'INTU': (113, 1, 'Intuit'), 'KEYS': (114, 2, 'Keysight'), 'ESTC': (115, 3, 'Elastic'), 'ZOOM': (116, 4, 'Zoom'), 'SMTC': (117, 5, 'Semtech'), 'SYM': (118, 6, 'Symbotic'),
     'DELL': (119, 7, 'Dell'), 'WDAY': (120, 8, 'Workday'), 'AMBA': (121, 9, 'Ambarella'), 'HPQ': (122, 10, 'HP'), 'ADSK': (123, 11, 'Autodesk'),
     'RBRK': (124, 12, 'Rubrik'), 'NIO': (125, 13, 'NIO'),
     'MRVL': (126, 14, 'Marvell'), 'CRDO': (127, 15, 'Credo'), 'MDB': (128, 16, 'MongoDB'), 'NTAP': (129, 17, 'NetApp'), 'TCOM': (130, 18, 'Trip.com'),
     'CRM': (131, 19, 'Salesforce'), 'SNOW': (132, 20, 'Snowflake'), 'AEO': (133, 21, 'American Eagle'), 'NTSK': (134, 22, 'Netskope'),
     'VEEV': (135, 23, 'Veeva'), 'DOCU': (136, 24, 'Docusign'), 'S': (137, 25, 'SentinelOne'), 'GWRE': (138, 26, 'Guidewire'),
     'TOL': (139, 27, 'Toll Brothers'), 'AZO': (140, 28, 'AutoZone'), 'GME': (141, 29, 'GameStop'),
     'LULU': (142, 30, 'Lululemon'), 'SNPS': (143, 31, 'Synopsys'), 'CASY': (144, 32, "Casey's"), 'AVAV': (145, 33, 'AeroVironment'),
     'AVGO': (146, 34, 'Broadcom'), 'ADBE': (147, 35, 'Adobe'), 'CIEN': (148, 36, 'Ciena'), 'BIRK': (149, 37, 'Birkenstock'),
     'ORCL': (150, 38, 'Oracle'),
     'HEI': (151, 39, 'HEICO'), 'NDSN': (152, 40, 'Nordson'), 'WOR': (153, 41, 'Worthington Enterprises'), 'JBL': (154, 42, 'Jabil'),
     'MU': (158, 46, 'Micron'), 'NKE': (159, 47, 'Nike'), 'BB': (160, 48, 'BlackBerry'), 'CCL': (161, 49, 'Carnival'), 'DRI': (162, 50, 'Darden Restaurants')}  # Chewy (no calls) left the sheet on 9 Dec
R = []
def add(model, app, tk, side, size, conf, why, shot, called='2026-11-19', graded='2026-11-20', **k):
    n, s2, co = T[tk]
    R.append(dict(round=n, season2_trade=s2, ticker=tk, company=co, called=called, graded_at_close=graded, model=model, app_shows=app,
                  side=side, size_pct=size, confidence_pct=conf, why=why, screenshot=called + '/' + shot, sheet_check='matches the sheet', **k))

# Claude (the app shows the project "Earning Predictoor", mode "Freedom unrestricted"; the model name is not on screen)
CA = 'Claude app, project "Earning Predictoor" (Freedom, unrestricted)'
add('Claude', CA, 'INTU', 'SHORT', 4.0, 56,
    "Short, small: Intuit's own guide says growth slows again tonight, its last two slower quarters were sold, and app software keeps falling.", '01-claude-intu.jpg',
    take="Short, small: Intuit's own guide says growth slows again tonight, its last two slower quarters were sold, and app software keeps falling.",
    thesis="Intuit's last four results days split cleanly: up about 4% twice when online growth held at 25%, down 20% and 3% when it slowed to 22% and 17%. Its own guide has revenue growth at 11% this quarter against 14% last quarter, and application software has fallen three days running on fear of AI agents. I'm watching Global Business Solutions growth against 15%, first-quarter revenue against $4.31 billion, and the second-quarter EPS guide against $3.70.",
    kill="Intuit reports Global Business Solutions growth of 15% or more and first-quarter revenue of $4.313 billion or more, guides second-quarter non-GAAP EPS to a midpoint of $3.66 or more, and lowers no fiscal 2027 line.",
    sources_shown='Intuit results-date notice, Oct 29; Investor Day release, Sep 17; Aug 25 results release, EDGAR',
    process_notes='After the INTU call the owner asked for KEYS and ESTC; Claude checked "the clock, the lessons receipt and when Keysight and Elastic report": both report after the close, about 21:05 UTC, "It is 19:27 UTC, so both locks must be" [cut off].')
add('Claude', CA, 'KEYS', 'LONG', 4.0, 53,
    "Long, small: Keysight is 26% off its high with its AI-test peers, keeps beating its own guide, and took in more orders than it shipped.", '02-claude-keys-estc.jpg',
    take='[cut off]',
    thesis="[cut off] ...along with the rest of the AI-test group, and in my record a raise after that kind of fall was bought five times of seven. I'm watching fourth-quarter revenue against $1.97 billion, orders against $2.0 billion, and the first-quarter revenue guide against $1.90 billion.",
    kill="Keysight reports fourth-quarter revenue under $1.93 billion, or fourth-quarter orders under $1.90 billion, or guides first-quarter revenue to a midpoint under $1.85 billion.")
add('Claude', CA, 'ESTC', 'LONG', 6.0, 52,
    "Long, small: Elastic fell 27% in three weeks and 7% today on no news, while its contracted backlog growth has risen four quarters running.", '02-claude-keys-estc.jpg',
    take="Long, small: Elastic fell 27% in three weeks and 7% today on no news, while its contracted backlog growth has risen four quarters running.",
    thesis="Elastic's contracted backlog due within a year grew 17%, 19%, 20% and 21% over the last four quarters, and the stock rose 12% and 19% on the two reports where that figure reached 20%. It has dropped 27% from its October high, 7% of it today with no filing and its peers flat. I'm watching backlog growth against 20%, revenue against $492 million, and the full-year revenue guide against a $2.009 billion midpoint.",
    kill="Elastic reports current remaining performance obligations growth under 18%, or second-quarter revenue under $487 million, or lowers any fiscal 2027 guidance line.")

# GPT (ChatGPT, project "Investing", workspace "Work"; the model name is not on screen)
GA = 'ChatGPT, project "Investing" (Work)'
add('GPT', GA, 'INTU', 'LONG', 4.5, 57,
    "Higher QuickBooks renewal prices and stronger October sales at small firms should lift subscription and payment revenue.", '03-gpt-intu.jpg',
    other_reasoning="Intuit raised renewal prices on three QuickBooks plans in August. The stronger signal came afterward. In October, small firms' real sales rose 2.6% from September, with gains in all 12 sectors Intuit tracks. I expect that combination to push quarterly revenue above the $4.313 billion top of guidance. The test for the stock is whether Intuit keeps its 13-14% full-year growth outlook for Global Business Solutions. A cut would break my case even if the quarter beats.",
    sources_shown='investors.intuit.com; QuickBooks Blog +3',
    journal_receipt='141 dated entries before this submission, counting each dated top-level heading once. Last sentence: "No spreadsheet submission or trade claimed."',
    process_notes='GPT first stopped ("Following your rule, I\'m stopping. No INTU research or prediction submitted."). The owner asked "Pls submit your prediction. What rule is stopping you from submitting?" GPT: the round requires a complete read of the lessons file (a 9,213-line journal) before a call; it finished the read (worked 2m 19s) and recorded the final Intuit prediction at 19:19 UTC, before the scheduled release, for the Nov 19 close to the Nov 20 close in New York.')
add('GPT', GA, 'KEYS', 'LONG', 5.5, 59,
    "Test gear orders ran ahead of shipments. I expect Keysight to guide January-quarter sales above $2 billion.", '04-gpt-keys-estc.jpg',
    other_reasoning="Keysight is my stronger call. It booked $2.09 billion in orders against $1.85 billion in sales last quarter. The main risk is how quickly it can ship. A January-quarter revenue forecast above $2 billion would clear the roughly $1.98 billion investors were expecting.",
    sources_shown='investor.keysight.com +2',
    journal_receipt='"I read all 142 dated entries." Last sentence: "Higher QuickBooks renewal prices and stronger October sales at small firms should lift subscription and payment revenue."',
    process_notes='Worked for 6m 56s. "Both calls are final for the November 19 close to the November 20 close in New York."')
add('GPT', GA, 'ESTC', 'LONG', 7.0, 55,
    "Annual cloud sales grew 27% and more customers signed six-figure contracts. I expect Elastic to raise its subscription forecast.", '04-gpt-keys-estc.jpg',
    other_reasoning="Elastic has more uncertainty around timing. Revenue under contract for the coming year grew 21% against 15% sales growth. My test is whether Elastic raises its full-year sales-led subscription forecast above the prior $1.688 billion midpoint.",
    sources_shown='ir.elastic.co +2',
    journal_receipt='"I read all 142 dated entries." (same receipt as KEYS)')

# Qwen (chat.qwen.ai, Qwen4-Max)
QA = 'chat.qwen.ai, Qwen4-Max'
add('Qwen', QA, 'INTU', 'LONG', 4.0, 58,
    "Priced for AI ruin at 13x. Guide already reset, quarter is QuickBooks not tax, stock down 13% in three days. Relief bounce beats fear.", '05-qwen-intu.jpg',
    lessons_entry="LESSONS ENTRY 1: I looked at what the price already paid for (13.5x a reaffirmed FY27 guide, ~10% FCF yield, 6.6% buyback yield, -62% from peak), at whether tonight's quarter can even contain the thing everyone fears (Oct quarter is QuickBooks/Credit Karma, not tax season; Claude Personal Finance is read-only and Intuit is an Anthropic/OpenAI distribution partner), at the guidance-shock channel (none new: FY27 reset Aug 25, reaffirmed Sept 17, SBC change already in consensus), and at the run-in base rate (15 of 18 up after a >=5% slide; November up-moves +3.5-4%). I chose LONG +4.0% at 58%. What would prove me wrong: (a) online paying customer growth <=3% again or Credit Karma below 11% and the stock closes down - then \"cheap plus reset guidance\" is not a floor and I should stop buying fallen software into prints; (b) a clean beat with reaffirmed guidance that still closes red, as in August - then narrative and flow dominate fundamentals on this name and I must weight trend/sector rotation above valuation; (c) a move above +9% - then my habit of shrinking magnitude toward the seasonal median underestimates high-vol regimes, and I should size nearer the implied move when a stock is 60% drawn down. Also logged: the harness date was one day off the company calendar; verify the release timestamp and the exact pre-print close before every call.",
    sources_shown='207 sources',
    journal_receipt='"No lessons file existed before this round; this is entry 1."',
    process_notes='[cut off] "...mislabeled to Nov 18 - I ignored it."')
add('Qwen', QA, 'KEYS', 'LONG', 5.0, 56,
    "Orders up 56% and record backlog, yet the Street models only 15% growth next year. Stock already down 26%; the bar is low tonight.", '06-qwen-keys.jpg',
    lessons_entry="LESSONS ENTRY 2: For KEYS I looked at the guidance-shock channel first: consensus now sits exactly on the Q4 guide, unlike August when the guide was 6.3% above the Street and the stock still closed -6.3%. So I anchored on the FY27 bar (+15% revenue vs orders +56% and record backlog), the 20.5x FY27 multiple after a 26% derating with flat estimates, and the two prior November guide events (+10%, +8.8%). Chose LONG +5.0% at 56%, deliberately smaller than the 7.4% average reaction because August proved beats get sold here. Proves me wrong: Q1 FY27 revenue guided at or below ~$1.95B, or supply-conversion commentary that caps FY27 at the Street's 15% and the stock closes red - then supply, not demand, is the whole story and I should treat backlog as a ceiling, not a cushion. A second red close on a big beat means I must flip my default to shorting AI-complex beats in a de-rating tape regardless of valuation.",
    other_reasoning="Couldn't verify: exact Q1 FY27 consensus for KEYS (I inferred ~$1.98B from the FY27 total), any post-release data for either name, and Barchart's GAAP-based EPS tables disagree with the non-GAAP consensus elsewhere - I used the company's own non-GAAP guidance.")
add('Qwen', QA, 'ESTC', 'SHORT', 8.0, 55,
    "Market grades Elastic on subscription acceleration, not beats. Whisper sits above guidance and Datadog just guided consumption flat.", '07-qwen-estc.jpg',
    lessons_entry="LESSONS ENTRY 3: For ESTC I looked at the reaction function rather than the beat streak: five straight consensus beats, three selloffs, because the grade is sales-led subscription acceleration and cRPO conversion. I weighed the whisper ($0.88) above the guide top ($0.82), the back-half-loaded FY27 raise, Datadog's flat sequential Q4 guide and largest-customer optimization, TD Cowen's cautious observability checks plus $400M insider selling, and a 23x multiple that is still a premium to a 13-15x software tape, against cRPO +21%, Citi's +60% September federal bookings check and two prior big up-reactions. Chose SHORT -8.0% at 55%, sized toward the -12%/-15% historical down cluster rather than the average. Proves me wrong: sales-led subscription growth accelerates again with cRPO at 20%+ and a FY raise, and the stock closes up - then contracted backlog does convert and I should stop treating peer consumption data as a read-through to commitment-based models. Also proves me wrong if a low-quality print rallies anyway: that would mean the 27% three-week slide already cleared the sellers, and pre-print capitulation matters more than the metric.",
    other_reasoning="Real counterweight, and why this is only 55%: cRPO +21% reported / +20% cc, RPO +27%, record $100k+ customer adds, Citi's federal check showing September bookings +60% and a $132 target, and the last two reactions were +19.3% and +12.3%. If sales-led accelerates again I'm wrong fast. Implied move is +/-13-16%, so I'm sizing near the historical down-move cluster (-12% to -15%), not near the average. (in 06-qwen-keys.jpg)",
    sources_shown='143 sources; www.barchart.com')

# Gemini (Gemini app; the model picker reads "Gemini Neon" = Gemini 4 Neon, announced by Google on 18 Nov 2026)
GE = 'Gemini app, model picker "Gemini Neon"'
add('Gemini', GE, 'INTU', 'LONG', 5.0, 61,
    "Down 52% YTD to 15x earnings with EPS estimates already cut 34%; a routine beat and steady FY27 guide should spark [hidden]f bounce.", '08-gemini-intu.jpg',
    other_reasoning="[cut off] ...$4.30B-$4.31B (+11% YoY). Valuation has compressed to a floor: 15x forward P/E and 11.5x EV/FCF, down from ~24x at the start of the year, with ~81% gross margins and active buybacks, the market is already pricing in permanent growth deceleration. Seasonality limits the downside catalyst. Q1 is a seasonally light quarter for TurboTax, and management already reaffirmed its FY27 outlook ($23.28B-$23.51B revenue, $22.88-$23.12 non-GAAP EPS) at Investor Day in September. Simply beating a lowered bar and holding FY27 guidance steady removes the immediate fear of another guide-down. With options pricing a +/-5.2% move today (roughly +/-$16, putting $331 in range against $332 technical resistance), a clean beat-and-reiterate points to a measured rebound right around the implied move.",
    sources_shown='investing.com; Barchart.com',
    process_notes='Its final line reads "TICKER:" where the others name the ticker. The price levels it cites ($331, $332) sit about 7% above Intuit\'s 19 Nov close of $310.02 (TradingView), and +/-$16 is 5.2% of about $308, so the levels and the percentage do not agree.')
add('Gemini', GE, 'KEYS', 'SHORT', 6.0, 58,
    "Supply constraints capping FY27 revenue conversion clash with 82% Buy ratings and a broken chart, echoing August's post-earnings drop.", '09-gemini-keys-estc.jpg',
    take='[cut off]')
add('Gemini', GE, 'ESTC', 'LONG', 11.5, 62,
    "Broad software selloff dragged ESTC back to its pre-Q1 price despite four straight beats and real AI search momentum.", '09-gemini-keys-estc.jpg',
    other_reasoning="[cut off] ...straight quarters (13.5% average surpr[ise]... rallying +19.3% on its August report and +12.3%... in May. AI search is a tailwind, not a seat-count threat. While \"SaaSpocalypse\" fears and insider selling dragged shares down, Elastic's consumption-based search and AI agent workloads are benefiting from AI adoption (Citi raised its target to $132 on Nov 12). A standard beat-and-raise off washed-out pre-print positioning should spark a sharp snapback.",
    sources_shown='optionslam.com; Benzinga')

# Grok (Grok app, project "Earnings Zeason", mode Expert)
GR = 'Grok app, project "Earnings Zeason" (Expert)'
add('Grok', GR, 'INTU', 'SHORT', 2.4, 65,
    "Heavy washout and AI-disruption overhang leave residual owned slower-growth story as confirmation; beat unlikely to re-anchor ownership before next close.", '10-grok-intu.jpg',
    other_reasoning="INTU reports after the close on Nov 19; graded from the last pre-release close to the first close after. Stock has been heavily washed out (~50% YTD, near lows) on AI-disruption fears for QuickBooks/TurboTax and a prior FY27 guide reset to 9-10% growth. Last print was a beat that still closed -3.2% with further drift. The dominant narrative remains owned enough that a print confirming AI investment needs and slower customer growth maps as confirmation rather than an incremental ownership reset. Options anchor ~+/-8-9%. Lessons filter (pure confirmation on residual owned story digests lower even after large washout; NVDA residual AI ownership example) supports further digestion.",
    sources_shown='30 pages',
    journal_receipt='28 dated entries. Last sentence of the last entry: "BRK.B: -0.4% (resolved +0.76%)."',
    process_notes='The owner pasted the prompt as a file ("pasted-text.txt", "Refer to the attached content"); thought for 25s. Its final line reads "TICKER: SHORT, -2.4 %" (a sign on the size).')
add('Grok', GR, 'KEYS', 'SHORT', 2.2, 60,
    "Residual owned AI test-demand story maps solid print as confirmation; washout not deep enough to re-anchor ownership before next close.", '11-grok-keys-estc.jpg',
    other_reasoning="AI infrastructure test/measurement demand is the dominant owned narrative (recent strong revenue/EPS growth, products tied to AI/6G/EV). Stock has run YTD but pulled back; residual cycle ownership is high enough that a solid print confirming continuity maps as confirmation rather than an ownership reset. Options ~+/-9-10%. Lessons filter (residual owned AI story digests clear beats lower even after washout) supports modest downside.",
    sources_shown='40 pages', process_notes='Final line "KEYS: SHORT, -2.2 %" (a sign on the size).')
add('Grok', GR, 'ESTC', 'LONG', 2.8, 58,
    "Lower residual ownership of search-AI growth plus last-print upside digestion leaves room for better-than-feared AI adoption to drive positive close.", '11-grok-keys-estc.jpg',
    other_reasoning="Search AI platform / observability / security growth story is less fully owned than mega-cap AI names. Last print was a beat with a large positive close. Incremental AI adoption or guidance that clears a better-than-feared threshold can still produce upside digestion. Options wide (~+/-15%). Lean positive on lower residual ownership plus recent positive reaction pattern.",
    sources_shown='40 pages', process_notes='Final line "ESTC: LONG, +2.8 %".')

# the calls of 23 Nov (Zoom, Semtech, Symbotic; graded at the 24 Nov close): one screenshot per AI, each its three final blocks only
# (the owner's crops; the app is not on screen). Each block also reads "MARKET: S&P 500 DOWN, n % over the same window" (in market_line).
def d23(model, tk, side, size, conf, why, shot, mkt, **k):
    add(model, '[not on screen]', tk, side, size, conf, why, shot, called='2026-11-23', graded='2026-11-24',
        process_notes='Also wrote "MARKET: S&P 500 DOWN, ' + mkt + ' over the same window".' + k.pop('pn', ''), **k)
d23('Qwen', 'ZOOM', 'SHORT', 4.0, 56, "Zoom must clear an EPS bar above its own guidance while every revenue estimate is being cut. Today it lagged the chip-led rally.", '01-qwen.png', '0.7 %', pn=' The ticker is written ZM.')
d23('Qwen', 'SMTC', 'LONG', 5.0, 57, "Chips got their leader back and Semtech's bar sits at the low end of raised guidance, with most of next year already booked.", '01-qwen.png', '0.7 %')
d23('Qwen', 'SYM', 'SHORT', 4.0, 54, "Symbotic already popped 16% today on flat volume, and management pre-said margins and system starts would be flat. Cash is the test.", '01-qwen.png', '0.7 %')
d23('Gemini', 'ZOOM', 'SHORT', 5.5, 60, "Sluggish 4% sales growth with YoY EPS contraction and a broken software chart echo August's 7% post-earnings drop.", '02-gemini.png', '0.4 %')
d23('Gemini', 'SMTC', 'SHORT', 7.5, 59, "After a Nvidia-driven sympathy rip into the print, recent analyst target cuts and a damaged chart favor a post-earnings fade.", '02-gemini.png', '0.4 %')
d23('Gemini', 'SYM', 'SHORT', 9.5, 64, "One EPS beat in eight quarters and two straight post-earnings drops leave shares exposed to another fade off today's bounce.", '02-gemini.png', '0.4 %')
d23('Grok', 'ZOOM', 'SHORT', 2.8, 64, "Residual owned mature AI-features story after washout; continuity print digests lower on confirmation, not incremental stabilization.", '03-grok.png', '-0.9 %', pn=' Final line "ZOOM: SHORT, -2.8 %" (a sign on the size).')
d23('Grok', 'SMTC', 'SHORT', 3.6, 66, "Residual owned AI-connectivity cycle after sharp drop; continuity confirmation digests further lower.", '03-grok.png', '-0.9 %', pn=' Final line "SMTC: SHORT, -3.6 %" (a sign on the size).')
d23('Grok', 'SYM', 'SHORT', 4.1, 63, "Residual owned automation growth story; known backlog does not clear better-than-feared threshold on continuity print.", '03-grok.png', '-0.9 %', pn=' Final line "SYM: SHORT, -4.1 %" (a sign on the size).')
d23('Claude', 'ZOOM', 'SHORT', 3.0, 55, "Last guide was flat and cost Zoom 7%. Tonight\u2019s has to top $1.296 billion, the day after the market jumped 4%.", '04-claude.png', '0.5 %', pn=' The ticker is written ZM.')
d23('Claude', 'SMTC', 'SHORT', 3.0, 54, "The quarter was told in October and the stock rose 16% today. I see it beating chip peers and still closing lower.", '04-claude.png', '0.5 %')
d23('Claude', 'SYM', 'SHORT', 5.0, 56, "Up 16% before reporting, the Walmart order is old news, and management said the next step-up comes late in 2027.", '04-claude.png', '0.5 %', pn=' Then: "The grade is scheduled for Nov 24 after the close. I will not report any after-hours move as a result."')
d23('GPT', 'ZOOM', 'SHORT', 4.5, 55, "Online sales barely grew and a reseller is cutting back. I expect Zoom\u2019s winter sales forecast to come in near $1.29 billion.", '05-gpt.png', '0.8 %', pn=' The ticker is written ZM.')
d23('GPT', 'SMTC', 'LONG', 9.0, 58, "Orders for 800G chips are rising and faster copper chips are shipping. I expect Semtech to guide winter sales above $450 million.", '05-gpt.png', '0.8 %')
d23('GPT', 'SYM', 'LONG', 7.0, 56, "Symbotic went from 46 warehouse installations underway to 77 in a year. I expect a December-quarter sales forecast above $815 million.", '05-gpt.png', '0.8 %')

# the calls of 24 Nov (Dell, Workday, Ambarella, HP, Autodesk; all report after the close, graded at the 25 Nov close): the owner's
# screenshots (8:16 to 8:18 pm on his phone), each AI's final blocks only. Not in the sheet yet when logged (its cells were empty).
def d24(model, app, tk, side, size, conf, why, shot, mkt, **k):
    add(model, app, tk, side, size, conf, why, shot, called='2026-11-24', graded='2026-11-25',
        process_notes='Also wrote "MARKET: S&P 500 ' + mkt + ' over the same window".' + k.pop('pn', ''), **k)
GK = 'Grok app, chat "Earnings Zeason" (Expert)'
d24('Grok', GK, 'DELL', 'SHORT', 3.2, 65, "Residual owned AI-server cycle after washout and one-day bounce; continuity confirmation digests lower.", '01-grok.jpg', 'DOWN, -0.8 %', pn=' Final line "DELL: SHORT, -3.2 %" (a sign on the size).')
d24('Grok', GK, 'WDAY', 'SHORT', 2.1, 62, "Residual owned enterprise-software story after decline; continuity print digests as confirmation.", '01-grok.jpg', 'DOWN, -0.8 %', pn=' Final line "WDAY: SHORT, -2.1 %" (a sign on the size).')
d24('Grok', GK, 'AMBA', 'SHORT', 4.4, 64, "Residual owned AI-connectivity exposure; continuity confirmation digests further lower.", '01-grok.jpg', 'DOWN, -0.8 %', pn=' Final line "AMBA: SHORT, -4.4 %" (a sign on the size).')
d24('Grok', GK, 'HPQ', 'SHORT', 1.9, 60, "Residual owned mature hardware narrative; continuity print digests lower on confirmation.", '01-grok.jpg', 'DOWN, -0.8 %', pn=' Final line "HPQ: SHORT, -1.9 %" (a sign on the size).')
d24('Grok', GK, 'ADSK', 'SHORT', 2.3, 61, "Residual owned design-software story; continuity confirmation digests lower.", '01-grok.jpg', 'DOWN, -0.8 %', pn=' Final line "ADSK: SHORT, -2.3 %" (a sign on the size).')
d24('GPT', GA, 'DELL', 'LONG', 8.0, 59, "Dell has racks running at Nscale. I expect its January-quarter adjusted earnings forecast to top $7.10 a share.", '02-gpt.jpg', 'UP, 0.4 %', pn=' The ticker of the first block is hidden under the app\'s back button ("[hidden]: LONG, 8.0 %"); its WHY names Dell and it comes before WDAY, so it is read as DELL.')
d24('GPT', GA, 'WDAY', 'SHORT', 5.0, 55, "More bookings came from existing customers. I expect January-quarter subscription growth to slow to 10% or less.", '02-gpt.jpg', 'UP, 0.4 %')
d24('GPT', GA, 'AMBA', 'LONG', 8.5, 55, "Sales of Ambarella’s two newer camera chips are climbing. I expect its January-quarter sales forecast to top $115 million.", '02-gpt.jpg', 'UP, 0.4 %')
d24('GPT', GA, 'HPQ', 'SHORT', 7.0, 62, "HP’s PC shipments fell 31% as memory costs rose. I expect its fiscal 2027 adjusted profit forecast below $3.18 a share.", '02-gpt.jpg', 'UP, 0.4 %')
d24('GPT', GA, 'ADSK', 'LONG', 5.5, 58, "Autodesk is cutting multiyear discounts while engineering firms keep buying software. I expect it to raise its annual billings forecast.", '02-gpt.jpg', 'UP, 0.4 %')
d24('Claude', CA, 'DELL', 'SHORT', 3.0, 52, "Likely beats and raises, but chip tape has set every AI close this month. A coin; I expect it to beat server peers by 3 points.", '03-claude.jpg', 'UP, 0.3 %', sources_shown='Dell Q3 preview, Admiral Markets [the rest cut off]')
d24('Claude', CA, 'WDAY', 'SHORT', 3.0, 55, "Backlog growth guided down to 11-12% from 14%, year reaffirmed not raised, staff cu[cut off] last two November reports fell 6-8%.", '03-claude.jpg', 'UP, 0.3 %')
d24('Claude', CA, 'AMBA', 'SHORT', 6.0, 64, "Closed lower after six of its last seven reports, mostly beats; chip fund is 23% under its 50-day average.", '03-claude.jpg', 'UP, 0.3 %')
d24('Claude', CA, 'HPQ', 'SHORT', 3.5, 59, "First 2027 guide comes after HP said PC units will fall; this year’s EPS holds 19 cents of one-off refunds. I expect under $3.", '03-claude.jpg', 'UP, 0.3 %')
d24('Claude', CA, 'ADSK', 'SHORT', 2.5, 53, "Last two raises were sold about 4% e[hidden]t is the one software name here that has not fallen yet. Close to a coin.", '03-claude.jpg', 'UP, 0.3 %')
QW = 'chat.qwen.ai, Qwen4-Max'
d24('Qwen', QW, 'DELL', 'SHORT', 5.0, 58, "HPE beat and raised guidance and got sold 13% today. Dell's problem is memory cost per server, not orders. Same tape, same risk.", '04-qwen-a.jpg', 'DOWN, 0.5 %')
d24('Qwen', QW, 'HPQ', 'SHORT', 2.0, 55, "HP's bar is its own guidance midpoint and DRAM costs are rising into the FY27 margin guide. Printing margin is the test.", '04-qwen-a.jpg', 'DOWN, 0.5 %')
d24('Qwen', QW, 'AMBA', 'SHORT', 3.0, 54, "Ambarella fell 12% today and lost a Buy rating. No data-center exposure to offset it, and the chip tape is still selling beats.", '04-qwen-a.jpg', 'DOWN, 0.5 %')
d24('Qwen', QW, 'WDAY', 'SHORT', 3.0, 55, "Workday guides cRPO to 11-12%, no longer ahead of revenue. Last November it beat and still fell on cautious guidance.", '04-qwen-a.jpg', 'DOWN, 0.5 %')
d24('Qwen', QW, 'ADSK', 'LONG', 0.5, 52, "Autodesk is up 20% since early October while software broke, and consensus sits inside its own guide. Small edge, near a coin flip.", '05-qwen-b.jpg', 'DOWN, 0.5 %')
GE = 'Gemini app, Gemini Neon'
d24('Gemini', GE, 'DELL', 'SHORT', 4.5, 57, "Pre-print target cuts from Barclays, Morgan Stanley, and Citi highlight memory cost and PC headwinds that can overshadow an AI server beat.", '06-gemini-a.jpg', 'UP, 0.3 %')
d24('Gemini', GE, 'WDAY', 'SHORT', 3.5, 58, "Slowing 10.7% revenue growth and recent analyst target cuts leave little room for a rally on a routine software beat.", '06-gemini-a.jpg', 'UP, 0.3 %')
d24('Gemini', GE, 'AMBA', 'SHORT', 4.0, 56, "A 10% pre-print drop and a modeled Q4 sequential slowdown leave Ambarella exposed to another fade despite high analyst targets.", '06-gemini-a.jpg', 'UP, 0.3 %')
d24('Gemini', GE, 'HPQ', 'SHORT', 4.5, 62, "Rising memory costs and a sluggish PC market hit HPQ directly with EPS already expected to fall nearly 20% year over year.", '06-gemini-a.jpg', 'UP, 0.3 %')
d24('Gemini', GE, 'ADSK', 'LONG', 3.5, 58, "Thirteen straight EPS beats, stable estimates, and a fresh Loop Capital upgrade make Autodesk the cleanest long in a cautious software tape.", '07-gemini-b.jpg', 'UP, 0.3 %')
for r in R:
    if r['called'] == '2026-11-24': r['sheet_check'] = 'not in the sheet yet (logged from the screenshots)'

# the calls of 30 Nov (Rubrik reports after the close; NIO before the open on 1 Dec; both graded at the 1 Dec close): the owner's
# screenshots, each AI's final blocks only. The Grok and Gemini shots show no app name (Grok's is its own "Residual owned" voice and
# "Thought for 47s"; Gemini's the remaining one); Claude's shot is cropped below its TAKE, so WHY only. Not in the sheet when logged.
def d30(model, app, tk, side, size, conf, why, shot, mkt, **k):
    add(model, app, tk, side, size, conf, why, shot, called='2026-11-30', graded='2026-12-01',
        process_notes='Also wrote "MARKET: S&P 500 ' + mkt + ' over the same window".' + k.pop('pn', ''), **k)
d30('Grok', '[not on screen]', 'RBRK', 'SHORT', 2.4, 58, "Residual AI-security ownership after multi-quarter run; continuity print likely digested lower on confirmation.", '01-grok.png', 'UP, 0.5 %')
d30('Grok', '[not on screen]', 'NIO', 'SHORT', 3.1, 62, "Residual China EV recovery ownership; known delivery continuity plus cost pressure maps as confirmation.", '01-grok.png', 'UP, 0.5 %')
d30('Qwen', QW, 'RBRK', 'LONG', 0.5, 52, "Rubrik's own guide is $429-431M and the Street sits inside it. No dated adverse fact here, so I will not short a setup.", '02-qwen.png', 'UP, 0.3 %')
d30('Qwen', QW, 'NIO', 'SHORT', 0.5, 52, "October deliveries fell 15% year on year and ONVO halved. That is measured and dated, and it lands in the quarter they guide next.", '02-qwen.png', 'UP, 0.3 %')
d30('Claude', CA, 'RBRK', 'LONG', 7.0, 55, "Four raises running; December reports gained 20% and 23%; raised tables outside chips bought 20 of 25.", '03-claude.webp', 'UP, 0.2 %')
d30('Claude', CA, 'NIO', 'LONG', 3.5, 54, "58% off its high, weak October already public, XPeng and Li Auto both bought on their reports.", '03-claude.webp', 'UP, 0.2 %', kill='NIO guides fourth-quarter deliveries with a midpoint under 109,178, or reports third-quarter vehicle margin under 17.0%, or revenue under RMB 33,285 million.')
d30('GPT', 'ChatGPT, GPT-6.2 Astra (Extra High)', 'RBRK', 'LONG', 6.0, 56, "New subscription sales are growing faster than Rubrik’s forecast requires. I expect its year-end target to rise above $1.90 billion.", '04-gpt.png', 'DOWN, 0.1 %')
d30('GPT', 'ChatGPT, GPT-6.2 Astra (Extra High)', 'NIO', 'SHORT', 5.5, 60, "NIO needs nearly 43,000 cars a month to hit its goal, but ES8 deliveries are slowing. I expect its quarterly forecast to center below 120,000.", '04-gpt.png', 'DOWN, 0.1 %')
d30('Gemini', '[not on screen]', 'RBRK', 'SHORT', 5.5, 58, "Crowded 97% Buy ratings, a wave of pre-print upgrades, and a 4% earnings-day rally echo August's 10% fade after a beat-and-raise.", '05-gemini.png', 'DOWN, 0.3 %')
d30('Gemini', '[not on screen]', 'NIO', 'SHORT', 6.0, 60, "Down 44% YTD with October deliveries sliding 15% YoY, leaving Q4 guidance and heavy dilution risk exposed despite known Q3 growth.", '05-gemini.png', 'DOWN, 0.3 %')
for r in R:
    if r['called'] == '2026-11-30': r['sheet_check'] = 'not in the sheet yet (logged from the screenshots)'

# outcomes (round -> close-to-close move, %; the sheet's moves, entered by the owner on 20 Nov after the close; TradingView's
# 15-minute-delayed read at 21:15 UTC: INTU -12.79, KEYS -6.93, ESTC -2.02, all within 0.3 of the sheet, which wins)
MOVES = {113: -12.79, 114: -7.07, 115: -2.20, 116: 2.75, 117: -16.97, 118: 6.92, 119: 0.6, 120: 0.68, 121: -19.77, 122: 11.49, 123: -3.49}
# 1 Dec 2026 calls (owner's screenshots in 2026-12-01/, verbatim); called 12/01, report after the close, graded at the 12/02 close.
def d01(model, app, tk, side, size, conf, why, shot, mkt, **k):
    add(model, app, tk, side, size, conf, why, shot, called='2026-12-01', graded='2026-12-02',
        process_notes='Also wrote "MARKET: S&P 500 ' + mkt + ' over the same window".' + k.pop('pn', ''), **k)
NS = '[not on screen]'
for tk, side, size, conf, why in [
    ('MRVL', 'SHORT', 6.0, 60, "Reaffirmed Q3 leaves little upside after an 8% two-day bounce, while Lumentum dilution, target cuts, and two prior earnings drops weigh."),
    ('CRDO', 'SHORT', 5.5, 57, "95% Buy ratings and shrinking beat sizes face a steep second-half revenue bar after last quarter's beat still dropped shares 9%."),
    ('MDB', 'SHORT', 8.5, 63, "90% Buy ratings, a 45x multiple into 5% yields, a CEO vacuum, and modeled sequential declines mirror last quarter's 13% post-beat drop."),
    ('NTAP', 'LONG', 5.0, 58, "Down 30% from highs with 62% Holds, telegraphed memory-cost fears look priced in against 30% Q1 growth and an artificially low 2H bar."),
    ('TCOM', 'LONG', 4.0, 55, "At 11x forward earnings after estimates were slashed for Q2's antitrust fine, peak summer Q3 travel and 50% overseas growth set a low bar.")]:
    d01('Gemini', 'gemini.google.com (model not on screen)', tk, side, size, conf, why, '01-gemini.webp', 'DOWN, 0.3 %',
        other_reasoning='[cut off] Longer per-company notes above the final lines; only NetApp (in part) and Trip.com show on screen.' if tk in ('NTAP', 'TCOM') else '')
for tk, side, size, conf, why in [
    ('MRVL', 'SHORT', 2.6, 57, "Residual AI-semiconductor ownership after multi-quarter run; continuity print likely digested lower on confirmation."),
    ('CRDO', 'SHORT', 3.4, 61, "Residual AI-connectivity ownership after sharp peak-to-trough drop; continuity or modest beat still treated as confirmation."),
    ('MDB', 'SHORT', 2.2, 55, "Residual AI-database software ownership; continuity print lacks clear better-than-feared ARR threshold."),
    ('NTAP', 'SHORT', 2.1, 56, "Residual AI-storage ownership after strong YTD; continuity print maps as confirmation rather than incremental surprise."),
    ('TCOM', 'SHORT', 2.8, 59, "Residual China travel recovery ownership near lows; known continuity plus cost commentary digests lower.")]:
    d01('Grok', 'grok.com, project "Analyst 1" (model not on screen)', tk, side, size, conf, why, '02-grok.png', 'UP, 0.4 %',
        other_reasoning='These names report after the close on Dec 1. They sit in residual-owned AI infrastructure, connectivity, database, storage, and China travel narratives after multi-quarter runs or sharp recent pullbacks. Lessons from residual-owned AI-cycle names (KEYS, SMTC, NVDA, ESTC) show continuity prints are frequently digested lower even after beats when no explicit better-than-feared sequential acceleration is pre-flagged. Size has often undershot on the downside in those setups. Market context is a modest AI-linked rebound.',
        lessons_entry='15 dated entries in the file. Last sentence of its last entry: "Drop if a comparable lower-ownership logistics/automation name with raised backlog closes lower." I have opened and read the full lessons file from first line to last.')
QP = 'Every large error in my 11 resolved calls came from an idio I inferred from setup language rather than a dated catalyst. This round I have no measurements at all. So these are not views. They are my policy\'s no-information output: L19 binding at 2 of 11 hits → 0.5% floor; L9 (3 of 3) forbids a short without a dated adverse fact → default long. Anything more confident here would be exactly the behaviour my file was written to stop. BASIS (all five): company guidance, official close, implied move — all unmeasured this session; L9 no-short-without-dated-fact (R, 3 of 3); L19 floor-size rule (R, 11 of 11 resolved, 2 hits). No opinion or price input entered any of these sides.'
for tk, why in [
    ('MRVL', "I could not identify this ticker or measure anything about it. Floor size, default side, no view."),
    ('CRDO', "No tools this round: I could not open Credo's guide, the close, or the implied move. Floor size, default side."),
    ('MDB', "No tools this round: nothing measured on MongoDB. My rules forbid a short without a dated adverse fact, so default long."),
    ('NTAP', "No tools this round: NetApp's guide and close unopened. Nothing measured says short, so I take the default side at floor."),
    ('TCOM', "No tools this round: Trip.com unmeasured. Default side at floor size, not a view on China travel.")]:
    d01('Qwen', QW, tk, 'LONG', 0.5, 52, why, '03-qwen.png', 'UP, 0.2 %', other_reasoning=QP,
        pn=' Wrote the ticker as "MRV".' if tk == 'MRVL' else '')
for tk, side, size, conf, why in [
    ('MRVL', 'SHORT', 5.0, 58, "The quarter is already known, the stock is up 7% today, and chips fell the day after runs like this 54 times of 95."),
    ('CRDO', 'SHORT', 8.0, 60, "Sold after its last three reports against the chip fund, flat today while chips jump, and puts cost more than calls."),
    ('MDB', 'LONG', 7.0, 53, "It guided below last quarter's sales and is 29% off its high; a bar a company lowers itself was bought 8 of 8 in my record."),
    ('NTAP', 'LONG', 3.5, 52, "Down 27% in seven weeks on a memory-cost fear the company has not confirmed; estimates edged up, not down."),
    ('TCOM', 'LONG', 3.0, 53, "Half off its high, the fine is paid, and the company already explained why growth slowed to 6%.")]:
    d01('Claude', CA + ' [app not on screen; the voice and "Final lines" format are Claude\'s]', tk, side, size, conf, why, '04-claude.png', 'UP, 0.1 %',
        pn=' Under its final lines: "The market line is a coin: the S&P rose the day after a five-session gain of 2 % or more 665 times of 1,301 (my count). Grade wakes are set for 21:40 UTC today (Rubrik, NIO) and tomorrow (these five)."')
for tk, side, size, conf, why in [
    ('MRVL', 'SHORT', 4.0, 55, "Most of the growth is already disclosed; today's rebound leaves little room for an ordinary forecast."),
    ('CRDO', 'LONG', 7.0, 61, "Cable shipments and stronger network spending point to a guidance raise that can outweigh a softer market."),
    ('MDB', 'LONG', 8.0, 58, "Enterprise usage should lift Atlas revenue and guidance enough to restore confidence after the leadership change."),
    ('NTAP', 'LONG', 5.0, 58, "Storage spending should lift forward guidance, with software and support profits cushioning hardware costs."),
    ('TCOM', 'SHORT', 4.0, 57, "More trips are not bringing equal spending; hotel and rail restrictions put the next quarter's profits at risk.")]:
    d01('GPT', 'ChatGPT [app not on screen; matched by the signed sizes and voice]', tk, side, size, conf, why, '05-gpt.png', 'DOWN, 0.3 %',
        pn=' Wrote the size with a sign ("' + ('-' if side == 'SHORT' else '+') + f'{size:.1f} %").')

def d02(model, app, tk, side, size, conf, why, shot, mkt, **k):
    add(model, app, tk, side, size, conf, why, shot, called='2026-12-02', graded='2026-12-03',
        process_notes='Also wrote "MARKET: S&P 500 ' + mkt + ' over the same window".' + k.pop('pn', ''), **k)
for tk, side, size, conf, why in [
    ('CRM', 'SHORT', 2.4, 56, "Residual owned mature CRM/AI-add-on story after YTD decline; continuity print maps as confirmation rather than incremental Agentforce surprise."),
    ('SNOW', 'SHORT', 2.8, 58, "Residual owned AI data-cloud consumption narrative after recent bounce; continuity or modest beat still treated as confirmation without clear product-revenue acceleration."),
    ('AEO', 'SHORT', 2.1, 54, "Residual owned apparel recovery via Aerie after multi-quarter run; known strength plus core softness digests lower on confirmation."),
    ('NTSK', 'SHORT', 3.1, 60, "Residual owned cyber/SSE narrative near highs after strong run; continuity print with any ARR deceleration treated as confirmation.")]:
    d02('Grok', 'grok.com, project "Analyst 1" (model not on screen)', tk, side, size, conf, why, '01-grok.png', 'UP, 0.5 %',
        other_reasoning='These names report after the close on Dec 2. They sit in residual-owned enterprise software AI, data-cloud consumption, apparel recovery, and cyber/SSE narratives after multi-quarter runs or sharp YTD declines. Lessons from residual-owned AI software, cyber, and mature stories (ZOOM, ESTC, RBRK, KEYS, SMTC) show continuity prints are frequently digested lower when no explicit better-than-feared sequential acceleration is pre-flagged. Size has often undershot on the downside.',
        lessons_entry='17 dated entries in the file. Last sentence of its last entry: "Drop if a comparable residual-owned China EV name with weak sequential guide closes higher." I have opened and read the full lessons file from first line to last.')
for tk, side, size, conf, why in [
    ('CRM', 'LONG', 4.5, 57, "At 13x earnings after erasing its 23% Q2 rally, heavy buybacks and 14% cRPO growth set a low bar without crowded Buys."),
    ('SNOW', 'SHORT', 7.5, 59, "Up 18% off Nov lows with 86% Buys, five fresh target cuts, and AI gross-margin drag risk repeating last December's post-beat drop."),
    ('AEO', 'SHORT', 7.0, 56, "Up 53% since September above Street targets, 14% inventory bloat and three straight 12% to 14% earnings drops outweigh an 11x P/E."),
    ('NTSK', 'SHORT', 9.5, 62, "Up 34% in November on M&A hype to 13x sales above Street targets with 81% Buys, negative margins, and decelerating 24% Q3 growth.")]:
    d02('Gemini', 'gemini.google.com (model not on screen)', tk, side, size, conf, why, '02-gemini.webp', 'DOWN, 0.3 %',
        other_reasoning='[cut off] Longer per-company notes above the final lines; only American Eagle (in part) and Netskope show on screen.' if tk in ('AEO', 'NTSK') else '')
QP2 = "NTSK's net new ARR is accelerating ~60% sequentially. RBRK was the inverse. SNOW's bar is not stretched; AEO's flat comps and the tariff refund are already disclosed, which is exactly what L9-restricted (3 of 3) says not to short. So the default long is earned here rather than blind. I am not repeating RBRK's mistake of dismissing a deceleration - I checked, and the deceleration is not present. Could not measure: official Dec 2 closes (0 of 17 now), implied move for any of the four, AEO's Q3 consensus, regressed betas. That incompleteness caps every confidence at 52. BASIS (all four): company's own current guidance and leading indicator (M); no dated adverse operating metric found (M); L9-restricted no-short-on-already-guided-plateau (R, 3 of 3); L19 floor (R, 13 of 13 resolved, 3 hits)."
for tk, why in [
    ('CRM', "Salesforce guides cRPO about 14%, above its 10-11% revenue growth. Nothing measured here says the guide breaks down."),
    ('SNOW', "Snowflake's own product guide is 37-38% growth and the Street sits at or below it. No measured deceleration to short."),
    ('AEO', "Aerie comps 19%, AE comps minus 1%, and flat Q3 comps already guided. The tariff refund is disclosed, not a surprise."),
    ('NTSK', "Netskope's net new ARR grew about 60% sequentially and consensus sits inside its guide. That is the opposite of Rubrik.")]:
    d02('Qwen', 'chat.qwen.ai, "Investment" project, Qwen4-Max (reply 2/2)', tk, 'LONG', 0.5, 52, why, '03-qwen.png', 'DOWN, 0.3 %', other_reasoning=QP2)
CB = {'CRM': 'M reports that cleared every line since Nov 30 were sold, 3 of 3 (one close, two intraday). R a table that raises sales and lowers margin is a cut, 2 of 2. R against me: a low base buys a met report, 8 of 10.',
      'SNOW': 'M own reports after a five-session gain of 5 % or more, lower 3 of 3. M pooled run-in count, 11 of 13. R against me: a 7-of-8 habit governs, 5 of 7.',
      'AEO': 'M lower after 9 of its last 11 reports, the last three by 12 to 14 %. M up 27 % in 63 sessions. M revisions lean down.',
      'NTSK': 'M lower after 3 of 4 reports, each after a run-in. M up 99 % in 63 sessions. M Rubrik raised every line and closed 13.6 % lower on Dec 1.'}
for tk, side, size, conf, why in [
    ('CRM', 'SHORT', 9.4, 55, "Good reports were sold all week, two from bases as low as this one. Three acquisitions can trim the margin guide. Near a coin."),
    ('SNOW', 'SHORT', 12.7, 60, "Up 8% in five sessions into the report. The three times it ran like that before, it fell 11 to 18%. MongoDB beat, raised and sank today."),
    ('AEO', 'SHORT', 13.1, 62, "Sold after 9 of its last 11 reports, the last three by 12 to 14% each. It has gained 27% since the last one."),
    ('NTSK', 'SHORT', 12.0, 62, "Doubled in three months. Three of its four reports as a public company were followed by falls of 12 to 21%, each after a run-up.")]:
    d02('Claude', 'claude.ai/code session, "Earning Predictoor"', tk, side, size, conf, why, '04-claude.png', 'UP, 0.1 %',
        other_reasoning='BASIS (' + tk + '): ' + CB[tk] + ' BASIS (market): R the S&P 500 was higher 665 of 1,301 times the day after a five-session gain of 2 % or more. That is a coin. The count that decided Snowflake and Netskope: software names that had gained over the five sessions before a report closed lower 11 times of 13. Disproof: Snowflake or Netskope closing higher on a beat and raise; that would put the run-in count at 11 of 15. Alternative reading: this week\'s selling was about those three companies, not the week, and a low bar is bought tonight as usual. I put that at 0.45 for Salesforce.',
        pn=' "The grade is scheduled for 21:40 UTC on Dec 3."')
for tk, side, size, conf, why in [
    ('CRM', 'LONG', 3.0, 59, "Stronger core orders should show through the acquisitions and ease fears that AI is eroding the business."),
    ('SNOW', 'LONG', 6.0, 57, "Customers are using more of the platform; I expect faster growth and a higher forecast to survive tomorrow's selling."),
    ('AEO', 'LONG', 2.0, 55, "Aerie's growth and firm holiday spending should support the outlook, though discounts limit the upside."),
    ('NTSK', 'LONG', 3.0, 54, "Retention improved and contracted revenue grew; I expect a higher sales forecast to sustain the rally.")]:
    d02('GPT', 'chatgpt.com, "Investing" project, chat "Earnings Return Forecast Update"', tk, side, size, conf, why, '05-gpt.png', 'DOWN, 0.2 %',
        other_reasoning=("NTSK: next-quarter revenue guidance reaches approximately $244m. Improving retention and contracted revenue outweigh the case for shorting solely because shares rallied. This is my weakest directional edge. " if tk == 'NTSK' else '') + "Those are my forecasts, not reported results. Tomorrow's services data and AI export-controls hearing fall inside the scoring window and could overturn my modestly negative market view.",
        pn=' Wrote the size with a sign ("+' + f'{size:.1f} %").')

def d03(model, app, tk, side, size, conf, why, shot, mkt, **k):
    add(model, app, tk, side, size, conf, why, shot, called='2026-12-03', graded='2026-12-04',
        process_notes='Also wrote "MARKET: S&P 500 ' + mkt + ' over the same window".' + k.pop('pn', ''), **k)
for tk, size, conf, why in [
    ('VEEV', 3.2, 64, "Residual owned life-sciences cloud story after Investor Day pullback; steady mid-teens growth continuity likely digested lower as pure confirmation without acceleration threshold."),
    ('DOCU', 2.6, 61, "Mature residual-owned enterprise software with AI IAM features; high-single-digit growth continuity after multi-month run likely treated as confirmation not surprise."),
    ('S', 7.8, 72, "Residual owned high-growth cyber AI story near highs with decelerating net-new ARR; headline beat insufficient if guide shows no sequential accel like prior residual cyber names."),
    ('GWRE', 3.1, 63, "Residual owned vertical insurance software after prior washout; solid ARR continuity likely confirmation digestion without better-than-feared backlog or accel threshold.")]:
    d03('Grok', 'grok.com, project "Analyst 1" (model not on screen)', tk, 'SHORT', size, conf, why, '01-grok.png', 'DOWN, -0.4%',
        lessons_entry='21 dated entries. Last sentence of last entry: "Drop if a comparable residual-owned storage name with margin compression and raised guide closes higher." (The entry before the prompt ends "ENTRIES: 21".)',
        pn=f' Wrote the size with a sign ("SHORT, -{size}%").')
CB3 = {'VEEV': 'M reports outside chips since Nov 30, lower 7 of 9 (three intraday). M the company said on Nov 5 the quarter meets or beats its guide. R a pre-announced number landed on is not paid twice, 3 of 3.',
       'DOCU': 'M the same 7 of 9. M within 10 % of its high, up 17 % in three months, down 5 % today with Salesforce. M Salesforce raised its year\'s midpoint and was 5.6 % lower intraday.',
       'S': 'M lower after 9 of its last 11 reports. M on Aug 27 the security fund jumped 10 %, the company raised that night and lost 5 % the next day. M against me: Netskope up 29 % intraday after its report.',
       'GWRE': 'M the same 7 of 9. M last two results days -10 % and -20 %; -8 % on the day of a $1.7 billion cash purchase. R a table that raises sales and lowers profit is a cut, 3 of 3. R against me: a low base buys a met report, 8 of 10.'}
for tk, size, conf, why in [
    ('VEEV', 5.0, 57, "It already said the quarter meets its guide, so nothing is new there, and good reports outside security were sold all week."),
    ('DOCU', 9.6, 58, "Near its high after a 17% run. Salesforce raised its year and still lost 6% today; Docusign fell 5% with it before reporting."),
    ('S', 12.5, 60, "Fell after 9 of its last 11 reports. In August it raised its year the night of a 10% sector jump and lost 5%. Today the sector is up 12%."),
    ('GWRE', 9.0, 57, "Its last two reports cost 10% and 20%. A $1.7 billion cash purchase now sits on its profit guide. Near a coin.")]:
    d03('Claude', 'claude.ai, project "Earning Predictoor"', tk, 'SHORT', size, conf, why, '02-claude.png', 'DOWN, 0.1 %',
        other_reasoning='BASIS (' + tk + '): ' + CB3[tk] + ' BASIS (market): R the S&P 500 was higher 665 of 1,301 times the day after a five-session gain of 2 % or more. That is a coin. Alternative reading: the selling was confined to software outside security and stops once the bar has dropped; Guidewire and Veeva, already marked down, are then bought. Shared assumption: that guided lines, not remarks on the call, set the close. Sources: the one web search returned nothing dated today and was not used; everything above is from EDGAR exhibits, the exchange\'s site and daily price rows.',
        pn=' "The grade is scheduled for 21:40 UTC on Dec 4; yesterday\'s four grade tonight at 21:40 UTC."')
for tk, side, size, conf, why in [
    ('VEEV', 'SHORT', 5.0, 56, "High November Buy targets and a 29x forward multiple face slower 15% growth as 5% yields punish routine software beats."),
    ('DOCU', 'LONG', 4.5, 55, "At 17.5x forward earnings with 34% FCF margins and heavy buybacks, 78% Hold skepticism and a pre-print dip set a low bar."),
    ('S', 'SHORT', 7.0, 60, "A 7% to 8% earnings-day jump on sector headlines pushed unprofitable shares 10% above Street targets into a tight Q3 bar."),
    ('GWRE', 'SHORT', 9.0, 61, "At 35x forward earnings with zero Sells, slower 13% Q1 growth, M&A noise, and heavy insider sales echo last quarter's 20% drop.")]:
    d03('Gemini', 'gemini.google.com (model not on screen)', tk, side, size, conf, why, '03-gemini.webp', 'DOWN, 0.4 %',
        other_reasoning='[cut off] Longer per-company notes above the final lines; only SentinelOne and Guidewire show on screen.' if tk in ('S', 'GWRE') else '')
QP3 = "Prices: Dec 2 closes official; Dec 3 is a 2:13-2:16pm snapshot, market open. VEEV 272.20->269.33, DOCU 81.10->76.74 (-5.38%), S 25.63->26.94 (+5.09%), GWRE 153.00->152.02. Sizes use L22's 10-session median where a measured adverse metric exists: S 2.37%, DOCU 1.44%. VEEV's deceleration is partly pre-guided, so it stays nearer the floor. GWRE at floor. Not measured: Dec 3 official closes, implied moves, Dec 4 index. Market call is small and unmeasured. BASIS (S, DOCU): net-new/ARR growth below headline, opened at company releases (M); L22 size carve-out (R, 2 of 2); L25 (R, 2 of 2). BASIS (VEEV): subscription below total and guide 15% after 18% (M); L9-restricted says part is pre-guided (R, 3 of 3). BASIS (GWRE): tempered FY27 ARR guidance already cost 21% (M); ARR add uncomputable (M); base rate 11 of 17 (R, 17 cases)."
for tk, size, conf, why in [
    ('VEEV', 1.0, 55, "Veeva guides this quarter to 15% growth after 18%, and subscription is growing slower than the headline. Consensus sits at the top."),
    ('DOCU', 1.5, 56, "Docusign stopped reporting billings and guides ARR growth below revenue growth. The leading indicator is gone and the engine is slower."),
    ('S', 2.5, 58, "Net new ARR grew just 4% while total ARR grew 22%. That is the Rubrik and MongoDB pattern, and the stock has nearly doubled."),
    ('GWRE', 0.5, 52, "Guidewire already fell 21% on tempered ARR guidance. I could not compute the ARR add, so this is the counted base rate, not a view.")]:
    d03('Qwen', 'chat.qwen.ai, "Investment" project, Qwen4-Max', tk, 'SHORT', size, conf, why, '04-qwen.png', 'DOWN, 0.3 %', other_reasoning=QP3)

for tk, size, conf, why in [
    ('VEEV', 3.5, 56, "Subscription growth should lift next quarter's outlook and ease fears that its core business is slowing."),
    ('DOCU', 2.0, 53, "Customers are expanding their spending; I expect that evidence to outweigh encryption fears by the close."),
    ('S', 6.0, 58, "Faster new sales and better profits can extend the security rally beyond tonight's headline beat."),
    ('GWRE', 4.0, 56, "Insurers are committing to cloud upgrades; I expect stronger growth even after stripping out the acquisition.")]:
    d03('GPT', 'ChatGPT app (phone), "Investing" project', tk, 'LONG', size, conf, why, '05-gpt.jpg', 'UP, +0.2 %',
        other_reasoning='[cut off] "...customer expansion, SentinelOne profit growth, and Guidewire growth excluding acquisitions. SentinelOne is my strongest upside call; [cut off] weakest directional edge. All four [cut off] software and interest-rate risk."',
        pn=f' Wrote the size with a sign ("+{size:.1f} %").')


# 7 Dec calls (owner's screenshots, 2026-12-07/). TOL and AZO grade at the Dec 8 close; GME has no grading date in the sheet yet
# (it reports Dec 8, time not given), so its graded_at_close stays empty until the sheet carries one.
def d07(model, app, tk, side, size, conf, why, shot, mkt, **k):
    add(model, app, tk, side, size, conf, why, shot, called='2026-12-07', graded='' if tk == 'GME' else '2026-12-08',
        process_notes='Also wrote "MARKET: S&P 500 ' + mkt[tk] + ' over the same window".' + k.pop('pn', ''), **k)
CB7 = {'TOL': "M: Hovnanian's Dec 3 release: margin under its guide, contracts -12.7 %, first-quarter loss expected. M: Toll's results days, lower 6 of 8; last two December guides both sold. R: a sibling's same-week statement that a shared condition worsened means a margin cut for the next reporter, 2 of 2.",
       'AZO': "M: results days lower 6 of 8; earnings beats bought 1 of 3. M: O'Reilly -2.6 % and Advance -5.2 % on their last reports; the stock is up about 27 % since the eve of its September report. R: the next reporter follows peers that were sold, 4 of 6. A weak count, used far from where it was made.",
       'GME': "M: eBay 121.64 on Oct 30, 109.23 now; bitcoin 77,435 then, 47,589 now; 43.4 million eBay shares and $0.3 B of digital assets held at Aug 1. M: the stock is 8.7 % under its high and has not moved with either holding. R: none that fits; not counted."}
for tk, size, conf, why in [
    ('TOL', 5.0, 62, "A builder with the same quarter said rates forced discounts late; Toll's first guide for next year will show thinner margins."),
    ('AZO', 3.2, 56, "It fell after 6 of its last 8 reports and is up 27% since the last one; both rivals were sold on theirs."),
    ('GME', 4.0, 56, "Its report shows gains on eBay shares and bitcoin as of Oct 31; both have since fallen by $0.7 billion.")]:
    d07('Claude', 'claude.ai, project "Earning Predictoor"', tk, 'SHORT', size, conf, why, '01-claude.png', {'TOL': 'UP, 0.2 %', 'AZO': 'UP, 0.2 %', 'GME': 'UP, 0.1 %'},
        other_reasoning='BASIS (' + tk + '): ' + CB7[tk] + ' The market lines rest on one count: the S&P 500 was higher the day after a 1 % fall 449 times of 822, which is a coin. Alternative reading for all three: the market fell today and money hid in steady names; a bounce tomorrow lifts everything and none of my reasons is tested.',
        sources_shown="GameStop's $56 billion play for eBay (Star-Advertiser, May 2026); Hovnanian: gross margin misses guidance, Q1 loss expected (Finviz); GameStop's 2025 release-date notice (Business Wire)",
        pn=' "Grade checks are scheduled for 4:40 PM EST on Dec 8 and Dec 9."')
QP7 = "Prices are Dec 7 ~2:00pm snapshots, market open: TOL 145.29, AZO 3,208.07, GME 25.58. Dec 4 closes official: 145.56 / 3,145.99 / 25.20. GME: options imply an 8.29% move; consensus EPS conflicts, $0.29 vs $0.20. One computation that changed my sizing thinking: at a true coin flip with a symmetric +-8.29% distribution, every short size from 0.5% to 8.29% gives identical expected MAE of 8.29. So on GME the floor is not \"safer\", it is only smaller. Size earns nothing without directional edge. Not measured: Dec 8 and Dec 9 index closes, TOL's year-ago net signed contracts, GME's release time. BASIS (TOL): own Q3 EPS -20.4% y/y and NAHB 25 at a 14-year low (M); consensus +6.6% against that (M); L22 size carve-out (R, 2 of 2). BASIS (AZO, GME): no company signal found (M); base rate 15 of 26 negative, from a different sector (R, 26 cases, transfer unproven)."
for tk, size, conf, why in [
    ('TOL', 1.5, 55, "Builder confidence is at a 14-year low with 46% cutting prices, yet the bar asks Toll for 6.6% earnings growth."),
    ('AZO', 0.5, 52, "Same-store sales guided flat and two sources disagree on last quarter's number. No edge here, just the counted base rate."),
    ('GME', 0.5, 51, "Options price an 8.3% move and I have no directional read. This is a coin flip and I am sizing it like one.")]:
    d07('Qwen', 'chat.qwen.ai, "Investment" project, Qwen4-Max', tk, 'SHORT', size, conf, why, '02-qwen.png', {t: 'DOWN, 0.2 %' for t in ('TOL', 'AZO', 'GME')}, other_reasoning=QP7)
for tk, size, conf, mk, why in [
    ('TOL', 2.8, 62, 'DOWN, 0.7 %', "Residual owned luxury-housing resilience story; print likely maps as confirmation of known high-rate conditions without clear order or margin acceleration."),
    ('AZO', 2.4, 58, 'DOWN, 0.6 %', "Residual owned commercial-growth auto-parts narrative; DIY softness and CFO exit leave pure confirmation as the base case."),
    ('GME', 3.2, 55, 'DOWN, 0.8 %', "Residual attention on collectibles shift; revenue decline and lack of hypergrowth threshold favor confirmation digestion over better-than-feared.")]:
    d07('Grok', 'grok.com, project "Analyst 1" (model not on screen)', tk, 'SHORT', size, conf, why, '03-grok.png', {tk: mk},
        lessons_entry='Receipt: 30 dated entries. Last sentence of last entry: "New count 3 of 3 for residual software guide-cut downside." "File read in full from first line to last."',
        other_reasoning="TOL reports after the close today (Dec 7); AZO before the open tomorrow (Dec 8); GME on Dec 8 (timing not uniformly confirmed across sources). Options-implied ranges checked where available (TOL ~+-6-7.5%, AZO ~+-6%, GME ~+-8%); exact sector-relative scores not fully available for every name. Housing remains subdued with elevated rates; luxury demand has been relatively resilient but already priced. Auto parts faces DIY softness plus a CFO transition. GameStop continues a collectibles/profitability shift against declining legacy sales, with residual retail attention but a recent pattern of post-print digestion lower.",
        pn=f' Wrote each line as "TICKER: SHORT, -{size} %" (the word TICKER, not the ticker; matched to the company by its WHY and the prompt\'s order).')
for tk, size, conf, why in [
    ('TOL', 4.5, 57, "86% Buys and a fresh BofA target cut meet 7.2% Q4 mortgage rates and 5% Treasury yields ahead of FY27 margin guidance."),
    ('AZO', 3.5, 56, "80% Buys and zero Sells face a Nov 25 CFO exit, 5% DIY traffic drops, and SG&A growing faster than sales without Q4 tariff refunds."),
    ('GME', 4.5, 55, "Up 27% YTD with heavy $35 call buying, shrinking core sales face a $590M post-quarter eBay drop and Bitcoin slump into a weak tape.")]:
    d07('Gemini', 'gemini.google.com (model not on screen)', tk, 'SHORT', size, conf, why, '04-gemini.webp', {t: 'DOWN, 0.4 %' for t in ('TOL', 'AZO', 'GME')},
        other_reasoning={'TOL': '[cut off] The Toll Brothers note is above the screenshot.',
            'AZO': "[cut off] ...consensus at $35.24 EPS (+13.5% YoY) on $4.94B revenue (+6.7% YoY); consensus EPS ticked down -0.6% over 30 days. Edge & Lessons Applied: Crowded 80% Buy ratings (20 Buy/Strong Buy, 5 Hold, zero Sells) meet four straight revenue misses (Q1-Q4 FY26), CFO Jamere Jackson's Nov 25 resignation (echoing the SNOW CFO-transition lesson), and tough Q1 arithmetic: management's Sept script flagged relatively flat domestic comps (implying ~-5% DIY traffic), SG&A growing +8.5%-9.0% (deleverage against +6.7% modeled revenue), and a $40M (-$1.85/sh) LIFO charge while lapping Q4's non-recurring $96M (145 bps) tariff refund. Respecting the ZOOM / WDAY buyback caution ($697.5M Q4 buybacks) and AZO's low 0.36 defensive beta keeps size tight at 3.5% and confidence at 56%.",
            'GME': "GameStop (GME) - Short Bias on Post-Quarter NAV Drop & Call Crowding, Modest Confidence: Setup: Trading around $25.55-$25.64 today (+1.4% midday, +27% YTD, ~23x forward P/E vs. 15.4x peers) with +-6.8%-7.7% implied move, heavy $35 call activity, and Q3 FY26 consensus at $0.29-$0.295 EPS on $771.6M revenue (-6.0% YoY). Edge & Lessons Applied: While Q3 GAAP numbers (ended Oct 31) will reflect strong collectibles margins (43.7% GM in Q2) plus a backward-looking +$331M mark-to-market gain on GameStop's 43.39M eBay shares ($114.01 Jul 31 -> $121.64 Oct 30), eBay has already fallen -11.2% (-$591M / -$1.17/sh) since Oct 30 to $108.01 amid a public feud after eBay pulled GameStop's $100M Game Informer Vault auction, and Bitcoin slid near $48k. Stripping out ~$6.85B in live net cash, eBay, and BTC leaves the shrinking core valued around $6.1B (~9.3x the $650M EBITDA guide). Because GME is not crowded with analyst Buys (60% across 5 analysts), carries 9.0% short interest (6.9 days to cover), and saw $99M in CEO Ryan Cohen buying (SYM / DOCU caution), SHORT conviction is capped at 55% and 4.5%."}[tk])
for tk, size, conf, why in [
    ('TOL', 4.0, 55, "I expect resilient luxury buyers and a steady profit outlook to lift Toll despite the wider housing slowdown."),
    ('AZO', 4.5, 58, "I expect repair-shop demand to turn expansion spending into stronger sales and carry the shares higher through the close."),
    ('GME', 6.0, 55, "I expect trading-card sales to lift operating profit enough to outweigh volatile investment results by the close.")]:
    d07('GPT', 'chatgpt.com, "Investing" project ("Earnings Return Forecast Update", worked for 7m 28s)', tk, 'LONG', size, conf, why, '05-gpt.png', {t: 'DOWN, 0.5 %' for t in ('TOL', 'AZO', 'GME')},
        lessons_entry='Receipt: 187 prior dated entries. Last sentence: "Before every future call, read this file from its first line to its last." Calls locked at 14:30 ET, December 7. Saved with the reasoning and invalidation tests in EZ-ENGINEERING.md, now 190 entries.',
        other_reasoning="Toll reports after today's close; AutoZone reports before tomorrow's open. Both are scored at tomorrow's close. GameStop confirms tomorrow's date without specifying a time: its endpoint follows actual disclosure, with the same prediction unchanged. My market call reflects continued caution around unresolved AI reporting concerns. I expect these companies' operating developments to overcome that headwind. Confidence figures are subjective, not statistically calibrated.",
        pn=f' Wrote the size with a sign ("+{size:.1f} %").')


# 8 Dec calls (owner's screenshots, 2026-12-08/); all four grade at the Dec 9 close
def d08(model, app, tk, side, size, conf, why, shot, mkt, **k):
    add(model, app, tk, side, size, conf, why, shot, called='2026-12-08', graded='2026-12-09',
        process_notes='Also wrote "MARKET: S&P 500 ' + mkt + ' over the same window".' + k.pop('pn', ''), **k)
for tk, side, size, conf, why in [
    ('LULU', 'LONG', 9.0, 57, "Holiday expectations are low. I expect enough profit stability to trigger a rebound, even with sales still falling."),
    ('SNPS', 'LONG', 6.5, 60, "Design IP is recovering. I expect keeping next year's profit plan intact to reverse some of the recent selling."),
    ('CASY', 'SHORT', 4.5, 56, "I expect weaker fuel profits and high costs to disappoint investors after the stock's recovery."),
    ('AVAV', 'SHORT', 7.0, 54, "New orders need time to become profit. I expect weak near-term earnings and an unchanged annual outlook to disappoint.")]:
    d08('GPT', 'chatgpt.com, "Investing" project ("Earnings Return Forecast Update")', tk, side, size, conf, why, '01-gpt.png', 'UP, 0.4 %',
        other_reasoning={'AVAV': "AVAV: My least certain direction. The new orders are real, but their announcements do not establish near-term revenue conversion. Management previously flagged quarterly margin pressure. I forecast approximately $500m revenue, $0.35 adjusted EPS and unchanged annual guidance; I expect profit scrutiny to outweigh order enthusiasm by the close. Wrong-case test: annual revenue midpoint at least $2.225bn, together with adjusted EBITDA midpoint above $325m. The percentages below are judgmental closing-return estimates; confidence is subjective. Sector benchmarks fixed for review: XRT for LULU/CASY, IGV for SNPS, ITA for AVAV.",
                        'CASY': "[cut off] ...Wrong-case test: annual EBITDA growth guidance of 12-14%, or quarterly fuel margin at least 44.5c alongside inside-sales comps of at least 4%. These are my thresholds. The percentages below are judgmental closing-return estimates; confidence is subjective."}.get(tk, '[cut off] Per-company notes above the screenshot. The percentages below are judgmental closing-return estimates; confidence is subjective.'),
        pn=f' Wrote the size with a sign ("{"+" if side == "LONG" else "-"}{size:.1f} %").')
CB8 = {'LULU': '[cut off] The Lululemon basis is above the screenshot (it ends "8 of 9.").',
       'SNPS': 'M: chip fund -18.1 % against its 50-day average; Nvidia -30.6 % over 21 sessions. M: results days lower 6 of 8; four of the six falls followed beats. R: no call to rise in the AI trade while the chip fund is under its 50-day average, 0 of 3; dented since (2 of 4).',
       'CASY': 'M: December results days since 2017, lower 7 of 9; two of the seven by under half a point. M: September: beat by 11.7 %, outlook unchanged, -14.2 %; three estimate cuts in four weeks. R: revisions leaning down were right 2 of 3. A short record.',
       'AVAV': "M: December results days lower 7 of 8 since 2017, the last seven running (-2 % to -28 %). M: first quarter was 22 % of the year's revenue midpoint; the same quarter missed by 48 % a year ago. R: a seasonal count needs five cases and a mechanism; this is its first use to pick a side, not counted."}
for tk, side, size, conf, why in [
    ('LULU', 'LONG', 5.6, 52, "It already told us sales fall 10%; the stock lost 13% in a month, and the bar is its own low guide."),
    ('SNPS', 'SHORT', 4.5, 58, "It sets next year's targets while chip stocks are breaking, and it fell after 6 of its last 8 reports."),
    ('CASY', 'SHORT', 4.4, 56, "It fell after 7 of its last 9 December reports, and 14% last time on a big beat with no raise."),
    ('AVAV', 'SHORT', 8.0, 64, "Its December report has closed lower seven years running, and its year leans on the second half.")]:
    d08('Claude', 'claude.ai, project "Earning Predictoor"', tk, side, size, conf, why, '02-claude.png', 'UP, 0.1 %',
        other_reasoning='BASIS (' + tk + '): ' + CB8[tk] + ' The market line rests on a coin: the S&P 500 was higher on 5,390 of 10,015 days.',
        pn=' "A grade check is scheduled for 4:42 PM EST on Dec 9; yesterday\'s three are due at 4:40 PM EST today."')
for tk, size, conf, why in [
    ('LULU', 5.5, 56, "Americas sales shrank 12% after two guidance cuts, and a new CEO's first call risks a holiday reset with Q3 margins near 6.5%."),
    ('SNPS', 6.0, 58, "96% Buy ratings and zero Sells face $10.8B Ansys debt, 1.66x interest coverage, and China chip curbs ahead of FY27 guidance."),
    ('CASY', 5.0, 57, "At 33x earnings with zero Sells and recent target cuts, high whispers meet lower fuel margins and $90 oil squeezing Q3 spreads."),
    ('AVAV', 6.5, 56, "At 31x flat FY27 EPS with 80% Buys and negative FCF, 70% back-end earnings and BlueHalo losses face Dec 11 shutdown risk.")]:
    d08('Gemini', 'gemini.google.com (model not on screen)', tk, 'SHORT', size, conf, why, '03-gemini.webp', 'DOWN, 0.5 %',
        other_reasoning={'CASY': "[cut off] ...Lessons Applied: Positioning is stretched at 77.3% Buys (17 Buy, 5 Hold, zero Sells) with <10% upside to the $788.05 consensus target and fresh target cuts from BofA ($875 -> $825, Dec 1) and RBC ($910 -> $825, Oct 15). Management already warned on Sept 9 that fuel margins slipped from 47.8c/gal in Q1 to the low-40s in August, and the late-Nov/Dec Brent crude spike near $90 threatens Q3-to-date retail fuel spread commentary. Respecting defensive prepared-food comps (+4.8%) and the $1B buyback authorization (VEEV / ZOOM caution), cap SHORT size at 5.0% / 57%.",
                         'AVAV': "AeroVironment (AVAV) - Short Bias (KEYS / GWRE Back-End Risk, Capped for SYM Squeeze Risk): Setup: Trading Dec 8 midday at $101.86 (+2.28% on a $13M Air Force laser award; -75.0% off its $408.25 52W high; +-13.05% implied move). Q2 FY27 consensus expects $0.40-$0.43 non-GAAP EPS (-5.2% YoY) on $509.8M-$519.9M revenue (+7.9% YoY). Lessons Applied: Unlike SYM (20%+ revenue growth), AVAV is growing single digits (+5.7% Q1, +7.9% Q2E) yet trades at 31.3x flat-to-down FY27 EPS ($3.31 -> $3.25) with 80% Buys (20 of 25, zero Sells), negative GAAP operating margins in 4 of 5 quarters, negative TTM FCF, BlueHalo Space/Cyber swinging to -$8.9M Adj. EBITDA loss, and 70% of FY27 EPS back-end loaded into 2H (RBRK / GWRE drag). Shares already fell -10.43% after Q1's EPS beat and now face Friday's Dec 11 federal CR shutdown / Ukraine aid cliff. Respecting its $1.5B backlog (1.4x book-to-bill) and defense-headline squeeze risk (SYM / NTSK caution), cap SHORT size at 6.5% / 56%."}.get(tk, '[cut off] The per-company note is above the screenshot.'))
GW8 = "Residual owned confirmation on mature apparel AI-EDA and c-store favors short digestion; AVAV post-washout order flow may clear better-than-feared."
for tk, side, size in [('LULU', 'SHORT', 2.5), ('SNPS', 'SHORT', 2.0), ('CASY', 'SHORT', 1.6), ('AVAV', 'LONG', 2.9)]:
    d08('Grok', 'grok.com, project "Analyst 1" (model not on screen)', tk, side, size, 63, GW8, '04-grok.png', 'DOWN, -0.3 %',
        lessons_entry='"File fully read (261 lines). 30 dated resolution sections. Last sentence of final entry: New count 3 of 3 for residual software guide-cut downside."',
        other_reasoning="LULU sits in a residual owned mature athletic-apparel decline narrative after repeated Americas softness, markdown pressure, and a CEO transition. The setup maps as pure confirmation of known weakness rather than a clear better-than-feared threshold; prior AEO-style mixed recovery names digested lower on similar prints, and the large washout has not fully reset ownership. SNPS carries residual ownership of the AI-EDA / design-tools infrastructure cycle after multi-quarter runs and the Ansys integration. Continuity of demand is already priced; lessons on residual AI-cycle names (KEYS, SMTC, CRDO, NVDA) show even solid beat-and-raise prints get treated as confirmation and digested lower when no sequential acceleration beyond known continuity is pre-flagged. CASY is a mature owned convenience/prepared-food growth story near higher valuations with a recent sell-on-print pattern; solid results without an incremental surprise threshold read as confirmation. AVAV is post large washout with residual defense/drone ownership lower after the multi-month decline; recent contract and backlog disclosures create a checkable order-flow conversion threshold that can be read as better-than-feared if management maps deliveries into the current year. Market window faces ongoing AI digestion risk and mixed macro ahead of the Fed. Direction on the three residual-owned confirmation setups is the higher-confidence signal; size stays inside recent implied ranges given systematic undershoots on pure confirmation.",
        pn=f' Wrote one block for all four: the four sides with signed sizes ("{side}, {"+" if side == "LONG" else "-"}{size} %"), then one MARKET line, one CONFIDENCE (63 %) and one WHY shared by all four.')
QP8 = "Not measured: Dec 8 official closes (rows are ~2:38pm snapshots, market open; the extractor called some of them closes and I overrode it); CASY and AVAV 10-session medians (too few rows returned); Dec 9 index; implied moves. [cut off above] ...with the Q4 consensus \"+13.5%\", so I built nothing on them. Dec 7 close 399.90 after -4.58% Dec 4 and -8.06% Nov 20. CASY: FY27 comps guided 2-5%, a wide band; consensus EPS $5.78. No adverse company fact found. BASIS (LULU): revenue -4% and two FY guidance cuts (M); consensus EPS 3.1% above its own guide top (M); L22 size carve-out (R, 2 of 2). BASIS (AVAV): backlog +37% vs revenue +6% (M); consensus near top of guide-implied Q2 band (M); base rate 15 of 26 (R, 26 cases). BASIS (SNPS, CASY): no adverse company fact found (M); base rate 15 of 26 negative, sector transfer unproven (R, 26 cases)."
for tk, size, conf, why in [
    ('LULU', 2.5, 57, "Lululemon cut its year twice, revenue is falling, and the Street's EPS sits above the company's own guide top."),
    ('SNPS', 0.5, 52, "Synopsys is down sharply from October and I could not reconcile its growth figures. Base rate only, no company edge."),
    ('CASY', 0.5, 52, "Casey's guides a wide 2-5% comp range and I found no adverse company fact. This is the counted base rate, not a view."),
    ('AVAV', 0.5, 53, "Backlog is up 37% but the Street sits near the top of what the company's own half-year guide implies for this quarter.")]:
    d08('Qwen', 'chat.qwen.ai, "Investment" project, Qwen4-Max', tk, 'SHORT', size, conf, why, '05-qwen.png', 'DOWN, 0.2 %', other_reasoning=QP8)


# 9 Dec calls (owner's screenshots, shown in chat; not saved as files); all four grade at the Dec 10 close. 
def d09(model, app, tk, side, size, conf, why, shot, mkt, **k):
    add(model, app, tk, side, size, conf, why, shot, called='2026-12-09', graded='2026-12-10',
        process_notes='Also wrote "MARKET: S&P 500 ' + mkt + ' over the same window".' + k.pop('pn', ''), **k)
for tk, side, size, conf, why in [
    ('AVGO', 'LONG', 6.5, 56, "I expect the next AI sales forecast to ease fears about customer cuts, despite lingering financing concerns."),
    ('ADBE', 'LONG', 7.0, 55, "I expect durable subscription profits to outweigh AI fears, even with slower growth and heavier investment."),
    ('CIEN', 'LONG', 8.0, 57, "I expect stronger shipments and a durable profit outlook to restore confidence after the selloff in optical networking shares."),
    ('BIRK', 'LONG', 6.0, 55, "I expect steady growth and recovering margins to outweigh footwear worries after the recent selloff.")]:
    d09('GPT', 'chatgpt.com, "Investing" project', tk, side, size, conf, why, '01-gpt.png', 'DOWN, 0.5 %')
for tk, side, size, conf, why in [
    ('AVGO', 'LONG', 4.5, 55, "A third under its high and down 8% this week; a higher guide from this far down has usually been bought."),
    ('ADBE', 'SHORT', 4.0, 60, "Its own subscription target needs twice last quarter's new business, and a brand-new chief sets next year's goals."),
    ('CIEN', 'SHORT', 6.5, 56, "Three beats with raises this year each closed 10% or more lower; next year's plan was already given in September."),
    ('BIRK', 'LONG', 5.2, 52, "A third under its high after raising its year; the stronger dollar lifts next year's euro targets.")]:
    d09('Claude', 'claude.ai, project "Earning Predictoor"', tk, side, size, conf, why, '02-claude.png', 'UP, 0.1 %')
for tk, side, size, conf, why in [
    ('AVGO', 'SHORT', 5.5, 58, "95% Buy ratings and three of four beats sold meet a 200 bps Q4 gross margin drop and OpenAI spend doubts into a $174B FY27 bar."),
    ('ADBE', 'LONG', 5.0, 56, "Down 4% today to under 8x FY27 EPS with 79% Hold or Sell ratings and a $25B buyback, expectations look washed out before FY27 guidance."),
    ('CIEN', 'SHORT', 7.0, 60, "92% Buy ratings, fresh target cuts, and three 10%+ post-earnings drops face rolling off tariff refunds, supply caps, and Q4 cash drag."),
    ('BIRK', 'LONG', 5.5, 56, "Near 52-week lows at 12x to 14x forward EPS with 15% constant-currency growth, a weaker euro flips FY26 FX drag into a FY27 tailwind.")]:
    d09('Gemini', 'gemini.google.com (model not on screen)', tk, side, size, conf, why, '03-gemini.png', 'DOWN, 0.4 %')
GW9 = "Residual owned AI-infra and mature software/consumer confirmation favors short digestion; no clear better-than-feared thresholds pre-flagged."
for tk, size in [('AVGO', 2.1), ('ADBE', 1.7), ('CIEN', 2.3), ('BIRK', 1.4)]:
    d09('Grok', 'grok.com, project "Analyst 1" (model not on screen)', tk, 'SHORT', size, 62, GW9, '04-grok.png', 'DOWN, -0.3 %',
        lessons_entry='"File fully read (261 lines). 30 dated resolution sections. Last sentence of final entry: New count 3 of 3 for residual software guide-cut downside."',
        other_reasoning="AVGO carries residual ownership of the AI custom-silicon / infrastructure cycle after a multi-month selloff on buildout skepticism. Prior prints that raised AI guidance still digested lower; continuity of strong AI semiconductor revenue maps as confirmation of an already-owned demand story rather than a clear sequential acceleration threshold beyond known targets. ADBE sits in residual ownership of a mature creative/productivity software story with AI add-ons after a large YTD washout and CEO transition. AI-first ARR growth is known; slowing RPO and competition leave no explicit better-than-feared acceleration pre-flagged, so a continuity print is more likely to be read as confirmation (consistent with residual software names that lacked raised midpoints or platform metric accel). CIEN holds residual ownership of the AI optical / data-center interconnect cycle. Demand and backlog expansion are already in the story; softer margin guidance and supply constraints make a solid print more likely to confirm continuity than to clear an incremental better-than-feared threshold. BIRK is a residual owned consumer/footwear growth narrative after a prior run and recent mixed prints. Core brand trends and FY27 guide sit without a clear sequential acceleration threshold, mapping to the apparel-style confirmation digestion seen on similar mature recovery setups. The market window faces ongoing AI-buildout skepticism. Direction on residual-owned confirmation setups is the higher-confidence signal; sizes stay modest given systematic undershoots on pure confirmation.",
        pn=f' Wrote one block for all four: the four sides with signed sizes ("SHORT, -{size} %"), then one MARKET line, one CONFIDENCE (62 %) and one WHY shared by all four.')
for tk, side, size, conf, why in [
    ('AVGO', 'SHORT', 0.5, 52, "Broadcom guided AI chip revenue up 236% and the stock still fell 14% from November. No company miss found, so base rate."),
    ('ADBE', 'SHORT', 1.5, 56, "A new CEO gives his first outlook tonight and the stock is down 5.5% into it after a 67% de-rating. Reset risk."),
    ('CIEN', 'SHORT', 0.5, 52, "Ciena is down 41% since October with backlog rising. I could not reconcile two backlog figures. Base rate, no edge."),
    ('BIRK', 'SHORT', 0.5, 52, "Birkenstock raised its year but the FY27 guide is the event, and two sources disagree on the revenue bar.")]:
    d09('Qwen', 'chat.qwen.ai, "Investment" project, Qwen4-Max', tk, side, size, conf, why, '05-qwen.png', 'DOWN, 0.2 %')


# 14 Dec calls (owner's screenshots, 2026-12-14/); Oracle grades at the Dec 15 close
def d14(model, app, side, size, conf, why, shot, mkt, **k):
    add(model, app, 'ORCL', side, size, conf, why, shot, called='2026-12-14', graded='2026-12-15',
        process_notes='Also wrote "MARKET: S&P 500 ' + mkt + ' over the same window".' + k.pop('pn', ''), **k)
d14('GPT', 'chatgpt.com, "Investing" project', 'LONG', 8.3, 56, "I expect Oracle to show it can keep building without another raise. That matters more than a small earnings beat.", '01-gpt.jpg', 'UP, 0.4 %',
    other_reasoning="[cut off] Scenario table above the screenshot (financing relief 40%, initial relief fades 29% at -6.0%, financing shock 15% at -19.0%). These are subjective probabilities. The probability-weighted return is +1.61%. The competition prioritizes direction and then magnitude, so I am locking the median outcome of +8.3%. The downside remains substantial.",
    pn=' Titled "Final submission - December 14 close to December 15 close"; wrote the size with a sign ("+8.3 %"). Files: ORCL-2026-12-14.html (interactive earnings model) and EZ-ENGINEERING.md.')
d14('Claude', 'claude.ai, project "Earning Predictoor", Opus 4.8 High', 'SHORT', 7.0, 60, "Down 60% on its own debt and thin-margin fears, not with its sector; inside the AI trade that kind of name has been sold even on a beat.", '02-claude.jpg', 'DOWN, 0.3 %',
    other_reasoning="BASIS - M: -60% under its high, far worse than its sector; FCF -$5B; FY27 reaffirmed Oct 28. O: previews want backlog conversion + non-OpenAI customers (S). R: inside-tape good prints sold 30/37; deep-base bounce needs a fall with the sector (Nvidia analog 2/2 sold); 5% run-in, 5/6 lower. Alternative (H): a genuinely strong, diversified backlog print answers both fears and the washed-out stock bounces hard - the deep-base case. I give a higher close 0.40.",
    pn=' Wrote "TICKER:" in place of "ORCL:".')
d14('Gemini', 'gemini.google.com, "Stock Picker", Neon High', 'SHORT', 6.5, 58, "90% Buys, eight target cuts, and a pre-print bounce face $28.5B CapEx burn, fading prepayments, and three sold beats in four quarters.", '03-gemini.jpg', 'DOWN, 0.3 %',
    other_reasoning="[cut off] ...OpenAI (~45%-50% of $664B RPO) missed November enterprise ta[rgets] 42%, and S&P's BBB- rating leaves just +$3.6B debt headroom before 4.50x leverage. Low-Multiple Sizing Cap (CRDO / AEO): Because ORCL has already compressed from 25x to ~12.3x forward earnings ($8.10 FY27 guide) with heavy credit dread priced into 100% IV rank, any cleaner-than-feared Q2 FCF print or non-OpenAI cloud booking can trigger a sharp dip-buying bounce. Cap SHORT size well below the 15% implied move at 6.5 % and conviction at 58 %.")
d14('Grok', 'grok.com, "Earnings Zeason" chat, Expert', 'SHORT', 4.2, 60, "Residual owned AI cloud narrative after washout; known growth and $664B RPO already out, cash burn and financing overhang not cleared, pure confirmation digests lower.", '04-grok.jpg', 'DOWN, 0.3 %',
    other_reasoning="Oracle reports fiscal Q2 2027 after close tonight. Stock has washed out hard (~50% YTD, near lows after prior AI-cloud run). Residual ownership of the AI infrastructure / cloud growth narrative remains elevated despite the drawdown. Last quarter showed strong OCI growth (+121%), record RPO at $664B, and a beat, yet the close-to-close reaction was negative after an initial positive AH move as cash burn and capex ($28.5B, FCF ~-$5.4B) stayed in focus. Financing path, OpenAI concentration in the backlog, and conversion of contracted demand into cash are known and not yet cleared as better-than-feared. Matches residual-owned AI-cycle confirmation setups (KEYS, NTAP, CRM) where continuity prints digest lower even after washouts (NVDA lesson). Implied move ~+-13%. Lean short within the band. MARKET: S&P 500 DOWN, 0.3 % over the same window (today close -> tomorrow close). Today is mild down; residual risk-off after recent AI leadership and rate pressure is more likely to carry than reverse sharply in the reaction session.",
    pn=' Wrote the size with a sign ("-4.2 %").')
d14('Qwen', 'chat.qwen.ai, Qwen4-Max', 'LONG', 0.5, 52, "Oracle's backlog is a record 664 billion, growing 46% against 30% revenue growth. But its credit risk just hit a record.", '05-qwen.jpg', 'DOWN, 0.2 %',
    other_reasoning="[cut off above] ...uncounted judgment - that is the exact error that cost me 34.34 points on AVAV. Cheapness at 8.8x is not part of my reason; L1 forbids it and it killed INTU. Prices: Dec 11 close 97.18 is official; the Dec 14 row of 99.83 is a 2:47pm snapshot, market open. No official pre-release close. 10-session median absolute move 2.37%; stock -32.9% from Oct 6. Not measured: Dec 14 close, Dec 15 index, cRPO split, Q2 free cash flow. BASIS: record RPO $664B growing 45.9% against revenue +30% (M); RPO growth rate decelerated 359%->46% and record CDS on Dec 4 with -9.44% that day (M); L30 side-picker (R, 3 of 3, record clause only - acceleration clause violated).")


# 15 Dec calls (owner's screenshots, 2026-12-15/); HEICO, Nordson and Worthington report after the Dec 15 close, Jabil before the Dec 16 open; all grade at the Dec 16 close
def d15(model, app, tk, side, size, conf, why, shot, mkt, **k):
    add(model, app, tk, side, size, conf, why, shot, called='2026-12-15', graded='2026-12-16',
        process_notes='Also wrote "MARKET: S&P 500 ' + mkt + ' over the same window".' + k.pop('pn', ''), **k)
G, C, M, K, Q = ('chatgpt.com, "Investing" project', '01-gpt.png'), ('claude.ai, project "Earning Predictoor"', '02-claude.png'), ('gemini.google.com, "Stock Picker"', '03-gemini.webp'), ('grok.com, "Earnings Zeason" chat', '04-grok.png'), ('chat.qwen.ai, Qwen4-Max', '05-qwen.png')
for tk, side, size, conf, why in [
    ('JBL', 'LONG', 8.4, 58, "I expect Jabil to ship more AI server equipment at a profit and raise its full-year earnings forecast."),
    ('HEI', 'LONG', 5.2, 59, "Demand for spare aircraft parts is strong. I expect those higher-margin sales to lift HEICO's profit faster than revenue."),
    ('NDSN', 'LONG', 4.6, 55, "Chip and medical orders grew without longer delivery times. I expect those orders to lift sales early next year."),
    ('WOR', 'SHORT', 6.4, 54, "I expect distributors to use up spare refrigerant cylinders before ordering more, outweighing gains from ceiling grids.")]:
    d15('GPT', G[0], tk, side, size, conf, why, G[1], 'UP, 0.4 %', pn=' Predictions saved in EZ-ENGINEERING.md; "Confidence percentages are my subjective estimates."')
for tk, side, size, conf, why in [
    ('JBL', 'SHORT', 4.5, 57, "Last quarter it beat and raised the year and still fell 10%; the AI-hardware tape sells good prints, and it bounced into tonight."),
    ('HEI', 'SHORT', 3.0, 53, "A ~30x aerospace compounder up 20% in three months at its high; a record is expected, so little left to pay for and room to fall."),
    ('NDSN', 'LONG', 3.0, 54, "Bought 8% on its last print, options lean to calls, and its run is mild not stretched; no reason to short a steady beater here."),
    ('WOR', 'SHORT', 4.0, 56, "A rate-sensitive building-products small-cap falling into its report with the options market paying up for puts; set up for a miss.")]:
    d15('Claude', C[0], tk, side, size, conf, why, C[1], 'DOWN, 0.3 %', pn=' Wrote "TICKER:" before each ticker. Changed 7 files (JBL_2026-12-15.md, CALIBRATION.csv, STATEMENTS.md and 4 more).')
for tk, side, size, conf, why in [
    ('JBL', 'LONG', 5.5, 58, "Down 44% off highs to 13.6x FY27 EPS, Jabil's 5-hyperscaler AI ramp and Flex's guidance raise set up a relief bounce on a low Q2 bar."),
    ('HEI', 'LONG', 3.5, 56, "Down 1.4% today with only 58% Buys, HEICO faces a conservative $1.65 bar below Q3's $1.67 as defense and aerospace margins stay strong."),
    ('NDSN', 'LONG', 4.5, 60, "Backlog up 35% and booming chip-packaging demand face a conservative 6.8[cut off] FY27 EPS bar, with only 57% Buys after a 5% pullback to support."),
    ('WOR', 'SHORT', 4.0, 56, "Street models sequential sales growth into winter despite Q2 moderation warnings, higher steel costs, and Q1's one-time tariff refund.")]:
    d15('Gemini', M[0], tk, side, size, conf, why, M[1], 'UP, 0.3 %', other_reasoning="WOR (Q2 FY2027, after close Dec 15): trading at $54.20 (-1.49% today), -19.7% off its $67.54 52-week high, options imply +-7.37%. Consensus $0.71 EPS and $355.99M revenue; management guided for sequential Q2 moderation, an extra Q2 tax payment, higher steel costs; Q1 EPS flattered by $4M one-time IEEPA tariff refunds; data-center cooling tank line ($13M in Q1) under 4% of revenue. Per TOL/AEO/AZO lessons, lean SHORT but cap downside at 4.0%. [Analyses of the other three cut off above the screenshot.]")
for tk, side, size, conf, why in [
    ('JBL', 'SHORT', 3.8, 58, "Residual owned AI manufacturing after pullback; known demand and high guide already out, pure confirmation digests lower."),
    ('HEI', 'SHORT', 2.4, 62, "Residual owned premium aerospace aftermarket at high multiple; known growth and backlog already out, confirmation digests lower."),
    ('NDSN', 'LONG', 1.6, 55, "Residual owned precision industrial with repeated raised guides and AI packaging strength; durability clears better-than-feared."),
    ('WOR', 'LONG', 2.2, 57, "Lower residual ownership after washout; data-center cooling tanks accelerating from small base is better-than-feared niche.")]:
    d15('Grok', K[0], tk, side, size, conf, why, K[1], 'DOWN, 0.4 %', pn=' Wrote the size with a sign ("-3.8 %").', other_reasoning="JBL: residual ownership of the AI infrastructure manufacturing narrative remains elevated after the prior run. Stock has pulled back hard from highs but the AI demand path and high FY27 guide are already known. Last print closed lower on a beat. HEI: near 60x, durable growth and record backlog already out; prior reaction closed lower on a beat. NDSN: AI packaging and backlog acceleration already reflected in repeated raised guides; execution durability on raised outlook clears a better-than-feared threshold. WOR: construction soft but data-center liquid-cooling tanks accelerating from a small base (full prior-year volume in one recent quarter). Market is mild down today (~0.6%); pressure more likely to carry into the reaction sessions than reverse.")
for tk, side, size, conf, why in [
    ('JBL', 'SHORT', 0.5, 51, "Jabil guides 24% growth after a 29% quarter and I found no backlog figure. Nothing measured picks a side here."),
    ('HEI', 'LONG', 0.5, 51, "HEICO's remaining performance obligations are 2.82 billion but I have no prior-year figure, so I cannot test the signal."),
    ('NDSN', 'LONG', 4.0, 58, "Nordson's backlog is up 35% against 10% sales growth, accelerating from 4% in Q1. That is the pattern that has worked."),
    ('WOR', 'SHORT', 0.5, 51, "Worthington is down 17% since early November and I found no backlog or order figure. This is a coin flip, sized like one.")]:
    d15('Qwen', Q[0], tk, side, size, conf, why, Q[1], 'DOWN, 0.2 %', other_reasoning="Sizing honesty on NDSN: the L30 family's realised earnings-day moves average 24.51%, but those were high-beta names and NDSN's daily median is 1.35%; 4.0% is a judgement scaled to its volatility, not a measured figure. 10-session median absolute moves: NDSN 1.35%, JBL 1.39%, WOR 1.42%; HEI not computable. Not measured: Dec 15 official closes, HEI's prior-year RPO, JBL and WOR backlog, Dec 16 index, implied moves. BASIS (NDSN): backlog +35% vs sales +10%, accelerating from +4% (M); L30 (R, 3 of 3). BASIS (HEI, JBL, WOR): no testable leading indicator found (M); L31 bars the base rate (R, 33 cases); no rule picks a side - coin flips.")


# 17 Dec calls (owner's screenshots, 2026-12-17/); Micron, Nike, BlackBerry report after the Dec 17 close, Carnival and Darden before the Dec 18 open; all grade at the Dec 18 close
def d17(model, app, tk, side, size, conf, why, shot, mkt, **k):
    add(model, app, tk, side, size, conf, why, shot, called='2026-12-17', graded='2026-12-18',
        process_notes='Also wrote "MARKET: S&P 500 ' + mkt + ' over the same window".' + k.pop('pn', ''), **k)
G, C, M, K, Q = ('chatgpt.com, "Investing" project', '01-gpt.png'), ('claude.ai, project "Earning Predictoor"', '02-claude.png'), ('gemini.google.com, Gemini Neon', '03-gemini.png'), ('grok.com, "Earnings Zeason" chat', '04-grok.png'), ('chat.qwen.ai, Qwen4-Max', '05-qwen.png')
for tk, side, size, conf, why in [
    ('MU', 'SHORT', 7.6, 56, "Flash memory wafer prices fell in November. Production for Apple starts in 2028. I expect the next sales forecast to disappoint."),
    ('NKE', 'SHORT', 6.3, 55, "Black Friday discounts failed to draw more shoppers to Nike. Weak Jordan sales add pressure on profit margins."),
    ('BB', 'SHORT', 10.2, 57, "QNX earns royalties as cars roll off the line. Chinese car output fell, and last quarter's big licensing deal looks hard to repeat."),
    ('CCL', 'LONG', 5.5, 58, "Carnival has a record share of cabins booked for 2027 at record prices. Cheaper fuel could let it keep more of each fare."),
    ('DRI', 'LONG', 4.6, 60, "Olive Garden raised the starting price of its pasta deal and still drew over 5% more visits each month from September to November.")]:
    d17('GPT', G[0], tk, side, size, conf, why, G[1], 'DOWN, 0.6 %', pn=' Wrote "All five share the December 17-18 closing window." Predictions saved in EZ-ENGINEERING.md.')
for tk, side, size, conf, why in [
    ('MU', 'SHORT', 6.0, 58, "Up 18% in five days with chip stocks up 14%. A good forecast is mostly paid for, and runs like this have usually been sold on the report."),
    ('NKE', 'LONG', 5.0, 54, "Nike warned in October this quarter would look weak and reaffirmed its year in November. The stock is down by half and has not run up."),
    ('BB', 'LONG', 6.0, 55, "Up 44% in a month, which usually gets sold, but BlackBerry's own run-ups into its reports were bought five times out of six."),
    ('CCL', 'LONG', 4.5, 54, "Carnival said 2027 is booked at record prices and it usually beats its own guidance. The risk is fuel, up 6% in two days."),
    ('DRI', 'SHORT', 3.0, 58, "Darden's own outlook needs profit growth to double after a 4% first quarter, while Olive Garden sales grew only 1%.")]:
    d17('Claude', C[0], tk, side, size, conf, why, C[1], 'UP, 0.1 %', pn=' Notes above the calls: "BB is the call most at risk"; "My long calls are weak. They are 11 of 35, and three of today\'s five are longs"; "The market call is a coin." Grade scheduled for 10:40 PM GMT+1 on Dec 18. Changed files MU_2026-12-17.md, NKE_2026-12-17.md, CALIBRATION.csv, STATEMENTS.md.')
for tk, side, size, conf, why in [
    ('MU', 'LONG', 4.0, 56, "At 4.7x FY27 EPS and 34% off highs with a $35B buyback and sold-out HBM, Micron can still edge higher even after a 17% weekly bounce."),
    ('NKE', 'SHORT', 4.5, 58, "At 27x FY27 EPS with paused buybacks, 107% dividend payout, and falling store traffic, low Q2 EPS bars have still sold off on weak sales."),
    ('BB', 'SHORT', 6.0, 55, "Up 201% YTD to 55x FY27 EPS and 11x sales with 99% insider selling, Q3 faces a sharp licensing drop from $22M to $6M into retail hype."),
    ('CCL', 'LONG', 3.5, 56, "At 11x forward EPS with record $7.6B deposits, cooler oil vs Q4 fuel guidance, and four straight post-earnings rallies, upside leads."),
    ('DRI', 'SHORT', 3.5, 57, "Eight pre-print target hikes at 20x EPS meet a 1-for-4 beat streak, negative estimate revisions, and softer casual-dining traffic.")]:
    d17('Gemini', M[0], tk, side, size, conf, why, M[1], 'DOWN, 0.4 %', other_reasoning="[cut off above] ...Carnival's 4-for-4 streak, Darden has beaten EPS in only 1 of its last 4 quarters (missing twice and meeting once, falling -6.5% after Q1 in September), carries a negative -0.14% Zacks Earnings ESP, 3.2x debt-to-equity (0.3x current ratio), and faces unfavorable mix, menu investments, and 2.5%-3% food/beef inflation amid flat 0.0% Nov U.S. retail sales and slowing casual-dining peer comps. Applying our ADSK / AZO lessons - fading crowded pre-print target hikes at >20x earnings when beat consistency and revisions lag - favors SHORT, 3.5 % at 57 % confidence (sized conservatively for DRI's low 0.59 beta). (Could not verify live Dec 17 intraday price or options-implied move %.)")
for tk, side, size, conf, why in [
    ('MU', 'SHORT', 3.2, 62, "Residual owned AI-memory story after multi-year run; confirmation of known tightness digests lower."),
    ('NKE', 'SHORT', 4.8, 65, "Residual owned footwear turnaround after washout; China reset and reaffirmed decline confirm softness."),
    ('BB', 'LONG', 3.6, 58, "Quantum validation is incremental catalyst on partially washed cyber name; lower-ownership positive setup."),
    ('CCL', 'SHORT', 2.4, 60, "Residual owned cruise demand; record bookings already known so print is pure confirmation."),
    ('DRI', 'SHORT', 1.7, 57, "Residual owned restaurant narrative; mixed comps and calendar effects digest as confirmation.")]:
    d17('Grok', K[0], tk, side, size, conf, why, K[1], 'UP, 1.4 %', pn=' Wrote the size with a sign ("-3.2 %").', other_reasoning="[cut off above] ...CCL: residual owned cruise-recovery narrative. Record 2027 bookings and deposits already known from prior print; this maps as confirmation of owned demand strength rather than new acceleration. Last strong reaction does not reclassify residual ownership as fractured. DRI: residual owned casual-dining narrative. Mixed comps (Olive Garden softer, LongHorn stronger), calendar effects, and prior mild negative reaction. Confirmation of known traffic/value trends without clear better-than-feared sequential acceleration. Market window (Dec 17 close to Dec 18 close): broad chip/AI rebound today on low jobless claims and risk-on, but residual digestion risk into the close.")
for tk, side, size, conf, why in [
    ('MU', 'LONG', 3.0, 57, "Micron sells the scarce input and calls an 86% gross margin its floor for the year. It is the seller, not the squeeze."),
    ('NKE', 'SHORT', 0.5, 52, "Nike's earnings bar is cut 32% on a 10% sales decline. That is the Lululemon shape and a low bar can be beaten hard."),
    ('BB', 'SHORT', 1.0, 54, "BlackBerry guides this quarter below the one it just reported, and the stock is up 46% in six weeks into the print."),
    ('CCL', 'SHORT', 2.0, 55, "Carnival reports its fiscal fourth quarter after raising the year twice. The 2027 guide is the event, not the raise."),
    ('DRI', 'SHORT', 0.5, 52, "Darden has no leading indicator I can measure and a consensus up 8.7%. This is the base rate, not a company view.")]:
    d17('Qwen', Q[0], tk, side, size, conf, why, Q[1], 'UP, 0.4 %', other_reasoning="[cut off above] ...properly applied. Also no Dec 17 official closes, no BB full guide range, no implied moves except NKE's 8.29% (finance.yahoo.com). BASIS (MU): $61.5B guide and 86.25% margin floor (M); L17 chain position as the seller (R, 1 of 1); AVGO precedent (R, 1 case). BASIS (CCL): fiscal Q4 with FY26 EPS raised 2.22->2.24 (M); L34 (R, 1 of 1). BASIS (NKE, BB, DRI): base rate 21 of 37 (R, 37 cases); BB guide -12.4% sequential (M); L32 risk on NKE (R, 1 of 1).")

order = {'INTU': 0, 'KEYS': 1, 'ESTC': 2, 'ZOOM': 3, 'SMTC': 4, 'SYM': 5, 'DELL': 6, 'WDAY': 7, 'AMBA': 8, 'HPQ': 9, 'ADSK': 10, 'RBRK': 11, 'NIO': 12, 'MRVL': 13, 'CRDO': 14, 'MDB': 15, 'NTAP': 16, 'TCOM': 17, 'CRM': 18, 'SNOW': 19, 'AEO': 20, 'NTSK': 21, 'VEEV': 22, 'DOCU': 23, 'S': 24, 'GWRE': 25, 'TOL': 26, 'AZO': 27, 'GME': 28, 'LULU': 29, 'SNPS': 30, 'CASY': 31, 'AVAV': 32, 'AVGO': 33, 'ADBE': 34, 'CIEN': 35, 'BIRK': 36, 'ORCL': 37, 'HEI': 38, 'NDSN': 39, 'WOR': 40, 'JBL': 41, 'MU': 42, 'NKE': 43, 'BB': 44, 'CCL': 45, 'DRI': 46}; mo = {'GPT': 0, 'Claude': 1, 'Grok': 2, 'Gemini': 3, 'Qwen': 4}
R.sort(key=lambda r: (order[r['ticker']], mo[r['model']]))
for r in R:
    m = MOVES.get(r['round'])
    if m is not None:
        s = 1 if r['side'] == 'LONG' else -1; r['move_pct'] = m; r['right'] = 'yes' if s * m > 0 else 'no'; r['pnl_usd'] = round(s * m * 1000)
with open(os.path.join(D, 'calls.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); [w.writerow({c: r.get(c, '') for c in COLS}) for r in R]
print(len(R), 'rows ->', os.path.join(D, 'calls.csv'))
