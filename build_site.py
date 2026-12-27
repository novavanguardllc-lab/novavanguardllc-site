import os,glob,re,sys
from email.utils import format_datetime
from datetime import datetime,timezone
from xml.sax.saxutils import escape
OUT=os.environ.get("OUT","/tmp/site/out");SRC=os.environ.get("SRC","/tmp/site/src/articles")
ARTS=[]
for f in sorted(glob.glob(SRC+"/*.txt")):
    L=open(f,encoding="utf8").read().strip().split("\n")
    d={"file":os.path.basename(f)[:-4],"title":L[0].strip(),"date":L[1].strip(),"video":L[2].strip(),"body":[p.strip() for p in "\n".join(L[3:]).split("\n\n") if p.strip()]}
    ARTS.append(d)
ARTS.sort(key=lambda a:a["date"],reverse=True)
YT="https://www.youtube.com/@tremainemccullough"; TT="https://www.tiktok.com/@tremaine.mccullough"
EM="tremainej@novavanguardllc.com"
def shell(title,desc,cur,body):
    nav=lambda n,h:f'<a href="{h}"'+(' aria-current="page"' if cur==n else '')+f'>{n}</a>'
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><link rel="stylesheet" href="style.css"><link rel="alternate" type="application/rss+xml" title="Tremaine McCullough" href="feed.xml"><link rel="preload" href="fonts/anton.woff2" as="font" type="font/woff2" crossorigin></head><body><a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="logo" href="index.html">Tremaine McCullough</a><nav aria-label="Main">{nav("Home","index.html")}{(nav("Articles","articles.html") if ARTS else "")}{nav("About","about.html")}{nav("Contact","contact.html")}</nav></div></header>
<main id="main">{body}</main>
<footer><div class="wrap"><p>© 2026 Tremaine McCullough</p><div class="links"><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="data-deletion.html">Delete my data</a><a href="mailto:{EM}">Email</a></div></div></footer></body></html>'''
def head(h,lead=""):
    return f'<section class="page-head"><div class="wrap"><h1>{h}</h1>'+(f'<p class="lead">{lead}</p>' if lead else '')+'</div></section>'
def page(h,lead,inner): return head(h,lead)+f'<div class="wrap"><div class="prose">{inner}</div></div>'
VID='<section class="block"><div class="wrap"><h2>Latest videos</h2><div class="player" id="player"><button type="button" id="playBtn">Load the YouTube player</button></div><p class="note">The player loads from YouTube when you press the button. It shows my newest uploads first. <a href="'+YT+'" rel="noopener">Or open the channel.</a></p></div></section><script>document.getElementById("playBtn").addEventListener("click",function(){var p=document.getElementById("player");p.innerHTML=\'<iframe src="https://www.youtube-nocookie.com/embed/videoseries?list=UUpEQKAS4LmSQPxmDeBx2diQ" title="Latest videos from Tremaine McCullough" allow="accelerometer;encrypted-media;picture-in-picture;fullscreen" allowfullscreen></iframe>\';});</script>'
home=f'''<section class="hero"><div class="wrap"><h1>Mediocre videos for the <span class="redact">masses.</span></h1><p class="lede">I make videos about the law and about scammers. Whatever I say, I put the proof on screen.</p><div class="btns"><a class="btn" href="{YT}" rel="noopener">Watch on YouTube</a><a class="btn ghost" href="{TT}" rel="noopener">Watch on TikTok</a></div></div></section>
{VID}<section class="block"><div class="wrap"><h2>Two channels</h2><div class="channels">
<article class="ch"><h3>Tremaine McCullough</h3><p class="handle">YouTube</p><p>The law in plain language. I read the law, then I show you the page it came from.</p><a class="btn" href="{YT}" rel="noopener">Go to the channel</a></article>
<article class="ch scam"><h3>Scam exposure</h3><p class="handle">TikTok @tremaine.mccullough</p><p>Fake rental ads and the accounts running them. I only show what the accounts put out themselves, and I say "appears to be" when I can't prove it.</p><a class="btn" href="{TT}" rel="noopener">Go to the channel</a></article></div></div></section>
<section class="block rules"><div class="wrap"><h2>Ground rules</h2><ul><li><strong>Proof first</strong>If I say it, there's a page or a screenshot behind it.</li><li><strong>I'm not a lawyer</strong>I explain the law. That's not legal advice.</li><li><strong>I fix mistakes</strong>If I get something wrong, I post the correction where the video is.</li></ul></div></section>'''
about=page("About",f"I'm Tremaine McCullough.",f'''<p>I run two video channels.</p><p>One is on YouTube. It's the law explained in plain language. The other is on TikTok, where I expose scammers that the platforms keep letting slide.</p><p>I'm not a lawyer. Nothing I put out is legal advice.</p><p>Got a scam account I should look at? Leave a comment or send me a message on <a href="{TT}" rel="noopener">TikTok</a>.</p>''')
contact=page("Contact","One inbox for everything.",f'''<p>Business, sponsorships, press, corrections. Email me and I'll get back to you.</p><p><a class="btn" href="mailto:{EM}">{EM}</a></p><h2>Scam tips</h2><p>Use TikTok for those. Leave a comment or send a message. And don't send money or personal info to anybody you're reporting.</p><h2>RSS feed</h2><p>Follow new videos in a feed reader: <a href="feed.xml">feed.xml</a>.</p><h2>Want your data deleted?</h2><p>Go to the <a href="data-deletion.html">delete my data</a> page.</p>''')
privacy=page("Privacy Policy","Short version: I don't collect anything on purpose. Here's the full version.",f'''<p>Last updated December 2026.</p>
<p>This covers this website. The site is run by Tremaine McCullough.</p>
<h2>What this site collects</h2>
<p>Nothing on purpose. There are no accounts, no sign-up forms, no ads, no tracking cookies and no analytics on this site.</p>
<p>My web host keeps standard server logs. That's your IP address, your browser type, which pages you opened and when. Hosts do this automatically. I don't use those logs to figure out who you are.</p>
<h2>If you email me</h2>
<p>I get your email address and whatever you write. I use it to answer you. I don't sell it, I don't hand it out, and I don't add you to any list. The only time I'd share it is if the law forces me to.</p>
<h2>Scam tips</h2>
<p>If you send me a tip about a scam account, I might use the information about the account. I won't post your name or details about you without asking you first.</p>
<h2>YouTube and TikTok</h2>
<p>The home page has a YouTube video player, but it only loads after you press the button. Once it loads, YouTube can set its own cookies and see you're watching, and their privacy policy covers that. This site also links to my channels. Comments, messages and views on those happen on YouTube and TikTok. Their privacy policies cover that, not mine.</p>
<h2>Kids</h2>
<p>This site isn't meant for anyone under 13. I don't knowingly collect anything from kids.</p>
<h2>Older accounts and purchases</h2>
<p>If you ever bought something from me or had an account with one of our older products, email me and I'll delete what I have on you. You can also use the <a href="data-deletion.html">delete my data</a> page.</p>
<h2>Changes</h2>
<p>If I change this policy, the new version goes on this page with a new date.</p>
<h2>Contact</h2>
<p><a href="mailto:{EM}">{EM}</a></p>''')
terms=page("Terms of Service","The rules for using this site, in plain words.",f'''<p>Last updated December 2026.</p>
<p>By using this site you agree to these terms. If you don't agree, don't use the site.</p>
<h2>Who runs this</h2>
<p>This site is run by Tremaine McCullough.</p>
<h2>This is not legal advice</h2>
<p>I'm not a lawyer. What I put out is general information about the law, and it can be out of date or not fit your situation. If you have a real legal problem, talk to a licensed attorney in your state. Reading this site or watching my videos doesn't make me your lawyer.</p>
<h2>Scam content</h2>
<p>My scam videos are built from what the accounts and ads showed publicly and from messages sent to me. When I can't prove something, I say "appears to be." If you think I got something wrong, email me with what you have. If I'm wrong, I'll fix it.</p>
<h2>Using the site</h2>
<ul><li>Use it legally.</li><li>Don't try to break into it or mess with how it works.</li><li>Don't scrape it or hammer it with bots.</li></ul>
<h2>My stuff stays mine</h2>
<p>The videos, writing, logos and design are mine unless I say otherwise. Sharing a link is fine. Copying and reposting my work without asking is not.</p>
<h2>Links to other sites</h2>
<p>I link to YouTube, TikTok and other places. I don't control them and I'm not responsible for what's on them.</p>
<h2>No guarantees</h2>
<p>The site is provided as is. I try to be accurate, but I can't promise everything is complete, current or error free. To the extent the law allows, I'm not liable for losses that come from using the site or relying on what's on it.</p>
<h2>Changes</h2>
<p>I can change these terms. If you keep using the site after a change, you accept the new version.</p>
<h2>Contact</h2>
<p><a href="mailto:{EM}">{EM}</a></p>''')
mail=f"mailto:{EM}?subject=Data%20Deletion%20Request&body=Please%20include%3A%0A-%20The%20email%20address%20tied%20to%20your%20order%20or%20account%0A-%20What%20you%20want%20deleted"
dele=page("Delete my data","Want me to delete what I have on you? Email me.",f'''<div class="request-card"><a class="request-btn" href="{mail}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6h18"/><path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"/><path d="M10 11v6"/><path d="M14 11v6"/><path d="M9 6V4a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/></svg>Email a deletion request</a><div class="request-meta">{EM}</div></div>
<h2>What to put in the email</h2>
<ul><li>The email address tied to your order or account, or the one you wrote me from.</li><li>What you want deleted.</li></ul>
<h2>What happens next</h2>
<p>I check that it's really you, then I delete your data within 30 days. If I have to keep something for tax or legal records, like an old order, I'll tell you what and why.</p>
<p>More on what I collect is on the <a href="privacy.html">privacy page</a>.</p>''')
for n,t,d,c,b in [("index","Tremaine McCullough","A plain-language law channel on YouTube and a scam-exposure channel on TikTok.","Home",home),("about","About | Tremaine McCullough","About Tremaine McCullough.","About",about),("contact","Contact | Tremaine McCullough","Contact Tremaine McCullough.","Contact",contact),("privacy","Privacy Policy | Tremaine McCullough","Privacy policy.","",privacy),("terms","Terms of Service | Tremaine McCullough","Terms of service.","",terms),("data-deletion","Delete my data | Tremaine McCullough","Request data deletion.","",dele)]:
    open(f"{OUT}/{n}.html","w").write(shell(t,d,c,b))

def nice(d): return datetime.fromisoformat(d).strftime("%B %-d, %Y")
for a in ARTS:
    inner="".join(f"<p>{escape(p)}</p>" for p in a["body"])
    if a["video"]!="-": inner+=f'<p><a class="btn" href="https://www.youtube.com/watch?v={a["video"]}" rel="noopener">Watch the video</a></p>'
    open(f"{OUT}/{a['file']}.html","w").write(shell(a["title"]+" | Tremaine McCullough",escape(a["body"][0][:150]),"Articles",page(escape(a["title"]),nice(a["date"]),inner)))
lst=""
if ARTS:
    lst="".join(f'<h2><a href="{a["file"]}.html">{escape(a["title"])}</a></h2><p>{nice(a["date"])}</p>' for a in ARTS)
    open(f"{OUT}/articles.html","w").write(shell("Articles | Tremaine McCullough","Articles from Tremaine McCullough.","Articles",page("Articles","The law, written out.",lst)))
base="https://novavanguardllc.com/"
items=""
if True:
    for a in ARTS:
        u=base+a["file"]+".html"; dt=format_datetime(datetime.fromisoformat(a["date"]).replace(hour=16,tzinfo=timezone.utc))
        html="".join(f"<p>{escape(p)}</p>" for p in a["body"])
        items+=f'<item><title>{escape(a["title"])}</title><link>{u}</link><guid isPermaLink="true">{u}</guid><pubDate>{dt}</pubDate><description>{escape(a["body"][0])}</description><content:encoded><![CDATA[{html}]]></content:encoded></item>\n'
    x=f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/"><channel><title>Tremaine McCullough</title><link>{base}</link><description>The law in plain language.</description><language>en-us</language>\n{items}</channel></rss>'
    open(f"{OUT}/feed.xml","w").write(x)
