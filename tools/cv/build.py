# Rebuilds the two-page Harvard-format CV and its page previews.
# Wording follows templates/experience-overview/index.html: change that page first, then this file.
# Needs: pip install playwright pillow && playwright install chromium, plus poppler (pdftoppm).
import html, pathlib, subprocess
from playwright.sync_api import sync_playwright
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent.parent / 'templates/static/cv'
PDF = OUT / 'John-Ngor-Deng-Garang-CV.pdf'
e = html.escape

def job(org, place, roles, bullets):
    assert len(bullets) <= 4, org  # at most four points per role
    r = ''.join(f'<div class="r"><i>{e(t)}</i><span>{e(d)}</span></div>' for t, d in roles)
    b = ''.join(f'<li>{e(x)}</li>' for x in bullets)
    return f'<div class="job"><div class="keep"><h3 class="r"><b>{e(org)}</b><span>{e(place)}</span></h3>{r}</div><ul>{b}</ul></div>'

MEDIA = [
 job('Sciences Po – Paris School of International Affairs (PSIA)', 'Paris, France',
  [('Executive Office Assistant', 'October 2026 – Present')], [
  'Prepare the Dean’s briefing and concept notes for high-level events with prime ministers, current and former heads of state, and presidents and directors of international organisations.',
  'Plan and manage PSIA’s LinkedIn content, covering institutional events, research, alumni and school news.',
  'Run social content for Master’s admissions campaigns across eight programmes.',
  'Edit short videos and design carousels, including speaker clips, interviews and event highlights.']),
 job('UrbanGeekz', 'Atlanta, USA (Remote)',
  [('Social Media Manager (Intern)', 'September 2026 – Present')], [
  'Produce AI-assisted short-form videos that turn people, businesses and news into visual stories.',
  'Help publish 30+ newsroom stories across Instagram, Facebook, X, Pinterest and TikTok.',
  'Develop recurring content for the UrbanGeekz 50 series, including honoree features and collaborative posts.',
  'Create quote cards and sponsor graphics, and help shape the team’s AI video workflow.']),
 job('Education Bridge', 'Kampala, Uganda & South Sudan (Remote/Hybrid)',
  [('Communications Lead (Promoted from Student Researcher)', 'May 2025 – September 2026')], [
  'Led social media and Mailchimp email campaigns: 947 new LinkedIn followers in eight months, a 63% average open rate and a 6.25% click rate.',
  'Developed the first brand handbook and the 2026 brand and messaging guidelines.',
  'Supported the new WordPress website launch: content, mobile testing, redirects and an 11-page SEO audit.',
  'Produced scripts and story videos, organised 750+ photos and profiled 46 prospective funders.']),
 job('Africa Inventor Alliance (AIA)', 'Kigali, Rwanda',
  [('Social Media Manager (Promoted from Social Media Intern)', 'October 2024 – July 2026')], [
  'Planned and managed content across LinkedIn, Instagram and X, from planning and design to publishing.',
  'Increased the organisation’s organic search visibility by 90%.',
  'Redesigned the 15-slide company profile used to introduce the organisation to new members.',
  'Rebranded eight training decks for sister organisation AIIPITT, covering innovation and intellectual property.']),
 job('Africa Careers Network × Jetstream Global', 'Remote',
  [('GTM Strategy Consultant, 2026 Unity Challenge', 'January 2026 – March 2026')], [
  'Led marketing and communications in a five-person team, making a technical AI product easier to pitch.',
  'Developed go-to-market recommendations for banks and small businesses. One of five finalist teams.']),
 job('Nalafem Collective', 'Remote',
  [('Graphic Designer', 'May 2025 – September 2025')], [
  'Designed visual assets for the 4th Nalafem Summit, including speaker cards, screen graphics and quote cards.',
  'Contributed to the summit report layout, and designed fellowship materials and webinar graphics.']),
 job('Creative Connect', 'Johannesburg, South Africa (Remote)',
  [('Social Media Manager (Intern)', 'February 2025 – May 2025')], [
  'Planned and produced content for more than 50 artists and 19 exhibitions, writing 100+ captions.',
  'Published 71 LinkedIn posts in three months, growing the page from 58 to 402 followers.',
  'Generated 43,000+ Instagram views in 90 days, 68% of them from non-followers.',
  'Supported coverage of 1-54 New York and two media partnerships in Ghana and Zambia.']),
 '<div style="break-before:page"></div>' + job('Surplus People Project', 'Cape Town, South Africa',
  [('Multimedia Apprentice', 'March 2024 – June 2024')], [
  'Built the organisation’s LinkedIn presence to 700+ followers, producing 50+ photos, videos and graphics, with digital engagement up 170%.',
  'Designed the materials for Tshintsha Amakhaya’s 2024 National Indaba, including the programme and speaker graphics, and filmed and photographed the gathering.',
  'Filmed and edited a video for Swedish partner Afrikagrupperna’s 50th anniversary.',
  'Co-led a three-day social media training for young people with SAFE, a farmers’ movement.']),
 job('Uganics Repellents Ltd', 'Kabasanda & Kampala, Uganda',
  [('Social Media Manager & Executive Assistant (Promoted from Intern)', 'September 2023 – July 2024')], [
  'Managed the company’s social media channels, and grew its online community by 68%.',
  'Designed 100+ graphics for product marketing and malaria-prevention campaigns.',
  'Developed social media and US digital marketing strategies, and prepared newsletters in HubSpot.',
  'Researched 20+ grant opportunities and supported the pitch deck and funding proposals.']),
]
TEACH = [
 job('Silicon High School', 'Ayilo I Refugee Settlement, Uganda (Remote)',
  [('Board Member (Governance and Ethics Committee)', 'June 2026 – Present')], [
  'Review institutional risk, budgets, strategy and child-protection matters.',
  'Support design, social media, reporting and branding, including a 68-page brand guide and the 14-page 2026 impact report.']),
 job('Ashinaga Foundation', 'Kampala, Uganda & Remote',
  [('University Preparatory Instructor (Internship)', 'July – December 2024, October – December 2025')], [
  'Taught SAT English and Maths, critical thinking and economics for a Tokyo-based foundation that has helped 110,000+ orphaned students reach higher education.',
  'Developed 60+ lesson plans and co-led 13 leadership workshops for 25+ students. In feedback, 80% reported greater confidence and stronger presentation skills.',
  'Designed and facilitated an eight-session online course in Economics and International Relations.']),
 job('African Leadership Academy', 'Johannesburg, South Africa (Remote)',
  [('ALforEducation Apprentice', 'April 2025 – August 2025')], [
  'Researched barriers facing South Sudanese students moving from secondary school to university.',
  'Produced an 87-page scholarship guide and a database of 103 opportunities, including 91 scholarships.']),
 job('African Leadership University (ALU)', 'Accra, Ghana & Remote',
  [('Hub Ambassador, Global Learning Experiences', 'January 2025 – April 2025'),
   ('Learning Assistant, BSc in Entrepreneurial Leadership', 'January 2025 – April 2025')], [
  'Supported about 25 students through ALU’s first six-week immersive programme in Ghana, with six host organisations, and managed the programme’s Instagram account.',
  'Worked with a co-assistant to follow 437 student engagement cases, with a 97.5% resolution rate.',
  'Built a student-engagement tracker, workflow chart and email templates to help staff monitor follow-up.']),
]
CSS = '''
@page{size:A4;margin:%(m)s}
*{box-sizing:border-box}
body{margin:0;font:11pt/%(lh)s "Times New Roman","Liberation Serif",Tinos,serif;color:#000}
header{text-align:center}
h1{font-size:18pt;line-height:1.1;margin:0 0 2pt}
header p{margin:0}
h2{font-size:11.5pt;line-height:1.15;margin:%(h)spt 0 3pt;padding-bottom:1pt;border-bottom:.8pt solid #000;break-after:avoid}
.r{display:flex;justify-content:space-between;gap:12pt;margin:0;font-size:11pt;font-weight:400}
.r span{text-align:right;white-space:nowrap}
.job{margin-bottom:%(j)spt}
.keep{break-inside:avoid;break-after:avoid}
ul{margin:0;padding-left:15pt}
li{padding-left:1pt;break-inside:avoid}
p{margin:0}
.kv p{margin-bottom:2pt}
a{color:#000;text-decoration:none}
'''
def page(o):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>John Ngor Deng Garang – CV</title><style>{CSS % o}</style></head><body>
<header><h1>John Ngor Deng Garang</h1>
<p>Paris, France | <a href="mailto:johnngordeng.garang@sciencespo.fr">johnngordeng.garang@sciencespo.fr</a> | <a href="https://johngarang.com">johngarang.com</a> | <a href="https://www.linkedin.com/in/j-garang">linkedin.com/in/j-garang</a></p></header>
<section><h2>SUMMARY</h2>
<p>Communications professional and multimedia storyteller with experience across education, social impact, creative industries, and technology ecosystems in Africa and Europe. Skilled in strategic communications, digital content, stakeholder engagement, brand storytelling, and event support. Combines creative execution with data-informed planning, including measurable growth in online visibility, engagement, and professional audiences.</p></section>
<section><h2>EDUCATION</h2>
<div class="r"><b>Sciences Po</b><span>Paris, France</span></div>
<div class="r"><i>Master’s in Communications, Media and Creative Industries</i><span>August 2026 – June 2028</span></div>
<div class="r" style="margin-top:{o['j']}pt"><b>African Leadership University</b><span>Kigali, Rwanda</span></div>
<div class="r"><i>BSc in Entrepreneurial Leadership, First Class Honours</i><span>May 2023 – July 2026</span></div></section>
<section><h2>MEDIA AND COMMUNICATIONS EXPERIENCE</h2>{''.join(MEDIA)}</section>
<section><h2>TEACHING AND LEADERSHIP EXPERIENCE</h2>{''.join(TEACH)}</section>
<section class="kv"><h2>SKILLS AND TOOLS</h2>
<p><b>Communications:</b> Strategic communications, content strategy, copywriting, brand storytelling, briefing notes, stakeholder engagement, event support, proposal writing.</p>
<p><b>Email and CRM:</b> Mailchimp (campaigns, newsletters, reporting); HubSpot (contact lists, newsletters, marketing emails).</p>
<p><b>Websites and SEO:</b> WordPress, Squarespace, content uploads, page testing, redirects, SEO audits, Google Analytics, Google Search Console.</p>
<p><b>Social media:</b> Meta Business Suite, Later; LinkedIn, Instagram, Facebook, X, TikTok and Pinterest.</p>
<p><b>Design and video:</b> Canva, CapCut, Kling AI, ElevenLabs; brand guidelines, reports, filming and photography.</p>
<p><b>Project and office tools:</b> Asana, Google Workspace, Microsoft Office.</p></section>
<section class="kv"><h2>FELLOWSHIPS AND LANGUAGES</h2>
<p><b>Fellowships:</b> Mastercard Foundation Scholar (both universities); CNN Academy Fellow, 2025; Take Action Lab, 2024; YALI East Africa, 2024; UNLEASH Global Innovation Lab, 2023.</p>
<p><b>Languages:</b> Dinka (native), English and Kiswahili (fluent), Arabic (conversational), French (beginner).</p></section>
</body></html>'''

if __name__ == '__main__':
    opts = dict(m='13mm 17mm 12mm 17mm', lh=1.13, h=8, j=5)
    tmp = HERE / 'cv.html'; tmp.write_text(page(opts), encoding='utf-8')
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(); g.goto(tmp.as_uri())
        g.pdf(path=str(PDF), prefer_css_page_size=True, print_background=True, tagged=True, outline=True); b.close()
    tmp.unlink()
    subprocess.run(['pdftoppm', '-r', '150', '-png', str(PDF), str(HERE / 'pg')], check=True)
    pages = sorted(HERE.glob('pg-*.png')); print(len(pages), 'pages')
    for i, f in enumerate(pages, 1):
        if i <= 2:
            im = Image.open(f).convert('L')
            im.save(OUT / f'cv-page-{i}.webp', quality=82, method=6)
            im.resize((700, 990), Image.LANCZOS).save(OUT / f'cv-page-{i}-sm.webp', quality=82, method=6)
        f.unlink()
