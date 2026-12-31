# Rebuilds the two-page CV: pip install playwright && playwright install chromium && python3 build.py
import os,pathlib
HERE=pathlib.Path(__file__).resolve().parent; os.chdir(HERE)
from playwright.sync_api import sync_playwright
def job(org,role,dates,place,items,desc=''):
    return f'''<article class="job"><div class="top"><h3>{org}</h3><p class="dt">{dates}</p></div><p class="role"><b>{role}</b><span>{place}</span></p>{f'<p class="desc">{desc}</p>' if desc else ''}<ul>{''.join(f'<li>{i}</li>' for i in items)}</ul></article>'''
P1=[
job('Sciences Po, Paris School of International Affairs','Executive Office Assistant','Oct 2026 – Present','Paris, France',[
 "Write briefing and concept notes for the Dean’s events, with guests such as Kosovo’s Prime Minister, the President of the International Committee of the Red Cross and US Congresswoman Pramila Jayapal.",
 "Lead on PSIA’s LinkedIn content: 27 items in the first eleven weeks, from events and alumni news to the Master’s admissions campaign.",
 "Edit short videos and design carousels for the school’s channels, working with the events, careers and admissions teams."]),
job('UrbanGeekz','Social Media Manager (Intern)','Sep 2026 – Present','Atlanta, USA (remote)',[
 "Help publish the newsroom’s stories on Instagram, Facebook and X: 30+ so far, as posts, carousels and reels.",
 "Produce AI-assisted video, including the launch reel for the 2026 UrbanGeekz 50 list, and researched the tools and costs behind it. The founder bought two of the tools I recommended."],
 'US news platform on technology and business, with a focus on Black and multicultural founders.'),
job('Education Bridge','Communications Lead (promoted from Student Researcher)','May 2025 – Sep 2026','Kampala, Uganda and South Sudan',[
 "Ran social media and email: 947 new LinkedIn followers in eight months and a 63% email open rate.",
 "Created the first brand handbook, then the 2026 brand and messaging guidelines.",
 "Supported the launch of the new website: content, mobile testing, redirects and domain access.",
 "Travelled to Juba and Bor, wrote and produced story videos, and organised a library of 750+ photos."],
 'Non-profit running secondary schools in South Sudan.'),
job('Africa Inventor Alliance','Social Media Manager (promoted from Intern)','Oct 2024 – Jul 2026','Kigali, Rwanda (hybrid)',[
 "Wrote the first social media plan, then designed and published content for LinkedIn, Instagram and X.",
 "Redesigned the company profile and rebranded eight training decks for its sister organisation, AIIPITT."]),
job('Creative Connect','Social Media Manager (Intern)','Feb – May 2025','Johannesburg, South Africa (remote)',[
 "Grew LinkedIn from 58 to 402 followers and reached 43,000+ Instagram views in three months.",
 "Wrote 100+ captions on more than 50 artists and 19 exhibitions. Covered the 1-54 New York art fair, and a photography festival in Lusaka as media partner."],
 'Platform for independent artists from Africa and the Global South.'),
job('Nalafem Collective','Graphic Designer','May – Sep 2025','Remote',[
 "Designed speaker, screen and quote cards for the 4th Nalafem Summit, a Pan-African feminist gathering, and worked on the layout of the summit report."]),
]
P2=[
job('Africa Careers Network and Jetstream','Marketing and Communications Lead, Unity Challenge 2026','Jan – Mar 2026','Remote',[
 "Led the marketing and pitch for a five-person team bringing Jetstream’s AI trade-finance platform to African banks. We were one of five finalists."]),
job('Surplus People Project','Multimedia Apprentice','Mar – Jun 2024','Cape Town, South Africa',[
 "Set up the organisation’s LinkedIn page, and filmed and edited its video for a Swedish partner’s 50th anniversary.",
 "Designed for and filmed a national land-reform gathering, and co-led a three-day social media training for young farmers."],
 'Land-rights organisation working with rural communities.'),
job('Uganics Repellents','Social Media Manager and Executive Assistant (promoted from Intern)','Sep 2023 – Jul 2024','Uganda',[
 "Ran the social media pages, and wrote the strategy, the newsletter and a digital marketing plan for the US market.",
 "Worked with the CEO on grant proposals and the pitch deck."],
 'Social enterprise making mosquito-repellent soap to fight malaria.'),
]
P3=[
job('Ashinaga Foundation','University Preparatory Instructor','Jul – Dec 2024','Kampala, Uganda',[
 "Taught SAT English and Maths, economics and leadership to students applying to universities abroad.",
 "Designed an eight-session online course in economics and international relations, in late 2025."],
 'Tokyo-based foundation that has helped 110,000+ orphaned students reach higher education.'),
job('African Leadership University (ALU)','Hub Ambassador, then Learning Assistant','Jan – Apr 2025','Accra, Ghana and remote',[
 "Supported about 25 students on ALU’s first immersive programme in Ghana, with six host organisations.",
 "Built the tracker staff used to follow student engagement on the Entrepreneurial Leadership degree."],
 'Pan-African university with students from across the continent.'),
job('African Leadership Academy','ALforEducation Apprentice','Apr – Aug 2025','Remote',[
 "Researched routes to university for South Sudanese students and wrote an 87-page scholarship guide."]),
job('Silicon High School','Board Member, Governance and Ethics Committee','Jun 2026 – Present','Uganda (remote)',[
 "Review risk, budget, strategy and child protection documents for a refugee-led school, and designed its 2026 impact report."]),
]
P3[1]=P3[1].replace('Hub Ambassador, then Learning Assistant','Hub Ambassador and Learning Assistant')
CSS='''
@font-face{font-family:Anton;src:url(fonts/anton.woff2)}
@font-face{font-family:SS;src:url(fonts/source-sans-3-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:SS;src:url(fonts/source-sans-3-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:SS;src:url(fonts/source-sans-3-latin-700-normal.woff2);font-weight:700}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font:400 11pt/1.3 SS,sans-serif;color:#26262a;-webkit-print-color-adjust:exact}
.pg{width:210mm;height:297mm;padding:0 16mm;overflow:hidden;position:relative;break-after:page}
.pg:last-child{break-after:auto}
.hd{margin:0 -16mm;padding:9mm 16mm 7mm;background:#e3e3e3 url(n.png);display:grid;grid-template-columns:1fr 32mm;gap:8mm;align-items:center}
h1{font:400 35pt/1 Anton;text-transform:uppercase;color:#0e0e10}
.pill{display:inline-block;background:#16b2dc;color:#0e0e10;font-weight:700;font-size:13pt;padding:1.2mm 3.4mm;border-radius:2.4mm;transform:rotate(-1deg);margin:2.6mm 0 2.6mm}
.ct{font-weight:600;color:#0e0e10}
.ct a{color:inherit;text-decoration:none}
.ph{position:relative;width:30mm;height:30mm}
.ph:before{content:"";position:absolute;inset:-6% -8% -5% -6%;background:#16b2dc;border-radius:42% 58% 63% 37%/41% 44% 56% 59%}
.ph img{position:absolute;inset:0;width:100%;height:100%;border-radius:50%;object-fit:cover}
h2{font:400 17pt/1 Anton;text-transform:uppercase;color:#0e0e10;margin:0 0 2.6mm;display:flex;align-items:center;gap:3mm}
h2:after{content:"";flex:1;height:.7mm;background:#16b2dc}
.sec{margin-top:5mm}
.job+.job{margin-top:VJmm}
.p2 .job+.job{margin-top:2.9mm}
.p2 .sec{margin-top:4.4mm}
.top{display:flex;justify-content:space-between;align-items:baseline;gap:6mm}
h3{font:700 12.5pt/1.2 SS;color:#0e0e10}
.dt{font-weight:600;white-space:nowrap;color:#0e0e10}
.role{display:flex;justify-content:space-between;gap:6mm}
.role b{color:#08678f;font-weight:700}
.role span{color:#55555c;white-space:nowrap}
.desc{color:#55555c}
ul{list-style:none;margin-top:.5mm}
li,p{text-wrap:pretty}
li{padding-left:4mm;position:relative}
li:before{content:"";position:absolute;left:.4mm;top:.52em;width:1.5mm;height:1.5mm;border-radius:50%;background:#16b2dc}
.two{display:grid;grid-template-columns:1fr 1fr;gap:0 9mm}
.kv p+p{margin-top:1mm}
.kv b{color:#0e0e10}
'''
VJ=4.7
body=f'''<div class="pg"><header class="hd"><div><h1>John Ngor Deng Garang</h1><p class="pill">Communications Professional</p>
<p class="ct"><a href="mailto:dengjohn200@gmail.com">dengjohn200@gmail.com</a> &nbsp;|&nbsp; <a href="https://johngarang.com">johngarang.com</a> &nbsp;|&nbsp; <a href="https://www.linkedin.com/in/j-garang">linkedin.com/in/j-garang</a> &nbsp;|&nbsp; Paris</p></div><div class="ph"><img src="p.jpg" alt="John Ngor Deng Garang"></div></header>
<section class="sec"><p>Communications professional with 4+ years’ experience in universities, media, non-profits and startups across Africa, Europe and the US. I plan and run social media, write for senior leaders, and design and edit what goes out. Mastercard Foundation Scholar and CNN Academy Fellow.</p></section>
<section class="sec"><h2>Media and communications</h2>{''.join(P1)}</section></div>
<div class="pg p2"><section class="sec" style="margin-top:9.5mm"><h2>Media and communications, continued</h2>{''.join(P2)}</section>
<section class="sec"><h2>Teaching and leadership</h2>{''.join(P3)}</section>
<section class="sec"><h2>Education</h2><div class="kv"><p><b>Sciences Po, Paris</b>, Master’s in Communications, Media and Creative Industries, Aug 2026 – Jun 2028.</p><p><b>African Leadership University</b>, BSc in Entrepreneurial Leadership, First Class Honours, May 2023 – Jul 2026.</p></div></section>
<section class="sec"><h2>Fellowships, skills and languages</h2><div class="kv"><p><b>Fellowships:</b> Mastercard Foundation Scholar at both universities; CNN Academy Fellow, 2025; Take Action Lab, 2024; UNLEASH Global Innovation Lab, 2023; YALI East Africa, 2024.</p><p><b>Skills:</b> social media strategy, copywriting, briefing notes, graphic design, video editing, brand guidelines, email campaigns, websites and SEO. Canva, CapCut, Meta Business Suite, Mailchimp, WordPress, Google Analytics.</p><p><b>Languages:</b> Dinka (native), English and Kiswahili (fluent), Arabic (basic), French (beginner).</p></div></section></div>'''
open('cv.html','w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>John Ngor Deng Garang, CV</title><style>{CSS.replace("VJ",str(VJ))}</style></head><body>{body}</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':794,'height':1123}); g.goto((HERE/'cv.html').as_uri()); g.wait_for_timeout(600)
    print(g.evaluate("[...document.querySelectorAll('.pg')].map(p=>{const l=p.lastElementChild.getBoundingClientRect(),q=p.getBoundingClientRect();return Math.round((q.bottom-l.bottom)/3.78)+'mm left'})"))
    g.pdf(path='../../templates/static/cv/John-Ngor-Deng-Garang-CV.pdf',prefer_css_page_size=True,print_background=True,tagged=True,outline=True); b.close(); os.remove('cv.html')
