"""Builds playbook.md and playbook.html (one file) from the data pulled in rea/.
Run from the rea/ folder:  python3 build_playbook.py
"""
import base64, csv, html, io, json
from PIL import Image

PULLED = "2026-12-01"
COST = {"1 · Site": 0.0011, "2 · Stack & news": 0.12, "3 · Traffic history (US+FR)": 0.3336,
        "4 · Keywords (US+FR) + ChatGPT": 0.0755, "5 · Ads (Meta, Google, TikTok) + quiz page": 0.0210,
        "6 · Mentions (X, YouTube, Reddit)": 0.0036, "7 · Instagram (4 pages) + TikTok": 0.0605,
        "8 · Backlinks + anchors": 0.0495, "9 · Job openings": 0.04}

# ---------------------------------------------------------------- the ten plays
PLAYS = [
 dict(
  title="Make daytime coffee the front door",
  stage="Pre-launch (now)",
  evidence="SEEN: TimeLeft sells coffee as \"a lighter way to meet people than a full evening out\" and \"an easy way to see what Timeleft is like before you sit down to a whole dinner\"; 8,200+ coffee attendees in Nov 2026; New York runs a Wednesday 10:00 am slot (timeleft.com/coffee). INFERRED: the hour after school drop-off is the same low-risk slot for your homemakers.",
  links=["https://timeleft.com/coffee/"],
  effort="Week", first="2 weeks · sign-ups for the first session, show-up rate", cost="$0 (members pay for their own coffee)",
  prompt="""You are helping me launch The Village Table, a social coffee club for parents (mostly homemakers) at private and international schools. Design our first format, "Coffee after drop-off":
1. A 75-minute coffee at a café within a 10-minute walk of [SCHOOL NAME], Tuesday and Thursday 8:45–10:00 am, groups of 5–6 strangers from the same school.
2. Write the one-page event description (what happens, who comes, what it costs, how the group is chosen, safety: public café, no 1:1 messages before meeting).
3. Write a run-of-show for a volunteer host: welcome line, 3 conversation prompts for parents new to the school, how to close and invite people back.
4. Draft a 3-line message I can paste into the school's class WhatsApp groups.
5. List 5 cafés near [SCHOOL ADDRESS] to approach and a 4-sentence email asking each to hold a table on those mornings.
Keep the tone warm, plain and short. Mention that a share of every booking funds a local food-security project."""),
 dict(
  title="Use a 3-question quiz as your sign-up page",
  stage="Pre-launch (now)",
  evidence="SEEN: all 43 active Meta ads point to quiz.timeleft.com/01, whose first screen asks only for an age band; the homepage opens with a personality quiz (\"Your opinions are usually guided by Logic and facts / Emotions and feelings\"). INFERRED: a quiz asks for a feeling before an email, so more people start.",
  links=["https://quiz.timeleft.com/01","https://timeleft.com/"],
  effort="Day", first="1 week · quiz starts → waitlist sign-ups (%)", cost="$0 (Tally or Typeform free tier)",
  prompt="""Build a 3-question quiz that is also the waitlist for The Village Table (coffee mornings for parents at private and international schools).
Title: "What kind of school-gate friend are you?"
Q1: Which school is your child at? (dropdown + "other")
Q2: How long have you lived here? (under 6 months / 6–24 months / longer)
Q3: After drop-off you'd rather… (talk about anything but the kids / swap tips about the city / just sit with a coffee and listen)
Result screen: one of 3 warm friend types, one sentence each, then "Join the first coffee at your school" (name + email + WhatsApp).
Write all copy, the 3 results, and the confirmation email. Also write the line: "A share of every coffee goes to [LOCAL FOOD PROJECT]." Output in a format I can paste into Tally."""),
 dict(
  title="Claim the empty answer: \"how do I meet other parents at an international school?\"",
  stage="Pre-launch (now)",
  evidence="SEEN: asked \"How can I meet other parents and make friends at my kids' international school?\", ChatGPT named no app and cited only school websites (Nord Anglia, ISB, AS Dubai…). Asked the general questions, it named Timeleft every time. SEEN: TimeLeft's audience pages (/expats, /introverts, /women-only-dinners) and its blog post \"/blog/making-friends-abroad/\". INFERRED: one clear, useful page could become the cited answer for your niche.",
  links=["https://timeleft.com/expats/","https://timeleft.com/blog/making-friends-abroad/"],
  effort="Week", first="60–90 days · page cited when you re-ask ChatGPT; Google impressions", cost="$0–$20 (domain + simple site)",
  prompt="""Write a 1,200-word guide for The Village Table website titled "How to make friends with other parents at an international school (when everyone seems to know each other)".
Audience: a parent, often a homemaker, who moved for a partner's job and feels isolated.
Structure: the honest problem (3 short paragraphs) → 7 practical moves (drop-off timing, PTA roles, class reps, cultural days, inviting one parent for coffee, recurring small groups, helping newer families) → a short section "Why a regular small coffee works better than big events" → a soft mention of The Village Table coffee mornings and our food-security giving.
Add an FAQ with 5 questions people actually type (e.g. "Is it normal to feel lonely as an expat parent?"). Use short sentences, no hype, and include a summary box at the top that answers the question in 3 bullets so AI assistants can quote it."""),
 dict(
  title="Pilot through one school, as a 4-week co-branded series",
  stage="Pre-launch (next 30 days)",
  evidence="SEEN: TimeLeft grows through partners that bring an audience: Heineken REFRESH (Apr 2025), Airbnb co-branded dining in France (Apr 2026), Polarsteps 4-week weekly dinner series in Massachusetts and Interrail 4-week series in France (Aug 2026). INFERRED: your B2B2C version is the school or its parents' association as the partner.",
  links=["https://timeleft.com/work-with-us/"],
  effort="Quarter (pitch in a week)", first="4 weeks · parents booked from one school; % who come twice", cost="$0–$100 (printed cards, first coffees)",
  prompt="""Draft a one-page partnership proposal from The Village Table to [SCHOOL NAME]'s Parents' Association / Head of Community.
Offer: a free 4-week pilot, "Village Coffee", every Tuesday after drop-off, small curated groups of 5–6 parents, priority for families new this year.
Include: the problem (isolation of relocated parents, with 2 cited statistics), what the school gets (better family retention and wellbeing, zero staff time, a monthly anonymous report), what we need (one mention in the school newsletter, a sign-up link in the parents' app), safeguarding notes, and the food-security giving.
Then write: the newsletter blurb (80 words), a follow-up email if no reply after 7 days, and 5 questions the school is likely to ask with short answers."""),
 dict(
  title="Let every member bring one parent free, then make repeat invites easy",
  stage="First sessions",
  evidence="SEEN: a TimeLeft member can share a link so a friend who is new to Timeleft joins that event without a membership; after an event members choose connections, leave \"Impressions\" and invite up to 5 connections to their next booking (timeleft.com/faq, /how-it-works). A home-page review: \"asked a girl how she met my friend… at a Timeleft dinner\". INFERRED: in a school, the loop is denser because everyone already shares a place.",
  links=["https://timeleft.com/faq/","https://timeleft.com/how-it-works/"],
  effort="Day", first="2 weeks · % of coffees with a +1; +1s who book again", cost="$0",
  prompt="""Design the invite loop for The Village Table coffee mornings.
1. "Bring one parent free": rules, the 2-line invite text a member forwards on WhatsApp, and what the guest sees.
2. After each coffee: a 30-second follow-up form (Who would you like to see again? One word you'd use for each person you met) and how we use the answers to form the next group.
3. "Same table next week": the message we send to people who picked each other.
Keep it simple enough to run by hand with a Google Form and WhatsApp for the first 50 members."""),
 dict(
  title="Post first-person creator reels, not statistics",
  stage="Pre-launch → first 100 members",
  evidence="SEEN (Instagram @timeleft, 39 settled posts, 2026-10-11 → 2026-11-24): all 4 reels in the top quarter are phone-shot, face-to-camera creator posts co-authored with @timeleft and marked \"ad\" (\"As someone that hasn't had a social life in almost 3 years…\", \"Let's talk about last night.\"); 0 of the 5 bottom posts are. 4 of the 5 bottom posts lead with health or survey statistics (\"healthcare through the lifestages\", \"Timeleft 2026 Social Health Survey\"). House style: cream background, black serif headline with one word in italics, orange accent, hand-drawn illustration.",
  links=["https://www.instagram.com/timeleft/"],
  effort="Week", first="14 days · saves + shares per reel; DMs asking how to join", cost="$0 (ask 3 parents) to $300 (3 paid micro-creators)",
  prompt="""Write 5 Instagram Reel scripts (25–40 seconds each) for The Village Table, filmed selfie-style by a real parent, with on-screen subtitles.
Formula 1: "As a [mum/dad] who moved to [CITY] [X months] ago, I hadn't had a real conversation with another adult in [time]…" → the first coffee → one specific moment → "there's another one Thursday."
Formula 2: "Let's talk about this morning." (holding a coffee in the car after drop-off) → what surprised them → who they met.
Give each script a 4-word on-screen hook, a caption whose first line works before "more", and 3 hashtags. Then design one carousel in our style (cream background, black serif headline with one word in italics, one warm accent colour, simple hand-drawn illustration) titled "Things nobody tells you about being the new parent at school"."""),
 dict(
  title="Run a weekly \"question at the school gate\" short-video series",
  stage="First 100 members",
  evidence="SEEN (TikTok @timeleftapp, 52 settled posts, 2026-06-03 → 2026-11-18): 7 of the 13 top-quarter covers show a stranger being asked a question on a Paris street or at a café table (\"do you want to become my friend?\", sign: \"What's something a friend did that made you feel loved?\", \"What's one red flag in a friendship?\"), 1 of the 5 bottom ones does; 12 of 13 top covers carry large text, 2 of 5 bottom ones. Recurring series at one café table with one big orange script word (\"THE fresh OR STALE GAME\"). 2 of the top 3 are illustrated cards that ask to be sent: \"Questions that turn strangers into friends\", \"Send this to your friend\".",
  links=["https://www.tiktok.com/@timeleftapp"],
  effort="Week", first="14 days · plays per video, shares", cost="$0",
  prompt="""Plan a 6-episode TikTok/Reels series for The Village Table called "One question at the school gate".
Each episode: a parent at a café table after drop-off is asked one question on camera, with consent. Write 12 candidate questions (e.g. "What do you wish someone had told you in your first month at this school?", "Who was the first parent who made you feel at home?").
For each episode give: the cover text (max 6 words, one word in a script font), the 3-second hook, the shot list (2 people, 1 table, daylight, one prop: coffee), and the caption ending "Coffee is Tuesday – link in bio".
Add one illustrated, shareable card: "5 questions that turn school-gate strangers into friends – send this to a parent who's new." Never film children."""),
 dict(
  title="Give away a free tool that schools will forward",
  stage="Pre-launch → first 100 members",
  evidence="SEEN: TimeLeft runs ~65 free, no-login tools (/tools/question-generator/, /tools/social-battery/, /tools/your-show/…) and question blog posts; \"icebreaker questions\" (74,000 searches/mo, US) ranks #7 and \"21 questions game\" (6,600/mo) ranks #11 (DataForSEO, US, 2026-12-01). INFERRED: a printable or simple web tool is something a school can forward without promoting a company.",
  links=["https://timeleft.com/tools/","https://timeleft.com/blog/ice-breaker-questions/"],
  effort="Week", first="30 days · downloads; schools/PTAs that share it", cost="$0",
  prompt="""Create "The New Parent Conversation Deck": 40 conversation cards for parents meeting at a new school, in 4 suits (Getting started, Our families, This city, Going deeper).
Each card: one question, under 15 words, never about children's grades.
Then write: a one-page printable layout description, a 120-word intro a school can paste into its newsletter, and the landing-page copy (headline, 3 bullets, "Get the free deck" button, one line about The Village Table and our food-security giving).
Also give 10 search phrases parents might type to find this (e.g. "conversation starters for school parents")."""),
 dict(
  title="Recruit one parent ambassador per school",
  stage="First 3 schools",
  evidence="SEEN: TimeLeft's ambassador program pays 50% commission on sales through a personal referral link, with a tracking dashboard and monthly payouts (timeleft.com/affiliate). Its job ads include a \"City Launcher UK\" and city managers (predictleads, 2023–2024). INFERRED: for you the \"city launcher\" is a class rep, and a cause can matter more than cash.",
  links=["https://timeleft.com/affiliate/"],
  effort="Week", first="30 days · members per ambassador", cost="Revenue share or donation-matched (your choice)",
  prompt="""Design The Village Table "School Host" program.
One parent per school hosts the first coffees and invites others.
Write: the role (2 hours/week), what they get (free membership + choose: a revenue share or that share added to our food-security donation in their name), a one-page host guide, the recruiting message I send to class reps and PTA members, and a simple tracker (columns) I can keep in a Google Sheet.
Include what a host should never do (pressure, sharing contacts without consent)."""),
 dict(
  title="Get the founder story onto parenting and expat podcasts",
  stage="Pre-launch → seed",
  evidence="SEEN: founder Maxime Barbier on \"LITTLE BIG THINGS – Ending Loneliness!\" (110,354 views) and My First Million \"The 2-Week Social App Doing $1M/Month\" (58,325 views); TODAY \"Why dinner parties with strangers are growing in popularity\" (51,747 views); creator \"honest review\" videos 11k–33k views each (YouTube, pulled 2026-12-01; upload dates approximate). INFERRED: the loneliness story travels further than the product.",
  links=["https://www.youtube.com/watch?v=oG4v2Iy2aOU"],
  effort="Week", first="60 days · bookings, waitlist sign-ups per episode", cost="$0",
  prompt="""Help me pitch myself, founder of The Village Table, to podcasts.
1. Write my 60-word bio and 3 talk angles: (a) the hidden loneliness of relocated parents at international schools, (b) why small repeated coffees beat big school events, (c) building a company that funds local food security from day one.
2. Find 15 podcasts or newsletters for expat parents, international-school families and stay-at-home parents (name, host, why it fits, how to contact via their public site).
3. Write a 120-word pitch email for each angle and one follow-up.
Do not invent statistics; mark any number I need to verify."""),
]

SKIP = [
 ("Thousands of city and event pages for Google", "SEEN: this built TimeLeft's US search traffic to ~20,700/mo (Jun 2025) and 22,081 ranking keywords (Dec 2025), then lost 76% of traffic and 97% of keywords by Nov 2026, around a site rebuild (Astro, first seen 2026-02-24) and while 648 spam-link domains pointed at the site. You have no cities or events yet; one good guide (play 3) does more now."),
 ("Paid ads at scale", "SEEN: 43 active Meta ads, 900 Google ad creatives, TikTok ads, connected-TV pixel (MNTN) from Sep 2026 — all after the Feb 2025 inflection and a growth-team hiring push. Paid acquisition needs a proven product and budget; a school partnership reaches the same parents for free."),
 ("Social-health statistics posts", "SEEN: 4 of the 5 lowest-engagement Instagram posts lead with health or survey statistics. Use a number inside a personal story instead."),
]

# ---------------------------------------------------------------- data helpers
def rows(p): return list(csv.DictReader(open(p)))
traffic = rows("traffic-history.csv")
moves = rows("moves-vs-growth.csv")
ig = rows("instagram/posts.csv"); tt = rows("tiktok/posts.csv")

def img_b64(path, w=1000):
    im = Image.open(path).convert("RGB"); im.thumbnail((w, 10000))
    b = io.BytesIO(); im.save(b, "JPEG", quality=70); return base64.b64encode(b.getvalue()).decode()

# ---------------------------------------------------------------- markdown
md = []
A = md.append
A("# How TimeLeft grew — and what The Village Table can copy")
A(f"*REA growth teardown of timeleft.com · data pulled {PULLED} · US + France · total data cost ${sum(COST.values()):.2f} · no affiliation with Timeleft SAS*\n")
A("Every finding is **SEEN** (a data pull or image shows it) or **INFERRED** (my reasoning from what was seen). Raw files: `rea/raw/`, CSVs in `rea/`.\n")
A("## The short version\n")
A("- **When it grew:** Google traffic took off in **February 2025** in both countries (US: 3-month average 6,347 → 15,214 visits/mo). US peak ~20,768/mo (Jun 2025); France peak ~10,490 (Dec 2025). Both fell sharply in 2026 (US −76%, France −92% from peak). These are website estimates; the app is the real product, so they understate total growth.")
A("- **What drove it (SEEN):** a short own video (\"Meet 5 new people every Wednesday in your city!\", 3.9M views), press and podcasts about loneliness, thousands of city/event pages and free tools for Google, brand partnerships (Heineken, Airbnb, Interrail, Polarsteps), a built-in bring-a-friend loop, a 50% affiliate program, and from mid-2026 heavy paid ads into a quiz.")
A("- **Biggest opening for you (SEEN):** ChatGPT names **no** app when asked how to meet other parents at an international school. TimeLeft owns \"dinner with strangers\"; nobody owns \"school-gate belonging\".")
A("- **Your first play this week:** Play 2, the 3-question quiz waitlist, then Play 1 at one school.\n")

A("## Ten plays for The Village Table\n")
A("Ordered by strength of evidence × fit for a pre-revenue, ideation-stage company.\n")
for i, p in enumerate(PLAYS, 1):
    A(f"### {i}. {p['title']}")
    A(f"**Stage:** {p['stage']} · **Effort:** {p['effort']} · **First result:** {p['first']} · **Cost to try:** {p['cost']}\n")
    A(f"**Evidence:** {p['evidence']} " + " ".join(f"<{u}>" for u in p["links"]) + "\n")
    A("**The prompt** (paste into your AI assistant):\n")
    A("```text\n" + p["prompt"] + "\n```\n")

A("## Things to skip\n")
for t, why in SKIP: A(f"- **{t}.** {why}")
A("")

A("## Timeline: moves against growth (step 10)\n")
A("Lift = average monthly traffic growth in the month of the move and 2 after, minus the 2 months before (percentage points). Moves in the same month are one cluster. Fewer than 5 dated moves per channel, so **no correlation is claimed**; the lift is SEEN, that the move caused it is INFERRED.\n")
A("| Month | Channel | Move | Reach | US lift | FR lift |\n|---|---|---|---|---|---|")
for m in moves: A(f"| {m['month']} | {m['channel']} | {m['move']} | {m['reach']} | {m['us_traffic_lift_pts']} | {m['fr_traffic_lift_pts']} |")
A("\nLargest lifts: **Feb 2024** (APAC launch; US +86 pts), **Dec 2024 cluster** (own 3.9M-view video, TODAY segment, first wave of linking sites; US +25, FR +12), **Sep 2026** (new ad pixels incl. connected TV; US +19 while France kept falling).\n")

A("## The path a member takes (step 11)\n")
A("| Stage | What TimeLeft does | Evidence |\n|---|---|---|")
A("| Get noticed | Own short videos, creator reels, street-question TikToks, podcasts and press on loneliness, Google (blog + free tools + city pages), ChatGPT answers, brand partnerships, paid Meta/Google/TikTok/CTV ads | SEEN (steps 2, 4–7) |")
A("| Sign up | Web quiz first (age band, then personality), then app or app.timeleft.com; no card to browse | SEEN (home, quiz.timeleft.com/01, FAQ) |")
A("| First win | Pick format, date, neighbourhood, language, budget; group and venue revealed shortly before; coffee is the low-risk first try | SEEN (/how-it-works, /coffee) |")
A("| Pay | Membership priced by country (longer = cheaper per month) or a single ticket on the web; food paid at venue | SEEN (FAQ) |")
A("| Share | Bring a friend free (first time), invite up to 5 connections, Impressions, group chat stays open, 50% affiliate link | SEEN (FAQ, /affiliate) |")
A("")

A("## By channel\n")
A("**Instagram @timeleft** (1.4M followers per Meta; 39 settled posts, 2026-10-11 → 2026-11-24). *Pattern (SEEN, counted):* all 4 top-quarter reels are face-to-camera creator posts co-authored with @timeleft and labelled \"ad\"; 0 of 5 bottom posts. 4 of 5 bottom posts lead with health/survey statistics. *House style (SEEN):* cream background, black serif headline with italic emphasis, orange accent (~#F07A1E), hand-drawn illustration; a green (~#0F7A4D) \"Social Health Survey\" series. *Formulas:* \"As someone that hasn't had a social life in almost [time]…\"; \"I'm [age]. If I were [younger age] again, here's what I would tell myself\"; strike-through confession card (\"I'm ~~finding it hard to meet people~~ fine\").\n")
A("**TikTok @timeleftapp** (51,200 followers; 52 settled posts, 2026-06-03 → 2026-11-18). *Pattern (SEEN, counted):* 7 of 13 top covers are strangers asked a question on a Paris street or at a café table vs 1 of 5 bottom; 12 of 13 top covers carry large text vs 2 of 5. Quiet monologues sit at the bottom. *House style:* Paris street daylight, one café table in a square, white sans + orange script word. *Formulas:* \"Do you want to become my friend?\"; \"The [fresh] or [stale] game\"; \"What's one [red flag] in a friendship?\"; illustrated \"Questions that turn strangers into friends — send this to your friend\". Note: older posts have had longer to collect plays.\n")
A("**YouTube** (no channel linked from site). Own 20-second ad-style video \"Meet 5 new people every Wednesday in your city!\" 3,946,308 views; women-only dinner video 1,349,668; creator honest reviews 11k–33k each. Dates are YouTube's \"N years ago\", so approximate.\n")
A("**X / Reddit.** No official account linked. X: investor/commentary threads mention Timeleft in the \"IRL connection economy\" (top post 3,015 likes, Apr 2026). Reddit: friendship threads in city subs (r/washingtondc, r/AskChicago, r/FriendsOver50) and one complaint about a Boston singles dinner being waitlisted (357 upvotes, Oct 2026).\n")
A("**Ads.** Meta: 43 active, oldest still running since 2026-06-23 (160+ days = a winner), 21 of 30 sampled are dynamic creative, all to quiz.timeleft.com/01, CTA \"Subscribe\", hook \"Strangers → special connections? Book one dinner, and see what happens… 👀\". Google: 900 creatives, longest shown 182 days. TikTok: 12 new ads (Nov 2026): \"Skip the swiping…\", \"Loved by 4M+ users\", \"Recently single?…\". LinkedIn: not checked (budget).\n")
A("**Search and AI answers.** US: 996 ranking keywords (2026-12-01), 43% of traffic from brand terms; non-brand winners are blog posts (\"icebreaker questions\", \"questions to get to know someone\", \"supper club\", \"bumble bff\"). France: only 59 keywords, 92% brand. ChatGPT names Timeleft for adult-friendship and dinner-with-strangers questions, and **no app** for international-school parents.\n")
A("**Product loop.** No \"made with / powered by\" badge loop (SEEN: no such anchor). Links: 2,017 referring domains; 648 of the top anchors' domains are link-seller spam from mid-2025 onward (dropped). Loop is people, not pages: bring-a-friend, connections, affiliates.\n")
A("**What's next for TimeLeft (step 9, jobs seen in the last 30 days):** backend engineering (US), data science, CX operations (Spain), venue coordinator (Japan), support (India). Earlier in 2026: Paid Social, User Acquisition, Growth PM, Lifecycle, Influencer Manager, Content Studio (Austin). INFERRED: scaling paid + lifecycle + Asia supply.\n")

A("## 14-day plan\n")
A("| Day | School partnership | Instagram / Reels | Web + AI answer |\n|---|---|---|---|")
plan = [
 ("1","List 10 target schools; pick 1 where you know a parent","Set up account in house style (cream, serif, one accent)","Buy domain; publish quiz waitlist (Play 2)"),
 ("2","Send proposal (Play 4) to that school's PTA","Film reel 1, formula 1 (Play 6)","Draft the international-school guide (Play 3)"),
 ("3","Approach 3 cafés near the school","Post reel 1","Publish the guide"),
 ("4","Recruit 1 School Host (Play 9)","Post carousel \"Things nobody tells you…\"","Ask ChatGPT the parent question; save the answer as baseline"),
 ("5","Share WhatsApp blurb via the host","Film 2 \"question at the gate\" episodes (Play 7)","Make the conversation deck (Play 8)"),
 ("6","—","Post episode 1","Add deck download to site"),
 ("7","Review sign-ups; confirm café","Post reel 2","Send deck to the PTA as a free gift"),
 ("8","First coffee (Play 1)","Film reel from a real attendee (with consent)","—"),
 ("9","Send follow-up form + \"same table next week\" (Play 5)","Post episode 2","—"),
 ("10","Turn on bring-one-parent-free","Post attendee reel","Pitch 5 podcasts (Play 10)"),
 ("11","Second coffee","Post deck card \"send this to a new parent\"","—"),
 ("12","Ask the PTA for a newsletter mention","Post episode 3","Pitch 5 more podcasts"),
 ("13","Third coffee","Reply to every DM/comment","Re-ask ChatGPT; note changes"),
 ("14","**Check: parents booked, % who came twice**","**Check: saves + shares per post**","**Check: quiz starts → waitlist %**"),
]
for r in plan: A("| " + " | ".join(r) + " |")
A("")
A("## Method notes\n")
A(f"- Data pulled {PULLED} through treg (team thevillagetable). Bill: balance before $1.00 → after $0.2953; **$0.7047 spent**.")
for k, v in COST.items(): A(f"  - {k}: ${v:.4f}")
A("- Endpoints: treg.web.map/search/extract; PredictLeads (technology, news, financing, jobs); DataForSEO (historical rank overview US 2840/en + FR 2250/fr from 2023-09; ranked keywords top 300 per country; backlinks summary; anchors); cloro ChatGPT (3 US prompts); ScrapeCreators (Meta Ad Library, Reddit; Instagram refused: \"age restricted\" → routed via justoneapi); SerpApi Google Ads Transparency; anyapi (TikTok ads, X search, YouTube search); crawl4ai (TikTok videos).")
A("- Skipped for budget: PredictLeads connections, LinkedIn ads, Akta traffic-by-channel (needs own key), founder X (no handle found), more than 300 keywords per country.")
A("- Not linked from the site: YouTube, LinkedIn, X accounts — not analysed as own channels. No financing events in PredictLeads (funding not seen).")
A("- The 2024-12 \"Best Hidden Gem… time management\" award and pre-2023 backlinks likely belong to an earlier product on the same domain (INFERRED).")
A("- Traffic and keywords are third-party estimates of Google web traffic, not app installs. YouTube dates are approximate. All interpretations marked INFERRED. No affiliation with Timeleft SAS.")
A("\n**First play to run this week:** Play 2 — publish the 3-question quiz waitlist, then take it to one school with Play 1.")
open("playbook.md", "w").write("\n".join(md))

# ---------------------------------------------------------------- html
E = html.escape
def chart():
    W, H, P = 900, 300, 44
    us = [(r["month"], int(r["organic_traffic_est"])) for r in traffic if r["country"] == "us"]
    fr = {r["month"]: int(r["organic_traffic_est"]) for r in traffic if r["country"] == "fr"}
    months = [m for m, _ in us]; mx = max(v for _, v in us) * 1.08
    x = lambda i: P + i * (W - 2 * P) / (len(months) - 1); y = lambda v: H - P - v / mx * (H - 2 * P)
    pts = lambda vals: " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(vals))
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Monthly Google traffic estimate, US and France, with moves pinned">']
    for t in range(0, int(mx), 5000):
        s.append(f'<line x1="{P}" x2="{W-P}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/><text x="{P-6}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{t//1000}k</text>')
    for i, m in enumerate(months):
        if m.endswith("-01"): s.append(f'<text x="{x(i):.1f}" y="{H-P+18}" class="ax" text-anchor="middle">{m[:4]}</text>')
    seen = set()
    for mv in moves:
        if mv["month"] in months and mv["month"] not in seen:
            seen.add(mv["month"]); i = months.index(mv["month"])
            tip = "; ".join(f'{m["move"]} (US lift {m["us_traffic_lift_pts"]})' for m in moves if m["month"] == mv["month"])
            s.append(f'<g class="pin"><line x1="{x(i):.1f}" x2="{x(i):.1f}" y1="{P-6}" y2="{H-P}"/><circle cx="{x(i):.1f}" cy="{P-6}" r="4"/><title>{E(mv["month"]+": "+tip)}</title></g>')
    s.append(f'<polyline class="us" points="{pts([v for _, v in us])}"/>')
    s.append(f'<polyline class="fr" points="{pts([fr.get(m, 0) for m in months])}"/>')
    i = months.index("2025-02"); s.append(f'<text x="{x(i)+6:.1f}" y="{y(12527)-8:.1f}" class="lab">Inflection: Feb 2025</text>')
    s.append("</svg>")
    return "".join(s)

def sheet(ch, label, data, n):
    return (f'<figure><figcaption>{E(label)}</figcaption><div class="pair">'
            f'<div><b>Top quarter</b><img alt="{ch} top posts" src="data:image/jpeg;base64,{img_b64(f"{ch}/sheet-top.jpg")}"></div>'
            f'<div><b>Bottom 5</b><img alt="{ch} bottom posts" src="data:image/jpeg;base64,{img_b64(f"{ch}/sheet-bottom.jpg", 800)}"></div></div>'
            f'<p class="small">{n} settled posts · links: ' + ", ".join(f'<a href="{E(r["url"])}">#{r["rank"]}</a>' for r in data if r["tier"] in ("top",)) + "</p></figure>")

def md_inline(t):
    import re
    t = E(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t); t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)
    t = re.sub(r"~~(.+?)~~", r"<s>\1</s>", t)
    t = re.sub(r"&lt;(https?://[^&]+)&gt;", r'<a href="\1">\1</a>', t)
    return t

play_html = []
for i, p in enumerate(PLAYS, 1):
    play_html.append(f'''<article class="play"><h3><span class="n">{i}</span>{E(p["title"])}</h3>
<dl><div><dt>Stage</dt><dd>{E(p["stage"])}</dd></div><div><dt>Effort</dt><dd>{E(p["effort"])}</dd></div><div><dt>First result</dt><dd>{E(p["first"])}</dd></div><div><dt>Cost to try</dt><dd>{E(p["cost"])}</dd></div></dl>
<p class="ev"><b>Evidence.</b> {E(p["evidence"])} {" ".join(f'<a href="{E(u)}">source</a>' for u in p["links"])}</p>
<details><summary>The prompt</summary><pre id="p{i}">{E(p["prompt"])}</pre></details>
<button class="copy" data-t="p{i}">Copy the prompt</button></article>''')

body_sections = []
cur = None
for line in md:
    pass  # sections below are rendered directly for better structure

moves_rows = "".join(f'<tr><td>{E(m["month"])}</td><td>{E(m["channel"])}</td><td>{E(m["move"])}</td><td>{E(m["reach"])}</td><td class="num">{E(m["us_traffic_lift_pts"])}</td><td class="num">{E(m["fr_traffic_lift_pts"])}</td></tr>' for m in moves)
plan_rows = "".join("<tr>" + "".join(f"<td>{md_inline(c)}</td>" for c in r) + "</tr>" for r in plan)
skip_html = "".join(f"<li><b>{E(t)}.</b> {E(w)}</li>" for t, w in SKIP)
def section(title):
    start = md.index(title); out = []
    for l in md[start + 1:]:
        if l.startswith("## "): break
        if l.strip(): out.append(f"<p>{md_inline(l)}</p>")
    return "".join(out)
path_rows = "".join("<tr>" + "".join(f"<td>{md_inline(c.strip())}</td>" for c in l.strip("|").split("|")) + "</tr>" for l in md[md.index("## The path a member takes (step 11)\n")+3:] if l.startswith("| ") and not l.startswith("| Stage") and "Day" not in l[:6] and "Month" not in l[:8] and l.count("|") == 4)
bill = "".join(f"<tr><td>{E(k)}</td><td class='num'>${v:.4f}</td></tr>" for k, v in COST.items())

page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TimeLeft Growth Playbook</title>
<style>
:root{{--bg:#faf7f2;--fg:#1d1b18;--mut:#6b655c;--card:#fff;--line:#e6dfd3;--acc:#c85a12;--acc2:#2f6f8f;--code:#f3eee6}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#17150f;--fg:#efe9df;--mut:#a59d90;--card:#211e17;--line:#3a352b;--acc:#f08a3c;--acc2:#7cb8d6;--code:#2a261e}}}}
:root[data-theme="dark"]{{--bg:#17150f;--fg:#efe9df;--mut:#a59d90;--card:#211e17;--line:#3a352b;--acc:#f08a3c;--acc2:#7cb8d6;--code:#2a261e}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 Georgia,"Iowan Old Style",serif}}
main{{max-width:980px;margin:0 auto;padding:24px 16px 80px}}h1{{font-size:2rem;line-height:1.15;margin:.2em 0}}h2{{margin-top:2.2em;border-top:1px solid var(--line);padding-top:1em}}
.sub,.small{{color:var(--mut);font-size:.9rem}}a{{color:var(--acc2)}}.tl{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}
.tl div{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px;font-size:.95rem}}
.play{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;margin:14px 0}}.play h3{{margin:0 0 8px;display:flex;gap:10px;align-items:baseline}}
.n{{background:var(--acc);color:#fff;border-radius:999px;min-width:28px;height:28px;display:inline-grid;place-items:center;font:600 .9rem system-ui}}
dl{{display:flex;flex-wrap:wrap;gap:6px 18px;margin:0 0 8px;font:.85rem system-ui}}dl div{{display:flex;gap:4px}}dt{{color:var(--mut)}}dd{{margin:0}}
.ev{{font-size:.95rem}}pre{{white-space:pre-wrap;background:var(--code);padding:12px;border-radius:8px;font:.85rem/1.5 ui-monospace,Menlo,monospace}}
summary{{cursor:pointer;font:600 .9rem system-ui;color:var(--acc)}}button.copy{{font:600 .85rem system-ui;background:var(--acc);color:#fff;border:0;border-radius:8px;padding:8px 12px;cursor:pointer;margin-top:6px}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font:.85rem/1.4 system-ui}}th,td{{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}}.num{{text-align:right;font-variant-numeric:tabular-nums}}
svg{{width:100%;height:auto;background:var(--card);border:1px solid var(--line);border-radius:10px}}.grid{{stroke:var(--line)}}.ax{{fill:var(--mut);font:11px system-ui}}.lab{{fill:var(--fg);font:600 12px system-ui}}
.us{{fill:none;stroke:var(--acc);stroke-width:2.5}}.fr{{fill:none;stroke:var(--acc2);stroke-width:2.5}}.pin line{{stroke:var(--mut);stroke-dasharray:2 3}}.pin circle{{fill:var(--mut)}}
.legend span{{display:inline-block;width:14px;height:3px;margin:0 6px 3px 12px;vertical-align:middle}}
figure{{margin:16px 0}}figcaption{{font:600 .95rem system-ui;margin-bottom:6px}}.pair{{display:grid;grid-template-columns:2fr 1fr;gap:10px}}.pair img{{width:100%;border-radius:8px;border:1px solid var(--line)}}
@media (max-width:640px){{.pair{{grid-template-columns:1fr}}h1{{font-size:1.6rem}}}}
.toggle{{float:right;font:.8rem system-ui;background:none;border:1px solid var(--line);color:var(--fg);border-radius:8px;padding:4px 8px;cursor:pointer}}
</style></head><body><main>
<button class="toggle" onclick="var r=document.documentElement;r.dataset.theme=(r.dataset.theme==='dark'||(!r.dataset.theme&&matchMedia('(prefers-color-scheme: dark)').matches))?'light':'dark'">Light / dark</button>
<p class="sub">REA growth teardown · timeleft.com · US + France · data pulled {PULLED} · ${sum(COST.values()):.2f} of data · no affiliation with Timeleft SAS</p>
<h1>How TimeLeft grew, and what The Village Table can copy</h1>
<p>Every finding is <b>SEEN</b> (a data pull or image shows it) or <b>INFERRED</b> (reasoned from what was seen).</p>
<div class="tl">
<div><b>When</b><br>Google traffic took off in <b>Feb 2025</b> in both countries; US peaked ~20.8k/mo (Jun 2025), then fell 76% in 2026.</div>
<div><b>How</b><br>A 3.9M-view own video, loneliness press and podcasts, programmatic pages and free tools, brand partners, bring-a-friend, affiliates, then paid ads into a quiz.</div>
<div><b>Your opening</b><br>ChatGPT names <b>no app</b> for meeting other parents at an international school.</div>
<div><b>This week</b><br>Play 2 (quiz waitlist), then Play 1 at one school.</div></div>
<h2>Traffic curve with every move pinned</h2>
<p class="legend small"><span style="background:var(--acc)"></span>US<span style="background:var(--acc2)"></span>France · dashed pins = dated moves (hover for the move and its lift)</p>
{chart()}
<h2>Ten plays for The Village Table</h2><p class="small">Ordered by strength of evidence × fit for a pre-revenue, ideation-stage company.</p>
{"".join(play_html)}
<h2>Things to skip</h2><ul>{skip_html}</ul>
<h2>How TimeLeft's content is made</h2>
{sheet("instagram","Instagram @timeleft — top quarter vs bottom 5", ig, len(ig))}
{sheet("tiktok","TikTok @timeleftapp — top quarter vs bottom 5", tt, len(tt))}
<h2>By channel</h2>{section("## By channel\n")}
<h2>Timeline: moves against growth</h2><p class="small">Lift = growth in the month of the move and 2 after, minus the 2 months before (percentage points). Under 5 moves per channel, so no correlation is claimed.</p>
<div class="tw"><table><tr><th>Month</th><th>Channel</th><th>Move</th><th>Reach</th><th>US lift</th><th>FR lift</th></tr>{moves_rows}</table></div>
<h2>The path a member takes</h2><div class="tw"><table><tr><th>Stage</th><th>What TimeLeft does</th><th>Evidence</th></tr>{path_rows}</table></div>
<h2>14-day plan</h2><div class="tw"><table><tr><th>Day</th><th>School partnership</th><th>Instagram / Reels</th><th>Web + AI answer</th></tr>{plan_rows}</table></div>
<h2>Method notes</h2>{section("## Method notes\n")}
<div class="tw"><table><tr><th>Step</th><th>Cost</th></tr>{bill}<tr><td><b>Total</b></td><td class="num"><b>${sum(COST.values()):.4f}</b></td></tr></table></div>
</main><script>
document.querySelectorAll('button.copy').forEach(b=>b.onclick=()=>{{const t=document.getElementById(b.dataset.t).textContent;
(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{{b.textContent='Copied';setTimeout(()=>b.textContent='Copy the prompt',1500)}}).catch(()=>{{const r=document.createRange();r.selectNode(document.getElementById(b.dataset.t));getSelection().removeAllRanges();getSelection().addRange(r);b.textContent='Selected – press Ctrl/Cmd+C'}})}});
</script></body></html>'''
open("playbook.html", "w").write(page)
print("ok", len(page) // 1024, "KB")
