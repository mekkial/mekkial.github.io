"""Writes index.html. Run: python3 build.py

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
("gigbid","GigBid","1:27","https://github.com/mekkial/Gigbid","AI agents find freelance jobs, skip the scams and draft proposals backed by evidence. Nothing is sent until you approve it.","LangGraph, FastAPI, React","",("#f7f7fb","#0a0a0b","#5a5d6d","#2f4dff","#dfe1ec"),"GigBid's proposal studio with a draft waiting for approval"),
("job-tracker","Job Tracker Agent","1:27","https://github.com/mekkial/job-tracker-agent","Manages job applications in plain language. It asks when a request is unclear, and refuses risky ones such as bulk deletes.","FastAPI, LangChain, Gemini","",("#f1f5f3","#183b30","#4a6459","#20634a","#d3e0d9"),"Job Tracker Agent asking which of three Google applications to update"),
("maqbool","Maqbool","1:28","https://github.com/ahmedsiddiqui90/maqbool","A sales assistant for car and property dealers. It finds a match, works out the payments, and books a visit only after the buyer says yes.","LangGraph, PostgreSQL, React","Team project. I built the agent core and the deployment.",("#fbf8f1","#14281f","#5a5f56","#17543f","#e4dfd2"),"Maqbool showing cars on the lot beside a chat"),
("qanoon","QanoonArena","1:26","https://github.com/mekkial/QanoonArena-G20","A Pakistani law chatbot that remembers the facts you gave it earlier. That memory raised its practice score from 55.8 to 89.8 out of 100.","LangGraph, NetworkX, Qwen3","Team project, built for research. It does not give legal advice.",("#f6f4ee","#16291f","#58665d","#2a7049","#dbdfd3"),"Chart of QanoonArena practice scores with and without memory"),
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
<a class="code" href="{u}">See the code<span class="vh"> for {n}</span></a>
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
<li>Full-stack web apps with Next.js, React, FastAPI and PostgreSQL</li>
</ul>
<p>I'm a computer science student at FAST NUCES, class of 2027, based in Islamabad.</p>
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
