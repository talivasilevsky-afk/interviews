#!/usr/bin/env python3
"""Build the Practice Pulse '26 state-of report (survey visual style) as print HTML, then PDF via render_pdf.js.
All figures are aggregates from the survey (155 agency respondents past screening). No personal data."""
import pathlib, html
ROOT = pathlib.Path(__file__).resolve().parent

def bars(rows, top=None):
    """rows: (label, pct, count_or_None). top: index highlighted in ochre (default: max)."""
    if top is None:
        top = max(range(len(rows)), key=lambda i: rows[i][1])
    out = ['<div class="bars">']
    for i, (lbl, p, n) in enumerate(rows):
        v = f"{n} · {p}%" if n is not None else f"{p}%"
        out.append(f'<div class="bar{" top" if i == top else ""}"><span class="lbl">{html.escape(lbl)}</span>'
                   f'<span class="tr"><span class="fill" style="width:{p}%"></span></span><span class="v">{v}</span></div>')
    out.append('</div>')
    return "\n".join(out)

def pairs(rows):
    out = ['<div class="bars pairs">']
    for lbl, o, e in rows:
        def tr(v, cls):
            return f'<span class="tr"><span class="fill {cls}" style="width:{v}%"></span></span>' if v is not None else '<span class="tr empty"></span>'
        fv = lambda v: f"{v}%" if v is not None else '<span class="na">not asked</span>'
        out.append(f'<div class="bar"><span class="lbl">{html.escape(lbl)}</span><span class="pr">{tr(o,"o")}{tr(e,"e")}</span>'
                   f'<span class="v">{fv(o)}<br>{fv(e)}</span></div>')
    out.append('</div>')
    return "\n".join(out)

def stack(parts, label):
    segs = "".join(f'<span class="s {c}" style="flex:{p}">{(str(p)+"%") if p >= 8 else ""}</span>' for _, p, c in parts)
    key = "".join(f'<span><i class="{c}"></i>{html.escape(n)} · {p}%</span>' for n, p, c in parts)
    return f'<div class="stack" role="img" aria-label="{html.escape(label)}">{segs}</div><div class="key">{key}</div>'

def dumbbell():
    rows = [("Workload & pace", 3.04, 4.91), ("Coordination & team management", 2.82, 4.67),
            ("Keeping quality high", 3.34, 4.63), ("Team’s professional level", 2.66, 4.52),
            ("Hiring & retention", 2.78, 4.44), ("Admin work", 3.18, 3.84)]
    X0, X1, W = 250, 640, 660
    x = lambda v: X0 + (v - 1) * (X1 - X0) / 6
    y0, dy = 34, 46
    H = y0 + dy * len(rows) + 30
    s = [f'<svg class="db" viewBox="0 0 {W} {H}" role="img" aria-label="Average frustration by area, owners versus employees">']
    for t in (1, 2, 3, 4, 5, 6, 7):
        s.append(f'<line class="grid" x1="{x(t):.1f}" y1="10" x2="{x(t):.1f}" y2="{H-26}"/><text class="ax" x="{x(t):.1f}" y="{H-8}" text-anchor="middle">{t}</text>')
    widest = max(range(len(rows)), key=lambda i: rows[i][2] - rows[i][1])
    for i, (lbl, o, e) in enumerate(rows):
        y = y0 + i * dy
        s.append(f'<text class="rl" x="0" y="{y+4}">{html.escape(lbl)}</text>')
        s.append(f'<line class="link" x1="{x(o):.1f}" y1="{y}" x2="{x(e):.1f}" y2="{y}"/>')
        s.append(f'<rect class="o" x="{x(o)-5:.1f}" y="{y-5}" width="10" height="10"/><rect class="e" x="{x(e)-5:.1f}" y="{y-5}" width="10" height="10"/>')
        s.append(f'<text class="val" x="{x(o):.1f}" y="{y-11}" text-anchor="middle">{o:.1f}</text><text class="val" x="{x(e):.1f}" y="{y-11}" text-anchor="middle">{e:.1f}</text>')
        if i == widest:
            mid = (x(o) + x(e)) / 2
            s.append(f'<rect class="pt" x="{mid-3.5:.1f}" y="{y-3.5}" width="7" height="7"/>')
    s.append('</svg>')
    return "".join(s)

PAGES = []
def page(body, cls="", folio=True):
    PAGES.append((body, cls, folio))

# ---------- cover ----------
page(f'''
<div class="cover-top"><span class="masthead">Practice Pulse ’26</span><span class="label">Research report</span></div>
<div class="cover-main">
  <span class="label dim">The state of agency operations</span>
  <h1 class="corner">AI already writes the copy. Agencies want it to run the business next.</h1>
  <p class="voice-l">What 155 agency owners and teams told us about their working week.</p>
</div>
<div class="cover-line"><span class="ln"></span><span class="pt"></span></div>
<div class="kpis">
  <div><b>80%</b><span>use AI tools every working day</span></div>
  <div><b>79%</b><span>would let AI pull together the data behind decisions</span></div>
  <div><b>54%</b><span>of those holding back say the output isn’t good enough yet</span></div>
  <div><b>3%</b><span>of those holding back say price is the problem</span></div>
</div>
<div class="cover-foot"><span>Survey of 155 marketing and advertising agency professionals</span><span>December 2026</span></div>
''', "cover", folio=False)

# ---------- at a glance / who answered ----------
page(f'''
<span class="label">Introduction</span>
<h2 class="corner">Thank you for telling us how your week really goes.</h2>
<p class="voice-m">Here is what you and 154 other agency people shared.</p>
<p class="lead">Between late September and November 2026 we asked people who run and work in marketing agencies what frustrates them, where their hours go and what they would trust AI to take on. Owners and managing partners answered one track. Employees answered another, built around their day-to-day. This report brings the answers together, with a short note on what each finding means for marketers.</p>
<div class="grid3">
  <div class="panel"><span class="label">Role</span><p class="q">n = 155</p>
  {bars([("Employees",57,88),("Owners & managing partners",43,67)])}</div>
  <div class="panel"><span class="label">Based in</span><p class="q">n = 155</p>
  {bars([("United States",45,70),("UK, Canada & W. Europe",25,38),("Rest of the world",30,47)])}</div>
  <div class="panel"><span class="label">Agency size (people)</span><p class="q">n = 155</p>
  {bars([("2 – 5",25,39),("6 – 10",21,33),("11 – 24",21,32),("25 – 50",10,15),("51 – 100",23,36)], top=0)}</div>
</div>
<div class="contents">
  <span class="label">In this report</span>
  <ol>
    <li><span>01</span>AI is a daily habit, and it lives in the creative and research work</li>
    <li><span>02</span>The next handoff is operations, and owners want it most</li>
    <li><span>03</span>Quality is the barrier. Price isn’t.</li>
    <li><span>04</span>Owners and their teams aren’t feeling the same pain</li>
    <li><span>05</span>New business and big decisions still sit on the owner’s desk</li>
    <li><span>06</span>For teams, the drag is waiting, rework and things slipping between people</li>
    <li><span><i class="ptm"></i></span>What this means for marketers</li>
  </ol>
</div>
''')

def finding(no, title, voice, paras, panels, sowhat):
    purpose, line, stats = sowhat
    ps = "".join(f"<p>{p}</p>" for p in paras)
    st = "".join(f'<div class="stat"><b>{b}</b><span>{t}</span></div>' for b, t in stats)
    page(f'''
<span class="label">Finding {no}</span>
<h2 class="corner">{title}</h2>
<p class="voice-m">{voice}</p>
<div class="body">{ps}</div>
{panels}
<div class="sowhat">
  <span class="label legend">What it means for marketers</span>
  <div class="col"><span class="label dim">Purpose</span><p class="purpose">{purpose}</p><p class="voice-s">{line}</p></div>
  <div class="col reason"><span class="label dim">Reason</span><div class="stats2">{st}</div></div>
</div>
''')

finding("01", "AI is a daily habit, and it lives in the creative and research work.",
  "Eight in ten reach for it every working day.",
  ["Nearly everyone else uses AI a few times a week. Fewer than 2% use it rarely. Most of that use goes to research, content and analysis. Admin and client paperwork come last."],
  f'''<div class="panel"><span class="label">What do you use AI for?</span><p class="q">Pick all that apply · n = 152</p>
  {bars([("Professional research",74,113),("Content creation: writing, marketing copy",72,109),("Business data analysis",70,107),("Design or visual assets",44,67),("Drafting client emails or proposals",36,55),("Admin: email, calendar, scheduling",25,38)])}</div>
  <div class="panel"><span class="label">How often do you use AI at work?</span><p class="q">n = 152</p>
  {stack([("Every day",80,"c1"),("A few times a week",18,"c2"),("Weekly or less",2,"c3")],"Every day 80%, a few times a week 18%, weekly or less 2%")}</div>''',
  ('Point AI at the parts of the business it hasn’t reached yet.', 'Reporting, status and decision data are where the next gains are.', [('80%', 'use AI every working day'), ('25%', 'use it for admin work')]))

finding("02", "The next handoff is operations, and owners want it most.",
  "Only 5% would hand none of these tasks to AI.",
  ["We asked which tasks people would let AI handle, as long as it did them well. Pulling together data for decisions came top for both groups. After that, the two tracks split. Owners picked running the business: tracking progress and team alignment (71%), then invoicing and chasing payments (62%). Employees picked their own workload: prioritising and organising tasks (53%)."],
  f'''<div class="panel"><span class="label">If it were done well, which would you let AI handle?</span><p class="q">Pick all that apply · owners & partners n = 66 · employees n = 86</p>
  <div class="legend"><span><i class="o"></i>Owners & partners</span><span><i class="e"></i>Employees</span></div>
  {pairs([("Pulling together data & insights for decisions",80,78),("Tracking progress, deadlines & team alignment",71,29),("Invoicing, financial paperwork & chasing payments",62,None),("Prioritising & organising my tasks",None,53),("Drafting documents, proposals & client comms",45,38),("Email, calendar & meeting scheduling",42,30),("Lead generation",41,None),("Overseeing work quality & professional research",33,13)])}
  <p class="note">Owners and employees saw slightly different lists. “Not asked” means that option wasn’t offered to that group.</p></div>''',
  ('Talk about visibility and control to owners, and about protecting time to their teams.', 'The same help answers a different need for each.', [('71%', 'of owners would hand AI progress tracking'), ('53%', 'of employees want help prioritising tasks')]))

finding("03", "Quality is the barrier. Price isn’t.",
  "Three in four hesitant employees say the same thing: they don’t trust it to get things right.",
  ["People who held back from handing over some tasks gave two main reasons: the output isn’t good enough (54%) and data safety and client confidentiality (41%). Cost hardly came up (3%).",
   "Employees are more open than you might expect. 63% would embrace an AI assistant or give it a fair try, and only 2% are reluctant."],
  f'''<div class="panel"><span class="label">Why not let AI handle the other tasks?</span><p class="q">Pick all that apply · n = 143</p>
  {bars([("The output isn’t good enough",54,77),("Data safety & client confidentiality",41,58),("I prefer working with humans",23,33),("Too much effort to learn & set up",10,14),("Too expensive",3,4)])}</div>
  <div class="panel"><span class="label">Employees: how would you feel working with an AI business assistant?</span><p class="q">n = 86</p>
  {stack([("I’d embrace it",22,"c1"),("I’d give it a fair try",41,"c2"),("Cautious: show me first",35,"c4"),("Reluctant",2,"c3")],"Embrace 22%, try 41%, cautious 35%, reluctant 2%")}</div>''',
  ('Lead with proof of accuracy and safe data handling, not discounts.', 'Show the work: real examples, output people can check, and a human review before anything goes out.', [('54%', 'say the output isn’t good enough'), ('3%', 'say price is the problem')]))

finding("04", "Owners and their teams aren’t feeling the same pain.",
  "On every area both groups rated, employees were more frustrated.",
  ["The widest gaps are workload and pace (4.9 out of 7 for employees, 3.0 for owners) and coordination: deadlines, alignment and follow-ups (4.7 for employees, against 2.8 for owners on managing the team).",
   "What keeps owners up at night is something else: a steady stream of new clients (4.9 out of 7, with 43% rating it 6 or 7) and making informed strategic decisions (4.2)."],
  f'''<div class="panel"><span class="label">How frustrating is each area right now?</span><p class="q">Average rating · 1 = not at all · 7 = extremely · owners & partners n = 67 · employees n = 86</p>
  <div class="legend"><span><i class="o"></i>Owners & partners</span><span><i class="e"></i>Employees</span><span><i class="p"></i>Widest gap</span></div>
  {dumbbell()}
  <div class="owner-only"><span class="label">Owners only</span>
  {bars([("New clients & a steady stream of work",70,None),("Making informed strategic decisions",60,None),("Charging & collecting payment",49,None)], top=0).replace('%</span>','</span>').replace('<span class="v">70</span>','<span class="v">4.9</span>').replace('<span class="v">60</span>','<span class="v">4.2</span>').replace('<span class="v">49</span>','<span class="v">3.5</span>')}</div></div>''',
  ('Pitch growth and decisions to the owner, and pace and coordination to the team.', 'Inside one agency, the person who buys and the people who use feel different problems.', [('4.9', 'of 7: owners’ frustration with winning new clients'), ('4.9 vs 3.0', 'workload frustration, employees vs owners')]))

finding("05", "New business and big decisions still sit on the owner’s desk.",
  "Only a third of owners say they generally feel on top of things.",
  ["We asked owners who handles their most frustrating areas today. For winning new clients, 70% do it themselves, and about half of those who answered put 11 or more hours a week into it across the business. Strategic decisions almost never get delegated: 94% of owners make them themselves."],
  f'''<div class="stats">
    <div><b>70%</b><span>of owners handle new business themselves · n = 47</span></div>
    <div><b>48%</b><span>put 11+ hours a week into new business across the agency · n = 46</span></div>
    <div><b>94%</b><span>make strategic decisions themselves · n = 36</span></div>
  </div>
  <div class="panel"><span class="label">Owners: which of these do you relate to?</span><p class="q">Pick up to 3 · n = 66</p>
  {bars([("I generally feel I’m on top of things",32,21),("I really enjoy the managerial side of my work",30,20),("I’m wasting time chasing people: employees, vendors, clients",26,17),("I’m busy putting out fires",20,13),("I spend more time managing than doing the work I love",18,12),("Things fall through the cracks more than I’d like",17,11)])}</div>''',
  ('Give owners back hours on new business and a clearer view of the numbers.', 'The owner is the bottleneck for growth.', [('70%', 'of owners run new business themselves'), ('94%', 'make strategic decisions themselves')]))

finding("06", "For teams, the drag is waiting, rework and things slipping between people.",
  "Four in ten say things fall through the cracks between people.",
  ["Employees said the biggest thing slowing them down is waiting for answers or approvals (48%). Next came rework from unclear briefs or last-minute changes (38%), then juggling too many tools and too many meetings (35% each). A third say their plans rarely survive the day."],
  f'''<div class="panel"><span class="label">What slows you down most in a typical week?</span><p class="q">Employees · pick up to 3 · n = 86</p>
  {bars([("Waiting for answers or approvals",48,41),("Rework from unclear briefs or last-minute changes",38,33),("Juggling too many tools & systems",35,30),("Too many meetings & interruptions",35,30),("Unclear or shifting priorities",31,27),("Chasing people for inputs I need",29,25),("Admin: emails, scheduling, reporting",22,19)])}</div>
  <div class="panel"><span class="label">Employees: which of these do you relate to?</span><p class="q">Pick up to 3 · n = 86</p>
  {bars([("Things fall through the cracks between people",40,34),("I’m mostly reacting: my plans rarely survive the day",33,28),("I’m always chasing people for answers or approvals",30,26),("I genuinely enjoy my day-to-day",22,19)])}</div>''',
  ('Fix briefs, approvals and status before adding another tool.', 'Most of the friction sits in the handoffs between people.', [('48%', 'are slowed by waiting for approvals'), ('38%', 'by rework from unclear briefs')]))

page('''
<span class="label">Takeaways</span>
<h2 class="corner">What this means for marketers.</h2>
<p class="voice-m">Five moves the answers point to.</p>
<div class="takes">
  <div><span class="no">1</span><h3>Move AI from the content desk to the operations desk.</h3><p>Nearly everyone already uses AI for copy and research. The bigger untapped win is reporting, status tracking and decision data, and that is where owners say they want help.</p></div>
  <div><span class="no">2</span><h3>Earn trust with accuracy and safe data handling.</h3><p>Quality and confidentiality are what hold people back, not price. Run pilots where every output gets a human review, and be open about where client data goes.</p></div>
  <div><span class="no">3</span><h3>Fix the handoffs before adding tools.</h3><p>Approvals, unclear briefs and status that slips between people cost teams the most. One clear brief template and one place to see status can beat another app.</p></div>
  <div><span class="no">4</span><h3>Free the owner for growth.</h3><p>New business is the top frustration for owners, and most still run it themselves. Every hour moved off oversight and admin is an hour back for pipeline.</p></div>
  <div><span class="no">5</span><h3>Ask your team, not just yourself.</h3><p>Owners rate team coordination and workload far lower than their teams do. A short internal pulse check can show friction you can’t see from the top.</p></div>
</div>
''')

page(f'''
<span class="label">About this report</span>
<h2 class="corner">Thank you.</h2>
<p class="voice-m">Your answers shaped every page of this report.</p>
<div class="body cols">
<p>Practice Pulse ’26 was an online survey of people working at marketing and advertising agencies with two or more people, run from late September to November 2026. 155 people completed the agency track: 67 owners and managing partners, and 88 employees. People working in-house or solo were thanked and screened out, so they aren’t counted here.</p>
<p>Owners and employees saw slightly different questions, so each chart gives the number of people who answered it (n). Multi-select questions add up to more than 100%. Percentages are rounded. This is a self-selected sample, so read the numbers as a direction of travel, not a census of the industry.</p>
<p>Responses are reported only in aggregate. No individual answers or contact details are shared.</p>
</div>
<div class="back">
  <div class="cover-line"><span class="ln"></span><span class="pt"></span></div>
  <p class="masthead">Practice Pulse ’26</p>
  <p class="body-s">The state of agency operations · December 2026</p>
</div>
''', "last")

CSS = (ROOT / "report.css").read_text()
html_pages = []
total = len(PAGES)
for i, (body, cls, folio) in enumerate(PAGES, 1):
    foot = f'<footer class="folio"><span>Practice Pulse ’26 · The state of agency operations</span><span>{i:02d} / {total:02d}</span></footer>' if folio else ""
    html_pages.append(f'<section class="page {cls}">{body}{foot}</section>')
doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Practice Pulse ’26</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Newsreader:ital,opsz,wght@1,6..72,400&display=swap">
<style>{CSS}</style></head><body>{"".join(html_pages)}</body></html>'''
(ROOT / "practice-pulse-26.html").write_text(doc)
print("pages", total)
