"""Writes index.html and training-platform.html. Run: python3 build.py

Set CONTACT_EMAIL to show an email address. Without it, the address already on the page is kept.
"""
import os,re
from pathlib import Path
old=Path("index.html").read_text() if Path("index.html").exists() else ""
found=re.search(r'href="mailto:([^"]+)"',old)
EMAIL=os.environ.get("CONTACT_EMAIL") or (found.group(1) if found else "")
LINKEDIN="https://www.linkedin.com/in/mekkial-bilal"
top_email=f'<a href="mailto:{EMAIL}">Email</a>' if EMAIL else ""
if EMAIL:
    contact=f'<a class="cta" href="mailto:{EMAIL}">Email me</a><a href="{LINKEDIN}">LinkedIn</a>'
    addr=f'<p class="addr">{EMAIL}</p>'
else:
    contact=f'<a class="cta" href="{LINKEDIN}">Message me on LinkedIn</a>'
    addr=""
P=[
("tacit","Tacit","1:21","https://github.com/mekkial/tacit","Turns meeting recordings into summaries, tasks and answers. Every answer links to the moment in the audio it came from.","Next.js, pgvector, Gemini","",("#fbf8f1","#1b1613","#6b5e51","#b04817","#e6dcc9"),"Tacit answering a question across several meetings"),
("gigbid","GigBid","1:27","https://github.com/mekkial/Gigbid","AI agents find freelance jobs, skip the scams and draft proposals backed by evidence. Nothing is sent until you approve it.","LangGraph, FastAPI, React","",("#f7f7fb","#0a0a0b","#5a5d6d","#2f4dff","#dfe1ec"),"GigBid's inbox of jobs scored for fit, risk and price"),
("training-platform","Training Platform","1:48","","One training system for many companies, each with its own separate data. Staff watch lessons in order, pass quizzes and earn certificates.","NestJS, Next.js, PostgreSQL","Client project, so the code is private. I was the main developer in a team of three.",("#fdf6ef","#17151f","#665f70","#6d4bd8","#e6dce6"),"The training platform playing a food safety lesson, with later lessons locked"),
("job-tracker","Job Tracker Agent","1:27","https://github.com/mekkial/job-tracker-agent","Manages job applications in plain language. It asks when a request is unclear, and refuses risky ones such as bulk deletes.","FastAPI, LangChain, Gemini","",("#f1f5f3","#183b30","#4a6459","#20634a","#d3e0d9"),"Job Tracker Agent asking which of three Google applications to update"),
("maqbool","Maqbool","1:28","https://github.com/ahmedsiddiqui90/maqbool","A sales assistant for car and property dealers. It finds a match, works out the payments, and books a visit only after the buyer says yes.","LangGraph, PostgreSQL, React","Team project. I built the agent core and the deployment.",("#fbf8f1","#14281f","#5a5f56","#17543f","#e4dfd2"),"Maqbool showing cars on the lot beside a chat"),
("verplan","VerPlan","1:22","","Plans stock and ad spending for a small shop, then tests the plan day by day before it answers. Wrong plans presented as correct fell from 37% to 3%, partly because it answers fewer questions.","Python, Gemini, HiGHS","Team project with Mohammad Hadeed and Ahmed Siddiqui. The code is private.",("#f5f7fb","#0f172a","#5b6678","#2257d6","#dde3ee"),"VerPlan's chart of cash for each day of the plan"),
("qanoon","QanoonArena","1:26","https://github.com/mekkial/QanoonArena-G20","A Pakistani law chatbot that remembers the facts you gave it earlier. That memory raised its practice score from 55.8 to 89.8 out of 100.","LangGraph, NetworkX, Qwen3","Team project, built for research. It does not give legal advice.",("#f6f4ee","#16291f","#58665d","#2a7049","#dbdfd3"),"Chart of QanoonArena practice scores with and without memory"),
("chromasign","ChromaSign","1:20","","Reads ten American Sign Language letters from a photo and shows every step it took. All three methods scored 99% on test photos, which look a lot like the training photos.","PyTorch, OpenCV, React","University team project with Ahmed Siddiqui. The code is private.",("#f3f1ea","#1a1914","#615d50","#1f6f96","#dcd8ca"),"ChromaSign reading the letter L from a photo of a hand"),
]
def sec(p):
    i,n,d,u,t,s,team,c,alt=p
    return f'''<section id="{i}" aria-labelledby="{i}-h" style="--bg:{c[0]};--ink:{c[1]};--mute:{c[2]};--accent:{c[3]};--line:{c[4]}">
<div class="wrap work">
<div class="player">
<video controls playsinline preload="none" poster="posters/{i}.webp" width="1920" height="1080" aria-label="{n} film. {alt}."><source src="films/{i}.mp4" type="video/mp4"></video>
<button class="play" type="button" hidden aria-label="Play the {n} film, {d}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.2v13.6a.8.8 0 0 0 1.2.7l11-6.8a.8.8 0 0 0 0-1.4l-11-6.8A.8.8 0 0 0 8 5.2z"/></svg><span>Play film</span><span class="t">{d}</span></button>
<p class="err" role="alert" hidden>This film didn't load. <a href="films/{i}.mp4">Open the video file</a> or reload the page.</p>
</div>
<div class="about">
<h2 id="{i}-h">{n}</h2>
<p>{t}</p>
{f'<p class="note">{team}</p>' if team else ''}
<p class="note">Built with {s}.</p>
{f'<a class="code" href="{u}">See the code<span class="vh"> for {n}</span></a>' if u else ''}{'<a class="code" href="training-platform.html">See how it was built</a>' if i=="training-platform" else ''}
</div>
</div>
</section>'''
desc="Short films of AI agents, chatbots and full-stack web apps built by Mekkial Bilal."
html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mekkial Bilal: AI agents and web apps</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://mekkial.github.io/">
<meta property="og:title" content="Mekkial Bilal: AI agents and web apps">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://mekkial.github.io/">
<meta property="og:image" content="https://mekkial.github.io/posters/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#fbf8f1">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/source-serif-4.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#tacit">Skip to the films</a>
<header>
<div class="wrap">
<div class="top"><span class="name">Mekkial Bilal</span><div class="links">{top_email}<a href="{LINKEDIN}">LinkedIn</a><a href="https://github.com/mekkial">GitHub</a></div></div>
<h1>I build AI agents that can be checked, and the web apps around them.</h1>
<nav aria-label="Films"><ul>{"".join(f'<li><a href="#{p[0]}">{p[1]}</a></li>' for p in P)}</ul></nav>
</div>
</header>
<main>
{chr(10).join(map(sec,P))}
</main>
<footer>
<div class="wrap foot">
<h2>What I can build for you</h2>
<div>
<ul>
<li>Chatbots that answer from your own documents, with sources</li>
<li>AI agents that connect to your tools and ask before acting</li>
<li>Full-stack web apps with Next.js, React, NestJS, FastAPI and PostgreSQL</li>
</ul>
<p>I'm a computer science student at FAST NUCES, class of 2027, based in Islamabad. I'm open to freelance projects and job offers.</p>
<div class="contact">{contact}<a href="https://github.com/mekkial">GitHub</a></div>
{addr}
</div>
</div>
</footer>
<script src="player.js"></script>
</body>
</html>
'''
open("index.html","w").write(html)

# Case study for the client project, whose code is private.
T=next(p for p in P if p[0]=="training-platform")
c=T[7]
tdesc="How I built a training platform for many companies with NestJS, Next.js and PostgreSQL."
SHOTS=[
("limits","Platform owner: limits and features for one company","Each company gets its own limits",
 "The platform owner decides how many staff, courses and videos a company can have, and which features it can use. The server enforces these limits, so hiding a button is never the only protection."),
("quiz","A passed quiz at the end of a lesson","Lessons can't be skipped",
 "Staff watch lessons in order and pass a quiz to open the next one. Skipping ahead is refused by the server, not just by the video player."),
("certificate","An employee's certificate and completed workshop","Workshops end in a certificate",
 "An employee asks for a place, their branch manager approves it and the trainer marks who came. The certificate is then issued with an expiry date."),
("dashboard","Admin dashboard with certificate and course numbers","Admins see who is ready",
 "One screen shows valid, due and expired certificates, along with course progress and quiz scores."),
]
shots="\n".join(f'''<div class="step"><figure><img src="shots/{i}.webp" width="1400" height="715" loading="lazy" alt="{alt}"></figure><div><h3>{h}</h3><p>{t}</p></div></div>''' for i,alt,h,t in SHOTS)
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Training Platform: how it was built | Mekkial Bilal</title>
<meta name="description" content="{tdesc}">
<link rel="canonical" href="https://mekkial.github.io/training-platform.html">
<meta property="og:title" content="Training Platform: how it was built">
<meta property="og:description" content="{tdesc}">
<meta property="og:type" content="article">
<meta property="og:url" content="https://mekkial.github.io/training-platform.html">
<meta property="og:image" content="https://mekkial.github.io/posters/training-platform-share.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{c[0]}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/source-serif-4.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body class="case" style="--bg:{c[0]};--ink:{c[1]};--mute:{c[2]};--accent:{c[3]};--line:{c[4]}">
<a class="skip" href="#main">Skip to the case study</a>
<header>
<div class="wrap">
<div class="top"><a class="name" href="./">Mekkial Bilal</a><div class="links">{top_email}<a href="{LINKEDIN}">LinkedIn</a><a href="https://github.com/mekkial">GitHub</a></div></div>
<h1>One training system for many companies</h1>
<p class="lead">The client wanted to sell one training platform to many companies, with each company's data, colours and limits kept apart.</p>
</div>
</header>
<main id="main">
<div class="wrap">
<div class="player">
<video controls playsinline preload="none" poster="posters/training-platform.webp" width="1920" height="1080" aria-label="Training Platform film. {T[8]}."><source src="films/training-platform.mp4" type="video/mp4"></video>
<button class="play" type="button" hidden aria-label="Play the Training Platform film, {T[2]}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.2v13.6a.8.8 0 0 0 1.2.7l11-6.8a.8.8 0 0 0 0-1.4l-11-6.8A.8.8 0 0 0 8 5.2z"/></svg><span>Play film</span><span class="t">{T[2]}</span></button>
<p class="err" role="alert" hidden>This film didn't load. <a href="films/training-platform.mp4">Open the video file</a> or reload the page.</p>
</div>
<dl class="facts">
<div><dt>My part</dt><dd>Main developer in a team of three, across the backend, both web apps and the database</dd></div>
<div><dt>Built with</dt><dd>NestJS, Next.js, React, TypeScript, PostgreSQL, Prisma, Redis, Docker</dd></div>
<div><dt>Tested by</dt><dd>More than 450 automated API tests, run on every change</dd></div>
</dl>
<h2>What it does</h2>
{shots}
<h2>How it is built</h2>
<div class="prose">
<div><h3>Separate data for every company</h3>
<p>Each company has its own section of the database, called a schema, and its own web address. The server works out the company from the address before it reads anything.</p></div>
<div><h3>Three kinds of sign-in</h3>
<p>A company can use a password, a one-time code by text message, or a password followed by a code.</p></div>
<div><h3>Permissions the company controls</h3>
<p>Each company's admin decides what every role can see and change. Platform actions and company actions are logged separately.</p></div>
<div><h3>Two web apps, one API</h3>
<p>The platform owner has one portal. Admins, branch managers, trainers and staff share another, and each sees only their own part of it.</p></div>
</div>
<p class="note">This is client work, so the code is private and the client isn't named. The film and pictures show the real app with invented companies and people. I can walk you through the design on a call.</p>
</div>
</main>
<footer>
<div class="wrap foot">
<h2>Need something like this?</h2>
<div>
<p>I build web apps and AI agents, and I'm open to freelance projects and job offers.</p>
<div class="contact">{contact}<a href="./">See my other films</a></div>
{addr}
</div>
</div>
</footer>
<script src="player.js"></script>
</body>
</html>
'''
open("training-platform.html","w").write(page)
