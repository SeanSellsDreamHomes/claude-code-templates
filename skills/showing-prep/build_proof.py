#!/usr/bin/env python3
"""Renders the SYG 'Proof of Success' page (bifold flip-side) to PDF."""
import base64, pathlib
from weasyprint import HTML

BASE = pathlib.Path(__file__).parent
A = BASE / "assets"

def b64(p): return base64.b64encode((A / p).read_bytes()).decode()
LOGO = b64("syg_lockup.png")

# Reviews: (name, meta, stars, quote) -- trimmed to showing-relevant lines
REVIEWS = [
    ("Tyler B.", "Relocated Florida to LA", 5,
     "Sean had a great lineup of listings, and a booklet of related material, ready for us. Over one weekend we saw an excellent variety of homes that each met our family's criteria."),
    ("Travis Brendle", "Purchased in Valley Glen", 5,
     "Sean was incredibly strategic with our time, lining up strong choices and making every showing count. His instincts were spot on from the very beginning."),
    ("Enid Walton", "Apartment Rental Tenant", 5,
     "Sean K is the best! Awesome at researching properties, caring, and on top of his game. Ask for him!"),
    ("Suzie Dickens", "Sold in Altadena", 5,
     "Sean was instantly so kind, friendly and pleasant. Not only did we feel blessed to find him as an agent, but also as a friend. One of those people you feel lucky to know."),
]

def stars(n): return '<span class="star">&#9733;</span>' * n

cards = "\n".join(f"""
      <div class="card">
        <div class="stars">{stars(r[2])}</div>
        <p class="quote">&ldquo;{r[3]}&rdquo;</p>
        <div class="attr"><span class="name">{r[0]}</span><span class="meta">{r[1]}</span></div>
      </div>""" for r in REVIEWS)

HTML_DOC = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:'CG'; src:url('assets/Cormorant-Regular.ttf'); font-weight:400; }}
@font-face {{ font-family:'CG'; src:url('assets/Cormorant-Medium.ttf'); font-weight:500; }}
@font-face {{ font-family:'CG'; src:url('assets/Cormorant-SemiBold.ttf'); font-weight:600; }}
@font-face {{ font-family:'Script'; src:url('assets/PinyonScript-Regular.ttf'); }}
@font-face {{ font-family:'Grote'; src:url('assets/Inter-Regular.ttf'); font-weight:400; }}
@font-face {{ font-family:'Grote'; src:url('assets/Inter-Medium.ttf'); font-weight:500; }}
@font-face {{ font-family:'Grote'; src:url('assets/Inter-SemiBold.ttf'); font-weight:600; }}
@page {{ size: Letter; margin: 0; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ font-family:'Grote'; color:#231F20; background:#FFFFFF; }}
.page {{ width:8.5in; height:11in; padding:0.55in 0.8in 0.45in; }}
.logo {{ height:66px; display:block; margin:0 auto 0.24in; }}
.eyebrow {{ text-align:center; font-weight:600; letter-spacing:0.3em; font-size:9px;
  text-transform:uppercase; color:#6F5A36; margin-bottom:8px; }}
h1 {{ text-align:center; font-family:'CG'; font-weight:500; font-size:43px; line-height:1; }}
h1 .s {{ font-family:'Script'; font-weight:400; font-size:51px; }}
.subhead {{ text-align:center; font-size:10.5px; color:#463F38; max-width:4.9in;
  margin:14px auto 0; line-height:1.55; }}
.rule {{ width:40px; height:1px; background:#A5937B; margin:15px auto 4px; }}

.grid {{ margin-top:20px; display:grid; grid-template-columns:1fr 1fr;
  column-gap:18px; row-gap:16px; align-items:stretch; }}
.card {{ background:#FFFFFF; border:1.5px solid #D6CCBA; padding:22px 24px 18px;
  display:flex; flex-direction:column; }}
.stars {{ margin-bottom:14px; line-height:1; }}
.star {{ color:#C39A4E; font-size:15px; letter-spacing:3px; }}
.quote {{ font-family:'CG'; font-weight:500; font-size:16px; line-height:1.4;
  color:#2b2723; }}
.attr {{ margin-top:16px; padding-top:12px; border-top:1px solid #EFE9DD; }}
.attr .name {{ display:block; font-weight:600; font-size:10px; letter-spacing:0.14em;
  text-transform:uppercase; color:#231F20; }}
.attr .meta {{ display:block; font-size:9px; letter-spacing:0.1em; text-transform:uppercase;
  color:#6F5A36; margin-top:4px; }}

.stats {{ margin-top:22px; display:flex; justify-content:center; background:#231F20;
  color:#F6F2EA; padding:17px 0; }}
.stat {{ text-align:center; padding:0 30px; }}
.stat + .stat {{ border-left:1px solid #4a443d; }}
.stat .num {{ font-family:'CG'; font-weight:500; font-size:28px; line-height:1; }}
.stat .lbl {{ font-size:7.5px; letter-spacing:0.2em; text-transform:uppercase;
  color:#b7afa0; margin-top:6px; }}

.footer {{ margin-top:20px; text-align:center; }}
.footer .name {{ font-family:'CG'; font-weight:600; font-size:16px; letter-spacing:1.5px; }}
.footer .contact {{ font-size:9px; letter-spacing:0.07em; color:#5c564f; margin-top:5px; }}
.disc {{ margin-top:12px; text-align:center; font-size:6.3px; color:#5C544A;
  line-height:1.45; letter-spacing:0.02em; max-width:6in; margin-left:auto; margin-right:auto; }}
</style></head><body>
  <div class="page">
    <img class="logo" src="data:image/png;base64,{LOGO}">
    <div class="eyebrow">Proof of Success</div>
    <h1>A Forever <span class="s">Client</span></h1>
    <div class="subhead">One of the most reviewed real estate teams on the Westside of Los Angeles &mdash;
      with over 1,385 five-star reviews across Zillow, Google, and Yelp.</div>
    <div class="rule"></div>
    <div class="grid">{cards}</div>
    <div class="stats">
      <div class="stat"><div class="num">875</div><div class="lbl">Zillow &middot; 5.0</div></div>
      <div class="stat"><div class="num">424</div><div class="lbl">Google &middot; 5.0</div></div>
      <div class="stat"><div class="num">86</div><div class="lbl">Yelp &middot; 4.7</div></div>
    </div>
    <div class="footer">
      <div class="name">SEAN P. KINCAID</div>
      <div class="contact">323.977.7050 &nbsp;&middot;&nbsp; sean@stephanieyounger.com &nbsp;&middot;&nbsp; DRE 02228607</div>
    </div>
    <div class="disc">All material is intended for informational purposes only and is compiled from sources deemed
      reliable but is subject to errors and omissions. This is not intended to solicit property already listed. Equal Housing Opportunity.</div>
  </div>
</body></html>"""

out = BASE / "Proof_of_Success.pdf"
HTML(string=HTML_DOC, base_url=str(BASE)).write_pdf(str(out))
print("wrote", out)
