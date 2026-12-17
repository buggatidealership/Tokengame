#!/usr/bin/env python3
"""python3 w6/nt/pv/prep.py : the data for the five night prediction films (nt-pv1..5.html), from ez/data/s2-calls/calls.csv only.
Per company: name, ticker, logo, its colour, the call day and the grading day. Per call: side, called move, confidence, the WHY verbatim
and one short clause of it for the film (CL below), checked word for word against the WHY with the sentence marks dropped.
No outcome is written: the films are posted before the report."""
import csv, json, re, os, datetime
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(D + '/../../../../../../..')
rows = list(csv.DictReader(open(ROOT + '/ez/data/s2-calls/calls.csv')))
marks = json.load(open(D + '/../../../models5.json'))
CO = {'INTU': {'logo': 'data/co/INTU.svg', 'col': '#236cff', 'when': 'after the close'},
      'KEYS': {'logo': 'data/co/KEYS.png', 'col': '#e90029', 'when': 'after the close'},
      'ESTC': {'logo': 'data/co/ESTC.svg', 'col': '#005571', 'when': 'after the close'},
      # the week of 23 Nov (report times checked 2026-11-23: Zoom, Semtech, Medtronic, ADI, Ambarella their own notices; Dell, Workday, HP,
      # Autodesk earnings calendars; Symbotic an estimate, unconfirmed)
      'ZOOM': {'logo': 'data/co/ZOOM.png', 'col': '#0b5cff', 'when': 'after the close'}, 'SMTC': {'logo': 'data/co/SMTC.png', 'col': '#6bc4ca', 'when': 'after the close'},
      'SYM': {'logo': 'data/co/SYM.png', 'col': '#78be20', 'when': 'after the close'}, 'MDT': {'logo': 'data/co/MDT.png', 'col': '#224a87', 'when': 'before the open'},
      'ADI': {'logo': 'data/co/ADI.png', 'col': '#0067b9', 'when': 'before the open'}, 'DELL': {'logo': 'data/co/DELL.png', 'col': '#007db8', 'when': 'after the close'},
      'CRDO': {'logo': 'data/co/CRDO.png', 'col': '#111111', 'when': 'after the close'}, 'MDB': {'logo': 'data/co/MDB.png', 'col': '#00684a', 'when': 'after the close'},
      'NTAP': {'logo': 'data/co/NTAP.png', 'col': '#0067c5', 'when': 'after the close'}, 'TCOM': {'logo': 'data/co/TCOM.png', 'col': '#287dfa', 'when': 'after the close'},
      'MRVL': {'logo': 'data/co/MRVL.png', 'col': '#111111', 'when': 'after the close'},
      'CRM': {'logo': 'data/co/CRM.png', 'col': '#00a1e0', 'when': 'after the close'},
      'DOCU': {'logo': 'data/co/DOCU.png', 'col': '#4c00ff', 'when': 'after the close'},
      'LULU': {'logo': 'data/co/LULU.png', 'col': '#d22030', 'when': 'after the close'},
      'ORCL': {'logo': 'data/co/ORCL.png', 'col': '#c74634', 'when': 'after the close'},
      'MU': {'logo': 'data/co/MU.png', 'col': '#2d9fd9', 'when': 'after the close'},
      'JBL': {'logo': 'data/co/JBL.png', 'col': '#2b2b2b', 'when': 'before the open', 'rep': 'Reports tomorrow before the open'},
      'AVGO': {'logo': 'data/co/AVGO.png', 'col': '#cc092f', 'when': 'after the close'},
      'GME': {'logo': 'data/co/GME.png', 'col': '#e4002b', 'when': '', 'rep': 'Reports Tuesday'},
      'RBRK': {'logo': 'data/co/RBRK.png', 'col': '#08b697', 'when': 'after the close'}, 'NIO': {'logo': 'data/co/NIO.png', 'col': '#111111', 'when': 'before the open', 'rep': 'Reports tomorrow before the open'},
      'WDAY': {'logo': 'data/co/WDAY.png', 'col': '#3069b5', 'when': 'after the close'}, 'AMBA': {'logo': 'data/co/AMBA.png', 'col': '#95c76b', 'when': 'after the close'},
      'HPQ': {'logo': 'data/co/HPQ.png', 'col': '#0096d6', 'when': 'after the close'}, 'ADSK': {'logo': 'data/co/ADSK.png', 'col': '#000000', 'when': 'after the close'}}
LAB = {'GPT': ('OpenAI', 'US'), 'Claude': ('Anthropic', 'US'), 'Grok': ('xAI', 'US'), 'Gemini': ('Google', 'US'), 'Qwen': ('Alibaba', 'CN')}
# the clause each film shows: the AI's own words, short enough to read in about 3 s (1 s + 0.08 s a character)
CL = {'INTU': {'GPT': 'Higher QuickBooks renewal prices', 'Claude': 'growth slows again tonight', 'Grok': 'AI-disruption overhang',
               'Gemini': 'EPS estimates already cut 34%', 'Qwen': 'Relief bounce beats fear'},
      'KEYS': {'GPT': 'orders ran ahead of shipments', 'Claude': 'keeps beating its own guide', 'Grok': 'washout not deep enough',
               'Gemini': "echoing August's post-earnings drop", 'Qwen': 'the bar is low tonight'},
      'ESTC': {'GPT': 'Annual cloud sales grew 27%', 'Claude': 'backlog growth has risen', 'Grok': 'better-than-feared AI adoption',
               'Gemini': 'four straight beats', 'Qwen': 'Datadog just guided consumption flat'},
      'SMTC': {'GPT': 'Orders for 800G chips are rising', 'Claude': 'the stock rose 16% today', 'Grok': 'AI-connectivity cycle after sharp drop',
               'Gemini': 'analyst target cuts and a damaged chart', 'Qwen': 'Chips got their leader back'},
      'DELL': {'GPT': 'Dell has racks running at Nscale', 'Claude': 'chip tape has set every AI close', 'Grok': 'AI-server cycle after washout',
               'Gemini': 'memory cost and PC headwinds', 'Qwen': 'HPE beat and raised guidance and got sold 13% today'},
      'RBRK': {'GPT': 'New subscription sales are growing faster', 'Claude': 'Four raises running', 'Grok': 'AI-security ownership after multi-quarter run',
               'Gemini': 'Crowded 97% Buy ratings', 'Qwen': 'the Street sits inside it'},
      'CRDO': {'GPT': 'Cable shipments and stronger network spending', 'Claude': 'Sold after its last three reports', 'Grok': 'sharp peak-to-trough drop',
               'Gemini': 'shrinking beat sizes', 'Qwen': "I could not open Credo's guide"},
      'MDB': {'GPT': 'Enterprise usage should lift Atlas revenue', 'Claude': 'bought 8 of 8 in my record', 'Grok': 'lacks clear better-than-feared ARR threshold',
              'Gemini': 'a CEO vacuum', 'Qwen': 'nothing measured on MongoDB'},
      'NTAP': {'GPT': 'Storage spending should lift forward guidance', 'Claude': 'Down 27% in seven weeks', 'Grok': 'Residual AI-storage ownership after strong YTD',
               'Gemini': 'memory-cost fears look priced in', 'Qwen': "NetApp's guide and close unopened"},
      'TCOM': {'GPT': 'More trips are not bringing equal spending', 'Claude': 'Half off its high, the fine is paid', 'Grok': 'China travel recovery ownership near lows',
               'Gemini': 'At 11x forward earnings', 'Qwen': 'Trip.com unmeasured'},
      'MRVL': {'GPT': "today's rebound leaves little room", 'Claude': 'the stock is up 7% today', 'Grok': 'continuity print likely digested lower',
               'Gemini': 'little upside after an 8% two-day bounce', 'Qwen': 'I could not identify this ticker'},
      'CRM': {'GPT': 'Stronger core orders should show through', 'Claude': 'Good reports were sold all week', 'Grok': 'continuity print maps as confirmation',
              'Gemini': 'set a low bar without crowded Buys', 'Qwen': 'Salesforce guides cRPO about 14%'},
      'DOCU': {'GPT': 'Customers are expanding their spending', 'Claude': 'Near its high after a 17% run', 'Grok': 'continuity after multi-month run',
               'Gemini': 'a pre-print dip set a low bar', 'Qwen': 'Docusign stopped reporting billings'},
      'LULU': {'GPT': 'Holiday expectations are low', 'Claude': 'the bar is its own low guide', 'Grok': 'confirmation on mature apparel',
               'Gemini': 'Americas sales shrank 12%', 'Qwen': 'Lululemon cut its year twice'},
      'MU': {'GPT': 'I expect the next sales forecast to disappoint', 'Claude': 'A good forecast is mostly paid for', 'Grok': 'confirmation of known tightness digests lower',
             'Gemini': 'a $35B buyback and sold-out HBM', 'Qwen': 'It is the seller, not the squeeze'},
      'JBL': {'GPT': 'ship more AI server equipment at a profit', 'Claude': 'the AI-hardware tape sells good prints', 'Grok': 'known demand and high guide already out',
              'Gemini': 'a relief bounce on a low Q2 bar', 'Qwen': 'Nothing measured picks a side here'},
      'ORCL': {'GPT': 'keep building without another raise', 'Claude': 'Down 60% on its own debt', 'Grok': 'cash burn and financing overhang',
               'Gemini': '$28.5B CapEx burn', 'Qwen': 'its credit risk just hit a record'},
      'AVGO': {'GPT': 'ease fears about customer cuts', 'Claude': 'a higher guide from this far down', 'Gemini': 'three of four beats sold',
               'Qwen': 'the stock still fell 14% from November', 'Grok': 'no clear better-than-feared thresholds'},
      'GME': {'GPT': 'I expect trading-card sales to lift', 'Claude': 'both have since fallen by $0.7 billion', 'Grok': 'revenue decline and lack of hypergrowth',
              'Gemini': 'a $590M post-quarter eBay drop', 'Qwen': 'a coin flip and I am sizing it like one'},
      'NIO': {'GPT': 'ES8 deliveries are slowing', 'Claude': '58% off its high', 'Grok': 'China EV recovery ownership',
              'Gemini': 'October deliveries sliding 15% YoY', 'Qwen': 'ONVO halved'}}
strip = lambda s: ' ' + re.sub(r'\s+', ' ', re.sub(r'[.,;:!?"()]', ' ', s)).strip() + ' '
day = lambda d: datetime.date.fromisoformat(d).strftime('%A') if d else ''
out = {'cos': {}, 'calls': [], 'marks': {k: marks[k] for k in ['GPT', 'CLAUDE', 'GROK', 'GEMINI', 'QWEN']}}
for r in rows:
    t, m = r['ticker'], r['model']
    if t not in CO: continue
    if t not in CL: continue
    c = CL[t][m]
    if strip(c) not in strip(r['why']): raise SystemExit(f'clause not in the WHY: {t} {m}: {c}')
    out['cos'].setdefault(t, {'t': t, 'co': r['company'], **CO[t], 'called': r['called'], 'graded': r['graded_at_close'],
                              'callDay': day(r['called']), 'gradeDay': day(r['graded_at_close']), 'trade': int(r['season2_trade'])})
    out['calls'].append({'t': t, 'k': m.upper(), 'name': m, 'lab': LAB[m][0], 'flag': LAB[m][1], 'side': r['side'],
                         'call': float(r['size_pct']), 'conf': int(r['confidence_pct']), 'why': r['why'], 'clause': c})
json.dump(out, open(D + '/data.json', 'w'), indent=1)
for t in out['cos']: n = [x for x in out['calls'] if x['t'] == t]; print(t, sum(x['side'] == 'LONG' for x in n), 'LONG v', sum(x['side'] == 'SHORT' for x in n), 'SHORT', [(x['name'], len(x['clause'])) for x in n])
