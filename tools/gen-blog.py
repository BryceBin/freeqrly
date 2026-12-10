#!/usr/bin/env python3
"""Generate the 2 SEO blog posts for FreeQrly."""
import math
import os
import re

SITE = os.path.dirname(os.path.abspath(__file__)) + "/.."

HEADER = '''<div id="siteHeader"></div>
<script src="/assets/js/site-header.js?v=b3y-20261102"></script>
<script src="/assets/js/acct-menu.js?v=b3y-20261102"></script>
<script src="/assets/js/subpage-header.js?v=b3y-20261102"></script>'''

THEME_JS = ''

POSTS = [
 dict(
  slug="do-qr-codes-expire",
  cta=dict(title="Try it yourself — free", text="Everything in this article works in the FreeQrly studio right now. Static codes, all 17 content types, PNG and SVG export.", href="/#studio", btn="Open the studio"),
  title="Do QR Codes Expire? No — But Paid Ones Can Die | FreeQrly",
  desc="Do QR codes expire? Static codes never expire — the pattern holds your link forever. What actually stops working is paid dynamic codes when the subscription ends.",
  h1="Do QR codes <span class='hl hl-mint'>expire</span>?",
  lede="Short answer: no — at least, not the kind you make here. The longer answer is worth knowing before you print a thousand of them.",
  date="October 13, 2026", updated="November 3, 2026", dateModified="2026-11-03",
  mascot="privacy",
  body="""<p>Short answer: no — at least, not the kind you make here. A static QR code cannot expire, because there is no clock inside those little squares. A static code is just your link, drawn as a pattern. As long as the link works, the code works — print it today, scan it in ten years. What actually stops working is something else wearing the same name: a paid dynamic code whose subscription has ended, a link that has been deleted, or a print damaged beyond reading. Each of those failures needs a different fix, and only one of them is a reason to buy anything.</p>
<p>The confusion is understandable, because the warning usually arrives next to a pricing page: “free QR codes expire!” What expires in that sentence is rarely the code. It is the free trial, the subscription, or the vendor's willingness to keep redirecting your scans for free.</p>

<h2>Then why do people say QR codes expire?</h2>
<p>Three different things get tangled together:</p>
<ul>
<li><strong>Dynamic codes die when you stop paying.</strong> Many “free” generators actually make <em>dynamic</em> codes: instead of your link, the pattern holds a short URL on <em>their</em> server, which redirects to your link. Stop paying, and they switch the redirect off. Your code is not expired — it has been taken hostage.</li>
<li><strong>Links rot; codes do not.</strong> If the page behind the code is deleted, scanning leads nowhere. That is the destination dying, not the code. A QR code pointing at a dead link is a perfectly healthy code with nothing to say.</li>
<li><strong>Trial accounts get deactivated.</strong> Some services tie your codes to an account, then nudge you toward a subscription. The code did not expire — the account did.</li>
</ul>
<p>There is a fourth case that looks like expiry but is not the pattern's fault: codes issued by someone else's system. A boarding pass, ticket, or one-time login code can stop working because the issuer invalidates the session, ticket, or booking behind it. The pattern is still readable; the system behind it has withdrawn permission. That is a property of tickets and logins, not of QR codes in general.</p>

<h2>A pattern with no clock in it</h2>
<p>The QR code was developed in 1994 by DENSO WAVE to overcome the limits of barcodes on factory lines: the barcodes then in use could hold only about 20 alphanumeric characters, while parts tracking needed far more. The QR code that replaced them could store up to about 7,000 characters and was released with open patents and specifications, so anyone could use it. The format was designed as a way to carry data, not as a service with an account or a renewal date. The current edition of its standard, ISO/IEC 18004:2024, specifies the symbology, encoding, and error-correction rules — and it contains no timer, no licence check, and no expiry date, because a printed pattern has nowhere to store one and no one to report to.</p>
<p>That is why the FreeQrly angle is a consequence of the design, not a marketing claim. Every static code made here is free, and yours — no account, no redirect server, nothing to cancel. There is simply no mechanism by which it could expire. Paper can fade, tear, or be thrown away, but it cannot be switched off remotely.</p>

<h2>Static vs. dynamic, in one paragraph</h2>
<p>A <strong>static</strong> code encodes the destination directly: <code>WIFI:T:WPA;S:MyCafe;P:secret;;</code> or <code>https://your-site.com/menu</code>. Nothing to maintain, nothing to bill. A <strong>dynamic</strong> code encodes a redirect on someone's server, which lets the owner change the destination later and count scans. Useful for marketing campaigns — and a subscription for as long as the code must keep working. The full comparison, with the cases where each wins, is in <a href="/blog/static-vs-dynamic-qr-codes/">static vs dynamic QR codes</a>.</p>

<blockquote>Rule of thumb: if the destination will never change — your WiFi, your business card, your restaurant menu — static is not the cheap option. It is the <em>correct</em> option.</blockquote>

<h2>What actually stops a code: a diagnostic table</h2>
<table>
<tr><th>What you see on scanning</th><th>What actually failed</th><th>Fix</th></tr>
<tr><td>Nothing happens, on every phone</td><td>Print: too small, low contrast, damaged, or no quiet zone</td><td>Reprint larger, darker, with a clear margin; test a proof first</td></tr>
<tr><td>Code scans, but the page is missing</td><td>Link rot: page deleted, site moved, domain lapsed</td><td>Restore the page, or repoint a dynamic code; a static code needs a reprint</td></tr>
<tr><td>Code scans to a vendor upgrade or ad page</td><td>Subscription or trial ended; vendor switched the redirect off</td><td>Renew with that vendor, or replace the code with a static one</td></tr>
<tr><td>Code scans, then stops after many scans</td><td>Scan cap on a free dynamic plan</td><td>Upgrade, or replace with a code that has unlimited scans</td></tr>
<tr><td>Code scans on one phone, not another</td><td>Marginal print quality or a damaged finder square</td><td>Reprint larger and cleaner; do not rely on one phone's success</td></tr>
</table>

<h2>Steps: find out which failure you have</h2>
<ol>
<li><strong>Open the destination directly.</strong> Type the link into a browser, without scanning. If the page itself is missing, the code is innocent: restore the page, or, for a dynamic code, repoint it. If the page loads, the problem is the code, print, or redirect.</li>
<li><strong>Scan a printed proof on two phones.</strong> One iPhone and one Android if you can. If neither reads it, suspect size, contrast, damage, or a cropped quiet zone. If only one reads it, the print is marginal — reprint larger rather than trusting the phone that worked.</li>
<li><strong>Read the scan preview, not just the result.</strong> Before tapping, look at the URL your phone shows. A short vendor domain where you expected your own means a dynamic redirect is in the middle. A vendor upgrade page means the redirect has been switched off. A strange domain means a sticker or spoof, not an expiry.</li>
<li><strong>Check the account and plan behind a dynamic code.</strong> Log in to the creating account and check whether the plan is active, the code is within its scan allowance, and the code has not been deleted. Deleting a dynamic code stops its printed copies at once, on any vendor, because the redirect is removed.</li>
<li><strong>Fix the right layer.</strong> Print problem: reprint. Dead page: restore the page. Dead redirect: renew, or replace the code with a static code pointing at a page you control.</li>
</ol>

<h2>What actually goes wrong with printed codes</h2>
<p>Since expiry is not a thing, watch for these instead:</p>
<ul>
<li><strong>Print too small.</strong> As a rule of thumb, keep codes at least 2 × 2 cm with a quiet margin. Tiny codes on business cards are a common scan failure. The full sizing guidance, including distance, is in the <a href="/blog/qr-code-print-size-guide/">QR code print size guide</a>.</li>
<li><strong>Low contrast.</strong> Dark ink on a light background. That champagne-on-cream wedding code is beautiful and unreadable.</li>
<li><strong>Damage.</strong> Outdoor codes fade and scratch. Higher error correction helps: FreeQrly defaults to level M and bumps it automatically when you add a logo. At the High level in ISO/IEC 18004, up to about 30% of codewords can be restored — codewords, not visible area, so “30% damage” misleads. A small scratch over a finder square, the large corner square the scanner uses to locate the code, can stop a scan even when most of the pattern looks intact.</li>
<li><strong>No quiet zone.</strong> The blank margin around the code, at least 4 modules wide on all four sides under ISO/IEC 18004, is part of the code. Text or design crowded into it makes scanners fail to find the edges at all.</li>
<li><strong>Link changes.</strong> Moving your site? The old code still points at the old URL. Keep a list of where each code lives — or use a <a href="/dynamic-qr-code/">dynamic code</a> and repoint it instead of reprinting. Full checklist: <a href="/blog/why-is-my-qr-code-not-working/">why your QR code is not working</a>.</li>
</ul>

<h2>Scenarios: which codes should outlive their maker</h2>
<h3>A business card</h3>
<p>A business card is printed once and handed out for years. A static code holding a contact card or personal page is the right call: no account to maintain, no redirect to keep paying for, and no one who can switch it off. If the job title changes, the card is reprinted anyway, so the code's frozen destination costs nothing.</p>
<h3>A wedding invitation</h3>
<p>Invitations go out months before the day, and guests keep them on fridges long after. A static code to an RSVP page you control will still work when the thank-you notes go out, provided the page stays up. A dynamic code also works, but only if someone still minds the account in a year's time — for a one-day event, permanence beats editability. See <a href="/blog/wedding-rsvp-qr-code/">wedding RSVP QR codes</a> and <a href="/blog/free-qr-codes-that-dont-expire/">free QR codes that don't expire</a>.</p>
<h3>A restaurant menu or a shop window</h3>
<p>Here the choice splits on one question: does the destination change? A menu page you update in place needs only a static code pointing at that page — update the page, not the code. A menu that moves platforms, or a window offer that changes monthly, earns a dynamic code, because reprinting a window sign every month is the expensive option. See <a href="/blog/qr-codes-for-restaurants/">QR codes for restaurants</a>.</p>
<h3>A campaign poster with a deadline</h3>
<p>A poster is the classic dynamic case: it must print before the landing page is final, and later it can point at a recap or waiting list. But it is also where the subscription trap bites hardest, because the poster may still be on walls months after the campaign budget is gone. Before printing a campaign code on any vendor, read what that vendor does when the plan ends, and consider pointing, statically, at a campaign page you own instead.</p>
<h3>Packaging sold for years</h3>
<p>Packaging is the longest-lived print of all, and the worst place for a subscription-dependent code. A static code to a product page you control survives staff changes and budget cycles, because nothing about it needs renewing. A dynamic code on packaging is justified only when the destination genuinely must change over the product's life, and when someone owns keeping that account alive for the product's whole shelf life.</p>

<h2>The honest comparison: what vendors actually say</h2>
<p>Every vendor describes its own expiry behaviour on its pricing or FAQ page, and those pages are the only fair source for a comparison. The figures below are each vendor's own statements, checked on 3 November 2026. Prices and limits change, so check the vendor's page before you print anything that has to last — and read the free tier, not the headline.</p>
<table>
<tr><th>Vendor, free plan, as stated by the vendor</th><th>Free dynamic codes</th><th>Free scan limit</th><th>What the vendor says happens when a plan ends</th></tr>
<tr><td>FreeQrly, free account</td><td>20, currently unlimited during the limited-time promotion</td><td>Unlimited scans</td><td>Static codes never expire and need no account; deleting a dynamic code stops its printed copies and frees the slot</td></tr>
<tr><td><a href="/freeqrly-vs-qr-tiger/">QR TIGER</a>, freemium plan</td><td>3</td><td>500 scans per code</td><td>Paid codes have unlimited scans while the subscription is valid; “If your plan expires, it will stop working”; static codes are stated to never expire</td></tr>
<tr><td><a href="/freeqrly-vs-qr-code-generator/">The QR Code Generator</a>, free plan</td><td>2</td><td>The free allowance is the 2 codes</td><td>After a trial ends, 2 codes remain active but display ads; on its parent platform Uniqode, trial codes become inactive without a paid plan</td></tr>
</table>
<p>Three patterns in that table are worth learning to spot. First, a scan cap is a second expiry: a free code capped at 500 scans dies from popularity, not from age, at the worst possible moment — when the campaign is working. Second, a trial is a calendar: codes made during a trial may keep working, keep working with advertisements, or stop entirely, depending on the vendor, and the vendor's pricing or FAQ page, not the sales page, is where the distinction lives. Third, “unlimited scans” on a paid plan means unlimited while the subscription is valid — a fair deal for a live campaign, a poor deal for a permanent sign.</p>
<p>FreeQrly's own position: a static code has no account and no redirect, so there is nothing to expire or renew. A dynamic code is free on a free account with unlimited scans, editable after printing, and counted in the Dashboard. Deleting one stops it permanently, because the redirect is removed — so delete only codes with no printed copy left in circulation.</p>

<h2>A safety note the expiry debate usually skips</h2>
<p>A code that scans is not necessarily a code you should trust. In a consumer alert dated 6 December 2023, the US Federal Trade Commission warned that scammers place their own QR stickers over real codes on parking meters, and send QR codes in unexpected messages inventing urgent reasons to scan — a missed delivery, an account problem, a password that must be changed. A scammer's code can lead to a spoofed site or to malware. The FTC's advice is the best habit: inspect the URL preview before opening a code in an unexpected place, look for misspellings or a switched letter, and do not scan a code from an unexpected message urging immediate action — contact the company through a number or site you already know instead. For your own codes, check the preview after every edit.</p>

<h2>The FreeQrly angle, and the choice that follows</h2>
<p>Every static code made here is free, and yours — no account, no redirect server, nothing to cancel. There is simply no mechanism by which it could expire. That is just how static codes work when nobody inserts themselves in the middle. Dynamic codes are a different, honest trade: sign in free, get 20 codes (currently unlimited during the limited-time promotion), edit them after printing, and see their statistics, with unlimited scans — dependence on a redirect and an account, in exchange for editability and measurement.</p>
<p>So the question before printing is not “will this code expire?” but “what could stop this code, and who controls it?” If the answer is “nothing, because the destination is in the pattern and the page is mine,” print static and stop worrying. If the answer is “the destination will change, and I will be here to change it,” print dynamic, keep the account, and keep the list of where each code lives. If the answer is “a vendor's subscription, and I am not sure I will renew it,” do not print that code on anything meant to last — point a static code at a page you own instead. Start with a static code in the <a href="/">free generator</a>, or, when the destination must stay editable, with <a href="/blog/how-to-create-a-dynamic-qr-code/">how to create a dynamic QR code</a> and the <a href="/dynamic-qr-code/">dynamic QR code generator</a>. Already printed and need to fix a link? <a href="/blog/how-to-edit-a-qr-code-after-printing/">How to edit a QR code after printing</a> explains the two-minute fix — for dynamic codes, at least.</p>""",
  faq=[
  ('Do free QR codes expire?', 'No, if they are static. A free static QR code lasts as long as the link it points to. Codes that stop working are usually dynamic codes tied to a paid subscription — the vendor switches the redirect off when you stop paying — or codes pointing at a deleted page.'),
  ('Can a QR code stop working?', 'Yes, but not from expiry. The usual causes are: the destination page was deleted, the code was printed too small or with low contrast, it got physically damaged, its quiet zone was cropped, or a dynamic plan ended or hit a scan cap.'),
  ('How long do static QR codes last?', 'Indefinitely, as long as the destination still works. The pattern encodes your data directly with no server involved, so there is nothing to maintain or renew.'),
  ('What happens to paid dynamic codes when a subscription ends?', "It depends on the vendor, and the vendor's own FAQ page is the source to check. <a href=\"/qr-tiger-alternative/\">QR TIGER's FAQ</a> says paid codes have unlimited scans while the subscription is valid and 'If your plan expires, it will stop working.' <a href=\"/freeqrly-vs-qr-code-generator/\">The QR Code Generator</a> says that after a trial ends, 2 codes remain active but display ads, while on its parent platform Uniqode trial codes become inactive without a paid plan."),
  ('Can a scan limit stop a QR code?', "Yes, on vendors that cap free dynamic scans. QR TIGER's freemium plan, as stated on its own subscription page, gives 3 dynamic codes with a 500 scan limit each. A code that hits its cap stops serving its destination even though the pattern is undamaged. FreeQrly dynamic codes have unlimited scans."),
  ('Does damage kill a QR code?', 'Not always. Error correction can rebuild missing data: at the High level in ISO/IEC 18004, up to about 30% of codewords can be restored. That counts codewords, not visible area — a small scratch over a corner finder square can stop a scan even when most of the pattern looks intact.'),
  ('How do I tell a dead link from a dead subscription from a bad print?', "Open the destination directly in a browser; scan a printed proof on two phones; read the scan preview URL before tapping; and, for a dynamic code, check the creating account's plan and scan allowance. Each check points at a different layer, and each layer has a different fix."),
  ('Should a permanent sign or packaging use static or dynamic?', "Static, if the destination is fixed. A static code to a page you control needs no account and no renewal, so it survives staff changes and budget cycles. Use dynamic only when the destination genuinely must change and someone will keep the account alive for the code's whole life."),
],
  sources=[
  ('http://www.iso.org/standard/83389.html', 'ISO/IEC 18004:2024', 'Retained from the original post. The QR Code symbology specification, Edition 4, published August 2024. Defines the four error-correction levels (L 7%, M 15%, Q 25%, H 30% of codewords) and the 4-module quiet zone.'),
  ('https://www.denso-wave.com/en/adcd/info/detail__190808_01.html', 'DENSO WAVE: 25th Anniversary of the QR Code', 'Published 8 August 2019. Supports: QR Code developed in 1994; barcodes then in use could hold only about 20 alphanumeric characters; QR Code could store up to about 7,000 characters; released with open patents and specifications.'),
  ('https://www.qrcode-tiger.com/faq', 'QR TIGER FAQ', "Vendor's own FAQ page, accessed 2026-11-03 (no publication date shown on the page). Supports: 3 free dynamic codes with a 500 scan limit each; paid dynamic codes have unlimited scans while the subscription is valid; 'If your plan expires, it will stop working'; free static codes are unlimited and never expire."),
  ('https://www.qrcode-tiger.com/software-subscription', 'QR TIGER Subscription Plan Management', "Vendor's own subscription page, accessed 2026-11-03 (no publication date shown on the page). Supports: freemium plan with 3 dynamic codes at a 500 scan limit each; Regular US$7 with 12 dynamic codes; Advanced US$16 with 200; Premium US$37 with 600; Professional US$89 with 1,200."),
  ('https://www.the-qrcode-generator.com/pricing?lng=en&signup_source=custom-qr-code_explore_plans', 'The QR Code Generator (TQRCG) Pricing', "Vendor's own pricing page, accessed 2026-11-03 (no publication date shown on the page). Supports: Free plan with 2 dynamic codes and unlimited static codes; after a free trial ends, 2 dynamic codes remain active but display ads; on Uniqode, trial codes become inactive without a paid plan."),
  ('https://consumer.ftc.gov/consumer-alerts/2023/12/scammers-hide-harmful-links-qr-codes-steal-your-information', 'FTC: Scammers hide harmful links in QR codes to steal your information', 'Consumer alert dated 6 December 2023. Supports: scammers covering QR codes on parking meters with their own codes; QR codes sent in unexpected messages inventing urgent reasons to scan; advice to inspect the URL preview and look for misspellings or a switched letter.'),
],
 ),
 dict(
  slug="static-vs-dynamic-qr-codes",
  title="Static vs Dynamic QR Codes: Free Forever or a Subscription? | FreeQrly",
  desc="Static codes are free forever: no sign-up, no watermark, no expiry. Dynamic codes are editable and trackable — FreeQrly gives you 20 free (currently unlimited) with scan stats. Here is how to choose.",
  h1="Static vs <span class='hl hl-blush'>dynamic</span> QR codes",
  lede="One of them is free forever. The other is a subscription. Here's how to tell which one you actually need.",
  date="October 13, 2026",
  mascot="faq",
  body="""
<p>Every QR code generator wants to have the same conversation with you: <em>have you considered dynamic?</em> Before you answer, it helps to know what the two kinds actually are — and why the industry pushes one of them so hard.</p>

<h2>The difference, without the sales pitch</h2>
<p>A <strong>static QR code</strong> contains your destination directly. Scan it and your phone reads the WiFi password, the vCard, or the URL straight out of the pattern. No middleman, no server, no account.</p>
<p>A <strong>dynamic QR code</strong> contains a short link on the vendor's server. Scan it, your phone visits their server, and their server redirects you to the real destination. Because the destination lives on their server, the vendor can change it later — and count every scan.</p>
<p>That's the entire difference. Everything else is consequences.</p>

<h2>Static vs dynamic at a glance</h2>
<table>
<tr><th></th><th>Static code</th><th>Dynamic code</th></tr>
<tr><td><strong>Where the destination lives</strong></td><td>In the pattern itself</td><td>On the vendor's server, behind a short link</td></tr>
<tr><td><strong>Edit after printing</strong></td><td>No — print a new code</td><td>Yes — change the destination any time</td></tr>
<tr><td><strong>Scan statistics</strong></td><td>None — scans are silent</td><td>Counts and more, from the vendor</td></tr>
<tr><td><strong>Account needed</strong></td><td>No</td><td>Yes — a free account at minimum</td></tr>
<tr><td><strong>Cost</strong></td><td>Free forever</td><td>Free up to a limit, then a subscription</td></tr>
<tr><td><strong>Expiry</strong></td><td>Never — as long as the link works</td><td>Lives as long as the account and plan do</td></tr>
<tr><td><strong>Privacy</strong></td><td>Scans touch nothing but the destination</td><td>Every scan pings the vendor's server</td></tr>
</table>

<h2>When dynamic actually makes sense</h2>
<ul>
<li><strong>You run campaigns.</strong> A poster goes to print next week but the landing page isn't final. Dynamic lets you point it somewhere now and fix it later.</li>
<li><strong>You need scan analytics.</strong> How many people scanned, from where, on what. Static codes are silent; dynamic codes report home.</li>
<li><strong>You A/B test destinations.</strong> Swap the link behind a printed code without reprinting.</li>
</ul>

<h2>When static wins</h2>
<ul>
<li><strong>The destination won't change.</strong> WiFi passwords, business cards, app download links, restaurant menus, museum labels. Most QR codes in the wild are like this.</li>
<li><strong>You don't want a subscription.</strong> Dynamic means paying forever — stop, and the codes die. Static is a one-time act.</li>
<li><strong>Privacy matters.</strong> Every dynamic scan pings the vendor's server. Static scans touch nothing but the destination.</li>
</ul>

<blockquote>Here's the uncomfortable bit: most generators push dynamic because it's recurring revenue, not because you need it. If someone's "free" code requires an account, you're looking at a dynamic code with a trial timer.</blockquote>

<h2>A quick decision guide</h2>
<style>
.prose .qr-fig{background:#fff;border:1px solid #E8E0CE;border-radius:20px;padding:40px 44px;margin:36px 0}
.prose .qr-fig-eyebrow{font-size:12px;letter-spacing:2.5px;font-weight:bold;color:#8a6a1d;margin:0 0 12px}
.prose .qr-fig-title{font-size:28px;line-height:1.25;font-weight:bold;color:#1E2A32;margin:0 0 6px;letter-spacing:-.2px}
.prose .qr-fig-sub{font-size:15px;color:#666;line-height:1.7;margin:0 0 8px}
.prose .qr-fig-rule{width:48px;height:3px;background:#D9A441;margin:16px 0 28px}
.prose .qr-fig-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.prose .qr-fig-scroll svg{display:block;width:100%;min-width:620px;height:auto}
.prose .qr-fig-foot{font-size:13px;color:#777;line-height:1.7;margin:26px 0 0}
@media (max-width:640px){.prose .qr-fig{padding:24px 20px}.prose .qr-fig-title{font-size:22px}}
</style>
<figure class="qr-fig">

    <p class="qr-fig-eyebrow">FLOWCHART</p>
    <div class="qr-fig-title">Which code do I need?</div>
    <p class="qr-fig-sub">Two questions decide it.</p>
    <div class="qr-fig-rule"></div>
    <div class="qr-fig-scroll"><svg viewBox="0 0 860 520" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">
      <defs>
        <marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
          <path d="M0,0 L9,3 L0,6 Z" fill="#2F4A62"/>
        </marker>
      </defs>
      <g font-size="17">
        <rect x="170" y="20" width="260" height="52" rx="26" fill="#2F4A62"/>
        <text x="300" y="53" text-anchor="middle" fill="#fff" font-weight="bold">Choosing a code?</text>
        <line x1="300" y1="72" x2="300" y2="108" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <polygon points="300,112 450,165 300,218 150,165" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="158" text-anchor="middle" fill="#1E2A32" font-weight="bold">Will the link change?</text>
        <text x="300" y="182" text-anchor="middle" fill="#666" font-size="14">unfinalized URLs, future edits</text>
        <line x1="450" y1="165" x2="552" y2="165" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="498" y="152" text-anchor="middle" fill="#999" font-size="13">YES</text>
        <rect x="560" y="133" width="260" height="64" rx="12" fill="#D9A441"/>
        <text x="690" y="160" text-anchor="middle" fill="#1E2A32" font-weight="bold">Dynamic</text>
        <text x="690" y="183" text-anchor="middle" fill="#444" font-size="13">this is what it's for</text>
        <line x1="300" y1="218" x2="300" y2="254" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="244" fill="#999" font-size="13">NO</text>
        <polygon points="300,258 450,311 300,364 150,311" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="304" text-anchor="middle" fill="#1E2A32" font-weight="bold">Do you need scan counts?</text>
        <text x="300" y="328" text-anchor="middle" fill="#666" font-size="14">reports for a client, or yourself</text>
        <line x1="450" y1="311" x2="552" y2="311" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="498" y="298" text-anchor="middle" fill="#999" font-size="13">YES</text>
        <rect x="560" y="279" width="260" height="64" rx="12" fill="#D9A441"/>
        <text x="690" y="306" text-anchor="middle" fill="#1E2A32" font-weight="bold">Dynamic</text>
        <text x="690" y="329" text-anchor="middle" fill="#444" font-size="13">stats included</text>
        <line x1="300" y1="364" x2="300" y2="400" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="390" fill="#999" font-size="13">NO</text>
        <rect x="130" y="404" width="340" height="64" rx="12" fill="#2F4A62"/>
        <text x="300" y="431" text-anchor="middle" fill="#fff" font-weight="bold">Static</text>
        <text x="300" y="454" text-anchor="middle" fill="#cfd8de" font-size="13">WiFi · business cards · menu pages</text>
      </g>
    </svg></div>
    <p class="qr-fig-foot">Menu that changes seasonally? Still static — point it at your menu page and update the page, not the code.</p>
</figure>
<ul>
<li>WiFi for guests? <strong>Static.</strong></li>
<li>Contact details on a business card? <strong>Static.</strong></li>
<li>Menu that changes seasonally? <strong>Static</strong> — point it at your menu page and update the page, not the code.</li>
<li>Billboard for a product launch with unfinalized URLs? <strong>Dynamic</strong> — this is what it's for.</li>
<li>Need to report scan counts to a client? <strong>Dynamic.</strong></li>
</ul>

<h2>Where FreeQrly stands</h2>
<p>FreeQrly makes both. Static codes are free, unlimited, no account — and cover most everyday needs. Dynamic codes are free too: sign in (email, Google, or GitHub) and you get 20 free dynamic codes (currently unlimited during the limited-time promotion) with scan stats. <a href="/blog/how-to-create-a-dynamic-qr-code/">How to create one</a>, <a href="/blog/how-to-edit-a-qr-code-after-printing/">how to edit after printing</a>, and <a href="/blog/dynamic-qr-code-statistics/">what the stats tell you</a>. <a href="/dynamic-qr-code/">Make your first dynamic code</a> — free to start.</p>
""",
  faq=[
    ("What is the difference between static and dynamic QR codes?",
     "A static QR code encodes the destination directly in the pattern — free forever, uneditable. A dynamic QR code encodes a redirect on the vendor's server, so the destination can be changed later and scans can be tracked — but it requires an ongoing subscription."),
    ("Do I need a dynamic QR code?",
     "Probably not. If your destination won't change — WiFi, business cards, fixed links — static is the right choice. You need dynamic only for editable destinations or scan analytics, typically in marketing campaigns."),
    ("Why do free QR code generators push dynamic codes?",
     "Because dynamic codes require their server, which justifies a subscription. Many 'free' generators create dynamic codes tied to a trial — the code stops working when the trial ends."),
  ],
  sources=[
    ("https://www.qrcode-generator.com/", "QR Code Generator", "Free tool and PRO plans"),
    ("https://www.qrcode-tiger.com/software-subscription", "QR Tiger pricing", "Free plan and paid plan limits"),
  ],
 ),
]


POSTS += [{'body': """<p><strong>The short answer: point your phone's camera at the code, wait for the preview, read it, and tap it.</strong> No app to install, no account to create, no photo to take. Every modern iPhone and Android phone reads QR codes with the camera it already has, and the whole job takes a few seconds once you know the rhythm: frame the whole code, hold still, read the preview, tap. This guide covers what each kind of code does, what your phone asks along the way, the safety habit that matters most, and a fault chain for the moment nothing happens.</p>

<p>Start by recognising what you are looking at. A QR code is the square pattern with three large corner squares; those corners are the reader's landmarks, and a pattern without them is not a QR code at all — it may be an ordinary barcode, a proprietary mark, or a decorative pattern, and no QR reader will read it. A genuine QR code can hold several kinds of content, and knowing which kind you have scanned changes what you should expect next. A link opens a page, a Wi-Fi code offers a network, a contact code offers a person to save, a text code shows words, an event code offers a calendar entry, and a payment or ticket code opens an app or checkout. Your phone's preview tells you which kind it is before anything happens.</p>

<h2>What a scan gives you, by code type</h2>
<table>
<tr><th>Code holds</th><th>After the preview, expect</th><th>Check before you confirm</th></tr>
<tr><td>A web link</td><td>A browser page</td><td>The domain matches the sign or sender</td></tr>
<tr><td>Wi-Fi details</td><td>A prompt to join a network</td><td>The network name matches the sign</td></tr>
<tr><td>Contact details</td><td>A prompt to save a contact</td><td>The name and organisation look right</td></tr>
<tr><td>Plain text</td><td>The text itself, with a copy option</td><td>Nothing to confirm — just read it</td></tr>
<tr><td>An event</td><td>A prompt to add it to your calendar</td><td>Date, time, and place match the invitation</td></tr>
<tr><td>A payment or ticket</td><td>An app, a checkout, or a validation screen</td><td>Merchant or event name, and the amount</td></tr>
</table>

<h2>The steps, from code to destination</h2>
<ol>
<li><strong>Frame the whole code.</strong> Open the built-in Camera app and hold the phone so the entire square, including the blank margin around it, sits inside the frame. You do not need to press the shutter button. If part of the code is cut off, pull back until all four corners are visible.</li>
<li><strong>Hold still and let the camera focus.</strong> Give the camera a second to settle; a moving phone produces a blurred pattern.</li>
<li><strong>Read the preview.</strong> A link, a network name, or an action appears on screen. Read it fully before you tap — the domain, not just the first words. This step is the safety habit, and it is covered in detail below.</li>
<li><strong>Tap to open, and answer the confirmation.</strong> Tapping opens the destination; read any confirmation the same way, as a second preview.</li>
<li><strong>If nothing appears, work the fault chain.</strong> Do not keep pointing and hoping. The ordered checks below separate a phone problem from a light problem from a code problem in about a minute.</li>
<li><strong>If the code is already on your own screen, read the image instead.</strong> Screenshot the code, or save the image, and read it from the image (Photos on iPhone, Google Photos with Lens on Android). The full version is <a href="/blog/scan-qr-code-from-image/">the guide to scanning a QR code from a picture</a>.</li>
</ol>

<h2>Before you tap: permissions and confirmations</h2>
<p>Scanning asks very little of you, and that is part of its appeal — but the few things it does ask deserve attention. A browser-based scanner may ask for camera permission the first time; allow it while using the page, and revoke it afterwards. It does not need your photos, contacts, or location, and any such request is a reason to stop.</p>
<p>After the preview, confirmations follow the code type. A Wi-Fi code asks you to join a network — check the name against the sign before you join, since a rogue network with a plausible name is a real trick, and joining the wrong network is worse than failing to join the right one. A contact code asks you to save a person, and an app code asks you to open an app — check both against what you expected. A download should make you pause: a file is a larger commitment than a page. And a login form reached from a public code deserves a second look before any password goes near it.</p>

<h2>Scenarios: the same rhythm, different stakes</h2>
<p><strong>Menus, posters, and timetables</strong> are the lowest-stakes scans, and the rhythm is at its simplest: frame, preview, tap. Failures here are usually physical: tilt for glare, step closer for size, add light for darkness. <strong>Tickets and check-ins</strong> are higher-stakes because they are time-sensitive and often single-use. Have the code ready before you reach the queue, and scan promptly if it refreshes.</p>

<h2>The safety habit, in full</h2>
<p>A QR code hides its destination by design. You cannot read a URL from looking at the pattern, which is exactly why a code is such an effective vehicle for a link you would never tap if you could see it. The defence is not to avoid codes — it is to read the preview, every time, and to treat the preview as a decision, not a formality. The United States Federal Trade Commission warned about this pattern in a consumer alert dated December 6, 2023: scammers cover genuine codes with their own stickers — on parking meters, for example — or send codes in unexpected messages, and a scanned code can lead to a spoofed site that looks real, where anything entered can be stolen, or to malware. The FTC's advice in that alert is the same habit this guide recommends: inspect the URL before opening it, look for misspellings or a switched letter in a familiar name, and do not scan a code in an unexpected message, especially one urging immediate action.</p>
<p>Turn that advice into three checks: the domain, letter for letter, matches the business or sign in front of you; the code shows no tampering, such as a sticker pasted over another code; and the context fits — you expected this code, in this place, for this purpose. Failing any one of those checks is enough to stop. A preview showing only a shortened link hides the final destination just as thoroughly as the code itself did; if you do not recognise the sender, that is a reason to stop, not to tap and find out.</p>

<h2>When nothing happens: the fault chain, in order</h2>
<p>Work through this chain in order. Each step takes seconds, and the order matters: it moves from the cheapest fixes to the most conclusive test, so you stop as soon as you find the fault instead of trying everything at random. The phone-specific versions of these steps — the exact toggles and shortcuts on iPhone, Pixel, and Samsung — are in <a href="/blog/how-to-scan-qr-code-on-phone/">the phone scanning guide</a>; this chain is the logic that sits underneath them.</p>
<ol>
<li><strong>Frame.</strong> Is the whole code, including its quiet margin, inside the frame? Pull back until all four corners are visible. A code cropped by the frame's edge is the most common cause of silence.</li>
<li><strong>Mode.</strong> Use the normal photo view, not portrait or video, or use your phone's dedicated scanner shortcut.</li>
<li><strong>Setting.</strong> A toggle switched off by an update looks exactly like a broken code; check your camera settings first.</li>
<li><strong>Focus and steadiness.</strong> Hold steady and move slowly closer or farther until the pattern sharpens.</li>
<li><strong>Light.</strong> Add light in a dark room, remove glare in a bright one, and tilt slightly for a code behind glass.</li>
<li><strong>Lens.</strong> Is the lens clean? Wipe it with a soft cloth. A smudged lens blurs every code equally, which is why a dirty lens is so often mistaken for a bad print.</li>
<li><strong>Code integrity.</strong> Are the corner squares intact, the contrast dark-on-light, and the code free of damage, fading, or a distorting curve?</li>
<li><strong>Size and distance.</strong> Is the code large enough for the distance? Per the <a href="/blog/qr-code-print-size-guide/">print size guide</a>, a code should be at least one-tenth as wide as the scanning distance and at least 2 × 2 cm in print; move closer if it is too small for its distance.</li>
<li><strong>Second phone test.</strong> If another phone reads it, the problem is your phone; if none does, it is the code.</li>
</ol>

<h2>Going deeper: blur, damage, and the quiet zone</h2>
<p>Three code-side failures deserve more than a line in a chain, because they are the ones people misdiagnose most often. <strong>Blur</strong> is the first. A code can be blurred at creation — a low-resolution export stretched to poster size — or at capture — a moving phone, a shaky hand, a code photographed in poor light. Capture blur is fixed by holding still, adding light, and retaking; creation blur is fixed only by a better original. The full treatment is in <a href="/blog/why-is-my-qr-code-blurry/">why your QR code is blurry</a>.</p>
<p><strong>Damage</strong> is the second. Under ISO/IEC 18004, four error-correction levels — L, M, Q, H — let a reader reconstruct a damaged pattern: roughly 7% of codewords at L, 15% at M, 25% at Q, and 30% at H. So a scuffed code often still reads, and a code with a central logo reads because the correction absorbs the missing middle. The limit is the corner squares: damage one badly and the reader cannot orient the pattern at all, however good the error correction is elsewhere. That is why a torn corner fails while a scuffed middle succeeds.</p>
<p><strong>The quiet zone</strong> is the third, and the most often designed away. The blank margin around a code, at least four modules wide on every side under the standard, is what lets the reader find the code's edges. A design that crowds the code with text, borders, or graphics up to its edge is not being stylish; it is removing the margin the reader needs to find the pattern. Crowding, pale colours on white, and a logo covering a corner square are the design choices that most often turn a working code into a decoration; see <a href="/blog/why-is-my-qr-code-not-working/">why your QR code won't scan</a>.</p>

<h2>The honest comparison: built-in scanning, browser scanners, and scanner apps</h2>
<p>Three kinds of scanner compete for the same job, and the honest ranking is short. The built-in camera is the best default: already installed, already updated with the phone, and it reads standard codes with the same preview as any other reader, without an account or an ad between you and a menu. A browser scanner is the best backup: it needs no install, it works on a phone or a computer, and — when it decodes in your browser rather than uploading your image — it is the right tool for a code in a saved image or on a computer screen. Scanner apps are the weakest default for everyday scanning: they add an install, a permission screen, and often ads or an account, in exchange for a capability your phone already has.</p>
<p>The exceptions are real but narrow. A phone old enough to lack a built-in reader needs an app or a browser scanner. A person who scans codes all day for work — inventory, tickets, asset tags — may want a history, bulk reading, or exports, and a dedicated tool can justify itself there. And a code in a saved image on a phone whose gallery tools do not offer a reader may need a browser decoder, which is a better answer than an app for a single code. For everyone else, the case against an app is concrete: many scanner apps show ads, and some ask for permissions far beyond the camera — contacts, location, or an account that ties your scanning history to an identity. A scanner that knows every menu, ticket, and poster you have ever pointed it at knows a great deal about your movements, and that knowledge is the product being sold when the app itself costs nothing. The built-in camera reads the code and moves on; it does not keep a diary of your scans.</p>

<h2>When the scan works but the destination does not</h2>
<p>Sometimes everything above goes right and the result still disappoints: a dead link, a moved page, a form that no longer exists, a ticket that has already been used. That is not a scanning failure; it is a destination failure, and the fix belongs to whoever issued the code. A static code holds its destination directly, so if the destination is gone, the code has nothing to say. If the destination moved, only the issuer can point the code somewhere new — which is exactly what a dynamic code is for: it stays editable after printing, with scan statistics, under a free account. If you are the scanner and the link is dead, do not keep rescanning; ask the sender for a fresh code.</p>

<h2>Testing your own codes before anyone else scans them</h2>
<p>If you print codes for other people — a menu, a poster, a ticket, a business card — test them the way your audience will scan them, not the way you made them. Scan the printed proof, not just the screen version, because print changes size, contrast, and sharpness. Scan it on two phones if you can, one iPhone and one Android, because a code that reads on one and not the other has a real problem hiding in its size, contrast, or quiet zone. Scan it in the light and from the distance where it will actually be used. Thirty seconds of testing per code saves a reprint, a queue of confused customers, and a poster that is decoration rather than a door.</p>

<h2>Make your first code and scan it yourself</h2>
<p>The fastest way to learn all of this is to make a code and scan it yourself. FreeQrly's generator covers 17 types — links, Wi-Fi, contact cards, events, and more — and a static code made there is free with no sign-up, no watermark, and no expiry, so a test code costs nothing and keeps working. Print it, place it where you would actually use it, and try it in worse light, from farther away, and on a second phone. If the destination behind your code may change — a menu that updates seasonally, a poster going to print before its landing page exists — a dynamic code is the right tool instead: it stays editable after printing and reports scan statistics, with a free account. Dynamic codes are free for 20 codes, currently with unlimited availability during the promotional period, and with unlimited scans. For a batch of codes, <a href="/batch-qr-code/">batch generation</a> makes one code per link. Start with one static test code, scan it on your own phone, and build from a result you have actually seen work.</p>""",
  'date': '2026-10-14', 'updated': "November 3, 2026", 'dateModified': "2026-11-03",
  'desc': 'How to scan a QR code on iPhone and Android — no app needed. Use the built-in camera, '
          "Control Center, or Google Lens, and fix it when it won't scan.",
  'faq': [
  ('Do I need an app to scan QR codes?', 'No. iPhones and virtually all Android phones scan QR codes with the built-in camera. Third-party scanner apps are unnecessary for standard codes, and are a reasonable answer only for a phone with no built-in reader or for work that needs a history or bulk reading.'),
  ('What happens after I scan a QR code?', "It depends on what the code holds: a link opens a web page, a Wi-Fi code offers to join a network, a contact code offers to save a person, a text code shows words, and an event code offers a calendar entry. Your phone's preview tells you which kind it is before anything opens."),
  ("How do I scan a QR code that is on my own phone's screen?", 'Screenshot the code or save the image, then read it from the image: on iPhone, open it in Photos and press and hold the code; on Android, open it in Google Photos and tap Lens. A camera cannot point at its own screen.'),
  ("Why won't my camera scan the QR code?", 'Work the fault chain in order: whole code in frame, normal photo view, scanning switched on, steady focus, good light without glare, clean lens, intact corner squares and contrast, and size for the distance. Finish with a second-phone test: if another phone reads it, the problem is your phone; if none does, it is the code.'),
  ('What is the difference between a QR code and a barcode?', "A QR code is the square pattern with three large corner squares, which are the reader's landmarks. A pattern without those corner squares is not a QR code, and no QR reader will read it."),
  ("My QR code scans, but the link doesn't work. Is the code broken?", 'No. The code did its job; the destination is the problem — the page moved, the site is down, or the form no longer exists. Contact the sender for a fresh code, or, if you issued it, use a code whose destination you control or a dynamic code that stays editable.'),
  ('Is it safe to scan a QR code I find in public?', 'Read the preview before you tap: the domain should match the sign in front of you, the code should show no tampering such as a sticker pasted over another code, and you should have expected this code in this place. Failing any one of those checks is enough to stop.'),
  ('How do I test a QR code I printed before other people scan it?', 'Scan the printed proof, not just the screen version, on two phones if you can — one iPhone and one Android — in the light and from the distance where it will actually be used. A code that reads in all of those conditions has its size, contrast, and quiet zone right.'),
],
  'h1': 'How to <span class="hl hl-mint">scan</span> a QR code',
  'howto': [
  ('Frame the whole code', 'Open the built-in Camera app and hold the phone so the entire square, including the blank margin around it, sits inside the frame. Do not press the shutter button.'),
  ('Hold still and let the camera focus', 'Give the camera a second to settle; a moving phone produces a blurred pattern.'),
  ('Read the preview', 'A link, a network name, or an action appears on screen. Read it fully before you tap — the domain, not just the first words.'),
  ('Tap to open, and answer the confirmation', 'Tapping opens the destination or triggers the action. Read any confirmation the same way, as a second preview.'),
  ('If nothing appears, work the fault chain', 'Check in order: whole code in frame, normal photo view, scanning switched on, steady focus, good light without glare, clean lens, intact corner squares and contrast, size for the distance — then a second-phone test.'),
  ('If the code is already on your own screen, read the image instead', 'Screenshot the code, or save the image, and read it from the image: on iPhone, open it in Photos and press and hold the code; on Android, open it in Google Photos and tap Lens.'),
],
  'lede': 'No app required. Every modern iPhone and Android phone scans QR codes with the camera '
          "it already has. Here's how — plus what to do when nothing happens.",
  'mascot': 'scanner',
  'slug': 'how-to-scan-a-qr-code',
  'cta': {'title': 'Try it yourself — free', 'text': 'Everything in this article works in the FreeQrly studio right now. Static codes, all 17 content types, PNG and SVG export.', 'href': '/#studio', 'btn': 'Open the studio'},
  'title': 'How to Scan a QR Code (iPhone & Android) | FreeQrly',
  'sources': [
  ('https://support.apple.com/en-ca/102680', 'Apple Support: Scan a QR code with your iPhone or iPad', 'RETAINED from the original post (original URL kept verbatim). The same guide, verified on the current en-us page published September 14, 2026, describes opening Camera or Code Scanner, holding the device so the code appears, and tapping the link.'),
  ('https://consumer.ftc.gov/consumer-alerts/2023/12/scammers-hide-harmful-links-qr-codes-steal-your-information', 'FTC: Scammers hide harmful links in QR codes to steal your information', 'RETAINED from the original post. Consumer alert dated December 6, 2023 (FTC listing; page verified by opening it 2026-11-03). Supports: scammers covering genuine codes with their own stickers, including on parking meters, and sending codes in unexpected messages; a scanned code can lead to a spoofed site or malware; inspect the URL before opening it and do not scan a code in an unexpected message urging immediate action.'),
  ('http://www.iso.org/standard/83389.html', 'ISO/IEC 18004:2024', 'ADDED. The QR Code symbology specification. Supports the body figures: four error-correction levels (L roughly 7%, M roughly 15%, Q roughly 25%, H roughly 30% of codewords) and the quiet zone of at least 4 modules on every side. Page accessed 2026-11-03; the ISO listing itself carries no public summary with the figures, which were corroborated against standard explainers during verification.'),
  ('https://support.google.com/pixelphone/answer/16561572?hl=en', 'Google Support: Scan QR codes with your Pixel phone', 'ADDED. Page accessed 2026-11-03; no publication date shown on the page. Supports the generic troubleshooting steps reflected in the fault chain (hold steady, good light without glare, clean lens, move closer while keeping the whole square in frame).'),
  ('https://www.samsung.com/uk/support/mobile-devices/how-to-scan-qr-code-on-your-galaxy-phone-or-tablet/', 'Samsung Support: How to scan QR codes on your Samsung phone', 'ADDED. Updated October 6, 2026 (shown on the page, verified by opening it 2026-11-03). Supports the phone-specific steps the general guide points to (Camera app, Quick Settings Scan QR code tile, Camera settings Scan QR codes toggle).'),
]},
 {'body': """<p>A QR code that will not scan is almost never a mystery. Run through these checks — in order — and you will find the culprit in about two minutes. Before you change anything, <a href="/blog/qr-code-troubleshooting-guide/">split the problem three ways</a>: the phone, the printed or displayed code, and the destination. Scan with a second phone. If it reads the code, the first phone, its camera, or its lighting is the problem. If no phone reads it, the code itself — size, contrast, margin, damage, or logo — is the problem. If phones read it but the link goes nowhere, the code is doing its job and the destination is the problem. That three-way split saves most people a pointless reprint, because each branch has a different fix.</p>
<h2>The diagnostic table: check in this order</h2>
<table>
<tr><th>Order</th><th>Check</th><th>Quick test</th><th>Fix</th></tr>
<tr><td>1</td><td>Phone and camera</td><td>Wipe the lens; try a second phone</td><td>Clean lens, better light, steadier hold</td></tr>
<tr><td>2</td><td>Distance and angle</td><td>Move closer; fill half the viewfinder; shoot straight on</td><td>Print larger, or move the code closer</td></tr>
<tr><td>3</td><td>Size</td><td>Measure the code; compare with the distance rule</td><td>Reprint larger; see the <a href="/blog/qr-code-print-size-guide/">print size guide</a></td></tr>
<tr><td>4</td><td>Contrast</td><td>Check it in dim light: dark on light?</td><td>Black on white; drop busy backgrounds</td></tr>
<tr><td>5</td><td>Quiet zone</td><td>Clear blank margin on all four sides?</td><td>Restore a margin at least 4 modules wide</td></tr>
<tr><td>6</td><td>Damage and fading</td><td>Check the three corner squares and surface</td><td>Reprint; raise error correction for harsh use</td></tr>
<tr><td>7</td><td>Logo obstruction</td><td>How much of the grid does the logo hide?</td><td>Shrink the logo, raise error correction, print larger</td></tr>
<tr><td>8</td><td>Glare, curve, angle</td><td>Tilt the print; flatten the surface</td><td>Matte finish, flatter placement, larger code</td></tr>
<tr><td>9</td><td>Sharpness</td><td>Are module edges crisp or smeared?</td><td>Re-export larger or as SVG; see <a href="/blog/why-is-my-qr-code-blurry/">why your code looks blurry</a></td></tr>
<tr><td>10</td><td>Destination</td><td>Link preview shown? Link opens?</td><td>Fix the page, or redirect a dynamic code</td></tr>
</table>
<h2>The two standards that explain most failures</h2>
<p>Two ideas from ISO/IEC 18004, the QR code symbology specification, explain a surprising share of scan failures. The first is the quiet zone: a blank margin at least 4 modules wide on every side, where a module is one small square of the grid. Scanners use that border to find where the symbol begins and ends, so text, graphics, or a crop invading it can make a perfect code invisible to a camera. The second is error correction: extra data that lets a reader rebuild codewords that come back wrong or unreadable, at four levels — L approximately 7%, M approximately 15%, Q approximately 25%, H approximately 30%. Those percentages describe codewords, not visible area: a torn finder pattern can kill a code well inside its level, while scattered minor damage elsewhere may survive. Higher levels are not free either: more recovery data means a denser grid, so raising the level on an already-small code can make it harder to read. Raise it for a reason — a logo, rough handling, outdoor use — then re-check size and test-scan.</p>
<table>
<tr><th>Level</th><th>Approximate codeword recovery</th><th>Best for</th></tr>
<tr><td>L</td><td>7%</td><td>Clean, screen-only codes, no logo, no wear</td></tr>
<tr><td>M</td><td>15%</td><td>The usual default for ordinary print</td></tr>
<tr><td>Q</td><td>25%</td><td>Print that will be handled, scuffed, or weathered</td></tr>
<tr><td>H</td><td>30%</td><td>Codes with a central logo, or harsh conditions</td></tr>
</table>
<h2>Step 1: rule out the phone</h2>
<p>Wipe the lens. A smudged lens is behind an embarrassing number of supposedly broken codes, because a thin film of grease softens the whole image just enough to blur module edges. Then test on a second phone: if phone B reads it, the code was never the problem. The whole square must be in frame, with a little room around it — a code cropped by the viewfinder edge will not read. Hold still once the code fills about half the viewfinder, and move to better light in dim conditions. A code that shows a preview but goes nowhere when tapped has a destination problem (Step 9), not a scanning problem.</p>
<h2>Step 2: size and distance</h2>
<p>The classic failure is a code squeezed into a business card corner at 1 cm wide. As a rule of thumb, printed codes need at least 2 x 2 cm (about 0.8 inches), and bigger is always safer. Size and distance follow the 1:10 distance rule of thumb: code width at least one-tenth of scanning distance — 5 cm for a table card scanned from 50 cm, 50 cm for a poster scanned from 5 metres. Below that rule for its distance, no cleaning, re-angling, or re-exporting will reliably fix it — reprint larger, or move the code closer to where people stand. The full breakdown by use case is in the <a href="/blog/qr-code-print-size-guide/">print size guide</a>. Density tightens the rule: a short link gives a roomy grid, while a long link, full contact card, or long Wi-Fi password gives a denser grid with smaller modules, needing a larger print. A dynamic code shortens the printed pattern without shortening the final destination, because it encodes a short link you control and can redirect later, with scan stats showing performance.</p>
<h2>Step 3: contrast</h2>
<p>QR readers look for dark modules on a light background. Light grey on white, brand pastels, a dark code on dark, or a code over a busy photo will fail — especially in dim light. Judge it in the light where the code will actually be scanned: if you squint to tell modules from background, a phone camera will struggle too. The fix is black on white, which always works, with the quiet zone in the same light background colour. Inverted codes — light modules on dark — are a special case: some readers handle them and many do not, so do not rely on inversion for public codes. If brand colours matter, keep them in the surrounding design and a small central logo, not in the modules, and test the coloured version in dim light first.</p>
<h2>Step 4: the quiet zone</h2>
<p>The blank margin around the code is not decoration — scanners need it to find the edges. Keep a clear border at least 4 modules wide on all four sides, as specified in ISO/IEC 18004, and keep text, rules, decorative borders, and nearby images out of it. This failure is common in designed layouts, where a headline, a rule, or a photo edge creeps into the margin, and at a page edge, where a code too close to the trim loses its margin. Check all four sides: a margin generous on three sides and zero on the fourth still fails. The fix is layout, not re-export — give the code room, or place it on a plain light panel that guarantees the margin inside a busy layout.</p>
<h2>Step 5: damage, fading, and wear</h2>
<p>Creased flyers, sun-faded posters, scratched stickers, rain-spotted labels: error correction can survive some damage, but location matters more than size. Damage to the three large corner finder patterns is the most serious, because without them the reader cannot find or orient the grid — a torn finder pattern is often fatal even when the rest looks intact. Scattered scuffs across the data area are far more forgiving, because that is what error correction is built to rebuild. Fading is slower damage: as dark modules lighten towards the background, contrast falls until the reader can no longer separate modules, even though the pattern is still there. Judge a worn code corners first, then contrast, then surface. The fix for a damaged print is a reprint; for a code that will live a hard life — outdoors, on packaging, on a vehicle — be preventive: higher error correction, a larger print, lamination or a sheltered position.</p>
<h2>Step 6: logo obstruction</h2>
<p>A logo in the centre eats into the pattern, consuming part of the error-correction budget by design — which is why it can work, and why it can fail. Judge it by how much of the grid the logo covers and whether it touches a finder pattern: a small logo cleanly centred, clear of the three corners, is safe; a large logo, one spreading towards the corners, or one with busy detail mimicking modules is risky. As a rule of thumb, keep the logo under about 30% of the code area, print logo codes at 3 x 3 cm or larger, and use error correction Q or H. Test the logo version specifically: a plain code that scans tells you nothing about its logo sibling. If a logo code fails, shrink the logo first, then enlarge the print, then raise the level, testing after each change. See <a href="/blog/add-logo-to-qr-code/">how to add a logo to a QR code</a> and <a href="/qr-code-with-logo/">the logo code generator</a>.</p>
<h2>Step 7: glare, curve, and angle</h2>
<p>Glossy lamination under bright light, a code wrapped around a bottle, or a photo taken at a steep angle all distort what the camera sees. Glare washes modules out in patches; a curve stretches edge modules while compressing middle ones; a steep angle turns squares into trapezoids the reader must un-warp. Tilt the print slowly: if the unreadable patch moves with the reflection, it is glare. Flatten the surface if you can, and shoot straight on. Prefer a flat panel over a tight curve, matte over gloss where lights are strong, and a position people can face squarely. A bottle code that scans when turned to face the camera is a placement problem — move it to the flattest, most front-facing spot, and print it larger.</p>
<h2>Step 8: sharpness — when blur is the culprit</h2>
<p>If the code is the right size, high contrast, well margined, undamaged, and logo-free, yet still hesitates, look at the module edges: crisp or smeared? Low-resolution exports, JPEG compression, stretching, poor print, and copies of copies all soften edges, and soft edges fail first in dim light and at distance. The full diagnosis is in <a href="/blog/why-is-my-qr-code-blurry/">why your QR code looks blurry</a>. Short version: re-export at 1024 px for cards and flyers or 2048 px for posters, use SVG whenever the printer accepts it, never use JPEG for a code, keep proportions when resizing, and test-scan one real print at the real distance first. Softness and weak contrast compound, so fix both rather than hunting for a single culprit.</p>
<h2>Step 9: the destination is dead</h2>
<p>Sometimes the code scans fine — but the link is broken, the page moved, the site is down, or a trial-based generator deactivated the code. This is the expired-link trap: nothing useful happens after the tap, so it feels like a scanning failure. Watch the link preview: if a preview appears, the code decoded and the destination is the problem. Check whether the page opens when typed directly into a browser, and whether the link was shortened by a service that has since changed its terms. Static codes never expire on their own — the destination lives inside the pattern, so a static code fails only if the destination itself goes away. Dynamic codes point at a short link you control, so a moved page is fixable without reprinting: sign in, change the destination, and the printed code works again, with scan stats to confirm it. That editability is also the trap to avoid when choosing a generator: a code tied to an ended trial can stop working even though the pattern is perfect — see <a href="/blog/do-qr-codes-expire/">do QR codes expire?</a> before a large run. For codes already printed: static plus moved page means restore the page or reprint; dynamic means redirect it and test on two phones.</p>
<h2>Scenarios: the same checklist, different culprits</h2>
<h3>A flyer that scans in the office but not at the event</h3>
<p>Office light is kind; event light is not. The usual culprits are contrast that only just passes in bright light, a code slightly too small for the distance people stand at, and gloss under venue lights. Fix in order: test in the venue's light, enlarge the code, switch to matte, and return to black on white before reprinting.</p>
<h3>A business card that scans for you but not for clients</h3>
<p>Your phone knows the code; a stranger's phone meets it cold, in worse light, at a different angle. Check size first — below 2 cm as a rule of thumb fails on many phones — then the quiet zone, which card designs love to crowd, then the stock, which may absorb ink and soften edges.</p>
<h3>A code on screen — slides, video, or social images</h3>
<p>Screen codes fail on compression, size, and time. A code recompressed by a platform, shown small in a slide corner, or flashed briefly in a video gives the camera little to work with. Keep it large, flat to the camera, and on screen long enough to scan; for a code inside a photo, <a href="/blog/scan-qr-code-from-image/">scanning from an image</a> is the fallback.</p>
<h2>Honest comparison: reprint, redirect, or redesign?</h2>
<p>Not every failure deserves a reprint. If the destination moved and the code is dynamic, redirecting beats reprinting on cost, waste, and speed — the pattern stays valid and the fix takes minutes. If the code is static and the destination moved, redirecting is not an option: restore the destination or reprint, and choose dynamic next time if the destination may change again. If the pattern itself is at fault — too small, low contrast, crowded margin, heavy logo, soft print — no redirect will help, because the reader cannot decode the pattern; reprint with that parameter changed, one parameter at a time, so you learn which fix worked. Two trade-offs deserve a plain statement. First, higher error correction is not a cure-all: it buys tolerance for damage and logos, but it densifies the grid, so raising the level on an already-small code can make it worse. Second, a coloured or logo code that scans in your office is not proven: it is proven only when it scans first try, in the real light, at the real distance, on two different phones, on the real material.</p>
<h2>Test before you print — every time</h2>
<ol>
<li><strong>Scan on two phones</strong> — one iPhone, one Android if you can — before printing.</li>
<li><strong>Test at the real distance and in the real light</strong>, on the real material.</li>
<li><strong>Check the preview, then the destination</strong>: a preview means the code decoded; an opening page means the destination works.</li>
<li><strong>Change one thing at a time</strong> when a test fails, so you know which fix actually fixed it.</li>
</ol>
<p>Generate a test code in the <a href="/#studio">free generator</a> — 17 types, static codes free with no sign-up, no watermark, and no expiry, dynamic codes free after sign-in with editing and scan stats, and unlimited scans — and run it through the checklist above. If the failure is sharpness rather than size, contrast, or damage, see <a href="/blog/why-is-my-qr-code-blurry/">why your QR code looks blurry</a>; for sizing by use case, see the <a href="/blog/qr-code-print-size-guide/">print size guide</a>; and if the code scans but the destination must change after printing, see <a href="/blog/how-to-edit-a-qr-code-after-printing/">how to edit a QR code after printing</a>.</p>""",
  'date': 'October 14, 2026', 'updated': "November 3, 2026", 'dateModified': "2026-11-03",
  'datePublished': '2026-10-14',
  'desc': 'QR code not scanning? Seven real fixes: size, contrast, damage, quiet zone, and the '
          'expired-link trap — plus how to test before you print.',
  'faq': [
  ('Why does my QR code scan on one phone but not another?', 'Then the code itself is usually fine — it is the camera, lighting, or angle on the failing phone. Wipe the lens, move to better light, hold the code so it fills about half the viewfinder, and try again.'),
  ('Can a damaged QR code still work?', 'Often yes, thanks to error correction — at the High level, approximately 30% of codewords can be restored, as defined in ISO/IEC 18004. But damage to the three corner finder patterns or to the quiet zone is much harder to recover from, and heavy fading will kill a code even when its shape looks intact.'),
  ('My QR code scans but the link does not work — is the code broken?', 'No, the code is doing its job. The destination is the problem: the page moved, the site is down, or a trial-based generator deactivated it. If the code is dynamic, sign in and redirect it; if it is static, restore the page or reprint.'),
  ('How big should a printed QR code be?', 'As a rule of thumb, at least 2 x 2 cm, and at least one-tenth of the scanning distance: 5 cm for a table card scanned from 50 cm, 50 cm for a poster scanned from 5 metres. Denser codes holding long links or contact cards need to be larger at the same distance.'),
  ('Why does my logo code fail when the plain version scans?', 'The logo covers part of the grid and consumes error-correction budget. Keep the logo under about 30% of the code area as a rule of thumb, print logo codes at 3 x 3 cm or larger, use error correction Q or H, and test the logo version itself — a plain code that scans proves nothing about its logo sibling.'),
  ('How much blank space does a QR code need around it?', 'A quiet zone at least 4 modules wide on all four sides, as specified in ISO/IEC 18004. Keep text, rules, decorative borders, and nearby images out of it, and check all four sides — a margin generous on three sides and zero on the fourth still fails.'),
  ('Can I fix a printed QR code without reprinting?', 'Only if the problem is the destination and the code is dynamic: sign in, change the destination, and the printed pattern works again. If the pattern itself is at fault — too small, low contrast, crowded margin, heavy logo, or soft print — the fix is a reprint with that parameter changed.'),
],
  'h1': 'Why won’t this thing <span class="hl hl-blush">scan</span>?',
  'howto': [
  ('Rule out the phone', 'Wipe the lens and test on a second phone. If phone B reads it, the code was never the problem. Keep the whole square in frame and hold still once it fills about half the viewfinder.'),
  ('Check size and distance', 'As a rule of thumb, printed codes need at least 2 x 2 cm, and at least one-tenth of the scanning distance. Below that rule for its distance, reprint larger or move the code closer to where people stand.'),
  ('Check contrast', 'Dark modules on a light background. If you squint to tell modules from background in the real scanning light, return to black on white and do not rely on inverted codes for public use.'),
  ('Check the quiet zone', 'Keep a clear border at least 4 modules wide on all four sides, as specified in ISO/IEC 18004. Check all four sides — a margin generous on three sides and zero on the fourth still fails.'),
  ('Check damage, fading, and wear', 'Check the three corner finder patterns first, then contrast, then the surface. A torn finder pattern is often fatal; scattered scuffs are what error correction is built to rebuild.'),
  ('Check logo obstruction', 'Keep the logo under about 30% of the code area as a rule of thumb, print logo codes at 3 x 3 cm or larger, and use error correction Q or H. Test the logo version itself.'),
  ('Check glare, curve, and angle', 'Tilt the print to separate glare from blur, flatten the surface if you can, and shoot straight on. Prefer a flat panel over a tight curve and matte over gloss where lights are strong.'),
  ('Check sharpness', 'Look at the module edges: crisp or smeared? Re-export at 1024 px for cards and flyers or 2048 px for posters, use SVG whenever the printer accepts it, and never use JPEG for a code.'),
  ('Check the destination', 'If a link preview appears, the code decoded and the destination is the problem. Dynamic codes can be redirected without reprinting; static codes need the page restored or a reprint.'),
],
  'lede': "A QR code that won't scan is almost never a mystery. Run through these seven checks — "
          "in order — and you'll find the culprit in about two minutes.",
  'mascot': 'error',
  'slug': 'why-is-my-qr-code-not-working',
  'cta': {'title': 'Try it yourself — free', 'text': 'Everything in this article works in the FreeQrly studio right now. Static codes, all 17 content types, PNG and SVG export.', 'href': '/#studio', 'btn': 'Open the studio'},
  'title': 'QR Code Not Working? 7 Fixes That Help | FreeQrly',
  'sources': [
  ('http://www.iso.org/standard/83389.html', 'ISO/IEC 18004:2024', 'Retained from the original post. The QR Code symbology specification. ISO page shows Edition 4, published 2024-08 (page fetched 2026-11-03). Supports the four error-correction levels (L 7%, M 15%, Q 25%, H 30% of codewords) and the 4-module quiet zone, as defined in the standard.'),
  ('https://qrlynx.com/blog/iso-iec-18004-qr-code-standard-explained', 'ISO/IEC 18004:2024 Explained (QRLynx)', 'Reviewed July 2026 against ISO and DENSO WAVE. Supports the codeword reading of the error-correction percentages (7% / 15% / 25% / 30% of total codewords, not a guaranteed visible-area tolerance) and the four-module quiet zone specified by DENSO WAVE.'),
]},
 {'body': """<p>The short answer: at least 2 × 2 cm, at 300 dpi, with a clear margin. The longer answer — the one that keeps a poster scannable from across a room and a business card scannable from a handshake — is two rules of thumb plus a table. Rule one: never print a code smaller than 2 × 2 cm (0.8 × 0.8 in). Rule two: the code's width should be at least one-tenth of the scanning distance. A code scanned from 50 cm needs a 5 cm code; a poster scanned from 5 meters needs a 50 cm code. Everything below works those two rules out for every surface you are likely to print on, plus the format, margin, and proofing details that decide whether the size actually works.</p>


<style>
.prose .qr-fig{background:#fff;border:1px solid #E8E0CE;border-radius:20px;padding:40px 44px;margin:36px 0}
.prose .qr-fig-eyebrow{font-size:12px;letter-spacing:2.5px;font-weight:bold;color:#8a6a1d;margin:0 0 12px}
.prose .qr-fig-title{font-size:28px;line-height:1.25;font-weight:bold;color:#1E2A32;margin:0 0 6px;letter-spacing:-.2px}
.prose .qr-fig-sub{font-size:15px;color:#666;line-height:1.7;margin:0 0 8px}
.prose .qr-fig-rule{width:48px;height:3px;background:#D9A441;margin:16px 0 28px}
.prose .qr-fig-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.prose .qr-fig-scroll svg{display:block;width:100%;min-width:620px;height:auto}
.prose .qr-fig-foot{font-size:13px;color:#777;line-height:1.7;margin:26px 0 0}
@media (max-width:640px){.prose .qr-fig{padding:24px 20px}.prose .qr-fig-title{font-size:22px}}
</style>
<figure class="qr-fig">

    <p class="qr-fig-eyebrow">BAR CHART</p>
    <div class="qr-fig-title">Minimum QR code size by scanning distance</div>
    <p class="qr-fig-sub">10:1 rule of thumb — code width should be at least one tenth of the distance.</p>
    <div class="qr-fig-rule"></div>
    <div class="qr-fig-scroll"><svg viewBox="0 0 800 470" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">
      <g stroke="#EDE8DA" stroke-width="1">
        <line x1="214" y1="14" x2="214" y2="386"/><line x1="318" y1="14" x2="318" y2="386"/>
        <line x1="422" y1="14" x2="422" y2="386"/><line x1="526" y1="14" x2="526" y2="386"/>
        <line x1="630" y1="14" x2="630" y2="386"/>
      </g>
      <line x1="110" y1="14" x2="110" y2="394" stroke="#D8D2C2" stroke-width="1"/>
      <text transform="rotate(-90 28 210)" x="28" y="210" text-anchor="middle" font-size="13" font-weight="bold" fill="#2F4A62">Scanning distance (m)</text>
      <g font-size="15" fill="#1E2A32">
        <text x="95" y="50" text-anchor="end" fill="#555">0.3 m</text>
        <rect x="110" y="30" width="31" height="28" rx="6" fill="#2F4A62"/><text x="149" y="50" fill="#2F4A62" font-weight="bold">3 cm</text>
        <text x="95" y="114" text-anchor="end" fill="#555">0.5 m</text>
        <rect x="110" y="94" width="52" height="28" rx="6" fill="#2F4A62"/><text x="170" y="114" fill="#2F4A62" font-weight="bold">5 cm</text>
        <text x="95" y="178" text-anchor="end" fill="#555">1 m</text>
        <rect x="110" y="158" width="104" height="28" rx="6" fill="#2F4A62"/><text x="222" y="178" fill="#2F4A62" font-weight="bold">10 cm</text>
        <text x="95" y="242" text-anchor="end" fill="#555">2 m</text>
        <rect x="110" y="222" width="208" height="28" rx="6" fill="#2F4A62"/><text x="326" y="242" fill="#2F4A62" font-weight="bold">20 cm</text>
        <text x="95" y="306" text-anchor="end" fill="#555">3 m</text>
        <rect x="110" y="286" width="312" height="28" rx="6" fill="#2F4A62"/><text x="430" y="306" fill="#2F4A62" font-weight="bold">30 cm</text>
        <text x="95" y="370" text-anchor="end" fill="#555">5 m</text>
        <rect x="110" y="350" width="520" height="28" rx="6" fill="#2F4A62"/><text x="638" y="370" fill="#2F4A62" font-weight="bold">50 cm</text>
      </g>
      <line x1="110" y1="394" x2="660" y2="394" stroke="#D8D2C2" stroke-width="1"/>
      <g font-size="12" fill="#777" text-anchor="middle">
        <text x="214" y="416">10 cm</text><text x="318" y="416">20 cm</text>
        <text x="422" y="416">30 cm</text><text x="526" y="416">40 cm</text><text x="630" y="416">50 cm</text>
      </g>
      <text x="385" y="442" text-anchor="middle" font-size="13" font-weight="bold" fill="#2F4A62">Minimum code width (cm)</text>
    </svg></div>
    <p class="qr-fig-foot">Rule of thumb, not an ISO requirement. In poor light or on glossy material, go larger.</p>
</figure><h2>The two rules that matter</h2>

<p><strong>Rule of thumb 1 — minimum size:</strong> 2 × 2 cm (0.8 × 0.8 in). Below that, phone cameras cannot resolve the modules reliably, especially codes holding a lot of data like vCards. This is a practical minimum for close, hand-held scanning, not a guarantee: a dense code at 2 cm is far more fragile than a short-URL code at the same size, and older phones need more room than new ones.</p>

<p><strong>Rule of thumb 2 — the 1:10 distance ratio:</strong> the code's width should be at least one-tenth of the scanning distance. Scanning from 50 cm (a table card)? 5 cm code. From 5 meters (a poster)? 50 cm code. Printers and signage folks use this ratio as a rule of thumb — it is a planning guideline, not part of the QR standard itself — and the safe habit is to round up rather than down, because distance, lighting, and glare all eat into the margin of safety.</p>

<p>Those two rules interact. The 1:10 ratio can demand less than the 2 cm minimum — a code scanned from 15 cm would only need 1.5 cm by the ratio — and in that case the minimum wins: print 2 cm anyway.</p>

<h2>Cheat sheet by use case</h2>

<table>
<tr><th>Use case</th><th>Typical scanning distance</th><th>Minimum size</th><th>Notes</th></tr>
<tr><td>Business cards</td><td>20–25 cm, in the hand</td><td>2 × 2 cm</td><td>Keep it clear of the card edge. See the <a href="/business-card-qr-code/">business card generator</a>.</td></tr>
<tr><td>Flyers and menus</td><td>30–40 cm, arm's length</td><td>3 × 3 cm</td><td>People scan these at arm's length; go to 4 cm for dense codes.</td></tr>
<tr><td>Table tents</td><td>30–50 cm, from a seat</td><td>4–5 cm</td><td>Guests scan from their seats, often in dim light — size up.</td></tr>
<tr><td>Receipts and tickets</td><td>20–30 cm, in the hand</td><td>2–3 cm</td><td>Thermal printing blurs fine detail; use a short URL and test on the actual printer.</td></tr>
<tr><td>Packaging and labels</td><td>20–30 cm, in the hand</td><td>2 × 2 cm</td><td>Avoid curved surfaces that distort the pattern; use a flat panel.</td></tr>
<tr><td>Codes with a logo</td><td>As the plain version, or closer</td><td>3 × 3 cm</td><td>Keep the logo under about 30% of the code area. Full guide: <a href="/blog/add-logo-to-qr-code/">adding a logo to a QR code</a>.</td></tr>
<tr><td>Posters (A3/A2, on a wall)</td><td>1–1.5 m</td><td>10–15 cm</td><td>Size by the 1:10 ratio; check the viewing distance in the actual room.</td></tr>
<tr><td>Shop windows and noticeboards</td><td>2–3 m</td><td>20–30 cm</td><td>Watch for glass glare; test from outside.</td></tr>
<tr><td>Outdoor signage and banners</td><td>5 m and more</td><td>50 cm and more</td><td>Ask whether people will really scan from that far — a smaller sign closer to the walkway often works better.</td></tr>
<tr><td>Slides and screens</td><td>Arm's length to several meters</td><td>At least 200 × 200 px; scale with distance</td><td>For a projected slide, apply the 1:10 ratio to the projected width, not the file size.</td></tr>
</table>

<p>Two cautions apply to the whole table. First, the sizes are for the code itself; the quiet zone goes on top, so the total footprint is larger. Second, size up whenever the code holds a lot of data, carries a logo, or will be scanned in poor light.</p>

<h2>The distance rule, worked out</h2>

<p>To work out a size, divide the distance people will scan from by ten, then round up — and never below the 2 cm minimum. A few worked examples make the habit automatic:</p>

<table>
<tr><th>Scanning distance</th><th>Distance ÷ 10</th><th>Print at least</th></tr>
<tr><td>30 cm (a flyer in hand)</td><td>3 cm</td><td>3 cm</td></tr>
<tr><td>50 cm (a table card)</td><td>5 cm</td><td>5 cm</td></tr>
<tr><td>1 m (a wall poster)</td><td>10 cm</td><td>10 cm</td></tr>
<tr><td>2 m (a bus-stop poster)</td><td>20 cm</td><td>20 cm</td></tr>
<tr><td>5 m (a sign across a car park)</td><td>50 cm</td><td>50 cm</td></tr>
<tr><td>10 m (a billboard)</td><td>100 cm</td><td>1 m</td></tr>
</table>

<p>The distance to use is the distance people will actually stand at, not the distance you wish they would. A poster in a corridor is scanned from the corridor's width; a sign across a car park is scanned from where people walk, not from the far fence.</p>

<h2>Why data density changes the answer</h2>

<p>Not all QR codes have the same number of modules. The more data you put in, the more modules the code needs: the smallest code (Version 1) is 21 × 21 modules, and each version up adds four modules per side, to a maximum of 177 × 177. Printed at the same size, a denser code has smaller modules, and smaller modules are harder for a camera to separate — especially in poor light.</p>

<p>Error correction adds the same trade-off. Higher levels are more robust, which is useful for codes with a logo or on surfaces that may get scuffed, but they also add modules. As a rough example, a 40-character web address fits in a 29 × 29 code at level M, but needs 37 × 37 at level H; on a 2 cm code, that shrinks each module from about 0.69 mm to about 0.54 mm. The practical takeaway: keep the content short. Use a short, clean URL instead of a long tracking link, include only the vCard fields you actually need, and if a small printed item must hold a lot, make the code bigger. A dynamic code helps differently: its destination is editable after printing, so you can print a short redirect once and change where it points later, instead of encoding a long URL that forces a dense grid — and it carries scan statistics, so you can see whether the size you chose is actually getting scanned.</p>

<h2>Resolution: export big</h2>

<p>Print needs 300 dpi. A 2 cm code at 300 dpi is only about 240 px — but always export larger and let the designer scale down: <strong>PNG at 1024 or 2048 px</strong>, or <strong>SVG</strong>, which is infinitely scalable and the best choice for professional print. FreeQrly exports both, free. The pixel math is simple: divide a PNG's pixel width by 300 to get its maximum print width in inches, and multiply by 2.54 for centimeters. A 600 px image gives 2 inches, about 5 cm, at 300 dpi — fine for a table card, far too small for a poster. A 2048 px image gives about 17 cm at 300 dpi, which covers flyers, menus, and small posters, but not a shop window; for that, use SVG.</p>

<p>For very large formats viewed from a distance, printers commonly accept lower effective resolutions — around 150 dpi is a workable benchmark for large posters — because the eye cannot resolve fine detail from meters away. Two format rules do not bend with size. Avoid JPG for QR codes: its compression blurs the sharp module edges a scanner depends on. If you must enlarge a PNG, use nearest-neighbor scaling (sometimes called "hard edges" or "no smoothing") by a whole number such as 2×, 3×, or 4×, which keeps every module a crisp block instead of a soft blur. Better still, import the SVG and re-export at the required resolution rather than stretching a small PNG.</p>

<h2>Don't forget the quiet zone</h2>

<p>Leave a blank margin around the code <a href="http://www.iso.org/standard/83389.html">at least 4 modules wide</a> on every side, as specified in ISO/IEC 18004. Crowding it with text or graphics is one of the top reasons codes fail — more in <a href="/blog/why-is-my-qr-code-not-working/">why your code won't scan</a>. A module is one small square of the grid, so the physical margin depends on the code: count the squares across your code, work out how wide one module is, and leave four of those widths clear on every side. For a 2 cm code with 29 modules across, one module is about 0.7 mm, so you need about 2.8 mm of clear space all round — and that margin must be the same light color as the code's background, not a frame, a crop mark, or a fold.</p>

<p>The quiet zone is also where layout software quietly sabotages you. A design tool that crops an image to its visible pattern, a printer's bleed that trims the margin, or a frame drawn tight around the code can each eat the margin after you set it correctly. Check the margin on the final artwork, not just in the generator, and remember the margin is part of the footprint — a 2 cm code with its quiet zone needs more than 2 cm of clear space on the card.</p>

<h2>On screens: pixels instead of centimeters</h2>

<p>Print sizes do not translate directly to screens, because a screen's physical size varies. The working rule of thumb for screen display is not to go below about 200 × 200 pixels, with more being better — people usually hold their phones at arm's length when scanning, and a small on-screen code competes with glare and room light. For slides and projected displays, the distance rule takes over: estimate how far the furthest viewer sits, divide by ten, and make the projected code at least that wide. A code that looks generous on your laptop can be tiny on a hall wall,.</p>

<h2>Materials and surfaces: where good sizes go wrong</h2>

<p>Size is only one part of a reliable printed code, and the surface can undo a perfect size. Glossy laminates cause glare; a matte finish is usually safer for signs and menus, and a table code under a restaurant spotlight should be tested under that spotlight, not office lighting. Curved surfaces distort the grid — a code wrapped around a small bottle reads worse than the same code flat, so use a flat panel or print larger. Textured card and thermal receipt paper blur fine detail, which is why receipts need short URLs and a test on the actual printer. On dark stock, print the code on a white patch. Outdoors, print larger and use a higher error-correction level.</p>

<h2>Common print mistakes</h2>

<ul>
<li><strong>Printed too small.</strong> The code looks fine in the design file and fails in the hand, because each module is a fraction of a millimeter wide. Size up or shorten the content.</li>
<li><strong>Stretched or squashed.</strong> Dragging one corner without locking proportions distorts the finder patterns — the three large corner squares scanners use to locate the code.</li>
<li><strong>Upscaled from a small, blurry PNG.</strong> Normal smoothing turns crisp edges into grey blur. Use SVG, or nearest-neighbor scaling.</li>
<li><strong>Cropped quiet zone.</strong> Text, borders, or a tight crop running into the margin stops the scanner finding the code's edges.</li>
<li><strong>Low contrast.</strong> Brand colors that look elegant on screen can fail in print, where ink and paper shift the tones. Dark code on a light background, always — and check the printed proof.</li>
<li><strong>Logo too big for the print size.</strong> A logo code needs a 3 × 3 cm minimum in print, not 2 × 2 cm, and the logo should stay under about 30% of the code area. The <a href="/blog/add-logo-to-qr-code/">logo guide</a> covers the trade-off.</li>
<li><strong>Never proofed.</strong> The most expensive mistake, because it turns every item above from a fixable detail into a reprint.</li>
</ul>

<h2>Preflight checklist before you send the file</h2>

<ol>
<li><strong>Format:</strong> SVG for professional print and anything large; PNG at 1024 or 2048 px if the printer needs raster, never JPG.</li>
<li><strong>Size:</strong> the larger of the 2 cm minimum and distance ÷ 10, rounded up, checked against the real scanning distance.</li>
<li><strong>Density:</strong> short URL, only the needed fields, and a larger print if the grid looks dense.</li>
<li><strong>Quiet zone:</strong> at least four modules of clear, light margin on all four sides, confirmed on the final artwork.</li>
<li><strong>Contrast:</strong> dark modules on a light background, verified on the printed proof, not just the screen.</li>
<li><strong>Finish and surface:</strong> matte where glare is a risk, flat panels on curved objects, a white patch on dark stock.</li>
<li><strong>Proof:</strong> one copy at final size, on the final material, scanned with more than one phone in the lighting where it will be used, plus a check that the destination opens on mobile data.</li>
</ol>

<h2>The honest comparison: print versus screen, static versus dynamic</h2>

<p>Print and screen reward opposite habits. On screen, a code can be regenerated in seconds and tested instantly, so a small or experimental code costs nothing to fix. In print, every fix is a reprint, which is why print demands the conservative choices: SVG over PNG, the larger size, the full quiet zone, the proof scan. Treating a print file like a screen file — export small, crop tight, skip the proof — is how good designs become dead squares on a finished run.</p>

<p>The static-versus-dynamic choice matters in print for a different reason: what happens after the run. A static code encodes its destination directly, needs no sign-up, carries no watermark, and never expires — ideal for a fixed destination such as a homepage or a product manual. A dynamic code encodes a redirect, so its destination can be edited after printing and it carries scan statistics; that is the right choice when the destination may change, or when you need to know whether the size and placement you chose are working. What a dynamic code cannot do is rescue a badly sized print: editing the destination does not fix modules too small to read. Size the print correctly first.</p>

<p>One more comparison is worth making plainly, because it decides budgets: a bigger code is nearly free, and a reprint is not. Going from 2 cm to 3 cm on a business card costs nothing in print; reprinting a thousand cards costs the whole run. When the size decision is close, the larger size is almost always the cheaper choice — and a code with unlimited scans behind it stays useful however popular it becomes.</p>

<p>Make yours in the <a href="/qr-code-with-logo/">free generator</a> — any of the 17 types, PNG up to 2048 px or SVG, static codes with no sign-up and no expiry, or a free dynamic code you can edit after printing. If the code carries your logo, read the <a href="/blog/add-logo-to-qr-code/">logo guide</a> first: a logo code needs the bigger minimum this table already assumes.</p>""",
  'date': 'October 14, 2026', 'updated': "November 3, 2026", 'dateModified': "2026-11-03",
  'datePublished': '2026-10-14',
  'desc': 'How big should a QR code be in print? Minimum sizes for business cards, flyers, and '
          'posters — plus the 1:10 distance rule, resolution, and quiet-zone rules that keep codes scannable.',
  'faq': [
  ('What is the minimum size for a printed QR code?', 'As a rule of thumb, 2 × 2 cm (0.8 × 0.8 in). Smaller codes fail on many phones, especially for data-heavy codes like vCards.'),
  ('How big should a QR code be on a poster?', 'Use the 1:10 rule of thumb: the code width should be at least one-tenth of the expected scanning distance. A poster scanned from 5 meters needs a 50 cm code.'),
  ('PNG or SVG for print?', 'SVG is best — it scales infinitely with no quality loss. If your printer needs raster, export PNG at 2048 px. Never use JPG: its compression blurs the module edges a scanner depends on.'),
  ('How much margin does a QR code need?', 'A quiet zone at least 4 modules wide on every side, in the same light color as the code background, as specified in ISO/IEC 18004. For a 2 cm code with 29 modules across, that is about 2.8 mm all round.'),
  ('How do I work out the size for a scanning distance?', 'Divide the distance by ten and round up, never below the 2 cm minimum. A code scanned from 2 meters needs at least 20 cm; from 10 meters, at least 1 meter.'),
  ('Does a longer URL need a bigger print?', 'Yes. More data means more modules, and more modules at the same print size means smaller modules that are harder to read. Use a short, clean URL, or a dynamic code whose short redirect destination you can edit after printing.'),
  ('What size should a QR code be on a screen?', "As a rule of thumb, not below about 200 × 200 pixels. For slides and projected displays, apply the 1:10 ratio to the projected width and the furthest viewer's distance."),
  ('Why does my printed code fail when the screen version scans?', 'Common causes are a cropped quiet zone, glare on gloss laminate, ink spread on textured stock, a stretched grid, or a PNG upscaled with smoothing. Proof one copy at final size, on the final material, and scan it with more than one phone before the full run.'),
],
  'h1': 'How <span class="hl hl-mint">big</span> should a printed QR code be?',
  'lede': 'The short answer: at least 2x2 cm, at 300 dpi, with a clear margin. The longer answer — '
          'with the distance rule of thumb printers actually use — is below.',
  'mascot': 'batch',
  'slug': 'qr-code-print-size-guide',
  'cta': {'title': 'Try it yourself — free', 'text': 'Everything in this article works in the FreeQrly studio right now. Static codes, all 17 content types, PNG and SVG export.', 'href': '/#studio', 'btn': 'Open the studio'},
  'title': 'QR Code Print Size Guide: Business Cards to Posters | FreeQrly',
  'sources': [
  ('http://www.iso.org/standard/83389.html', 'ISO/IEC 18004:2024', 'The QR Code symbology specification, published 2024-08 (Edition 4). Supports the four error-correction levels (L 7%, M 15%, Q 25%, H 30%) and the 4-module quiet zone.'),
  ('https://www.qrcodebarn.com/blog/qr-code-size-guide.html', 'QRCodeBarn — QR Code Size Guide: How to Resize a QR Code Properly', 'Published 13 October 2026. Supports the 2 cm practical minimum, the distance ÷ 10 rule of thumb with worked examples, the 4-module quiet zone (2.8 mm on a 2 cm, 29-module code), 300 DPI raster guidance, the 600 px = about 5 cm at 300 DPI check, and the 29 × 29 to 37 × 37 level M/H example.'),
  ('https://www.adobe.com/uk/creativecloud/photography/discover/image-resolution.html', 'Adobe — What Does Resolution Mean? Image Resolution Guide', 'No publication date shown on the page; accessed 2026-11-03. Supports 300 DPI as the minimum for best print results and 150 DPI as workable for large prints viewed from a distance.'),
  ('https://pretty-qr.com/blog/qr-design-best-practices', 'Pretty QR — QR Code Design Rules: 10 Rules for Beautiful Codes That Still Scan', 'No publication date shown on the page; accessed 2026-11-03. Supports the 2 cm print minimum, scan distance ÷ 10, the 4-module quiet zone, and the 200 × 200 px minimum for screens.'),
  ('https://www.notraqr.com/qr-codes-technical.html', 'NoTraQR — QR Code Technical Guide: Error Correction, File Formats and Barcode Comparison', 'No publication date shown on the page; accessed 2026-11-03. Supports the error-correction table, the 2 cm / 3 cm rules of thumb, D/10 sizing, and testing on at least two devices (iOS and Android).'),
]},
 {'body': '\n'
          '<h2>1. The menu code</h2>\n'
          '<p>Link it to your online menu — your website, a <a href="/pdf-qr-code/">PDF</a>, or your Google Business menu. '
          'Print one per table or a single framed code at the entrance. Generate it with the <a '
          'href="/google-form-qr-code/">link generator</a> in seconds, export at 1024 px, and '
          "you're done. Pro tip: link to a page you control, not a screenshot — when the menu "
          'changes, you update the page, not the print.</p>\n'
          '<h2>2. The review code</h2>\n'
          '<p>This is the highest-ROI square centimeter in your restaurant. A code linking '
          'straight to your Google review form — on the receipt, the table tent, the takeout bag — '
          "turns happy meals into public reviews. There's a dedicated <a "
          'href="/google-review-qr-code/">Google review QR generator</a> that walks through '
          'finding your review link.</p>\n'
          '<h2>3. The WiFi code</h2>\n'
          '<p>Guests ask for the WiFi password fifty times a day. A <a href="/wifi-qr-code/">WiFi '
          'QR code</a> on each table connects them in one scan — no spelling out "capital K, '
          'underscore, 123" ever again. It never expires, so print it once.</p>\n'
          '<h2>Printing tips for restaurants</h2>\n'
          '<p>Laminate table codes (spills happen), use at least 3x3 cm so guests scan from their '
          'seats, and keep contrast high — dim dining rooms punish pastel codes. Full sizing '
          'rules: <a href="/blog/qr-code-print-size-guide/">print size guide</a>.</p>\n'
          '<h2>Setup checklist</h2>\n'
          '<ul>\n'
          '<li>Menu code: one per table, or a single framed code at the entrance.</li>\n'
          '<li>Review code: on the receipt, the table tent, and the takeout bag.</li>\n'
          '<li>WiFi code: one on each table.</li>\n'
          '<li>Laminate table codes, print at least 3x3 cm, and keep contrast high.</li>\n'
          '</ul>\n'
          '<h2>What it costs</h2>\n'
          '<p>Nothing. These are static codes — no subscriptions, no scan limits, no "pro plan" to '
          "unlock the menu link. Print them once and they work for years. That's the whole "
          'pitch.</p>\n',
  'date': 'October 14, 2026',
  'datePublished': '2026-10-14',
  'desc': 'How restaurants use QR codes: digital menus, Google reviews, and guest WiFi. Free setup '
          'guide with printable codes — no fees.',
  'faq': [('What QR codes does a restaurant need?',
           'Three: a menu link, a Google review link, and the WiFi credentials. That covers nearly '
           'every guest interaction.'),
          ('Should the menu QR link to a PDF or a webpage?',
           'A webpage you control. When prices change you update the page — the printed code stays '
           'the same. A PDF works but is harder to update.'),
          ('How do I get more Google reviews with a QR code?',
           'Link a code directly to your Google review form and place it where happy customers '
           'look: receipts, table tents, takeout bags.')],
  'h1': 'The restaurant <span class="hl hl-blush">playbook</span>',
  'lede': 'Three QR codes cover 90% of what a restaurant needs: the menu, the review link, and the '
          'WiFi password. All free, all printable today.',
  'mascot': 'faq',
  'slug': 'qr-codes-for-restaurants',
  'title': 'QR Codes for Restaurants — Free Guide | FreeQrly'},
 {'body': '\n'
          '<h2>Static vs. dynamic: the only distinction that matters</h2>\n'
          '<p>A <b>static</b> code encodes your link directly in the pattern. Nothing to expire, '
          'nothing to renew — it works as long as the link works. A <b>dynamic</b> code encodes a '
          "redirect on the vendor's server, so they can charge you monthly to keep it alive. The "
          'full explainer: <a href="/blog/static-vs-dynamic-qr-codes/">static vs dynamic QR '
          'codes</a>.</p>\n'
          '<h2>The trial trap</h2>\n'
          '<p>Many "free QR code generators" quietly create dynamic codes on a short trial. '
          'Your printed flyers work beautifully — until the trial ends and every code goes dead. '
          'Red flags:</p>\n'
          '<ul>\n'
          '<li>The site asks for your email before generating.</li>\n'
          '<li>It mentions "scan analytics" or talks about "campaigns".</li>\n'
          '</ul>\n'
          '<p>A truly free static generator needs none of that.</p>\n'
          '<h2>The 30-second test</h2>\n'
          '<p>Before you trust a generator with your print run: generate a code <b>without '
          "creating an account</b>. If it works, it's static. Static codes from FreeQrly need no account, so there's nothing to expire. That's also why <a "
          'href="/blog/do-qr-codes-expire/">QR codes don\'t have to expire</a>.</p>\n'
          "<h2>What can still break (it's not the code)</h2>\n"
          '<p>A static code lasts forever, but its destination might not: if you delete the page '
          'it links to, the code "stops working". Link to stable URLs you control, and your codes '
          'will outlive most of your marketing materials.</p>\n'
          '<h2>Make yours</h2>\n'
          '<p>Pick any type in the <a href="/">free generator</a> — link, vCard, WiFi — download '
          'the PNG or SVG, and print it. No sign-up needed for a static code, no trial, no expiry date hiding in the fine '
          'print.</p>\n',
  'date': 'October 14, 2026',
  'datePublished': '2026-10-14',
  'desc': "Free QR codes that don't expire do exist — they're called static codes. How to spot "
          'trial-trap generators and make codes that last forever.',
  'faq': [('Do free QR codes expire?',
           "Static ones don't — the destination is baked into the pattern. Dynamic ones from "
           'trial-based generators stop working when the subscription or trial ends.'),
          ('How can I tell if my QR code will expire?',
           "If the generator required an account or email, it's almost certainly dynamic and tied "
           'to a subscription. True static generators work with no sign-up.'),
          ("What's the catch with FreeQrly?",
           "There isn't one for static codes: they're generated entirely in your browser, so "
           "there's no server cost to pass on to you.")],
  'h1': 'Free codes that <span class="hl hl-mint">never</span> expire',
  'lede': "Yes, they exist — they're called static QR codes. Here's how to tell them apart from "
          'the trial-trap kind, and how to make yours in 30 seconds.',
  'mascot': 'privacy',
  'slug': 'free-qr-codes-that-dont-expire',
  'title': "Free QR Codes That Never Expire | FreeQrly"}]


POSTS += [{'body': '\n'
          '<h2>Why "no upload" matters</h2>\n'
          '<p>QR codes often contain sensitive things: WiFi passwords, event tickets, boarding '
          "passes, private links. Uploading that image to a stranger's server — just to read it — "
          "is a privacy trade most people don't realize they're making. FreeQrly's <a "
          'href="/scan/">QR scanner</a> decodes the image with JavaScript on your device (the '
          '<a href="https://github.com/cozmo/jsQR">open-source jsQR library</a>). The image never leaves the page.</p>\n'
          '<h2>Two ways to scan</h2>\n'
          '<p><b>Camera:</b> hit "Start camera", point at the code, done. Uses your rear camera on '
          "phones. Your browser will ask for camera permission once — that's between you and your "
          'browser; we never see the feed.</p>\n'
          '<p><b>Upload:</b> got a screenshot, a saved flyer, or a photo with a code in it? Upload '
          "the image and it's decoded instantly. This even works <b>offline</b> — load the page "
          'once, disconnect, and upload scanning still works.</p>\n'
          '<h2>What you get back</h2>\n'
          '<p>The raw decoded content, plus smart actions: links get an "Open link" button (check '
          'the URL first — the <a href="/blog/how-to-scan-a-qr-code/">scanning guide</a> has a '
          '3-second safety habit), everything else gets a Copy button.</p>\n'
          "<h2>When it can't read your code</h2>\n"
          '<p>Blurry photos, tiny codes, heavy glare — the usual suspects. The full fix list is in '
          '<a href="/blog/why-is-my-qr-code-not-working/">why your QR code won\'t scan</a>. And if '
          'you need to <a href="/">make your own QR code</a> instead, that\'s the main studio — '
          'also free, also private.</p>\n',
  'date': 'October 14, 2026',
  'datePublished': '2026-10-14',
  'desc': 'Scan a QR code online in seconds: use your camera or upload a photo or screenshot. '
          'Decoded in your browser, so nothing is ever uploaded. No app, no sign-up.',
  'faq': [('Is it safe to scan QR codes online?',
           'It depends where the image goes. Many online scanners upload your image to their '
           'server. FreeQrly decodes it locally in your browser, so nothing is transmitted '
           'anywhere.'),
          ('Do I need to download an app to scan QR codes?',
           'No. The scanner runs in any modern browser on phone or desktop — camera mode on '
           'mobile, image upload everywhere.'),
          ('Can I scan a QR code from a screenshot?',
           "Yes — upload the screenshot and it's decoded instantly, even offline after the page "
           'has loaded.')],
  'h1': 'Scan QR codes <span class="hl hl-mint">online</span>, privately',
  'howto': [('Open the scanner',
             'Go to the <a href="/scan/">FreeQrly scanner</a> — no app to install, no account needed.'),
            ('Use your camera or upload',
             'Point your camera at the code, or upload a photo or screenshot that contains one.'),
            ('Get the result instantly',
             'The decoded text or link appears immediately. Links get an Open button; everything '
             'else gets Copy.')],
  'lede': "Many online QR scanners ask you to upload your image to their server. Ours doesn't — the "
          'code is decoded right in your browser. Camera or image upload, free forever.',
  'mascot': 'scanner',
  'slug': 'scan-qr-code-online',
  'title': 'Scan Any QR Code Online Free — No App, No Upload | FreeQrly',
  'sources': [('https://github.com/cozmo/jsQR', 'jsQR on GitHub', 'A pure JavaScript QR code reading library. Takes in raw images and locates, extracts and parses any QR code found within.')]},
 {'body': """<p><strong>The short answer: you do not need a second phone, and you do not need to point a camera at your own screen.</strong> A QR code that arrives as a photo, a screenshot, a message attachment, or a picture on a web page can be read from the image itself. On an iPhone, open the image in Photos and press and hold the code. On Android, open it in Google Photos and tap the Lens button. On a computer, upload the image to a decoder that reads it in your browser, such as <a href="/scan/">FreeQrly's scanner</a>. The rest of this guide is about choosing the right one of those paths for where your image actually lives, cleaning up a stubborn image before you give up on it, and keeping private images private while you do it.</p>

<p>The core distinction is simple. A live camera reads a pattern in front of it. An image reader reads a pattern already stored as pixels. The two jobs look similar, but they use different tools, and reaching for the live camera when the code is already a file is the most common reason people conclude a code "cannot be scanned" when it can. If the code is in your hand as a file, start with an image reader, not with a camera.</p>

<h2>Where the image lives decides the method</h2>
<table>
<tr><th>Where the code is</th><th>First method to try</th><th>What you need</th></tr>
<tr><td>A photo or screenshot on your iPhone</td><td>Photos, press and hold the code</td><td>Nothing to install</td></tr>
<tr><td>A photo or screenshot on your Android phone</td><td>Google Photos, Lens button</td><td>Google Photos and Lens, already on most Android phones</td></tr>
<tr><td>A photo on a Samsung Galaxy</td><td>Gallery with Bixby Vision, or the Quick Settings scanner's gallery icon</td><td>Nothing to install</td></tr>
<tr><td>An image on a computer, or a code on a web page</td><td>A browser decoder with image upload</td><td>The saved image file, or a screenshot of the page</td></tr>
<tr><td>An image someone sent you in a chat or email</td><td>Save it first, then use the method for your phone</td><td>The saved file, so you are not reading inside a chat bubble</td></tr>
<tr><td>A code inside a video</td><td>Pause on a sharp frame, screenshot it, then read the screenshot</td><td>A still frame where the code is in focus and fully visible</td></tr>
</table>

<h2>The basic steps, whichever device you use</h2>
<ol>
<li><strong>Get the image into a form a reader can open.</strong> Save an attachment, take a screenshot of a code shown on screen, or download the picture from the page. A reader needs a file or an open image, not a thumbnail in a chat list.</li>
<li><strong>Open the image full-screen.</strong> Readers work on what they can see. A code shrunk to a thumbnail in a message thread is a much smaller target than the same code opened full-screen, and opening it full-screen costs nothing.</li>
<li><strong>Use your phone's built-in image reader first.</strong> On iPhone, Photos; on Android, Google Photos with Lens; on Samsung, Gallery. These readers run on the device and need no upload, which matters for the privacy section below.</li>
<li><strong>Read the preview before you open anything.</strong> The same rule as live scanning applies, with one extra reason: an image forwarded to you has passed through someone else's hands, and the preview is your check that the code leads where the sender said it does.</li>
<li><strong>If the first reader finds nothing, clean the image and try again</strong> — crop, brighten, and retry — before you conclude the code is unreadable. The cleaning steps below rescue more images than any change of reader.</li>
</ol>

<h2>On iPhone: Photos, press and hold</h2>
<p>Open the photo or screenshot in the Photos app and press and hold the QR code itself. The phone detects the code in the image and offers the link or action, which you tap after reading the preview. That is the whole method, and it covers the most common cases: a screenshot a friend sent you, a photo of a poster you took yesterday, a boarding pass saved to your camera roll, a code inside an email that you screenshotted rather than saved. If pressing and holding does nothing, check two things before anything else: that you are pressing on the code itself rather than on empty space near it, and that the code is fully visible in the image rather than cut off at an edge. A code cropped by the screenshot's edge is the image equivalent of a code cropped by the camera's frame, and no reader can reconstruct the missing corner.</p>
<p>When the code is not a saved photo at all — it is showing in a message, an email, or a web page on the same phone — take a screenshot first, then open the screenshot in Photos and press and hold the code. This two-step dance feels clumsy the first time and becomes automatic quickly, and it is the answer to the question that confuses the most people: you cannot point your own camera at your own screen, so you capture the screen and read the capture instead. Live codes in front of you are covered in <a href="/blog/how-to-scan-qr-code-on-phone/">the phone scanning guide</a> and <a href="/blog/how-to-scan-a-qr-code/">the general scanning guide</a>.</p>

<h2>On Android: Google Photos and Lens</h2>
<p>Open the image in Google Photos and tap the Lens button. Lens analyses the image, finds the code, and shows the decoded link or action, which you tap after reading the preview. Lens reads pixels, not sources, so it works for a saved photo, a screenshot, or a downloaded image alike. If you do not see a Lens button, look for it in the image's options or share menu. You can also reach Lens from the Google app by tapping its Lens icon and choosing the image.</p>
<p>On a Samsung Galaxy, there is an additional built-in path. Open the image in the Samsung Gallery app and tap the Bixby Vision button; the phone reads the image and offers to open the link or copy it. Samsung's support guide, updated in October 2026, describes the same path through the Quick Settings scanner: open Quick Settings, tap Scan QR code, tap the gallery image icon at the bottom, choose the photo, and confirm. Either door leads to the same result, so use whichever you find first. If your phone is neither a Samsung nor a phone with Google Photos, the fallback is the same as on a computer: save the image and upload it to a browser decoder, which is covered next.</p>

<h2>On a computer: upload to a browser decoder</h2>
<p>A computer has no built-in image reader for QR codes in the way a phone does, so this is where a browser decoder earns its keep. Save the image — or take a screenshot of the code on the web page, in the document, or in the presentation — and upload it to a decoder. <a href="/scan/">FreeQrly's scanner</a> decodes the image in your browser, so the image never leaves the page; that detail matters most exactly when the screenshot contains something private, which is often, and the privacy section below explains why. The decoder returns the raw decoded content, with a link button for links and a copy button for everything else. Read the decoded link before you open it, just as you would read a phone's preview.</p>

<h2>Images other people send you</h2>
<p>A code sent to you in a chat, an email, or a social post deserves one extra habit: save it before you scan it. Reading inside a chat bubble means reading a small, possibly compressed version of the image, inside an app that may not offer a reader at all. Saving the image gives you the full file, opens it in Photos or Google Photos where the reader lives, and lets you crop and brighten it if the first attempt fails. It also gives you a moment to think: a code arriving from a sender you do not know, with an urgent story attached, is the image version of the unexpected message the safety guides warn about. Save it, read the preview, and only then decide.</p>

<h2>Cleaning up a stubborn image</h2>
<p>Most unreadable images are not unreadable codes; they are readable codes buried in a bad picture. Work through these fixes in order, and retest after each one, because the first fix that works saves you the rest.</p>
<ul>
<li><strong>Crop tight around the code.</strong> Cut away the chat window, the surrounding text, the table, and the background. Keep the quiet zone — the blank margin around the code — inside the crop.</li>
<li><strong>Straighten and flatten.</strong> A code photographed at an angle, on a curved surface, or in perspective is stretched in the image. If your photo app offers a straightening tool, use it lightly; otherwise retake the photo straight-on.</li>
<li><strong>Brighten, do not sharpen blindly.</strong> Raising brightness or contrast can rescue a code shot in dim light. Heavy sharpening can invent edges that are not there, so brighten first and sharpen only a little.</li>
<li><strong>Try the original file.</strong> If you have been working from a compressed chat copy, go back to the original photo, the original download, or a fresh screenshot. Editing cannot restore detail that compression removed.</li>
<li><strong>Try a different reader.</strong> If Photos finds nothing, try Lens; if Lens finds nothing, try a browser decoder; if a browser decoder finds nothing, try the other phone in the house. A code on the edge of readability sometimes passes one reader and not another. A code that no reader can read from the original file should be replaced by the sender.</li>
</ul>

<h2>Special cases: video stills, multiple codes, and tiny codes</h2>
<p><strong>A code inside a video</strong> is a screenshot problem in disguise: pause on a frame where the code is sharp, fully visible, and not in motion, screenshot that frame, and read the screenshot. <strong>Multiple codes in one image</strong> — a poster, a page of tickets — should be read one at a time: crop to a single code, read it, and repeat, since a reader shown several codes will typically pick one, and it may not be the one you wanted. <strong>A tiny code in a large image</strong> may simply be too few pixels to resolve; crop to it, and if the modules still blur together when you zoom in, the image does not contain enough detail — ask for a closer photo, a higher-resolution download, or a fresh code.</p>

<h2>Privacy: what your screenshot contains besides the code</h2>
<p>Screenshots and photos almost always contain more than the QR code. A screenshot of a chat contains the conversation around the code. A photo of a ticket contains the name, the booking reference, and the barcode next to the code. A screenshot of a payment page contains amounts and account details. Before you upload any such image to a decoder, look at what else is in the frame, and crop it out. Cropping is not just a readability fix; it is a privacy fix, and it costs the same few seconds either way.</p>
<p>The deeper question is where the image goes. Many online decoders upload your image to their server to read it, which means a stranger's server receives your screenshot — chat, ticket, and all — just to read one code. A decoder that reads the image in your browser, like <a href="/scan/">FreeQrly's scanner</a>, never sends the image anywhere; the reading happens on your device, in the page, and the image stays with you. Prefer a local decoder for any image you would not email to a stranger, and crop before you upload even then.</p>

<h2>The honest comparison: built-in readers, browser decoders, and scanner apps</h2>
<p>For a code in an image, three kinds of tool compete, and the honest ranking depends on the image, not on the tool's marketing. Built-in readers — Photos on iPhone, Lens on Android, Gallery on Samsung — are the best first choice for a saved image on your own phone: they are already installed, they run on the device, and they need no upload. Browser decoders are the best choice on a computer, and the best backup on a phone when the built-in reader fails, provided the decoder reads locally in the browser rather than uploading your image. Scanner apps are the weakest default for this job: they add an install, a permission screen, and often ads or an account, in exchange for a capability your phone already has.</p>
<p>One more honest note: no reader rescues a code whose detail is gone. A heavily compressed forward, a blurred video frame, a code cut off at the edge of a screenshot — these are missing-data problems, not reader problems, and switching readers five times will not restore what was never captured. The fix for missing data is a better original, and asking the sender for one is faster and more honest than trying every decoder on the internet. Readers are good at finding codes in images; they are not good at inventing codes that are not there.</p>

<h2>When the image reads but the destination fails</h2>
<p>Sometimes the image reads perfectly and the result still disappoints: a dead link, a moved page, a form that no longer exists, a ticket that has already been used. That is not a scanning failure; it is a destination failure, and the fix belongs to whoever issued the code. A static code holds its destination directly, so if the destination is gone, the code has nothing to say — and if the destination moved, only the issuer can point the code somewhere new, which is exactly what a dynamic code is for: it stays editable after printing, with scan statistics, under a free account. For codes that will not read at all, see <a href="/blog/why-is-my-qr-code-not-working/">why your QR code won't scan</a> and <a href="/blog/why-is-my-qr-code-blurry/">why your QR code is blurry</a>. If the link is dead, ask the sender for a fresh code rather than rescanning.</p>

<h2>Make a code worth sending as an image</h2>
<p>The other side of this guide is worth a paragraph, because the codes people struggle to read from images are often codes that were made badly in the first place. If you are the one sending a code as an image, send the original file, not a screenshot of a screenshot; keep the code large in the frame, with its quiet zone intact and dark modules on a light background; and test it by reading it back from the image yourself before you send it. FreeQrly's generator covers 17 types, and a static code made there is free with no sign-up, no watermark, and no expiry, so a test code costs nothing. If the code will be forwarded or reused, consider a dynamic code instead: it stays editable if the destination changes, reports scan statistics, and is free for 20 codes, currently with unlimited availability during the promotional period, and with unlimited scans. For many codes at once, <a href="/batch-qr-code/">batch generation</a> makes one code per link. Send a clean original, and the person on the other end will not need this guide's cleaning section at all.</p>""",
  'date': 'October 14, 2026', 'updated': "November 3, 2026", 'dateModified': "2026-11-03", 'sources': [
  ('https://www.samsung.com/uk/support/mobile-devices/how-to-scan-qr-code-on-your-galaxy-phone-or-tablet/', 'Samsung Support: How to scan QR codes on your Samsung phone', "ADDED (the original post had no sources field at all). Updated October 6, 2026 (shown on the page, verified by opening it 2026-11-03). Supports: Gallery with Bixby Vision for a saved picture, and the Quick Settings Scan QR code tile's gallery image icon for choosing a photo and extracting its link."),
],
  'datePublished': '2026-10-14',
  'desc': 'Your QR code is in a photo, not in front of your camera. Here is how to decode it on '
          'iPhone, Android, and PC — free, no app needed.',
  'faq': [
  ('How do I scan a QR code from a screenshot on iPhone?', 'Open the screenshot in the Photos app and press and hold the QR code itself. The phone detects the code in the image and offers the link or action; read the preview before you tap it.'),
  ('How do I scan a QR code from an image on Android?', 'Open the image in Google Photos and tap the Lens button. Lens reads the code inside the image and shows the decoded link or action. On a Samsung Galaxy you can also open the image in Gallery and tap the Bixby Vision button.'),
  ('How do I scan a QR code from an image on a computer?', "Save the image, or screenshot the code on the page, and upload it to a browser decoder. Prefer a decoder that reads the image in your browser, so the image is never sent to a server — FreeQrly's scanner works that way."),
  ('Someone sent me a QR code in a chat. How do I scan it?', 'Save the image first, then open the saved file in Photos or Google Photos and use the built-in image reader. Reading inside a chat bubble means reading a smaller, possibly compressed copy, and the chat app may offer no reader at all.'),
  ("Why can't the decoder read my picture?", 'Usually the code is cut off at an edge, too small in the frame, blurred, or shot at an angle. Crop tight around the code while keeping its quiet zone, brighten if it is dim, try the original file instead of a compressed forward, and try a different reader. If no reader can read the original file, ask the sender for a fresh code.'),
  ('What if one image contains several QR codes?', 'Crop to a single code and read it, then repeat for the next. A reader shown several codes at once will typically pick one, and it may not be the one you wanted.'),
  ('Is it safe to upload a screenshot to an online decoder?', 'Crop out everything except the code first — screenshots often contain chats, tickets, or payment details beside the code. Prefer a decoder that reads locally in your browser, so the image is never uploaded to a server.'),
],
  'h1': 'Scan a QR code <span class="hl hl-honey">from a picture</span>',
  'howto': [
  ('Get the image into a form a reader can open', 'Save an attachment, take a screenshot of a code shown on screen, or download the picture from the page.'),
  ('Open the image full-screen', 'Readers work on what they can see, so open the image full-screen rather than reading a thumbnail in a message thread.'),
  ("Use your phone's built-in image reader first", 'On iPhone, open the image in Photos and press and hold the code. On Android, open it in Google Photos and tap the Lens button. On Samsung, Gallery with Bixby Vision works too.'),
  ('Read the preview before you open anything', 'Check that the decoded link or action matches what the sender said the code leads to, especially for a forwarded image.'),
  ('If the first reader finds nothing, clean the image and try again', 'Crop tight around the code while keeping its quiet zone, brighten if it is dim, try the original file instead of a compressed forward, and try a different reader before concluding the code is unreadable.'),
],
  'lede': "The code is in a photo, not in front of your camera. Here's how to decode it on iPhone, "
          'Android, and desktop — no app required.',
  'mascot': 'scanner',
  'slug': 'scan-qr-code-from-image',
  'cta': {'title': 'Try it yourself — free', 'text': 'Everything in this article works in the FreeQrly studio right now. Static codes, all 17 content types, PNG and SVG export.', 'href': '/#studio', 'btn': 'Open the studio'},
  'title': 'How to Scan a QR Code from a Picture, Photo, or Screenshot | FreeQrly'},
 {'body': """<p>Check-in lines, ticket chaos, “where are the photos?” — a few well-placed QR codes solve the recurring event headaches. The trick is not the code itself; it is matching each code to one moment in the guest's journey, and choosing static or dynamic for each moment deliberately. A code on the invitation does a different job from a code on the exit sign, and printing the wrong kind in the wrong place is how events end up with a wall of codes nobody scans.</p>
<p>Start from the guest, not from the technology. A guest meets your event in roughly five moments: they hear about it, they commit, they arrive, they take part, and they leave. Each moment has one question — when is it, am I in, where do I go, what is happening, what did I think — and each question has a code that answers it in one scan.</p>
<h2>The event code map</h2>
<table>
<tr><th>Guest moment</th><th>The code</th><th>Where it goes</th><th>Static or dynamic</th></tr>
<tr><td>Before: hearing about it</td><td>Add-to-calendar code (event type)</td><td>Invitation, save-the-date, email</td><td>Static — the date, time, and venue rarely change, and a keepsake invitation should keep working</td></tr>
<tr><td>Before: committing</td><td>RSVP or registration form</td><td>Invitation details card, event page</td><td>Static if the form link is final; dynamic if the form might move</td></tr>
<tr><td>Before: tickets</td><td>Ticket validation page, one code per ticket</td><td>Ticket email, printed ticket</td><td>Dynamic when a ticket can be transferred or cancelled; static only for a simple, non-transferable ticket</td></tr>
<tr><td>Arrival: check-in</td><td>Check-in form or “I'm here” page</td><td>Confirmation email, entrance sign</td><td>Dynamic if the check-in page or the day's schedule might change</td></tr>
<tr><td>During: agenda and speakers</td><td>Agenda page, speaker bios</td><td>Program, session signs, slide footers</td><td>Dynamic — agendas change, speakers drop out, rooms move</td></tr>
<tr><td>During: connectivity</td><td>Venue WiFi</td><td>Entrance and table signage</td><td>Static — the network rarely changes on the day</td></tr>
<tr><td>During: photos</td><td>Shared photo album</td><td>Table cards, photo wall, closing slide</td><td>Dynamic if you might switch albums; static if the album is set</td></tr>
<tr><td>After: feedback</td><td>Short feedback form</td><td>Exit signage, closing slide, thank-you email</td><td>Dynamic if you reuse the sign for the next event</td></tr>
</table>
<p>The pattern in that table is the whole strategy: anything that might change after printing goes dynamic, and anything fixed goes static. A static code never expires — right for a keepsake invitation, wrong for an agenda that will be edited the morning of the event.</p>
<h2>Before the event: invitations, calendar, and RSVP</h2>
<p>The invitation is where most event codes fail, because organizers print a code that leads to a homepage and expect guests to find the RSVP form themselves. Link the code to the form, not to the site. Build your RSVP form first — a simple form tool works fine — then generate the code, print it on the invitation suite, and guests scan, tap, and respond. No stamps, no lost reply cards, no deciphering handwriting. After the responses roll in, the form tallies them automatically, meal choices included; export to a sheet, share it with the caterer, and the admin is done.</p>
<p>Pair the RSVP code with an add-to-calendar code, the most underused event code there is. One scan drops the event — title, start and end time, location — straight into the guest's calendar on both iPhone and Android. Print it on the invitation, and one less step sits between the invite and the calendar, which may mean fewer no-shows. A wedding invitation suite is the classic case: the RSVP code goes on the details card, the calendar code beside it, and the photo album code waits for the table cards. The same invitation trick works for holiday parties — see the <a href="/christmas-qr-code/">Christmas QR code generator</a>.</p>
<p>Word the invitation code the way you would word an instruction to a stranger. Print exactly what to do next to the code: “Scan to RSVP by June 1st.” Older guests may need the nudge, and the truly scan-averse still need a phone number on the invitation. Every code should sit beside a short printed alternative — a link or a phone number — so a guest with a dead battery, no signal, or no camera phone is not locked out.</p>
<h2>Tickets: one code per ticket, and what that really means</h2>
<p>For ticketed events, link each ticket to its own validation page rather than printing one shared code on every ticket. A shared code cannot tell one ticket from another, so it cannot catch a ticket scanned twice — and a screenshot of a shared code is a free ticket for anyone who receives it.</p>
<p>Batch generation turns a list of ticket links into a set of codes in one download. Name the files by ticket or guest and test-scan a sample before sending. At the door, the check-in team needs one thing above all: a fallback. Phones die, screens crack, and screenshots arrive too dim to read. Keep a printed guest list at the entrance, and train the door team to check a name when a code will not read.</p>
<h2>At the door: check-in without the clipboard queue</h2>
<p>Put a code on the confirmation email linking to a check-in form, or to a simple “I'm here” page. Guests scan at the door instead of spelling their names for a volunteer with a clipboard. For a small event, that form can be as simple as a name field and a submit button.</p>
<p>Three details make door check-in work. First, print the entrance code large and at chest height, where a guest holding a phone naturally points it — not on a table where people queue behind it, and not on a swinging door. Second, give the door team a second way in: a printed link and the guest list on paper. Third, decide before doors open what happens when a code has already been used. A ticket scanned twice is either a returning guest or a screenshot doing the rounds; the door team needs a rule, not a debate in front of a queue.</p>
<h2>During the event: agenda, speakers, WiFi, and the photo wall</h2>
<h3>Agenda and speaker bios</h3>
<p>A code on the program — or in the footer of each session slide — linking to the live agenda page saves you from reprinting the program every time a session moves rooms. This is the strongest case for dynamic codes at an event: the printed pattern stays the same while the destination changes from your Dashboard. Speaker bios work the same way.</p>
<h3>Venue WiFi</h3>
<p>Attendees will ask for WiFi. A <a href="/wifi-qr-code/">WiFi QR code</a> on signage connects them in one scan — no password spelling over loud music, no queue at the help desk. Put it where people first look for it: the entrance, the registration desk, and the tables, not only on a slide that disappears after thirty seconds. One honest trade-off: anyone who photographs the printed code can join the network, so treat a venue WiFi code like a guest key.</p>
<h3>The shared photo album</h3>
<p>Every event has the same problem: the photos scatter across fifty phones, and the organizer spends the next week begging for them. A code linking to a shared album on table cards fixes it — guests upload their shots in one tap, all night, into one place. Print it on the table cards, on a photo wall sign, and on the closing slide, where guests see it when they take a photo. Check the album's sharing settings before the event: anyone with the link can usually add to a shared album. If the album is meant for guests only, keep the code inside the room rather than on a public event page.</p>
<h2>After the event: feedback while it is still fresh</h2>
<p>A code linking to a short feedback form on the exit signage or the closing slide catches guests while the event is still fresh, instead of competing with a follow-up email days later that most guests will ignore. Keep the form to two questions: one rating and one open box for what to change. A ten-question survey at the exit gets abandoned; a two-question form gets answered on the walk to the car. The thank-you email the next day can carry the same code again, plus the photo album link, for guests who left too quickly.</p>
<p>After the event is also when the static-versus-dynamic choice pays off a second time. A dynamic code on a reusable sign can be repointed at the next event's feedback form, so the sign never needs reprinting. A static code on a keepsake keeps working for years as a memento. Decide which kind of afterlife each sign should have before you print it.</p>
<h2>Static or dynamic: the before-and-after difference</h2>
<p>The honest comparison is not “dynamic is better.” The two kinds fail differently, and an event is exactly where both failure modes show up:</p>
<table>
<tr><th></th><th>Static</th><th>Dynamic</th></tr>
<tr><td><strong>What it holds</strong></td><td>The destination itself, inside the pattern</td><td>A short link that redirects to the destination</td></tr>
<tr><td><strong>If the destination changes after printing</strong></td><td>The code breaks; reprint</td><td>Edit the destination in the Dashboard; every printed copy follows</td></tr>
<tr><td><strong>If you want to know what got scanned</strong></td><td>Nothing is recorded; static codes never report home</td><td>Scan statistics show totals, timing, and breakdowns — see <a href="/blog/dynamic-qr-code-statistics/">what dynamic QR code statistics tell you</a></td></tr>
<tr><td><strong>Needs an account</strong></td><td>No — free, no sign-up, no watermark, never expires</td><td>Yes — free sign-in, 20 codes on the free account, unlimited scans during the limited-time promotion</td></tr>
<tr><td><strong>Best event uses</strong></td><td>Invitations, calendar codes, WiFi, keepsakes</td><td>Agenda, check-in, feedback, reusable signage, anything that might move</td></tr>
<tr><td><strong>Failure mode</strong></td><td>Silent: a changed link means a dead code nobody reports</td><td>Dependent: the redirect service must stay up for the code to work</td></tr>
</table>
<p>A practical rule: use dynamic codes for everything the event team controls on the day — agenda, check-in, feedback — and static codes for everything the guest keeps — invitations, calendar entries, photo albums that should outlive the event. If anyone might need to change where a code points after it is printed, make it dynamic.</p>
<h2>Printing and testing: the unglamorous part that decides everything</h2>
<p>Event codes get scanned in chaotic lighting by hurried people. Print for that reality, not for a design mockup:</p>
<ul>
<li><strong>Go bigger than you think.</strong> The <a href="/blog/qr-code-print-size-guide/">1:10 distance rule of thumb</a> is a good starting point: a code scanned from a metre away needs to be roughly ten times larger than one scanned from ten centimetres. Size each one for its actual distance.</li>
<li><strong>Keep contrast high and the margin clear.</strong> Dark ink on a light background, with a clear quiet margin around the code. A code printed over a busy photo, or in brand colours with low contrast, is the most common reason an otherwise fine code fails at an event.</li>
<li><strong>Print for damage.</strong> Tickets get folded, table cards get spilled on, outdoor signs get rained on. The QR standard, ISO/IEC 18004:2024, defines four error-correction levels — L, M, Q, and H — recovering 7%, 15%, 25%, and 30% of the symbol's codewords respectively, so a code with a higher level keeps scanning after more of it is damaged. Use a higher level for anything guests will handle, and keep logos small and centred so they do not eat into that margin.</li>
<li><strong>Test on both iPhone and Android before printing a hundred of anything.</strong> The built-in camera on modern phones reads codes with no app needed — Apple's support page describes opening Camera or the Control Center scanner, holding the phone so the code appears in frame, and tapping the link that appears — but camera behaviour varies between models, and a code that scans on one phone in bright light may fail on another in a dim hall. Test the actual print, at the actual size, in lighting like the venue's.</li>
<li><strong>One code per sign, with a label.</strong> Two codes side by side make guests hesitate and cameras pick the wrong one. Label every code with what it does — “Scan for WiFi,” “Scan for photos” — because a bare code at an event is a code guests walk past.</li>
</ul>
<p>One more number worth knowing before you plan around phones: in Pew Research Center's 2026 survey of United States adults, 91% said they owned a smartphone, up from 35% in the Center's first such survey in 2011. That is a United States figure, from a survey of 5,511 adults conducted from January 30 to June 18, 2026 — not a global rate, and not a promise about your particular guest list. Its practical meaning is modest: for most audiences, planning around phone cameras is planning around the device nearly everyone already carries, while still keeping a printed alternative for the rest.</p>
<h2>What can go wrong — and the fix for each</h2>
<ul>
<li><strong>A code leads to a page that moved.</strong> Fix: dynamic codes for anything the team might move, and a final link check the morning of the event, from a phone, on the venue's network.</li>
<li><strong>Guests cannot connect because the WiFi code is on one slide.</strong> Fix: WiFi codes on permanent signage at the entrance and the tables, not only on a slide.</li>
<li><strong>The photo album fills with uploads from strangers.</strong> Fix: keep the album code inside the room, check the sharing settings before doors open, and change the album link after the event if the link escaped.</li>
<li><strong>A ticket screenshot does the rounds.</strong> Fix: one code per ticket, a rule for second scans at the door, and the paper guest list as backup.</li>
<li><strong>Older guests or guests without smartphones are stranded.</strong> Fix: a phone number on the invitation, a paper list at the door, and a printed agenda beside the code. The code is an additional route, never the only one.</li>
</ul>
<h2>Event code checklist</h2>
<ul>
<li>Check-in: a code on the confirmation email, scanned at the door.</li>
<li>Add-to-calendar: on the invitation, so guests keep the date.</li>
<li>RSVP: on the details card, linking to the form.</li>
<li>Tickets: one code per ticket, batch-generated, test-scanned before sending.</li>
<li>Agenda and speakers: on the program and slide footers, dynamic.</li>
<li>Photo album: on table cards, so shots land in one shared album.</li>
<li>Venue WiFi: on signage, so nobody spells the password over loud music.</li>
<li>Feedback: on exit signage and the closing slide, while the event is still fresh.</li>
</ul>
<p>Put together: one code per guest question, dynamic where things change, static where things should last, each code labelled, tested, and backed by a printed alternative. Make the codes in the <a href="/dynamic-qr-code/">dynamic QR code studio</a> for anything the event team might need to change, or as free static codes for the invitations and keepsakes — and if you are still deciding which kind you need, <a href="/blog/static-vs-dynamic-qr-codes/">static vs dynamic, explained honestly</a> lays out the trade-off without the sales pitch. Planning a wedding specifically? The <a href="/blog/wedding-rsvp-qr-code/">wedding RSVP guide</a> covers the invitation suite in detail.</p>""",
  'date': 'October 14, 2026', 'updated': "November 3, 2026", 'dateModified': "2026-11-03", 'sources': [
  ('https://support.apple.com/en-us/102680', 'Apple Support — Scan a QR code with your iPhone or iPad', 'Supports the test-scan method: open Camera or the Control Center Scan Code control, hold the phone so the code appears in frame, and tap the link that appears. Published September 14, 2026.'),
  ('http://www.iso.org/standard/83389.html', 'ISO/IEC 18004:2024 — QR code bar code symbology specification', "Supports the error-correction levels used in the printing section: L recovers 7%, M 15%, Q 25%, and H 30% of the symbol's codewords. 2024 edition of the standard."),
  ('https://www.pewresearch.org/internet/fact-sheet/mobile/', "Pew Research Center — Americans' Use of Mobile Devices in 2026", "Supports: 91% of United States adults said they owned a smartphone and 98% said they owned a cellphone of some kind, up from 35% smartphone ownership in the Center's first such survey in 2011. Based on a survey of 5,511 United States adults conducted January 30 to June 18, 2026, margin of error plus or minus 1.8 percentage points."),
],
  'datePublished': '2026-10-14',
  'desc': 'How to use QR codes for events: check-in, registration, tickets, photo sharing, and '
          'add-to-calendar codes. Free generator.',
  'faq': [
  ('How do I make a QR code for event check-in?', 'Link the code to your check-in form or registration page, print it for the entrance, and guests scan on arrival instead of queueing at a desk. Keep a printed guest list beside the scanner as a fallback for phones that die or screens that will not read.'),
  ('Can a QR code add an event to my calendar?', "Yes — calendar (VEVENT) QR codes open an 'add to calendar' prompt on iPhones and Androids. FreeQrly generates them free with its event type: title, start and end time, and location in one scan."),
  ('What QR codes do I need for an event?', 'At minimum: check-in/registration, a shared photo album, and venue WiFi. Add-to-calendar codes on invitations are the high-value extra. For conferences, add agenda and speaker codes; for ticketed events, add one code per ticket.'),
  ('Should event ticket codes be static or dynamic?', 'One code per ticket, and dynamic when a ticket can be transferred or cancelled or when the validation page might change — a dynamic code can be repointed without reprinting the ticket. A simple, non-transferable ticket with a final validation page can use a static code. Never print one shared code on every ticket: it cannot tell one ticket from another.'),
  ("What if a guest's ticket code will not scan at the door?", 'Check the name against the printed guest list instead of turning the guest away. Phones die, screens crack, and screenshots arrive too dim to read. Decide before doors open what the door team does when a code has already been used — a returning guest or a screenshot doing the rounds needs a rule, not a debate in front of a queue.'),
  ('Can I reuse event signage for the next event?', "Yes, if the codes on it are dynamic. A dynamic code on a reusable sign can be repointed at the next event's feedback form or agenda, so the sign never needs reprinting. Static codes are better for keepsakes — invitations and printed programs that should keep working for years."),
  ('How big should event QR codes be printed?', "Size each code for its actual scanning distance, using the 1:10 distance rule of thumb from the print size guide: a code scanned from a metre away needs to be roughly ten times larger than one scanned from ten centimetres. Keep contrast high, leave a clear quiet margin, and test the actual print on both iPhone and Android in lighting like the venue's before printing a full run."),
],
  'h1': 'QR codes for <span class="hl hl-blush">events</span>, done right',
  'lede': "Check-in lines, ticket chaos, 'where are the photos?' — a few well-placed QR codes "
          "solve the recurring event headaches. Here's the playbook.",
  'mascot': 'wedding',
  'slug': 'qr-codes-for-events',
  'cta': {'title': 'Try it yourself — free', 'text': 'Everything in this article works in the FreeQrly studio right now. Static codes, all 17 content types, PNG and SVG export.', 'href': '/#studio', 'btn': 'Open the studio'},
  'title': 'QR Codes for Events: Check-In, Tickets & More | FreeQrly'},
 {'body': '\n'
          '<h2>The setup</h2>\n'
          '<p>Build your RSVP form first (Google Forms is free and perfect for this — see the <a '
          'href="/google-form-qr-code/">Google Form QR generator</a>). Then generate the code, '
          'print it on the invitation suite, and guests scan → tap → done. No stamps, no lost '
          'reply cards, no deciphering handwriting.</p>\n'
          '<h2>Where to print it</h2>\n'
          '<ul>\n'
          '<li><b>Invitations:</b> on the details card, at least 2x2 cm.</li>\n'
          '<li><b>Save-the-dates:</b> link it to your wedding website.</li>\n'
          '<li><b>Table cards:</b> a second code linking to the <a href="/wedding-qr-code/">shared photo album</a> — guests upload their shots all night.</li>\n'
          '</ul>\n'
          '<h2>The add-to-calendar trick</h2>\n'
          '<p>Pair the RSVP code with an <a href="/?type=event">event QR code</a> on the '
          'invitation. One scan drops your wedding — date, time, venue — into their calendar. '
          'Fewer "wait, when was it again?" texts.</p>\n'
          '<h2>RSVP wording that works</h2>\n'
          '<p>Next to the code, print exactly what to do: <i>"Scan to RSVP by June 1st."</i> Older '
          'guests may need the nudge — and keep a phone number on the invitation for the truly '
          'scan-averse.</p>\n'
          '<h2>After the RSVPs roll in</h2>\n'
          '<p>Google Forms tallies responses automatically — meal choices included. Export to a '
          'sheet, share with the caterer, done. The whole pipeline costs nothing: free form, <a '
          'href="/">free QR code</a>, zero postage.</p>\n',
  'date': 'October 14, 2026',
  'datePublished': '2026-10-14',
  'desc': 'Wedding RSVP QR codes: link your RSVP form, print on invitations, track responses — '
          'no stamps, no lost reply cards. Free generator.',
  'faq': [('How do I create a QR code for my wedding RSVP?',
           'Make your RSVP form (Google Forms works great), paste its link into a free QR '
           'generator, and print the code on your invitations at 2x2 cm or larger.'),
          ('Should the RSVP QR code link to a form or a website?',
           'A form — one tap to respond. Link your wedding website separately for details like '
           'travel and registry.'),
          ('Do wedding QR codes expire?',
           "Static ones don't. Generate them months ahead; they'll scan on the day and for years "
           'after as a keepsake.')],
  'h1': 'Wedding <span class="hl hl-honey">RSVP</span> codes, minus the chase',
  'lede': 'Plenty of RSVPs arrive late because the reply card is sitting in a drawer. A QR code on '
          'the invitation — straight to your RSVP form — fixes the biggest wedding admin headache.',
  'mascot': 'wedding',
  'slug': 'wedding-rsvp-qr-code',
  'title': 'Wedding RSVP QR Codes: No More Chasing Replies | FreeQrly'}]


POSTS += [
 dict(
  slug="how-to-create-a-dynamic-qr-code",
  title="How to Create a Dynamic QR Code Free (Editable After Printing) | FreeQrly",
  desc="Create a dynamic QR code free: sign in, pick a type, style it, print it. Edit the destination later without reprinting — 20 free codes, currently unlimited.",
  h1="How to create a <span class='hl hl-mint'>dynamic</span> QR code",
  lede="A dynamic QR code lets you change the destination after printing — and see how many people scanned. Here's how to make one, free, in about a minute.",
  date="October 16, 2026", updated="November 3, 2026", dateModified="2026-11-03", sources=[
  ('http://www.iso.org/standard/83389.html', 'ISO/IEC 18004:2024', 'The QR Code symbology specification, Edition 4, published August 2024. Defines the error-correction levels, including High at about 30% of codewords, and the quiet zone of at least 4 modules on all four sides.'),
  ('https://www.qrcode-tiger.com/faq', 'QR TIGER FAQ', "Vendor's own FAQ page, accessed 2026-11-03 (no publication date shown on the page). Supports: 3 free dynamic codes with a 500 scan limit each; paid dynamic codes have unlimited scans while the subscription is valid; 'If your plan expires, it will stop working'; free static codes are unlimited and never expire."),
  ('https://www.qrcode-tiger.com/software-subscription', 'QR TIGER Subscription Plan Management', "Vendor's own subscription page, accessed 2026-11-03 (no publication date shown on the page). Supports: freemium plan with 3 dynamic codes at a 500 scan limit each; Regular US$7 with 12 dynamic codes; Advanced US$16 with 200; Premium US$37 with 600; Professional US$89 with 1,200."),
  ('https://www.the-qrcode-generator.com/pricing?lng=en&signup_source=custom-qr-code_explore_plans', 'The QR Code Generator (TQRCG) Pricing', "Vendor's own pricing page, accessed 2026-11-03 (no publication date shown on the page). Supports: Free plan with 2 dynamic codes and unlimited static codes; after a free trial ends, 2 dynamic codes remain active but display ads; on Uniqode, trial codes become inactive without a paid plan; Flex plan at US$10/month billed yearly."),
],
  datePublished="2026-10-16",
  mascot="faq",
  body="""<p>Yes — you can create a dynamic QR code free, in about a minute, and change where it points after you have printed it. Choose dynamic when the destination is not final yet, when you want to count scans, or when one printed code must serve a new page next month. Choose static when the destination will never change: a fixed link, a WiFi password, or a business card needs no account and no redirect. This guide covers the FreeQrly process, the redirect mechanism in plain language, and the free limits up front.</p>
<p>On FreeQrly, dynamic codes are free. Sign in with email and password, Google, or GitHub, and you get 20 dynamic codes on the free account, currently unlimited during the limited-time promotion. There is no trial period and no card required to start, and scans are unlimited. You can edit a code after printing, see its scan statistics, generate codes in bulk in static form, and use the API.</p>

<h2>Dynamic or static? Decide before you print</h2>
<p>The decision cannot be reversed for a code that is already printed. A static code holds the destination inside the pattern, so it can never be repointed. A dynamic code holds a short link that redirects to the destination, so the destination can be changed later. A printed static code with a wrong link needs a reprint; a printed dynamic code needs only an edit in the Dashboard.</p>
<table>
<tr><th>Your situation</th><th>Choose</th><th>Why</th></tr>
<tr><td>Link, WiFi password, or contact details will not change</td><td>Static</td><td>No account, no redirect, nothing to maintain</td></tr>
<tr><td>Landing page is not final, but the poster must go to print</td><td>Dynamic</td><td>Print now, repoint later</td></tr>
<tr><td>You need to report how many people scanned</td><td>Dynamic</td><td>Only dynamic codes report scans</td></tr>
<tr><td>Seasonal menu, event, or campaign changes often</td><td>Dynamic</td><td>One print run serves every season</td></tr>
</table>
<p>If you are still unsure, <a href="/blog/static-vs-dynamic-qr-codes/">static vs dynamic, explained honestly</a> gives more examples. In short: dynamic buys flexibility and measurement at the price of dependence on a redirect service and an account; static buys independence at the price of a destination frozen at print time.</p>

<h2>How a dynamic code actually works</h2>
<style>
.prose .qr-fig{background:#fff;border:1px solid #E8E0CE;border-radius:20px;padding:40px 44px;margin:36px 0}
.prose .qr-fig-eyebrow{font-size:12px;letter-spacing:2.5px;font-weight:bold;color:#8a6a1d;margin:0 0 12px}
.prose .qr-fig-title{font-size:28px;line-height:1.25;font-weight:bold;color:#1E2A32;margin:0 0 6px;letter-spacing:-.2px}
.prose .qr-fig-sub{font-size:15px;color:#666;line-height:1.7;margin:0 0 8px}
.prose .qr-fig-rule{width:48px;height:3px;background:#D9A441;margin:16px 0 28px}
.prose .qr-fig-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.prose .qr-fig-scroll svg{display:block;width:100%;min-width:620px;height:auto}
.prose .qr-fig-foot{font-size:13px;color:#777;line-height:1.7;margin:26px 0 0}
@media (max-width:640px){.prose .qr-fig{padding:24px 20px}.prose .qr-fig-title{font-size:22px}}
</style>
<figure class="qr-fig">

    <p class="qr-fig-eyebrow">HOW IT WORKS</p>
    <div class="qr-fig-title">Dynamic vs static: what changes after printing?</div>
    <p class="qr-fig-sub">A dynamic code points to a redirect you control. A static code points straight to the destination.</p>
    <div class="qr-fig-rule"></div>
    <div class="qr-fig-scroll"><svg viewBox="0 0 900 640" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">
      <defs>
        <marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
          <path d="M0,0 L9,3 L0,6 Z" fill="#2F4A62"/>
        </marker>
        <marker id="ahg" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
          <path d="M0,0 L9,3 L0,6 Z" fill="#D9A441"/>
        </marker>
        <marker id="ahgr" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
          <path d="M0,0 L9,3 L0,6 Z" fill="#999"/>
        </marker>
      </defs>
      <!-- DYNAMIC lane label -->
      <text x="20" y="40" font-size="13" font-weight="bold" letter-spacing="2.5" fill="#2F4A62">DYNAMIC</text>
      <rect x="20" y="48" width="48" height="3" fill="#D9A441"/>
      <!-- printed code -->
      <rect x="20" y="60" width="170" height="170" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
      <g transform="translate(67,76)" fill="#1E2A32">
<rect x="0" y="0" width="5" height="5"/>
<rect x="5" y="0" width="5" height="5"/>
<rect x="10" y="0" width="5" height="5"/>
<rect x="15" y="0" width="5" height="5"/>
<rect x="20" y="0" width="5" height="5"/>
<rect x="25" y="0" width="5" height="5"/>
<rect x="30" y="0" width="5" height="5"/>
<rect x="40" y="0" width="5" height="5"/>
<rect x="45" y="0" width="5" height="5"/>
<rect x="50" y="0" width="5" height="5"/>
<rect x="55" y="0" width="5" height="5"/>
<rect x="60" y="0" width="5" height="5"/>
<rect x="65" y="0" width="5" height="5"/>
<rect x="70" y="0" width="5" height="5"/>
<rect x="0" y="5" width="5" height="5"/>
<rect x="30" y="5" width="5" height="5"/>
<rect x="40" y="5" width="5" height="5"/>
<rect x="70" y="5" width="5" height="5"/>
<rect x="0" y="10" width="5" height="5"/>
<rect x="10" y="10" width="5" height="5"/>
<rect x="15" y="10" width="5" height="5"/>
<rect x="20" y="10" width="5" height="5"/>
<rect x="30" y="10" width="5" height="5"/>
<rect x="40" y="10" width="5" height="5"/>
<rect x="50" y="10" width="5" height="5"/>
<rect x="55" y="10" width="5" height="5"/>
<rect x="60" y="10" width="5" height="5"/>
<rect x="70" y="10" width="5" height="5"/>
<rect x="0" y="15" width="5" height="5"/>
<rect x="10" y="15" width="5" height="5"/>
<rect x="15" y="15" width="5" height="5"/>
<rect x="20" y="15" width="5" height="5"/>
<rect x="30" y="15" width="5" height="5"/>
<rect x="40" y="15" width="5" height="5"/>
<rect x="50" y="15" width="5" height="5"/>
<rect x="55" y="15" width="5" height="5"/>
<rect x="60" y="15" width="5" height="5"/>
<rect x="70" y="15" width="5" height="5"/>
<rect x="0" y="20" width="5" height="5"/>
<rect x="10" y="20" width="5" height="5"/>
<rect x="15" y="20" width="5" height="5"/>
<rect x="20" y="20" width="5" height="5"/>
<rect x="30" y="20" width="5" height="5"/>
<rect x="40" y="20" width="5" height="5"/>
<rect x="50" y="20" width="5" height="5"/>
<rect x="55" y="20" width="5" height="5"/>
<rect x="60" y="20" width="5" height="5"/>
<rect x="70" y="20" width="5" height="5"/>
<rect x="0" y="25" width="5" height="5"/>
<rect x="30" y="25" width="5" height="5"/>
<rect x="40" y="25" width="5" height="5"/>
<rect x="70" y="25" width="5" height="5"/>
<rect x="0" y="30" width="5" height="5"/>
<rect x="5" y="30" width="5" height="5"/>
<rect x="10" y="30" width="5" height="5"/>
<rect x="15" y="30" width="5" height="5"/>
<rect x="20" y="30" width="5" height="5"/>
<rect x="25" y="30" width="5" height="5"/>
<rect x="30" y="30" width="5" height="5"/>
<rect x="40" y="30" width="5" height="5"/>
<rect x="45" y="30" width="5" height="5"/>
<rect x="50" y="30" width="5" height="5"/>
<rect x="55" y="30" width="5" height="5"/>
<rect x="60" y="30" width="5" height="5"/>
<rect x="65" y="30" width="5" height="5"/>
<rect x="70" y="30" width="5" height="5"/>
<rect x="0" y="40" width="5" height="5"/>
<rect x="5" y="40" width="5" height="5"/>
<rect x="10" y="40" width="5" height="5"/>
<rect x="15" y="40" width="5" height="5"/>
<rect x="20" y="40" width="5" height="5"/>
<rect x="25" y="40" width="5" height="5"/>
<rect x="30" y="40" width="5" height="5"/>
<rect x="40" y="40" width="5" height="5"/>
<rect x="45" y="40" width="5" height="5"/>
<rect x="55" y="40" width="5" height="5"/>
<rect x="65" y="40" width="5" height="5"/>
<rect x="70" y="40" width="5" height="5"/>
<rect x="0" y="45" width="5" height="5"/>
<rect x="30" y="45" width="5" height="5"/>
<rect x="45" y="45" width="5" height="5"/>
<rect x="50" y="45" width="5" height="5"/>
<rect x="55" y="45" width="5" height="5"/>
<rect x="60" y="45" width="5" height="5"/>
<rect x="65" y="45" width="5" height="5"/>
<rect x="0" y="50" width="5" height="5"/>
<rect x="10" y="50" width="5" height="5"/>
<rect x="15" y="50" width="5" height="5"/>
<rect x="20" y="50" width="5" height="5"/>
<rect x="30" y="50" width="5" height="5"/>
<rect x="40" y="50" width="5" height="5"/>
<rect x="45" y="50" width="5" height="5"/>
<rect x="65" y="50" width="5" height="5"/>
<rect x="0" y="55" width="5" height="5"/>
<rect x="10" y="55" width="5" height="5"/>
<rect x="15" y="55" width="5" height="5"/>
<rect x="20" y="55" width="5" height="5"/>
<rect x="30" y="55" width="5" height="5"/>
<rect x="40" y="55" width="5" height="5"/>
<rect x="50" y="55" width="5" height="5"/>
<rect x="55" y="55" width="5" height="5"/>
<rect x="60" y="55" width="5" height="5"/>
<rect x="65" y="55" width="5" height="5"/>
<rect x="0" y="60" width="5" height="5"/>
<rect x="10" y="60" width="5" height="5"/>
<rect x="15" y="60" width="5" height="5"/>
<rect x="20" y="60" width="5" height="5"/>
<rect x="30" y="60" width="5" height="5"/>
<rect x="40" y="60" width="5" height="5"/>
<rect x="55" y="60" width="5" height="5"/>
<rect x="65" y="60" width="5" height="5"/>
<rect x="70" y="60" width="5" height="5"/>
<rect x="0" y="65" width="5" height="5"/>
<rect x="30" y="65" width="5" height="5"/>
<rect x="40" y="65" width="5" height="5"/>
<rect x="50" y="65" width="5" height="5"/>
<rect x="55" y="65" width="5" height="5"/>
<rect x="65" y="65" width="5" height="5"/>
<rect x="70" y="65" width="5" height="5"/>
<rect x="0" y="70" width="5" height="5"/>
<rect x="5" y="70" width="5" height="5"/>
<rect x="10" y="70" width="5" height="5"/>
<rect x="15" y="70" width="5" height="5"/>
<rect x="20" y="70" width="5" height="5"/>
<rect x="25" y="70" width="5" height="5"/>
<rect x="30" y="70" width="5" height="5"/>
<rect x="50" y="70" width="5" height="5"/>
      </g>
      <text x="105" y="178" text-anchor="middle" font-size="15" font-weight="bold" fill="#1E2A32">Printed code</text>
      <text x="105" y="199" text-anchor="middle" font-size="12" fill="#888">you print this once</text>
      <!-- scan arrow -->
      <line x1="190" y1="145" x2="227" y2="145" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
      <text x="208" y="132" text-anchor="middle" font-size="13" fill="#666">scan</text>
      <!-- redirect box -->
      <rect x="235" y="60" width="210" height="170" rx="12" fill="#2F4A62"/>
      <text x="340" y="122" text-anchor="middle" font-size="17" font-weight="bold" fill="#fff">FreeQrly redirect</text>
      <text x="340" y="146" text-anchor="middle" font-size="13" fill="#cfd8de">the code points here</text>
      <rect x="285" y="164" width="110" height="24" rx="12" fill="#D9A441"/>
      <text x="340" y="180" text-anchor="middle" font-size="11" font-weight="bold" letter-spacing="1.5" fill="#1E2A32">EDITABLE</text>
      <!-- destination A -->
      <line x1="445" y1="90" x2="497" y2="90" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
      <rect x="505" y="60" width="210" height="60" rx="10" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
      <text x="610" y="90" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">Destination A</text>
      <text x="610" y="110" text-anchor="middle" font-size="13" fill="#666">current target</text>
      <!-- destination B -->
      <line x1="445" y1="200" x2="497" y2="200" stroke="#D9A441" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#ahg)"/>
      <rect x="505" y="170" width="210" height="60" rx="10" fill="#FFFBF0" stroke="#D9A441" stroke-width="2"/>
      <text x="610" y="200" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">Destination B</text>
      <text x="610" y="220" text-anchor="middle" font-size="13" fill="#666">after you switch</text>
      <text x="610" y="152" text-anchor="middle" font-size="13" font-weight="bold" fill="#8a6a1d">switch anytime</text>
      <!-- stats connector -->
      <line x1="340" y1="230" x2="340" y2="264" stroke="#D9A441" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#ahg)"/>
      <text x="352" y="254" font-size="13" fill="#8a6a1d">every scan is counted</text>
      <!-- stats card -->
      <rect x="235" y="270" width="480" height="160" rx="12" fill="#FBF6EC" stroke="#E5DCC8" stroke-width="1.5"/>
      <text x="255" y="298" font-size="12" font-weight="bold" letter-spacing="1.5" fill="#2F4A62">SCAN STATISTICS</text>
      <rect x="595" y="282" width="110" height="22" rx="11" fill="#D9A441"/>
      <text x="650" y="297" text-anchor="middle" font-size="12" font-weight="bold" letter-spacing="1" fill="#1E2A32">SAMPLE DATA</text>
      <text x="255" y="326" font-size="12" letter-spacing="1" fill="#777">TOTAL SCANS · 30 DAYS</text>
      <text x="255" y="362" font-size="32" font-weight="bold" fill="#1E2A32">1,284</text>
      <text x="255" y="386" font-size="12" fill="#777">Top country: US</text>
      <text x="255" y="406" font-size="12" fill="#777">Top device: iPhone</text>
      <g>
        <rect x="420" y="373" width="14" height="12" rx="2" fill="#2F4A62"/>
        <rect x="444" y="368" width="14" height="17" rx="2" fill="#2F4A62"/>
        <rect x="468" y="376" width="14" height="9" rx="2" fill="#2F4A62"/>
        <rect x="492" y="362" width="14" height="23" rx="2" fill="#2F4A62"/>
        <rect x="516" y="355" width="14" height="30" rx="2" fill="#2F4A62"/>
        <rect x="540" y="359" width="14" height="26" rx="2" fill="#2F4A62"/>
        <rect x="564" y="351" width="14" height="34" rx="2" fill="#D9A441"/>
        <g font-size="11" fill="#777" text-anchor="middle">
          <text x="427" y="402">M</text><text x="451" y="402">T</text><text x="475" y="402">W</text>
          <text x="499" y="402">T</text><text x="523" y="402">F</text><text x="547" y="402">S</text><text x="571" y="402">S</text>
        </g>
        <text x="640" y="402" font-size="12" fill="#777">scans / day</text>
      </g>
      <!-- separator -->
      <line x1="20" y1="465" x2="880" y2="465" stroke="#E5DCC8" stroke-width="1"/>
      <!-- STATIC lane label -->
      <text x="20" y="500" font-size="13" font-weight="bold" letter-spacing="2.5" fill="#999">STATIC</text>
      <rect x="20" y="508" width="48" height="3" fill="#D8D2C2"/>
      <!-- static boxes -->
      <rect x="20" y="520" width="150" height="70" rx="10" fill="#F2F2F2" stroke="#BBB" stroke-width="1.5"/>
      <text x="95" y="561" text-anchor="middle" font-size="15" font-weight="bold" fill="#777">Printed code</text>
      <line x1="170" y1="555" x2="207" y2="555" stroke="#999" stroke-width="2" marker-end="url(#ahgr)"/>
      <rect x="215" y="520" width="210" height="70" rx="10" fill="#F2F2F2" stroke="#BBB" stroke-width="1.5"/>
      <text x="320" y="551" text-anchor="middle" font-size="15" font-weight="bold" fill="#777">Fixed destination</text>
      <text x="320" y="572" text-anchor="middle" font-size="12" fill="#999">baked into the code</text>
      <line x1="425" y1="555" x2="462" y2="555" stroke="#999" stroke-width="2" marker-end="url(#ahgr)"/>
      <rect x="470" y="520" width="240" height="70" rx="10" fill="#fff" stroke="#D9A441" stroke-width="2"/>
      <text x="590" y="551" text-anchor="middle" font-size="15" font-weight="bold" fill="#1E2A32">To change it,</text>
      <text x="590" y="572" text-anchor="middle" font-size="15" font-weight="bold" fill="#1E2A32">you must reprint</text>
      <rect x="725" y="538" width="150" height="32" rx="16" fill="#F2F2F2" stroke="#DDD" stroke-width="1.5"/>
      <text x="800" y="558" text-anchor="middle" font-size="12" fill="#777">No scan statistics</text>
    </svg></div>
</figure>
<p>A dynamic code does not hold your link directly. It holds a short FreeQrly link, in the form <code>freeqrly.com/q/XXXXXXX</code>, and the pattern encodes that short link. When someone scans the code, their phone opens the short link, FreeQrly's server looks up the destination you currently have set, and the scanner is redirected there. The scanner ends up on your page; the short link is only the junction in the middle.</p>
<p>That junction explains every feature and limit:</p>
<ul>
<li><strong>Editing works because the pattern never changes.</strong> The pattern holds only the short link. Editing changes the record behind it, so every printed copy serves the new destination at the next scan.</li>
<li><strong>Counting works because every scan passes through the junction.</strong> The server sees the scan on its way to the destination and adds it to the statistics. A static code never touches a server, so there is nothing to count.</li>
<li><strong>An account is required because the junction must belong to someone.</strong> Only the creating account may change where its short link points. Without an owner, anyone could repoint anyone else's printed code.</li>
<li><strong>Deleting is permanent because the junction is removed.</strong> Delete a code and its short link stops redirecting, so printed copies stop working. There is no undo, and the freed slot can be used for a new code.</li>
</ul>
<p>Scanners do not see any of this — they point, tap the preview, and land on your page. One thing they can notice is a redirect that shows an advertisement or a vendor-branded page first, so when comparing generators, scan a sample code and watch what appears before your destination loads.</p>

<h2>Step by step: create a dynamic QR code</h2>
<ol>
<li><strong>Sign in — free.</strong> Open the <a href="/login/">sign-in page</a> and create an account with email and password, Google, or GitHub. Static codes never need this; dynamic codes do, because the code must belong to someone who alone may edit it.</li>
<li><strong>Switch to Dynamic.</strong> In the <a href="/?mode=dynamic">studio</a>, flip the toggle from Static to Dynamic. Types, styling, and download all work exactly the same.</li>
<li><strong>Pick a type and fill it in.</strong> Website, WiFi, contact, event — all 17 content types work as dynamic codes. (<a href="/batch-qr-code/">Batch</a> stays static: one dynamic code per generation, because each needs its own short link and Dashboard record.)</li>
<li><strong>Style it if you want.</strong> Dots, colors, logo, frame — the preview updates live, and the style is saved with the code, so the Dashboard thumbnail and the download match. Keep contrast strong and never cover the three large finder squares in the corners.</li>
<li><strong>Generate.</strong> Hit Generate. You get a short link like <code>freeqrly.com/q/XXXXXXX</code> — that is what the pattern encodes. Name the download file for where the code will live, for example <code>cafe-window-menu.png</code>.</li>
<li><strong>Manage it later.</strong> Your codes live in the <a href="/dashboard/">Dashboard</a>: edit, check stats, or delete one to free a slot. Test the printed code with your phone camera before a full print run, and again after any edit.</li>
</ol>

<h2>Choosing the type</h2>
<p>The type decides what the scanner sees and does. A Website code opens a page. A WiFi code offers to join a network. A contact code offers to save a person. An event code offers to save a date. The right type removes a step, and that is usually worth more than a cleverer design. A restaurant should use a Website code pointing at its menu page, not a text code containing the menu: the page can be updated, the text code cannot. A guest WiFi code should be a WiFi code, because the phone can join from the scan itself — see <a href="/blog/share-wifi-with-qr-code/">how to share WiFi with a QR code</a>.</p>
<p>Point at a page you control, not a file hosted somewhere you do not control: a deleted file leaves a working code pointing at nothing. And note that long text makes a denser pattern, which needs a larger print size to scan at the same distance; see the <a href="/blog/qr-code-print-size-guide/">QR code print size guide</a>.</p>

<h2>Styling without breaking the scan</h2>
<p>Dynamic codes support the same styling as static codes: dot shapes, colors, a logo in the centre, and a frame with text. Three rules keep a styled code scannable. First, keep contrast high and the background light; scanners read dark modules against light ones. Second, keep the logo modest and centred, and never cover a finder square. Error correction rebuilds modules hidden behind a small central logo — at the High level in ISO/IEC 18004, up to about 30% of codewords can be restored — but that budget covers all damage combined, including print wear and dirt, not the logo alone. Third, keep the quiet zone: the blank margin around the code, at least 4 modules wide on all four sides under ISO/IEC 18004, is part of the code, not decoration. More on logos is in <a href="/blog/add-logo-to-qr-code/">how to add a logo to a QR code</a>.</p>
<p>For print, test a real printed proof, not just the screen preview: one copy at the intended size, on the intended material, scanned on two different phones — one iPhone and one Android if you can — in the lighting where it will actually be used. Glossy lamination under bright light and a code wrapped around a bottle fail in ways a screen preview never shows. If the proof scans slowly, print larger; size is the cheapest fix available.</p>

<h2>Reading the statistics honestly</h2>
<p>Every dynamic code reports to your Dashboard: total scans, scans today, unique scans, and a seven-day chart, with breakdowns by country, city, device, and operating system. The full guide is in <a href="/blog/dynamic-qr-code-statistics/">what dynamic QR code statistics tell you</a>. Three habits matter most. Compare codes against each other, not against an imagined benchmark: a shop-window code and a delivery-box code live in different worlds. Treat zero as data: a code with no scans for a week usually means the placement is wrong, the call to action is missing, or the code is too small. And give a spike context: a burst of scans right after a post goes out is the post, not the poster.</p>
<p>FreeQrly's stats are aggregates only — counts by day, country, city, device, and operating system — with no per-visitor record and no way to identify an individual scanner. A unique scan is counted with a one-way hash, not a name or an address.</p>

<h2>Scenarios where dynamic earns its keep</h2>
<h3>A restaurant menu that changes with the season</h3>
<p>Print one code on the table tents and point it at the menu page. When the season changes, update the page or repoint the code — the tents stay. See <a href="/blog/qr-codes-for-restaurants/">QR codes for restaurants</a>.</p>
<h3>An event poster printed before the details are final</h3>
<p>Posters go to print weeks before a venue, ticket link, or schedule is locked. A dynamic code lets the poster ship pointing at a holding page, then move to the ticket page when sales open, and to a recap page after the event. See <a href="/blog/qr-codes-for-events/">QR codes for events</a>.</p>
<h3>A product or package that outlives its first campaign</h3>
<p>Packaging is printed in bulk and sold over months or years. A dynamic code on the pack can start at a launch offer, move to a manual or warranty page, and later to a successor product — without a reprint. Keep a list of where each code lives: a code you cannot find in the Dashboard is a code you cannot fix.</p>
<h3>One code per placement, or the numbers lie</h3>
<p>Give each placement its own code. Sharing one code across a flyer, a business card, and a market stall merges their statistics into one number that explains nothing. A code by the till that opens a review page works the same way; see <a href="/blog/get-google-reviews-with-qr-code/">how to get Google reviews with a QR code</a>.</p>

<h2>The honest comparison: what dynamic costs elsewhere</h2>
<p>Dynamic codes are not free everywhere in the same way. What hurts after printing is how many free codes you get, whether scans are capped, and what happens when a plan ends. The figures below are each vendor's own statements on its own pricing or FAQ page, checked on 3 November 2026. Prices and limits change, so check the vendor's page before you print anything that has to last.</p>
<table>
<tr><th>Vendor, free plan, as stated by the vendor</th><th>Free dynamic codes</th><th>Free scan limit</th><th>What the vendor says happens when a plan ends</th></tr>
<tr><td>FreeQrly, free account</td><td>20, currently unlimited during the limited-time promotion</td><td>Unlimited scans</td><td>No trial period, no card to start; deleting a code stops its printed copies and frees the slot</td></tr>
<tr><td><a href="/freeqrly-vs-qr-tiger/">QR TIGER</a>, freemium plan</td><td>3</td><td>500 scans per code</td><td>Paid codes have unlimited scans while the subscription is valid; “If your plan expires, it will stop working”</td></tr>
<tr><td><a href="/freeqrly-vs-qr-code-generator/">The QR Code Generator</a>, free plan</td><td>2</td><td>The free allowance is the 2 codes</td><td>After a trial ends, 2 codes remain active but display ads; on parent platform Uniqode, trial codes become inactive without a paid plan</td></tr>
</table>
<p>This is not a verdict on any vendor — a paid plan with more codes, a custom domain, or team seats can be the right buy for a large campaign — but it shows why the free tier needs reading, not skimming. A scan-capped free tier is a code that can die from popularity. A trial-tied free tier is a code with a calendar attached. The fair question for any generator, including FreeQrly, is: what exactly happens to a printed code if I never pay, if I stop paying, and if I delete the code? The answer should be one sentence each, on the pricing page.</p>
<p>One dependence deserves plain statement. A dynamic code depends on the vendor's redirect service for as long as it circulates — true here too. If that service were gone, dynamic codes would stop redirecting, while static codes, which hold the destination in the pattern, would keep working. That is why static is right for anything that must work for decades with no one maintaining it, such as a permanent sign. Dynamic is for living material that someone still looks after; static is for material that must look after itself.</p>

<h2>Mistakes that waste a print run</h2>
<ul>
<li><strong>Printing static when the link was not final.</strong> If the destination might change, the code should have been dynamic before printing; a printed static code cannot be rescued by an edit.</li>
<li><strong>Sharing one dynamic code across placements.</strong> One code, one placement, one statistics record — otherwise the numbers cannot say which placement worked.</li>
<li><strong>Deleting a code to “tidy up”.</strong> Deleting is permanent and printed copies stop at once. Repoint a retiring code to a closing page first, and delete only when no printed copy remains in circulation.</li>
<li><strong>Skipping the printed proof.</strong> A screen preview proves the design; only a printed proof at the real size, material, and light proves the scan. See <a href="/blog/why-is-my-qr-code-not-working/">why your QR code is not working</a>.</li>
<li><strong>Forgetting the call to action.</strong> A bare code asks scanners to guess. A frame saying what they get — menu, tickets, WiFi, discount — turns a decoration into a doorway.</li>
</ul>

<h2>Bulk, API, and the limits, stated plainly</h2>
<p>Dynamic codes are generated one at a time, because each needs its own short link and Dashboard record. If you need many codes at once — one per product, per table, per parcel — <a href="/batch-qr-code/">batch generation</a> stays static; see <a href="/blog/bulk-qr-codes/">bulk QR codes</a>. For programs that generate codes from another system, FreeQrly also offers an API for dynamic codes. The free limits, in one place:</p>
<ul>
<li><strong>20 codes, free (currently unlimited during the limited-time promotion).</strong> Delete a code and the slot frees up.</li>
<li><strong>Unlimited scans.</strong> A popular code does not stop because it was scanned too often.</li>
<li><strong>One at a time.</strong> Dynamic codes are generated one by one; batch generation stays static.</li>
<li><strong>Editing changes the destination, not the pattern.</strong> The printed code keeps working through every edit.</li>
<li><strong>Deleting is permanent.</strong> Printed copies stop working, with no undo, so delete only retired codes.</li>
</ul>
<p>Not sure whether you need dynamic at all? <a href="/blog/static-vs-dynamic-qr-codes/">Static vs dynamic, explained honestly</a>. Already printed and need to fix a link? <a href="/blog/how-to-edit-a-qr-code-after-printing/">How to edit a QR code after printing</a>. Curious what the numbers look like? <a href="/blog/dynamic-qr-code-statistics/">What dynamic QR code statistics tell you</a>. Ready to make one? Open the <a href="/dynamic-qr-code/">dynamic QR code generator</a>, sign in free, switch to Dynamic, and print a code you can still fix next month.</p>""",
  howto=[
  ('Sign in — free', 'Open the sign-in page and create an account with email and password, Google, or GitHub. Static codes never need this; dynamic codes do, because the code must belong to someone who alone may edit it.'),
  ('Switch to Dynamic', 'In the studio, flip the toggle from Static to Dynamic. Types, styling, and download all work exactly the same.'),
  ('Pick a type and fill it in', 'Website, WiFi, contact, event — all 17 content types work as dynamic codes. Batch stays static: one dynamic code per generation, because each needs its own short link and Dashboard record.'),
  ('Style it', 'Dots, colors, logo, frame — the preview updates live, and the style is saved with the code, so the Dashboard thumbnail and the download match. Keep contrast strong and never cover the three large finder squares in the corners.'),
  ('Generate', 'Hit Generate. You get a short link like freeqrly.com/q/XXXXXXX — that is what the QR pattern encodes. Name the download file for where the code will live.'),
  ('Manage it later', 'Your codes live in the Dashboard: edit, check stats, or delete one to free a slot. Test the printed code with your phone camera before a full print run, and again after any edit.'),
],
  faq=[
  ('Is creating a dynamic QR code really free?', 'Yes. Sign in free and create up to 20 dynamic codes, currently unlimited during the limited-time promotion, with unlimited scans. There is no trial period and no card required to start. Static codes remain free and unlimited with no account at all.'),
  ('Do I need an account for a dynamic QR code?', 'Yes — the code has to belong to someone so only you can edit it. Sign in with email and password, Google, or GitHub. Static codes never need an account.'),
  ('How many dynamic QR codes can I have?', '20 on the free account, currently unlimited during the limited-time promotion. Delete a code to free its slot — but deleting is permanent, and printed copies of a deleted code stop working.'),
  ('What does a dynamic QR code link to?', 'A short FreeQrly link (freeqrly.com/q/XXXXXXX) that redirects to your destination. Scanners land on your page; the redirect is what makes editing and scan statistics possible.'),
  ('Can I edit a dynamic QR code after printing?', 'Yes. Editing changes the destination behind the short link, not the printed pattern, so every printed copy serves the new destination at the next scan. Test the code again after any edit.'),
  ('When should I choose static instead of dynamic?', 'When the destination will never change — a fixed link, a WiFi password, a business card. Static codes hold the destination in the pattern itself, need no account, and keep working with no redirect service to maintain.'),
  ('Can I create dynamic codes in bulk?', 'No — dynamic codes are generated one at a time, because each needs its own short link and Dashboard record. Batch generation stays static.'),
  ('What happens to my scans if a code gets popular?', "Nothing bad on FreeQrly: scans are unlimited, so a popular code does not stop working because it was scanned too often. On some other vendors' free plans, a scan cap can stop a code — check the vendor's pricing or FAQ page before printing."),
],
  cta=dict(title="Make your first dynamic code",
           text="Free sign-in, 20 codes (currently unlimited), editable after printing. Start in the studio.",
           href="/?mode=dynamic", btn="Create a dynamic code"),
 ),
 dict(
  slug="how-to-edit-a-qr-code-after-printing",
  title="How to Edit a QR Code After Printing (Without Reprinting) | FreeQrly",
  desc="Printed the wrong link? Fix it free, without reprinting. Edit a dynamic QR code's destination, type, or style in the Dashboard — the printed code updates instantly.",
  h1="Edit a QR code <span class='hl hl-blush'>after printing</span>",
  lede="The flyers are already out — and the link is wrong. With a dynamic code, that's a two-minute fix, not a reprint.",
  date="October 16, 2026",
  datePublished="2026-10-16",
  mascot="error",
  body="""
<p>The flyers are already out — and the link is wrong. Or the menu moved. Or the campaign page wasn't final when the poster went to print. With a static code, that's a reprint. With a dynamic code, it's a two-minute fix.</p>
<p>The trick: a dynamic code's pattern never changes. It points at a short link on FreeQrly's server, and you control where that link sends people. Edit the destination, and every printed copy — already on walls, flyers, packaging — serves the new content instantly. No reprint, no stickers over the old code.</p>

<ol>
<li><b>Sign in.</b> Open the <a href="/login/">sign-in page</a> and log in to the account that owns the code.</li>
<li><b>Open the Dashboard.</b> Go to <a href="/dashboard/">your Dashboard</a>. Every dynamic code on your account is there as a card, with its QR thumbnail and scan count.</li>
<li><b>Open Edit.</b> On the code's card, click Edit. You'll see the same generator you used to create it — type, content, style, all of it.</li>
<li><b>Change what you need.</b> Destination, content, even the type: a Website code can become a WiFi code. Colors, logo, frame — all editable too.</li>
<li><b>Save.</b> Hit Save changes. Done. The printed code now serves the new content. Test it with your phone camera to be sure.</li>
</ol>

<h2>What you can change — and what you can't</h2>
<ul>
<li><strong>Destination and content:</strong> the link, the text, the WiFi password — anything the code carries.</li>
<li><strong>Type:</strong> switch a code from one content type to another. The pattern doesn't care; it only holds the short link.</li>
<li><strong>Style:</strong> colors, dots, logo, frame. The Dashboard thumbnail updates to match.</li>
<li><strong>What you can't change:</strong> the printed pattern itself — but you never need to, since the pattern only holds the short link. And you can't transfer a code to another account.</li>
</ul>

<h2>Two things worth knowing</h2>
<p><strong>Edits are instant and silent.</strong> There's no "republish" step and no delay — the next scan gets the new destination. If the old destination was a page you took down, fix the code first, then take the page down.</p>
<p><strong>Deleting is permanent.</strong> Delete a code and its printed copies stop working — there's no undo. Delete only when the code is truly retired; the slot frees up for a new code. (Still unsure whether dynamic is right for you? <a href="/blog/static-vs-dynamic-qr-codes/">Static vs dynamic, explained honestly</a>. Want the full creation walkthrough? <a href="/blog/how-to-create-a-dynamic-qr-code/">How to create a dynamic QR code</a>.)</p>
""",
  howto=[
    ("Sign in",
     "Log in to the account that owns the code."),
    ("Open the Dashboard",
     "Your codes are listed as cards with thumbnails and scan counts."),
    ("Open Edit",
     "On the code's card, click Edit — the full generator opens with your content prefilled."),
    ("Change what you need",
     "Destination, content, type, style — everything is editable."),
    ("Save",
     "Hit Save changes. The printed code serves the new content instantly — test it with your phone."),
  ],
  faq=[
    ("Do I need to reprint a QR code after editing it?",
     "No. The printed pattern holds a short link; editing changes where that link points. Every printed copy serves the new content immediately."),
    ("Can I change a dynamic QR code to a different type?",
     "Yes. In the Dashboard, open Edit and pick a new type — a Website code can become a WiFi code, for example. The printed pattern stays valid."),
    ("Does editing a QR code reset its scan statistics?",
     "No. Stats keep accumulating on the same code. Deleting a code removes it and its stats permanently."),
    ("What if I delete a dynamic QR code by mistake?",
     "There's no undo — printed copies stop working and the slot frees up. Only delete codes that are truly retired."),
  ],
  cta=dict(title="Fix a printed code",
           text="Sign in, open the Dashboard, edit, save. The printed code updates instantly.",
           href="/dashboard/", btn="Open the Dashboard"),
 ),
 dict(
  slug="dynamic-qr-code-statistics",
  title="Dynamic QR Code Statistics: What Scans Actually Tell You | FreeQrly",
  desc="Dynamic QR code statistics: total and unique scans, by day, country, city, device, and OS — free with your codes. And what FreeQrly never tracks.",
  h1="What dynamic QR <span class='hl hl-honey'>statistics</span> tell you",
  lede="A dynamic code reports home every time it's scanned. Here's what FreeQrly counts, how to read it, and what it never collects.",
  date="October 16, 2026", updated="November 3, 2026", dateModified="2026-11-03", sources=[
  ('http://www.iso.org/standard/83389.html', 'ISO/IEC 18004:2024 — QR code bar code symbology specification', "Supports the error-correction table: L recovers 7%, M 15%, Q 25%, and H 30% of the symbol's codewords. 2024 edition of the standard."),
  ('https://www.pewresearch.org/internet/fact-sheet/mobile/', "Pew Research Center — Americans' Use of Mobile Devices in 2026", "Supports: 91% of United States adults said they owned a smartphone and 98% said they owned a cellphone of some kind, up from 35% smartphone ownership in the Center's first such survey in 2011. Based on a survey of 5,511 United States adults conducted January 30 to June 18, 2026, margin of error plus or minus 1.8 percentage points."),
],
  datePublished="2026-10-16",
  mascot="batch",
  body="""<p>A static code is silent: it never reports home, so nobody — including you — knows how often it was scanned. A dynamic code reports every scan to your Dashboard. Here is what FreeQrly counts, how to read it, what it deliberately never collects, and how to use your own numbers to make decisions — plus the only outside numbers this post cites, each with its original source, so you can check them yourself.</p>
<p>The short answer first: scan statistics answer three questions, and only three. Which placement got attention? When did it get it? And on what kind of device and from roughly where? Everything else — whether a scan became a customer, whether the poster was good — is an interpretation you add on top, and most misreadings come from treating an interpretation as if it were a measurement.</p>
<h2>What FreeQrly counts</h2>
<p>Open a dynamic code in your Dashboard and you see the same set of numbers for every code. The definitions matter, because two of the most common misreadings come from confusing “total” with “unique” and “today” with “all time.”</p>
<table>
<tr><th>Number</th><th>What it means</th><th>How to read it</th></tr>
<tr><td><strong>Total scans</strong></td><td>Every scan of the code, all time</td><td>The lifetime footprint of that code. Compare totals only between codes that have been out for the same length of time.</td></tr>
<tr><td><strong>Today</strong></td><td>Scans so far today</td><td>A live pulse, not a verdict. A quiet morning says nothing about the evening.</td></tr>
<tr><td><strong>Unique scans</strong></td><td>Distinct scanners, counted once per day. Two scans by the same person on the same day count as one unique scan.</td><td>The closest thing to “how many people.” If total is far above unique, a small group is scanning repeatedly — or one code is being passed around.</td></tr>
<tr><td><strong>Last 7 days</strong></td><td>A daily bar chart covering today and the previous six days — always seven bars, with zero-height bars for quiet days</td><td>Shape matters more than height. Gaps, evening clusters, and weekday-only patterns are visible at a glance.</td></tr>
<tr><td><strong>By country</strong></td><td>Where scans came from, from the scanner's approximate location</td><td>Useful for spotting a code that travelled — a new country usually means someone shared it online.</td></tr>
<tr><td><strong>By city</strong></td><td>The same approximate location, at city level</td><td>Useful for comparing two neighbourhoods or two venues. Approximate means approximate: treat a city as a region, not an address.</td></tr>
<tr><td><strong>By device</strong></td><td>Phone, tablet, or desktop</td><td>A poster that gets desktop scans at noon is probably being scanned from a screenshot, not from the wall.</td></tr>
<tr><td><strong>By OS</strong></td><td>iOS, Android, and the rest</td><td>A sanity check on your audience and your testing: if nearly all scans are on one OS, test the destination on that OS first.</td></tr>
</table>
<p>Each breakdown comes with counts and percentages. Percentages are shares of that code's scans, not shares of anything larger — a code with mostly iOS scans does not mean most of your customers use iPhones. It means most of the people who scanned that code did so on an iPhone.</p>
<h2>Two outside numbers, with their sources attached</h2>
<p>This post deliberately cites very few outside numbers, and the reason is worth stating plainly: a QR statistic borrowed from a roundup usually arrives without the three facts that make a number usable — what was measured, over whom, and when. The two numbers below arrive with all three, from their original publishers.</p>
<h3>The QR standard itself: how much damage a code can survive</h3>
<p>Scan statistics are only half of a print decision; the other half is whether the code survives handling. The QR standard, ISO/IEC 18004:2024, defines four error-correction levels, each stating how much of the symbol's codewords can be recovered if damaged:</p>
<table>
<tr><th>Level</th><th>Recoverable codewords</th><th>Typical use</th></tr>
<tr><td>L</td><td>7%</td><td>Clean digital display</td></tr>
<tr><td>M</td><td>15%</td><td>Everyday indoor print</td></tr>
<tr><td>Q</td><td>25%</td><td>Print that gets handled or lives outdoors</td></tr>
<tr><td>H</td><td>30%</td><td>Codes carrying a centre logo, or rough handling</td></tr>
</table>
<p>Source: ISO/IEC 18004:2024, the QR code bar code symbology specification, via the ISO standard page (<a href="http://www.iso.org/standard/83389.html">iso.org/standard/83389.html</a>). Read the percentages carefully: they describe codewords, not printed surface area. A code at level H does not survive every possible 30% hole in the print, and a higher level buys resilience by spending more of the code on redundancy. For statistics, the practical point: a code printed at a low level on a handled surface will under-report its true audience — people tried to scan, the code failed, and no scan was recorded.</p>
<h3>Who carries a camera phone: Pew's United States survey</h3>
<p>When you read a device breakdown, it helps to know the ceiling: how many people in the audience could scan at all. Pew Research Center's 2026 mobile fact sheet reports that 91% of United States adults said they owned a smartphone, and 98% said they owned a cellphone of some kind, up from 35% smartphone ownership in the Center's first such survey in 2011. Source: Pew Research Center, “Americans' Use of Mobile Devices in 2026” (<a href="https://www.pewresearch.org/internet/fact-sheet/mobile/">pewresearch.org/internet/fact-sheet/mobile/</a>), based on a survey of 5,511 United States adults conducted January 30 to June 18, 2026, with an overall margin of error of plus or minus 1.8 percentage points.</p>
<p>Three cautions travel with that number, and they apply to any outside figure you meet. First, population: this is United States adults, not the world, and not your event's guest list. Second, measure: self-reported ownership, not scanning behaviour. Third, date: a 2026 survey describes 2026. A number used outside its population, its measure, or its date stops being evidence and becomes decoration.</p>
<h2>How to read your own numbers: five questions</h2>
<p>Your Dashboard numbers need no outside benchmark to be useful. Run every reading through these five questions before acting on it:</p>
<ol>
<li><strong>Compared with what?</strong> A code's total means little alone. Compare codes that ran in the same period, in similar placements, for the same offer. A flyer code and a poster code from the same week can be compared; a flyer code from last spring and a poster code from this week cannot, because the season, the offer, and the audience all changed between them.</li>
<li><strong>Over what period?</strong> The 7-day chart exists to stop single-day readings. A code that looks dead on a Monday may be an evening code, a weekend code, or a commuter-route code. Read the shape of the week before judging the height of a day.</li>
<li><strong>Total or unique?</strong> If total runs far ahead of unique, the same people are coming back — which is good for a menu or a timetable, and a warning sign for a one-time offer. If unique runs close to total, each scan is a different person, and the code is reaching broadly rather than deeply.</li>
<li><strong>What else happened that day?</strong> Spikes need context. A burst of scans right after a post goes out is the post, not the poster. A burst on a day you changed the destination is the new destination, not the old placement. Note external events — a post, a mention, a price change — beside the chart, or the chart will mislead you with perfect confidence.</li>
<li><strong>What did the scan lead to?</strong> A scan is a glance, not a conversion. Pair scan statistics with whatever the destination itself measures — form submissions, orders, sign-ups — and judge the code by the destination's outcome, not by the scan count alone.</li>
</ol>
<h2>Reading a real week: patterns, not just totals</h2>
<p>The same breakdowns, read as behaviour rather than numbers:</p>
<ul>
<li><strong>Evening-only scans.</strong> A code that wakes up after work hours is probably on a commuter route or an evening venue — evening visitors, not office visitors.</li>
<li><strong>A sudden new city.</strong> Scans spreading to a city you never printed in usually mean someone shared the code in a chat or a post — the code travelled without you. Check where the code is pointing: a shared code sends strangers to your destination, so the destination should make sense to a stranger.</li>
<li><strong>Weekday-only scans.</strong> A code that goes quiet on weekends is probably on an office poster or a weekday venue, not a weekend one.</li>
<li><strong>Desktop-heavy scans.</strong> A poster that gets desktop scans is probably being scanned from a screenshot or a forwarded image, not from the wall. The wall version may be fine; the screenshot version is doing the work, and the destination should be checked on a desktop screen as well as on a phone.</li>
<li><strong>Zero is data.</strong> A code with no scans for a week is telling you the placement is wrong, not the code. Codes do not fail silently very often — a printed code either scans or it does not, and a quick test with your own phone settles that in seconds. If it scans and nobody scans it, the problem is position, size, contrast, or the absence of a reason to scan, in that order.</li>
</ul>
<h2>A worked example, with the arithmetic shown</h2>
<p>Illustrative example — the numbers below are hypothetical, used only to show the arithmetic, not measurements from any real campaign. Suppose two codes point at the same page for the same two weeks. Code A, on a counter sign, records 120 total scans and 90 unique scans. Code B, on a window poster, records 60 total scans and 55 unique scans. Three readings follow, each with a different action:</p>
<style>
.prose .qr-fig{background:#fff;border:1px solid #E8E0CE;border-radius:20px;padding:40px 44px;margin:36px 0}
.prose .qr-fig-eyebrow{font-size:12px;letter-spacing:2.5px;font-weight:bold;color:#8a6a1d;margin:0 0 12px}
.prose .qr-fig-title{font-size:28px;line-height:1.25;font-weight:bold;color:#1E2A32;margin:0 0 6px;letter-spacing:-.2px}
.prose .qr-fig-sub{font-size:15px;color:#666;line-height:1.7;margin:0 0 8px}
.prose .qr-fig-rule{width:48px;height:3px;background:#D9A441;margin:16px 0 28px}
.prose .qr-fig-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.prose .qr-fig-scroll svg{display:block;width:100%;min-width:620px;height:auto}
.prose .qr-fig-foot{font-size:13px;color:#777;line-height:1.7;margin:26px 0 0}
@media (max-width:640px){.prose .qr-fig{padding:24px 20px}.prose .qr-fig-title{font-size:22px}}
</style>
<figure class="qr-fig">

    <p class="qr-fig-eyebrow">BAR CHART</p>
    <div class="qr-fig-title">Two codes, one page, two weeks</div>
    <p class="qr-fig-sub">Totals tell you how much. Unique counts tell you how many people. The gap between them is repeat use.</p>
    <div class="qr-fig-rule"></div>
    <div class="qr-fig-scroll"><svg viewBox="0 0 900 500" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">
      <!-- legend -->
      <rect x="620" y="14" width="16" height="16" rx="3" fill="#2F4A62"/>
      <text x="644" y="27" font-size="13" fill="#1E2A32">Total scans</text>
      <rect x="748" y="14" width="16" height="16" rx="3" fill="#D9A441"/>
      <text x="772" y="27" font-size="13" fill="#1E2A32">Unique scans</text>
      <!-- gridlines: 0/30/60/90/120 at y 400/325/250/175/100 -->
      <g stroke="#EDE8DA" stroke-width="1">
        <line x1="190" y1="100" x2="640" y2="100"/><line x1="190" y1="175" x2="640" y2="175"/>
        <line x1="190" y1="250" x2="640" y2="250"/><line x1="190" y1="325" x2="640" y2="325"/>
      </g>
      <line x1="190" y1="60" x2="190" y2="400" stroke="#D8D2C2" stroke-width="1"/>
      <text transform="rotate(-90 28 230)" x="28" y="230" text-anchor="middle" font-size="13" font-weight="bold" fill="#2F4A62">Scans (2 weeks)</text>
      <g font-size="12" fill="#777" text-anchor="end">
        <text x="180" y="104">120</text><text x="180" y="179">90</text>
        <text x="180" y="254">60</text><text x="180" y="329">30</text><text x="180" y="404">0</text>
      </g>
      <!-- group A: total 120 (h300, y100), unique 90 (h225, y175) -->
      <rect x="230" y="100" width="44" height="300" rx="4" fill="#2F4A62"/>
      <rect x="288" y="175" width="44" height="225" rx="4" fill="#D9A441"/>
      <text x="252" y="88" text-anchor="middle" font-size="15" font-weight="bold" fill="#2F4A62">120</text>
      <text x="310" y="163" text-anchor="middle" font-size="15" font-weight="bold" fill="#2F4A62">90</text>
      <!-- group B: total 60 (h150, y250), unique 55 (h138, y262) -->
      <rect x="480" y="250" width="44" height="150" rx="4" fill="#2F4A62"/>
      <rect x="538" y="262" width="44" height="138" rx="4" fill="#D9A441"/>
      <text x="502" y="238" text-anchor="middle" font-size="15" font-weight="bold" fill="#2F4A62">60</text>
      <text x="560" y="250" text-anchor="middle" font-size="15" font-weight="bold" fill="#2F4A62">55</text>
      <line x1="190" y1="400" x2="640" y2="400" stroke="#D8D2C2" stroke-width="1"/>
      <text x="281" y="425" text-anchor="middle" font-size="14" font-weight="bold" fill="#1E2A32">Code A — counter sign</text>
      <text x="531" y="425" text-anchor="middle" font-size="14" font-weight="bold" fill="#1E2A32">Code B — window poster</text>
      <text x="281" y="452" text-anchor="middle" font-size="13" fill="#666">Repeat: +30 — regulars return</text>
      <text x="531" y="452" text-anchor="middle" font-size="13" fill="#666">Repeat: +5 — mostly one-offs</text>
    </svg></div>
    <p class="qr-fig-foot">Illustrative example from this post — hypothetical numbers, used only to show the arithmetic.</p>
</figure>
<ul>
<li><strong>Reach:</strong> Code A reached more distinct people (90 against 55), so the counter sign is the broader placement.</li>
<li><strong>Repeat use:</strong> Code A's total runs 30 scans ahead of its unique count, while Code B's runs only 5 ahead, so counter visitors scan repeatedly while poster visitors mostly scan once. That fits a counter sign seen by regulars and a poster seen by passers-by — and it suggests the counter code's destination should reward a second visit, while the poster code's destination should make its case in one visit.</li>
<li><strong>Next test:</strong> Swap nothing yet. Move Code B's poster to the counter for a week and Code A's sign to the window, then compare again. If the pattern follows the placement, the placement was the cause. If the pattern follows the code, the destination or the design was the cause. One swap beats a month of debate about which sign is better.</li>
</ul>
<p>The discipline in that example is the point, not the numbers: same period, same destination, one change at a time, and a decision rule written before the test runs.</p>
<h2>Set up a comparison you can trust</h2>
<ol>
<li><strong>Give each placement its own dynamic code.</strong> One code per placement — counter, window, flyer, receipt — all pointing at the same destination. Shared codes cannot tell placements apart, and a comparison built on a shared code is guesswork with a chart.</li>
<li><strong>Keep the destination identical.</strong> If two codes point at different pages, you are testing pages, not placements. Test one variable at a time.</li>
<li><strong>Run them for the same period.</strong> Start and end together, through the same weekdays and weekends. A code that ran over a holiday weekend is not comparable with one that ran over an ordinary week.</li>
<li><strong>Note what else happened.</strong> Keep a one-line log beside the chart: post published, price changed, venue closed. Spikes without notes become mysteries.</li>
<li><strong>Decide the action before you look.</strong> Write down what you will do if A outpulls B — move B, reprint B, retire B — before opening the statistics.</li>
<li><strong>Act on the result, then re-measure.</strong> Move the weak code, change the destination of the strong one, or retire the silent one — and watch the next 7-day chart for the change. A statistic that never changes a decision was entertainment, not measurement.</li>
</ol>
<h2>What FreeQrly never collects</h2>
<p>Stats are aggregates — there is no per-visitor record to look at. A “unique scan” is a one-way hash of the scanner's IP address, browser, and date: enough to count distinct scanners per day, impossible to reverse into a person. No names, no emails, no exact locations, no cross-code tracking of individuals. And static codes track nothing at all — they never touch a server, so there is nothing to count.</p>
<p>That limit shapes what you should ask of the statistics. You can ask which placement won, when it won, and on what devices. You cannot ask who scanned: a scan carries no identity, and any identity attached to it came from somewhere else. If your decision genuinely needs to know who responded, put a form behind the code and let people identify themselves there, voluntarily.</p>
<h2>What scan statistics cannot tell you</h2>
<ul>
<li><strong>Scans are not customers.</strong> A scan is a glance. Someone can scan out of curiosity, by accident, or to show a friend, and none of those are a sale. Judge the destination's outcome, not the scan count.</li>
<li><strong>Scans are not satisfaction.</strong> A heavily scanned code on a complaint form is not a success story. Read the destination's content alongside the counts.</li>
<li><strong>Averages hide the shape.</strong> Two codes with the same weekly total can have opposite patterns — one steady, one spiky — and the steady one is usually the healthier placement. Always read the 7-day chart, not just the total.</li>
<li><strong>Silence is ambiguous.</strong> Zero scans can mean a bad placement, a damaged print, a changed destination, or a code printed where nobody looks. Test the print with your own phone before concluding anything about the audience.</li>
<li><strong>Outside benchmarks mislead more than they help.</strong> A figure quoted without its population, measure, and date cannot be compared with your codes, because you do not know what it counted. Vendor-published figures deserve an extra check: read them as the vendor's own account of its own users, and look for the methodology page that states who was surveyed and how. A figure whose original page states its method can be used, with its scope attached; a figure carried secondhand, stripped of its method, should be left out of your decision entirely. That is why this post leans on your own Dashboard and on two standards-grade sources rather than on a roundup of borrowed percentages.</li>
</ul>
<h2>A weekly routine that takes ten minutes</h2>
<ul>
<li>Open each live code and read the 7-day chart shape first, totals second.</li>
<li>Compare placements that ran side by side, same period, same destination.</li>
<li>Move, repoint, or retire the weakest placement — one change, not five.</li>
<li>Check the destination on the device most scanners used that week.</li>
<li>Note any external event beside the chart, so next week's spike has an explanation ready.</li>
</ul>
<p>Do that weekly for a month and the statistics become a habit that moves signs and retires dead placements.</p>
<p>Ready to try it? <a href="/blog/how-to-create-a-dynamic-qr-code/">Create your first dynamic code</a> — free sign-in, 20 codes on the free account with unlimited scans during the limited-time promotion — and check back after your first print run. Already printed and need a fix? <a href="/blog/how-to-edit-a-qr-code-after-printing/">How to edit a QR code after printing</a> shows how to change the destination without reprinting.</p>""",
  faq=[
  ('What counts as a unique scan?', 'One scanner, once per day. FreeQrly counts distinct scanners using a one-way hash of IP address, browser, and date — the same person scanning twice in a day counts once.'),
  ('Do static QR codes track scans?', 'No. Static codes never touch a server — the destination lives in the pattern — so there is nothing to count. Only dynamic codes report scans.'),
  ('Is visitor data private?', 'Yes. Stats are aggregates only: counts by day, country, city, device, and OS. No names, emails, exact locations, or per-visitor records. Unique scans use a non-reversible hash.'),
  ('Can I see who scanned my QR code?', 'No — and that is by design. FreeQrly counts scans; it does not identify scanners. A scan carries no identity, so if a decision needs to know who responded, put a form behind the code and let people identify themselves there voluntarily.'),
  ('Why does one code show many more total scans than unique scans?', 'Because the same people are scanning repeatedly. A total far ahead of the unique count fits a code seen by regulars, such as a counter sign or a menu; a total close to the unique count fits a code seen mostly by passers-by. Compare the two numbers together — total alone hides repeat use.'),
  ('My code shows zero scans — is it broken?', 'Not necessarily. First test the print with your own phone: if it scans, the problem is placement, size, contrast, or the absence of a reason to scan, in that order. Zero scans for a week is data about the placement, not proof the code failed. If it does not scan, check damage, contrast, and size before concluding anything about the audience.'),
  ('How do I compare two placements fairly?', 'Give each placement its own dynamic code pointing at the same destination, run them for the same period through the same weekdays and weekends, and decide the action before you look — what you will do if one outpulls the other. Note anything else that happened that week, such as a post going out, beside the chart.'),
  ('Why does this post cite so few outside statistics?', "Because an outside figure is only usable with its measure, its population, and its date attached. This post cites two figures that arrive with all three from their original publishers — the ISO QR error-correction levels and Pew's United States smartphone survey — and leans on your own Dashboard for the rest. A figure carried secondhand, stripped of its method, is left out of decisions here."),
],
  cta=dict(title="Try it with your next print run",
           text="Create a free dynamic code and watch the stats come in.",
           href="/?mode=dynamic", btn="Create a dynamic code"),
 ),
]

REL_CSS = """<style>
.rel-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:10px}
.rel-card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px;text-decoration:none;color:inherit;display:block}
.rel-card:hover{border-color:var(--gold)}
.rel-card b{font-size:14px;font-weight:600;line-height:1.4}
@media(max-width:720px){.rel-grid{grid-template-columns:1fr}}
</style>"""
SOURCES_CSS = """<style>
.sources{margin-top:34px;padding:18px 20px;border:1px solid var(--line);border-radius:14px;background:var(--card)}
.sources h2{font-size:15px;margin:0 0 8px}
.sources ul{margin:0;padding-left:18px;font-size:13.5px;line-height:1.7;color:var(--soft)}
.sources a{color:inherit;text-decoration:underline}
</style>"""
POSTS += [
 dict(
  slug="qr-code-vs-barcode",
  title="QR Code vs Barcode: Which One Do You Actually Need? | FreeQrly",
  desc="QR code vs barcode: what each one holds, how much data fits, and when to use which. Barcodes for checkout, QR codes for links, menus, and WiFi.",
  h1="QR code vs <span class='hl hl-mint'>barcode</span>",
  lede="Barcodes identify products at checkout. QR codes carry links, menus, WiFi passwords, contact cards. Same idea, very different jobs.",
  date="October 17, 2026",
  datePublished="2026-10-17",
  mascot="faq",
  body="""
<p>They look like cousins, but a barcode and a QR code solve different problems. A barcode is a row of vertical lines that encodes a short number — usually a product ID. A QR code is a square grid that encodes text, links, or whole contact cards. If you only remember one line: <strong>barcodes point at a database entry; QR codes carry the content itself.</strong></p>

<h2>The differences that matter</h2>
<table>
<tr><th></th><th>Barcode (1D)</th><th>QR code (2D)</th></tr>
<tr><td><strong>What it holds</strong></td><td>A short number (typically 8–13 digits)</td><td>Text, URLs, WiFi details, contacts — up to ~4,000 characters</td></tr>
<tr><td><strong>How it scans</strong></td><td>Laser scanners read it in one direction; needs to be aligned</td><td>Any phone camera, from any angle, in a fraction of a second</td></tr>
<tr><td><strong>Damage tolerance</strong></td><td>Low — a scratched line can kill it</td><td>High — error correction recovers up to 30% of a damaged code</td></tr>
<tr><td><strong>Needs a database?</strong></td><td>Yes — the number is useless without the lookup</td><td>No — the content lives inside the pattern</td></tr>
<tr><td><strong>Typical use</strong></td><td>Retail checkout, inventory, library books</td><td>Menus, tickets, payments, WiFi, marketing, contact cards</td></tr>
</table>

<h2>When a barcode is still the right call</h2>
<p>Retail checkout, warehouse inventory, and anything scanned by a dedicated laser scanner at close range. Barcodes are cheap to print, fast on laser hardware, and the whole retail world already speaks UPC/EAN. If your workflow is "scan a product, look up its record," a barcode is the tool.</p>

<h2>When a QR code wins</h2>
<p>Anything a <em>person</em> scans with a phone: menus, tickets, payment links, WiFi join codes, contact cards, product pages, feedback forms. QR codes hold far more, survive damage, and need no special hardware. They can also carry a product link — a QR code on packaging that opens the manual, the warranty page, or the reorder page is a barcode's job done better.</p>

<h2>Can a QR code replace a barcode on products?</h2>
<p>For consumer-facing uses, yes — and retail is moving that way with GS1 Digital Link, which puts a QR code on pack that carries the same product identity a barcode does, plus a link to web content. For checkout lanes with laser-only scanners, barcodes stay for now: laser scanners cannot read 2D codes. The practical rule: barcode where laser scanners rule, QR code everywhere a phone is involved.</p>

<p>Want the QR side? <a href="/#studio">Make a QR code</a> — free, no sign-up for static codes. Curious about the editable kind? <a href="/blog/static-vs-dynamic-qr-codes/">Static vs dynamic, explained honestly</a>.</p>

<p>Need a barcode instead? <a href="/barcode-generator/">Make a barcode</a> — free, no sign-up.</p>
""",
  faq=[
    ("Can a QR code hold the same number as a barcode?",
     "Yes — a QR code can encode any barcode's number (UPC, EAN, Code 128) as plain text. But a phone scanning it will show the number, not look it up, unless the code points at a page that does the lookup."),
    ("Why do barcodes still exist if QR codes hold more?",
     "Legacy hardware. Millions of checkout lanes and warehouses run laser scanners that read only 1D barcodes. Until that hardware turns over, barcodes stay for checkout — QR codes take everything else."),
    ("Which is better for a product label?",
     "For checkout: a barcode (or both). For customers: a QR code linking to the manual, warranty, or reorder page. Many brands now print both on the same pack."),
    ("Do QR codes expire while barcodes don't?",
     "Neither expires on its own. A static QR code works as long as its destination exists — same as a barcode's number staying valid. Only dynamic codes can stop working, if the service behind them shuts down."),
  ],
  cta=dict(title="Make a QR code",
           text="Barcodes for checkout, QR codes for everything else. Make yours free.",
           href="/#studio", btn="Open the studio"),
 ),
 dict(
  slug="make-qr-code-in-canva-excel-word",
  title="How to Make a QR Code in Canva, Excel, or Word (Free) | FreeQrly",
  desc="Canva, Excel, and Word have no built-in QR tool. Make the code in FreeQrly (free, no sign-up), download PNG, and drop it into your design or document.",
  h1="QR codes in <span class='hl hl-honey'>Canva, Excel & Word</span>",
  lede="None of these apps has a good built-in QR maker. The fast route: generate the code in FreeQrly, download a PNG, and drop it in. Two minutes, every time.",
  date="October 17, 2026",
  datePublished="2026-10-17",
  mascot="batch",
  body="""
<p>Canva has a QR app buried in its marketplace. Excel has none. Word has none. Google Docs and Sheets have none either. Every one of them, though, lets you insert an image — and a QR code is just an image. So the reliable workflow is the same everywhere: <strong>make the code in a real generator, download a PNG, insert it.</strong></p>

<h2>The workflow (works in all four)</h2>
<ol>
<li><b>Make the code.</b> In the <a href="/#studio">FreeQrly studio</a>, pick the type (Website for a link, WiFi for a network, vCard for a contact), fill it in, style it if you want.</li>
<li><b>Download PNG.</b> Use the PNG download at 1024 px or higher. PNG keeps the edges crisp in print and on screen; SVG is better if your app accepts it (Word and Docs do not, Canva does).</li>
<li><b>Insert it.</b> Canva: Uploads → Upload files. Excel: Insert → Pictures. Word: Insert → Pictures. Google Docs/Sheets: Insert → Image → Upload from computer.</li>
<li><b>Test it.</b> Point your phone camera at the screen (or a test print). If it scans on the first try, ship it.</li>
</ol>

<h2>Canva</h2>
<p>Canva's own QR app works, but it locks the style and the code lives inside Canva. A FreeQrly PNG gives you full control — logo, colors, frame — and the same file works in your flyer, your Instagram post, and your PDF export. Upload once, reuse everywhere. Size it to at least 2 × 2 cm on the final design so phones read it at arm's length.</p>

<h2>Excel</h2>
<p>Excel has no QR function. The IMAGE function (newer Excel) can display a QR code from a URL, but it needs the image hosted somewhere and breaks in older versions and in print. A pasted PNG is the dependable route: it prints, it survives file sharing, and it works in every Excel version. Place it in a cell corner or floating over the sheet — either way, keep the quiet margin around it clear.</p>

<h2>Word</h2>
<p>Word has no QR tool either. Insert → Pictures, then set text wrapping to Square or Tight so the paragraph flows around it. For letterheads and invoices, pin the code to a fixed spot (a header, a footer, or a text box) so it lands in the same place on every page. For print, export the document as PDF — the code stays sharp.</p>

<h2>Google Docs & Sheets</h2>
<p>Same pattern: Insert → Image → Upload from computer. In Docs, use "Wrap text" so the code sits beside the paragraph. In Sheets, float it over a corner cell range. One extra tip: Docs compresses large images on export, so start from a 1024 px PNG and keep the code at a reasonable size — a tiny code on a big page is the most common reason scans fail.</p>

<h2>Three mistakes that break scans</h2>
<ul>
<li><strong>Too small.</strong> Under 2 × 2 cm on print, or under ~150 px on screen, phones struggle. When in doubt, go bigger.</li>
<li><strong>Low contrast.</strong> Fancy colors look great and fail quietly. Dark code on a light background, always. See the <a href="/blog/qr-code-print-size-guide/">print size guide</a> for the distance rule.</li>
<li><strong>Stretching.</strong> Dragging a corner distorts the grid. Resize proportionally (hold Shift in most apps) so the squares stay square.</li>
</ul>
""",
  howto=[
    ("Make the code",
     "In the FreeQrly studio, pick the type, fill it in, style it if you want."),
    ("Download PNG",
     "PNG at 1024 px or higher. SVG if your app accepts it; Word and Docs do not."),
    ("Insert it",
     "Canva: Uploads. Excel/Word: Insert → Pictures. Docs/Sheets: Insert → Image."),
    ("Test it",
     "Scan with your phone camera. If it reads on the first try, ship it."),
  ],
  faq=[
    ("Does Canva have a built-in QR code generator?",
     "Canva has a QR app in its marketplace, but it locks the style and keeps the code inside Canva. A FreeQrly PNG gives you full control and works everywhere."),
    ("Can Excel generate QR codes natively?",
     "No. Excel has no QR function. Paste a PNG — it prints, survives file sharing, and works in every version."),
    ("PNG or SVG for Word and Docs?",
     "PNG. Word and Google Docs handle PNG images natively; SVG support is inconsistent. Export at 1024 px or higher for print."),
    ("Will the code stay sharp when I export to PDF?",
     "Yes, if you start from a 1024 px PNG and don't shrink it tiny. Test-scan the exported PDF before sending it out."),
  ],
  cta=dict(title="Make your QR code",
           text="Free, no sign-up for static codes. PNG and SVG export.",
           href="/#studio", btn="Open the studio"),
 ),
]

POSTS += [
 dict(
  slug="best-free-qr-code-generators",
  title="Best Free QR Code Generators in 2026 | FreeQrly",
  desc="5 free QR code generators compared: FreeQrly, QRCode Monkey, QR Tiger, QR Code Generator, ME-QR. Free tiers, watermarks, limits, and who each fits.",
  h1="The best free QR code generators, <span class='hl hl-mint'>compared honestly</span>",
  lede="Every generator calls itself free. The difference is what free actually includes — static codes, editable codes, watermarks, batch, and what happens when you hit the limit.",
  date="October 17, 2026",
  datePublished="2026-10-17",
  mascot="faq",
  body="""
<p>"Free" in QR generators means at least three different things: free static codes (the code itself, forever), a few free dynamic codes (editable, with stats), and a free trial that ends. The right pick depends on which one you actually need. Here is how the five best-known free options compare — including this site, with its limits stated plainly.</p>

<h2>The comparison</h2>
<table>
<tr><th></th><th>FreeQrly</th><th>QRCode Monkey</th><th>QR Tiger</th><th>QR Code Generator</th><th>ME-QR</th></tr>
<tr><td><strong>Free static codes</strong></td><td>Unlimited, no sign-up</td><td>Free, with logo / SVG / PDF / EPS</td><td>Free tool</td><td>Free tool</td><td>Free tool</td></tr>
<tr><td><strong>Free dynamic codes</strong></td><td>20 free, with scan stats</td><td>Paid (via Bitly)</td><td>3 free</td><td>Paid plans</td><td>Free dynamic codes</td></tr>
<tr><td><strong>Batch generation</strong></td><td>50 per batch, static</td><td>Not stated</td><td>Up to 3,000 per batch</td><td>Not stated</td><td>Supports bulk generation</td></tr>
<tr><td><strong>Type range</strong></td><td>17 types</td><td>Core types</td><td>20–24 solutions</td><td>~37 types</td><td>50+ types</td></tr>
<tr><td><strong>Best for</strong></td><td>Free dynamic codes + privacy</td><td>Simple free static codes</td><td>Bulk + enterprise features</td><td>Longest track record (since 2009)</td><td>Widest type range</td></tr>
</table>
<p><small>Limits and prices change — check each site before you commit. Figures from public pages and comparisons, October 2026.</small></p>
<p>Want the full head-to-head? <a href="/freeqrly-vs-qr-tiger/">FreeQrly vs QR Tiger</a>, <a href="/freeqrly-vs-qr-code-monkey/">FreeQrly vs QRCode Monkey</a>, and <a href="/freeqrly-vs-qr-code-generator/">FreeQrly vs QR Code Generator</a> put each free plan under the microscope.</p>

<h2>What "free" actually means</h2>
<p>A <strong>static</strong> code carries its content inside the pattern. It costs the provider nothing to serve, so genuinely free static codes — no watermark, no expiry — are the norm, and you should never pay for one. A <strong>dynamic</strong> code points at a short link on the provider's server, which is what makes editing and stats possible — and what costs them money. That is why dynamic codes are where the free tiers end. If a tool's "free" plan gives you dynamic codes, read the number: 3, 8, or unlimited changes everything. <a href="/blog/static-vs-dynamic-qr-codes/">Static vs dynamic, explained honestly</a>.</p>

<h2>The 5 questions to ask before you pick</h2>
<ol>
<li><b>Watermark?</b> Some free tiers stamp their logo on your code. If your code goes on packaging, that matters.</li>
<li><b>Expiry?</b> Static codes should never expire. If a "free" code stops working, it was dynamic on a trial.</li>
<li><b>Edit after printing?</b> Only dynamic codes allow it. If your link might change, you need dynamic — <a href="/blog/how-to-edit-a-qr-code-after-printing/">here is how editing works</a>.</li>
<li><b>Stats?</b> Only dynamic codes count scans. Static codes are private by design — nobody, including the provider, sees them.</li>
<li><b>Privacy?</b> Static codes made in your browser never leave your device. Dynamic codes live on a server by definition. Pick the model that matches the data.</li>
</ol>

<h2>The verdict</h2>
<ul>
<li><strong>Need free dynamic codes with stats?</strong> FreeQrly: 20 free, editable after printing, scan stats included.</li>
<li><strong>Need bulk or enterprise features?</strong> QR Tiger: up to 3,000 codes per batch, CRM integrations, white-label. (<a href="/qr-tiger-alternative/">QR Tiger alternative</a>.)</li>
<li><strong>Just want a quick free static code?</strong> QRCode Monkey is the classic — simple, free, no fuss. (<a href="/qr-code-monkey-alternative/">QRCode Monkey alternative</a>.)</li>
<li><strong>Want the widest type range?</strong> ME-QR lists 50+ types.</li>
<li><strong>Want the longest-running brand?</strong> QR Code Generator (Egoditor, since 2009, now part of Bitly).</li>
</ul>

<p>Whatever you pick, test it: generate one code, print it at the size you will actually use, and scan it with your phone. A generator is only as good as its codes on paper. <a href="/#studio">Make a QR code</a> — free, no sign-up for static codes.</p>
""",
  faq=[
    ("Is FreeQrly really free?",
     "Yes. Static codes are free and unlimited with no account. Dynamic codes are free too: sign in and you get 20 free dynamic codes (currently unlimited during the limited-time promotion) with scan stats. No trial, no card, no expiry games."),
    ("Which QR code generator is best for beginners?",
     "Any of the five above will make a working code. Pick by what you need next: free dynamic editing (FreeQrly), bulk (QR Tiger), widest type range (ME-QR), or the simplest possible static code (QRCode Monkey)."),
    ("Do free QR codes expire?",
     "Static codes never expire — the content lives inside the pattern. Dynamic codes can stop working if the provider shuts down or the free tier ends, which is why the provider's longevity matters for dynamic codes."),
    ("Can I edit a free QR code after printing?",
     "Only if it is dynamic. Static codes are frozen at print time; dynamic codes point at a short link you control, so you can change the destination without reprinting."),
  ],
  sources=[
    ("https://www.qrcode-tiger.com/software-subscription", "QR Tiger pricing", "Free plan and paid plan limits"),
    ("https://www.qrcode-monkey.com/", "QRCode Monkey", "Free static codes and PRO features"),
    ("https://www.qrcode-generator.com/", "QR Code Generator", "Free tool and PRO plans"),
    ("https://me-qr.com/faq", "ME-QR FAQ", "Free dynamic codes and unlimited scans"),
  ],
  cta=dict(title="Compare for yourself",
           text="Make a code in the studio — free, no sign-up for static codes.",
           href="/#studio", btn="Open the studio"),
 ),
 dict(
  slug="why-is-my-qr-code-blurry",
  title="Why Is My QR Code Blurry? 5 Fixes That Work | FreeQrly",
  desc="Blurry QR code won't scan? 5 usual causes — low-res export, wrong size, JPEG compression, stretching, bad print — and how to fix each one.",
  h1="Why is my QR code <span class='hl hl-blush'>blurry</span>?",
  lede="A blurry QR code is almost always a resolution problem: too few pixels stretched across too much space. The fix is to export bigger — or as SVG.",
  date="October 17, 2026", updated="November 3, 2026", dateModified="2026-11-03", sources=[
  ('http://www.iso.org/standard/83389.html', 'ISO/IEC 18004:2024', 'The QR Code symbology specification. ISO page shows Edition 4, published 2024-08 (page fetched 2026-11-03). Supports the four error-correction levels (L 7%, M 15%, Q 25%, H 30% of codewords) and the 4-module quiet zone, as defined in the standard.'),
  ('https://www.4over4.com/guide/understanding-image-resolution-dpi-in-print-vs-web-part2', '4OVER4: Export Settings for Print vs Web, Sizes and DPI', 'Supports 300 DPI as the professional print standard for close-viewed items (business cards, postcards, brochures, flyers) and lower effective resolution for large-format items viewed from a distance. No explicit publication date on the page; accessed 2026-11-03.'),
  ('https://dev.to/bitran/image-formats-explained-jpg-vs-png-vs-webp-vs-avif-2hm7', 'Image Formats Explained: JPG vs PNG vs WebP vs AVIF', 'Supports JPEG as lossy compression that smears crisp edges and degrades further on re-saving, versus PNG as lossless compression that preserves every pixel exactly. No explicit publication date on the page; accessed 2026-11-03.'),
  ('https://qrlynx.com/blog/iso-iec-18004-qr-code-standard-explained', 'ISO/IEC 18004:2024 Explained (QRLynx)', 'Reviewed July 2026 against ISO and DENSO WAVE. Supports the codeword reading of the error-correction percentages (7% / 15% / 25% / 30% of total codewords, not a guaranteed visible-area tolerance) and the four-module quiet zone specified by DENSO WAVE.'),
],
  datePublished="2026-10-17",
  mascot="error",
  body="""<p>A blurry QR code is almost always a resolution problem: too few pixels stretched across too much space. The fix is to export bigger — or as SVG. If the code looked sharp on screen and turned to mush on paper, the image did not have enough pixels for the size it was printed at. A QR code is a grid of tiny squares called modules; when there are not enough pixels, their edges smear into each other, phones cannot find the grid, and scans fail. Start with the export, not a new design: regenerate at higher resolution or as a vector file, reprint one copy at the real size, and scan it at the real viewing distance before printing the batch.</p>
<p>That answer covers most cases, but blur has more than one cause, each with a different fix: a small export, JPEG compression, stretching, printer or paper, or a copy of a copy. The sections below separate those causes, give you a numbers table for the printer, walk through the fix in order, and cover codes that look sharp yet still will not scan — those belong to <a href="/blog/why-is-my-qr-code-not-working/">why your QR code will not scan</a>.</p>
<h2>What blur actually does to a code</h2>
<style>
.prose .qr-fig{background:#fff;border:1px solid #E8E0CE;border-radius:20px;padding:40px 44px;margin:36px 0}
.prose .qr-fig-eyebrow{font-size:12px;letter-spacing:2.5px;font-weight:bold;color:#8a6a1d;margin:0 0 12px}
.prose .qr-fig-title{font-size:28px;line-height:1.25;font-weight:bold;color:#1E2A32;margin:0 0 6px;letter-spacing:-.2px}
.prose .qr-fig-sub{font-size:15px;color:#666;line-height:1.7;margin:0 0 8px}
.prose .qr-fig-rule{width:48px;height:3px;background:#D9A441;margin:16px 0 28px}
.prose .qr-fig-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.prose .qr-fig-scroll svg{display:block;width:100%;min-width:620px;height:auto}
.prose .qr-fig-foot{font-size:13px;color:#777;line-height:1.7;margin:26px 0 0}
@media (max-width:640px){.prose .qr-fig{padding:24px 20px}.prose .qr-fig-title{font-size:22px}}
</style>
<figure class="qr-fig">

    <p class="qr-fig-eyebrow">DIAGRAM</p>
    <div class="qr-fig-title">What blur does to a code</div>
    <p class="qr-fig-sub">The camera decides module by module: dark or light. Blur turns that decision into grey.</p>
    <div class="qr-fig-rule"></div>
    <div class="qr-fig-scroll"><svg viewBox="0 0 900 500" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">
      <defs>
        <filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter>
      </defs>
      <!-- sharp panel -->
      <rect x="20" y="60" width="400" height="320" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
      <text x="220" y="92" text-anchor="middle" font-size="13" font-weight="bold" letter-spacing="2" fill="#2F4A62">SHARP</text>
      <g transform="translate(108,110) scale(3)" fill="#1E2A32">
<rect x="0" y="0" width="5" height="5"/>
<rect x="5" y="0" width="5" height="5"/>
<rect x="10" y="0" width="5" height="5"/>
<rect x="15" y="0" width="5" height="5"/>
<rect x="20" y="0" width="5" height="5"/>
<rect x="25" y="0" width="5" height="5"/>
<rect x="30" y="0" width="5" height="5"/>
<rect x="40" y="0" width="5" height="5"/>
<rect x="45" y="0" width="5" height="5"/>
<rect x="50" y="0" width="5" height="5"/>
<rect x="55" y="0" width="5" height="5"/>
<rect x="60" y="0" width="5" height="5"/>
<rect x="65" y="0" width="5" height="5"/>
<rect x="70" y="0" width="5" height="5"/>
<rect x="0" y="5" width="5" height="5"/>
<rect x="30" y="5" width="5" height="5"/>
<rect x="40" y="5" width="5" height="5"/>
<rect x="70" y="5" width="5" height="5"/>
<rect x="0" y="10" width="5" height="5"/>
<rect x="10" y="10" width="5" height="5"/>
<rect x="15" y="10" width="5" height="5"/>
<rect x="20" y="10" width="5" height="5"/>
<rect x="30" y="10" width="5" height="5"/>
<rect x="40" y="10" width="5" height="5"/>
<rect x="50" y="10" width="5" height="5"/>
<rect x="55" y="10" width="5" height="5"/>
<rect x="60" y="10" width="5" height="5"/>
<rect x="70" y="10" width="5" height="5"/>
<rect x="0" y="15" width="5" height="5"/>
<rect x="10" y="15" width="5" height="5"/>
<rect x="15" y="15" width="5" height="5"/>
<rect x="20" y="15" width="5" height="5"/>
<rect x="30" y="15" width="5" height="5"/>
<rect x="40" y="15" width="5" height="5"/>
<rect x="50" y="15" width="5" height="5"/>
<rect x="55" y="15" width="5" height="5"/>
<rect x="60" y="15" width="5" height="5"/>
<rect x="70" y="15" width="5" height="5"/>
<rect x="0" y="20" width="5" height="5"/>
<rect x="10" y="20" width="5" height="5"/>
<rect x="15" y="20" width="5" height="5"/>
<rect x="20" y="20" width="5" height="5"/>
<rect x="30" y="20" width="5" height="5"/>
<rect x="40" y="20" width="5" height="5"/>
<rect x="50" y="20" width="5" height="5"/>
<rect x="55" y="20" width="5" height="5"/>
<rect x="60" y="20" width="5" height="5"/>
<rect x="70" y="20" width="5" height="5"/>
<rect x="0" y="25" width="5" height="5"/>
<rect x="30" y="25" width="5" height="5"/>
<rect x="40" y="25" width="5" height="5"/>
<rect x="70" y="25" width="5" height="5"/>
<rect x="0" y="30" width="5" height="5"/>
<rect x="5" y="30" width="5" height="5"/>
<rect x="10" y="30" width="5" height="5"/>
<rect x="15" y="30" width="5" height="5"/>
<rect x="20" y="30" width="5" height="5"/>
<rect x="25" y="30" width="5" height="5"/>
<rect x="30" y="30" width="5" height="5"/>
<rect x="40" y="30" width="5" height="5"/>
<rect x="45" y="30" width="5" height="5"/>
<rect x="50" y="30" width="5" height="5"/>
<rect x="55" y="30" width="5" height="5"/>
<rect x="60" y="30" width="5" height="5"/>
<rect x="65" y="30" width="5" height="5"/>
<rect x="70" y="30" width="5" height="5"/>
<rect x="0" y="40" width="5" height="5"/>
<rect x="5" y="40" width="5" height="5"/>
<rect x="10" y="40" width="5" height="5"/>
<rect x="15" y="40" width="5" height="5"/>
<rect x="20" y="40" width="5" height="5"/>
<rect x="25" y="40" width="5" height="5"/>
<rect x="30" y="40" width="5" height="5"/>
<rect x="40" y="40" width="5" height="5"/>
<rect x="45" y="40" width="5" height="5"/>
<rect x="55" y="40" width="5" height="5"/>
<rect x="65" y="40" width="5" height="5"/>
<rect x="70" y="40" width="5" height="5"/>
<rect x="0" y="45" width="5" height="5"/>
<rect x="30" y="45" width="5" height="5"/>
<rect x="45" y="45" width="5" height="5"/>
<rect x="50" y="45" width="5" height="5"/>
<rect x="55" y="45" width="5" height="5"/>
<rect x="60" y="45" width="5" height="5"/>
<rect x="65" y="45" width="5" height="5"/>
<rect x="0" y="50" width="5" height="5"/>
<rect x="10" y="50" width="5" height="5"/>
<rect x="15" y="50" width="5" height="5"/>
<rect x="20" y="50" width="5" height="5"/>
<rect x="30" y="50" width="5" height="5"/>
<rect x="40" y="50" width="5" height="5"/>
<rect x="45" y="50" width="5" height="5"/>
<rect x="65" y="50" width="5" height="5"/>
<rect x="0" y="55" width="5" height="5"/>
<rect x="10" y="55" width="5" height="5"/>
<rect x="15" y="55" width="5" height="5"/>
<rect x="20" y="55" width="5" height="5"/>
<rect x="30" y="55" width="5" height="5"/>
<rect x="40" y="55" width="5" height="5"/>
<rect x="50" y="55" width="5" height="5"/>
<rect x="55" y="55" width="5" height="5"/>
<rect x="60" y="55" width="5" height="5"/>
<rect x="65" y="55" width="5" height="5"/>
<rect x="0" y="60" width="5" height="5"/>
<rect x="10" y="60" width="5" height="5"/>
<rect x="15" y="60" width="5" height="5"/>
<rect x="20" y="60" width="5" height="5"/>
<rect x="30" y="60" width="5" height="5"/>
<rect x="40" y="60" width="5" height="5"/>
<rect x="55" y="60" width="5" height="5"/>
<rect x="65" y="60" width="5" height="5"/>
<rect x="70" y="60" width="5" height="5"/>
<rect x="0" y="65" width="5" height="5"/>
<rect x="30" y="65" width="5" height="5"/>
<rect x="40" y="65" width="5" height="5"/>
<rect x="50" y="65" width="5" height="5"/>
<rect x="55" y="65" width="5" height="5"/>
<rect x="65" y="65" width="5" height="5"/>
<rect x="70" y="65" width="5" height="5"/>
<rect x="0" y="70" width="5" height="5"/>
<rect x="5" y="70" width="5" height="5"/>
<rect x="10" y="70" width="5" height="5"/>
<rect x="15" y="70" width="5" height="5"/>
<rect x="20" y="70" width="5" height="5"/>
<rect x="25" y="70" width="5" height="5"/>
<rect x="30" y="70" width="5" height="5"/>
<rect x="50" y="70" width="5" height="5"/>
      </g>
      <text x="220" y="362" text-anchor="middle" font-size="14" fill="#666">Edges clean — every module reads dark or light</text>
      <!-- blurred panel -->
      <rect x="480" y="60" width="400" height="320" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
      <text x="680" y="92" text-anchor="middle" font-size="13" font-weight="bold" letter-spacing="2" fill="#8a6a1d">BLURRED</text>
      <g transform="translate(568,110) scale(3)" fill="#1E2A32" filter="url(#blur4)">
<rect x="0" y="0" width="5" height="5"/>
<rect x="5" y="0" width="5" height="5"/>
<rect x="10" y="0" width="5" height="5"/>
<rect x="15" y="0" width="5" height="5"/>
<rect x="20" y="0" width="5" height="5"/>
<rect x="25" y="0" width="5" height="5"/>
<rect x="30" y="0" width="5" height="5"/>
<rect x="40" y="0" width="5" height="5"/>
<rect x="45" y="0" width="5" height="5"/>
<rect x="50" y="0" width="5" height="5"/>
<rect x="55" y="0" width="5" height="5"/>
<rect x="60" y="0" width="5" height="5"/>
<rect x="65" y="0" width="5" height="5"/>
<rect x="70" y="0" width="5" height="5"/>
<rect x="0" y="5" width="5" height="5"/>
<rect x="30" y="5" width="5" height="5"/>
<rect x="40" y="5" width="5" height="5"/>
<rect x="70" y="5" width="5" height="5"/>
<rect x="0" y="10" width="5" height="5"/>
<rect x="10" y="10" width="5" height="5"/>
<rect x="15" y="10" width="5" height="5"/>
<rect x="20" y="10" width="5" height="5"/>
<rect x="30" y="10" width="5" height="5"/>
<rect x="40" y="10" width="5" height="5"/>
<rect x="50" y="10" width="5" height="5"/>
<rect x="55" y="10" width="5" height="5"/>
<rect x="60" y="10" width="5" height="5"/>
<rect x="70" y="10" width="5" height="5"/>
<rect x="0" y="15" width="5" height="5"/>
<rect x="10" y="15" width="5" height="5"/>
<rect x="15" y="15" width="5" height="5"/>
<rect x="20" y="15" width="5" height="5"/>
<rect x="30" y="15" width="5" height="5"/>
<rect x="40" y="15" width="5" height="5"/>
<rect x="50" y="15" width="5" height="5"/>
<rect x="55" y="15" width="5" height="5"/>
<rect x="60" y="15" width="5" height="5"/>
<rect x="70" y="15" width="5" height="5"/>
<rect x="0" y="20" width="5" height="5"/>
<rect x="10" y="20" width="5" height="5"/>
<rect x="15" y="20" width="5" height="5"/>
<rect x="20" y="20" width="5" height="5"/>
<rect x="30" y="20" width="5" height="5"/>
<rect x="40" y="20" width="5" height="5"/>
<rect x="50" y="20" width="5" height="5"/>
<rect x="55" y="20" width="5" height="5"/>
<rect x="60" y="20" width="5" height="5"/>
<rect x="70" y="20" width="5" height="5"/>
<rect x="0" y="25" width="5" height="5"/>
<rect x="30" y="25" width="5" height="5"/>
<rect x="40" y="25" width="5" height="5"/>
<rect x="70" y="25" width="5" height="5"/>
<rect x="0" y="30" width="5" height="5"/>
<rect x="5" y="30" width="5" height="5"/>
<rect x="10" y="30" width="5" height="5"/>
<rect x="15" y="30" width="5" height="5"/>
<rect x="20" y="30" width="5" height="5"/>
<rect x="25" y="30" width="5" height="5"/>
<rect x="30" y="30" width="5" height="5"/>
<rect x="40" y="30" width="5" height="5"/>
<rect x="45" y="30" width="5" height="5"/>
<rect x="50" y="30" width="5" height="5"/>
<rect x="55" y="30" width="5" height="5"/>
<rect x="60" y="30" width="5" height="5"/>
<rect x="65" y="30" width="5" height="5"/>
<rect x="70" y="30" width="5" height="5"/>
<rect x="0" y="40" width="5" height="5"/>
<rect x="5" y="40" width="5" height="5"/>
<rect x="10" y="40" width="5" height="5"/>
<rect x="15" y="40" width="5" height="5"/>
<rect x="20" y="40" width="5" height="5"/>
<rect x="25" y="40" width="5" height="5"/>
<rect x="30" y="40" width="5" height="5"/>
<rect x="40" y="40" width="5" height="5"/>
<rect x="45" y="40" width="5" height="5"/>
<rect x="55" y="40" width="5" height="5"/>
<rect x="65" y="40" width="5" height="5"/>
<rect x="70" y="40" width="5" height="5"/>
<rect x="0" y="45" width="5" height="5"/>
<rect x="30" y="45" width="5" height="5"/>
<rect x="45" y="45" width="5" height="5"/>
<rect x="50" y="45" width="5" height="5"/>
<rect x="55" y="45" width="5" height="5"/>
<rect x="60" y="45" width="5" height="5"/>
<rect x="65" y="45" width="5" height="5"/>
<rect x="0" y="50" width="5" height="5"/>
<rect x="10" y="50" width="5" height="5"/>
<rect x="15" y="50" width="5" height="5"/>
<rect x="20" y="50" width="5" height="5"/>
<rect x="30" y="50" width="5" height="5"/>
<rect x="40" y="50" width="5" height="5"/>
<rect x="45" y="50" width="5" height="5"/>
<rect x="65" y="50" width="5" height="5"/>
<rect x="0" y="55" width="5" height="5"/>
<rect x="10" y="55" width="5" height="5"/>
<rect x="15" y="55" width="5" height="5"/>
<rect x="20" y="55" width="5" height="5"/>
<rect x="30" y="55" width="5" height="5"/>
<rect x="40" y="55" width="5" height="5"/>
<rect x="50" y="55" width="5" height="5"/>
<rect x="55" y="55" width="5" height="5"/>
<rect x="60" y="55" width="5" height="5"/>
<rect x="65" y="55" width="5" height="5"/>
<rect x="0" y="60" width="5" height="5"/>
<rect x="10" y="60" width="5" height="5"/>
<rect x="15" y="60" width="5" height="5"/>
<rect x="20" y="60" width="5" height="5"/>
<rect x="30" y="60" width="5" height="5"/>
<rect x="40" y="60" width="5" height="5"/>
<rect x="55" y="60" width="5" height="5"/>
<rect x="65" y="60" width="5" height="5"/>
<rect x="70" y="60" width="5" height="5"/>
<rect x="0" y="65" width="5" height="5"/>
<rect x="30" y="65" width="5" height="5"/>
<rect x="40" y="65" width="5" height="5"/>
<rect x="50" y="65" width="5" height="5"/>
<rect x="55" y="65" width="5" height="5"/>
<rect x="65" y="65" width="5" height="5"/>
<rect x="70" y="65" width="5" height="5"/>
<rect x="0" y="70" width="5" height="5"/>
<rect x="5" y="70" width="5" height="5"/>
<rect x="10" y="70" width="5" height="5"/>
<rect x="15" y="70" width="5" height="5"/>
<rect x="20" y="70" width="5" height="5"/>
<rect x="25" y="70" width="5" height="5"/>
<rect x="30" y="70" width="5" height="5"/>
<rect x="50" y="70" width="5" height="5"/>
      </g>
      <text x="680" y="362" text-anchor="middle" font-size="14" fill="#666">Modules bleed into grey — the reader starts guessing</text>
      <!-- error correction strip -->
      <rect x="20" y="410" width="860" height="56" rx="10" fill="#FBF6EC" stroke="#E5DCC8" stroke-width="1.5"/>
      <text x="450" y="445" text-anchor="middle" font-size="15" fill="#1E2A32">Error correction is a safety net, not permission — L 7% · M 15% · Q 25% · H 30% of codewords (ISO/IEC 18004)</text>
    </svg></div>
</figure>
<p>A phone camera does not read a QR code the way a person reads a picture. It looks for the three large square finder patterns in the corners, works out the grid from them, and then decides, module by module, whether each small square is dark or light. Blur attacks exactly that decision: when neighbouring modules bleed into each other, the camera sees grey where it needs black or white, and it starts guessing. A little guessing is survivable, because QR codes carry built-in error correction — extra data that lets a reader rebuild codewords that come back wrong or unreadable. That protection is measured in codewords, not visible area: the four levels in ISO/IEC 18004 restore approximately 7% of codewords at level L, 15% at M, 25% at Q, and 30% at H. A smudge over a finder pattern, or blur spread across the whole symbol, can defeat a reader long before any neat percentage suggests it should survive. Treat error correction as a safety net, never as permission to print a soft code.</p>
<p>Density makes blur worse. A short link produces a roomy grid with large modules; a long link, a full contact card, or a Wi-Fi code with a long password produces a denser grid with smaller modules, and smaller modules blur sooner. That is why the same export can look fine for a short URL and fail for a data-heavy code at the same print size. If a code is both dense and printed small, shorten the destination where you can, print larger, or both. A dynamic code helps differently: the printed pattern encodes a short link you can redirect later, so the grid stays roomy even if the final destination is long. For a destination that will never change, a static code is simpler: free, no account, no watermark, and it does not expire.</p>
<h2>The numbers: print size, pixels, and format</h2>
<p>Printers talk about resolution in dots or pixels per inch. For close-viewed print, 300 pixels per inch at the final print size is the widely used professional baseline for sharp output. The table below turns that baseline into pixel counts: print width in inches multiplied by 300. A 2 cm code is about 0.8 inches wide, so it needs roughly 240 pixels at 300 pixels per inch — and that is the bare minimum, not a comfortable margin. Always export larger than the minimum and let the designer scale down, because scaling down preserves sharpness while scaling up only enlarges the blur.</p>
<table>
<tr><th>Print width</th><th>Pixels at 300 per inch (minimum)</th><th>Export to send</th></tr>
<tr><td>2 cm (business card)</td><td>~240 px</td><td>PNG at 1024 px, or SVG</td></tr>
<tr><td>3 cm (flyer, menu)</td><td>~350 px</td><td>PNG at 1024 px, or SVG</td></tr>
<tr><td>5 cm (table tent, label)</td><td>~590 px</td><td>PNG at 1024 px, or SVG</td></tr>
<tr><td>10 cm (poster detail)</td><td>~1,180 px</td><td>PNG at 2048 px, or SVG</td></tr>
<tr><td>20 cm (poster)</td><td>~2,360 px</td><td>SVG; PNG at 2048 px only as a fallback</td></tr>
<tr><td>50 cm (large poster, signage)</td><td>~5,900 px</td><td>SVG</td></tr>
</table>
<p>Two rules of thumb sit behind that table. First, the print size in centimetres, multiplied by roughly 100, gives a quick pixel target — a 5 cm code wants around 500 pixels at minimum, a 10 cm code around 1,000. Second, the 1:10 distance rule of thumb from the <a href="/blog/qr-code-print-size-guide/">print size guide</a>: the code width should be at least one-tenth of the scanning distance, so a code scanned from 50 cm should be at least 5 cm wide, and a poster scanned from 5 metres needs a 50 cm code. A poster code viewed from metres away can tolerate a lower effective resolution than a card held in the hand, but it still needs enough pixels for its size — and only a vector file gives you that without a ceiling.</p>
<table>
<tr><th>Format</th><th>How it behaves</th><th>Use it for</th></tr>
<tr><td>SVG</td><td>Vector: no pixels, scales without limit, edges stay exact</td><td>Professional print, large posters, designer layouts</td></tr>
<tr><td>PNG</td><td>Lossless raster: every pixel preserved, no compression smear</td><td>Office printing, slides, apps that do not accept SVG</td></tr>
<tr><td>JPEG</td><td>Lossy: discards detail and smears sharp edges</td><td>Photographs only — never for a QR code</td></tr>
<tr><td>Screenshot or chat image</td><td>Re-compressed and often downscaled by the sending app</td><td>Nothing in print — go back to the original export</td></tr>
</table>
<h2>The 5 usual causes, in detail</h2>
<h3>1. Low-resolution export</h3>
<p>This is the most common cause, and the most forgiving to fix. A 512 px PNG looks fine at 2 cm wide; blown up to a 20 cm poster, each module becomes a smudge, because the same 512 pixels now cover ten times the area. The screen hides the problem — a display shows the code small, so the pixels look tight — while paper shows it at true size. The fix is at the source: re-export at 1024 px for cards and flyers, 2048 px for posters, or SVG whenever the printer accepts it. Enlarging the small file in an editor does not add detail; it only makes the existing blur bigger. If the original export is gone, regenerate from the same destination rather than stretching the file you have.</p>
<h3>2. JPEG compression</h3>
<p>JPEG is built for photographs, and it works by discarding detail the eye is least likely to notice in a photo. That trade is poor for a QR code, which is nothing but sharp edges and flat areas — exactly the features JPEG smears. A code saved as a low-quality JPEG can fail even at small sizes, and the damage worsens every time the file is re-saved as JPEG. PNG uses lossless compression, preserving every pixel exactly, and SVG has no pixels to lose. The rule is simple: PNG or SVG only. If a designer, chat app, or social platform hands you back a JPEG version, treat it as a preview, not print artwork, and replace it with the original PNG or SVG before printing.</p>
<h3>3. Stretching</h3>
<p>Dragging one corner distorts the grid: squares become rectangles, module spacing changes unevenly, and scanners give up. This happens most often in slide decks, word processors, and page-layout tools, where an image is dragged to fill a gap. Always resize proportionally — hold Shift, or use the lock icon, so width and height change together and the squares stay square. A code stretched and then stretched back is not automatically square again, because rounding in the layout tool can leave it slightly off. When in doubt, delete the placed image and place a fresh export at the intended size.</p>
<h3>4. Bad print: printer, ink, and paper</h3>
<p>Low-resolution printers, ink bleed on rough or absorbent paper, and glossy glare all soften edges. An inkjet on uncoated, absorbent stock lets ink spread into the fibres, so thin white gaps between modules fill in and the code looks bold and muddy. A laser printer on smooth or coated stock holds edges far better, which is why matte paper and a laser printer beat an inkjet on a napkin. Glossy lamination is different: the paper can stay sharp yet throw reflections back at the camera — tilt the print under the light to tell glare apart from blur. For fabric, embroidery, engraving, or very rough surfaces, expect edges to soften regardless, and compensate with a larger code, higher error correction, and a physical test first.</p>
<h3>5. Copy of a copy</h3>
<p>Screenshotting a code from a message, then screenshotting that screenshot, loses resolution each time. Messaging apps also recompress and downscale images, so a code forwarded through chat can arrive far smaller and softer than the original export. Photographing a printed code to reuse it adds perspective distortion, uneven light, and lens softness on top of the original print. Always go back to the original export, or regenerate from the same destination. If the destination is a dynamic code, generate a fresh code for the same short link — no old file needed.</p>
<h2>How to fix it, step by step</h2>
<ol>
<li><strong>Find the original file.</strong> If you only have a JPEG, a screenshot, or a forwarded chat image, stop and regenerate — no edit restores detail compression already threw away.</li>
<li><strong>Export at the right size.</strong> PNG at 1024 px for cards and flyers, 2048 px for posters, SVG whenever the printer or designer accepts it. Above about 20 cm, SVG is the only format that keeps edges exact without an enormous file.</li>
<li><strong>Use PNG or SVG, never JPEG.</strong> PNG for screens and office printing, SVG for professional print. If a tool insists on JPEG, use its highest quality setting for a screen preview only, never as the print master.</li>
<li><strong>Keep proportions when resizing.</strong> Hold Shift or the lock icon so the squares stay square. Place the image at the final size, rather than placing it small and stretching it later.</li>
<li><strong>Keep the code dark on light, with a clear margin.</strong> Blur and low contrast compound each other: a grey code on a pale background that is also soft fails sooner than either fault alone. Keep a blank margin at least 4 modules wide on every side, as specified in ISO/IEC 18004, and keep text, logos, and decorative borders out of it.</li>
<li><strong>Match paper and printer to the job.</strong> Smooth or coated stock and a laser printer for small codes; matte finish where glare is a risk; larger size and higher error correction for rough or textured surfaces.</li>
<li><strong>Test-scan the real print.</strong> Print one copy at final size, step back to the real viewing distance, and scan it in the real lighting. A first-try scan means the batch is safe. If it hesitates, fix the export or the size now — a run of soft codes cannot be rescued afterwards.</li>
</ol>
<h2>Scenarios: where blur bites hardest</h2>
<h3>Flyers, menus, and table tents</h3>
<p>These are scanned at arm's length, often in dim rooms, so they need both sharpness and size: at least 3 cm on a flyer or menu, 4–5 cm on a table tent as a rule of thumb. Menus add lamination risk: gloss under overhead lights can glare, while matte laminate keeps the code readable and wipes clean. For a menu that changes, link to a page you control rather than a screenshot, so the print never goes stale — and a dynamic code lets you change that destination after printing, with scan stats to show which tables actually scan.</p>
<h3>Posters and signage</h3>
<p>Posters fail differently: the export is usually the problem, not the printer. A 512 px file that looked fine on screen becomes visibly soft at 20 cm or 50 cm, and no printer can invent the missing pixels. Use SVG, apply the 1:10 distance rule of thumb, and proof the code panel at full size before the run. Outdoors, allow for fading too: a code that starts sharp but fades in sun drifts towards failure over weeks, so a higher error-correction level and a sheltered position matter more than a marginally sharper first print.</p>
<h3>Packaging and labels</h3>
<p>Small labels combine small size, dense data, and curved or textured surfaces. Keep the code at 2 cm or larger as a rule of thumb, avoid wrapping it around a tight curve where edge modules stretch, and test on the actual container — a code that scans flat can fail on a bottle. If the material is rough or printing coarse, print larger and simpler: a short link keeps the grid roomy, including a short link behind a dynamic code.</p>
<h2>Honest comparison: what fixes blur, and what does not</h2>
<p>Not every sharpening trick works, and some popular advice wastes a print run. Upscaling a small file — in an editor, with an enlarger tool, or by exporting the same small image larger — does not add detail; it interpolates between the pixels you already have, so edges stay soft, only bigger. A sharpening filter can make edges look crisper to the eye while adding halos that confuse a camera, so a filtered code can scan worse. Converting a JPEG to PNG does not undo JPEG damage either: the format changes, but the smeared pixels stay smeared. The only reliable repair is a fresh export from the original data at higher resolution, or as SVG.</p>
<p>Format choice has its own trade-offs. SVG is the best choice for print, but some office tools, older apps, and social platforms do not accept it — in those cases a high-resolution PNG is the right fallback, not a reason to fall back to JPEG. PDF can be a good carrier for print because it can hold the vector code, but only if the code inside the PDF is actually vector; a PDF with a small JPEG pasted inside it is just a JPEG with a fancier wrapper, so check what is inside before trusting the file extension.</p>
<p>Finally, sharpness is necessary but not sufficient. A perfectly sharp code can still fail if it is too small for its distance, if contrast is weak, if the quiet zone is crowded, if a logo covers too much of the centre, or if the destination itself is dead. Those are diagnosis questions, covered in order in <a href="/blog/why-is-my-qr-code-not-working/">the full troubleshooting guide</a>. If your reprint is sharp and still will not scan, work through the <a href="/blog/qr-code-troubleshooting-guide/">troubleshooting guide</a> before reprinting again — a second reprint only helps if it changes the thing that is actually wrong.</p>
<p>Make the next code sharp from the start: generate it in the <a href="/#studio">free generator</a>, choose from 17 types, and export PNG up to 2048 px or infinitely scalable SVG — free for static codes, with no sign-up, no watermark, and no expiry. For sizing by use case, see the <a href="/blog/qr-code-print-size-guide/">print size guide</a>, and for a logo code, see <a href="/blog/add-logo-to-qr-code/">how to add a logo to a QR code</a>.</p>""",
  howto=[
  ('Find the original file', 'If you only have a JPEG, a screenshot, or a forwarded chat image, stop and regenerate — no edit restores detail compression already threw away.'),
  ('Export at the right size', 'PNG at 1024 px for cards and flyers, 2048 px for posters, SVG whenever the printer or designer accepts it. Above about 20 cm, SVG is the only format that keeps edges exact without an enormous file.'),
  ('Use PNG or SVG, never JPEG', 'PNG for screens and office printing, SVG for professional print. If a tool insists on JPEG, use its highest quality setting for a screen preview only, never as the print master.'),
  ('Keep proportions when resizing', 'Hold Shift or the lock icon so the squares stay square. Place the image at the final size, rather than placing it small and stretching it later.'),
  ('Keep the code dark on light, with a clear margin', 'Blur and low contrast compound each other. Keep a blank margin at least 4 modules wide on every side, as specified in ISO/IEC 18004, and keep text, logos, and decorative borders out of it.'),
  ('Match paper and printer to the job', 'Smooth or coated stock and a laser printer for small codes; matte finish where glare is a risk; larger size and higher error correction for rough or textured surfaces.'),
  ('Test-scan the real print', 'Print one copy at final size, step back to the real viewing distance, and scan it in the real lighting. A first-try scan means the batch is safe. If it hesitates, fix the export or the size now.'),
],
  faq=[
  ('Why does my QR code look blurry but still scan?', "Phones are forgiving — error correction rebuilds codewords that come back wrong or unreadable. But a code that scans in a bright office may fail in dim light or at arm's length. Sharp is safe; barely scanning is not."),
  ('What resolution do I need for a poster?', 'SVG is the best choice, because it scales without limit. If the printer needs a raster file, use PNG at 2048 px; a poster at 20 cm needs roughly 2,360 px at 300 pixels per inch, so a 512 px export will look soft at that size.'),
  ('PNG or SVG for print?', 'SVG whenever the printer or designer accepts it — it scales infinitely with zero blur. PNG at 1024 px for cards and flyers, or 2048 px for posters, is the fallback for office printing and apps that do not take SVG.'),
  ('Can I fix a blurry printed code without reprinting?', 'No. The blur is baked into the printed image. Reprint from a higher-resolution export (or SVG). Editing a dynamic code will not help — the pattern on paper is what it is, even though a dynamic code lets you change the destination behind a fresh print.'),
  ('Why does the same export look fine on screen but soft in print?', 'A screen shows the code small, so its pixels look tight. Paper shows the code at its true size, so the same pixel count spread over centimetres reveals the blur. Check the export against the print size before sending it to print.'),
  ('Will upscaling or a sharpening filter fix a blurry code?', 'No. Upscaling interpolates between the pixels you already have, so edges stay soft, only bigger. A sharpening filter can add halos that confuse a camera, and converting a JPEG to PNG does not undo JPEG damage. The only reliable repair is a fresh export from the original data at higher resolution, or as SVG.'),
],
  cta=dict(title="Make a sharp code",
           text="Export PNG up to 2048 px or infinitely scalable SVG. Free, no sign-up for static codes.",
           href="/#studio", btn="Open the studio"),
 ),
 dict(
  slug="how-to-scan-qr-code-on-phone",
  title="How to Scan a QR Code on Your Phone: iPhone & Android, No App Needed | FreeQrly",
  desc="No app needed: point your camera at the code. iPhone Camera and Control Center, Android camera and Google Lens — plus fixes for when it won't scan.",
  h1="How to scan a QR code <span class='hl hl-mint'>on your phone</span>",
  lede="No app to install — your phone already knows how. Here's where the scanner lives on iPhone and Android, and what to do when it won't read.",
  date="October 19, 2026", updated="November 3, 2026", dateModified="2026-11-03",
  datePublished="2026-10-19",
  mascot="scanner",
  body="""<p><strong>The short answer: open your phone's Camera app, point it at the code, and tap the link that appears.</strong> You do not need to download a scanner app, create an account, or press the shutter button. On a modern iPhone or Android phone, QR reading is built into the camera and into a few system shortcuts around it. The skill is knowing which shortcut fits each situation: the Camera app for a menu on the table, a dedicated scanner view for a ticket queue in dim light, and a saved-image method when the code is already on your own screen.</p>

<p>One habit covers all of them: read the preview before you tap. Your phone shows the link, the Wi-Fi network name, or the action the code wants to take before anything opens. That preview is your one chance to spot a code that does not belong where it sits. If the preview does not match the sign in front of you, stop before you tap.</p>

<h2>Which scanner to use, at a glance</h2>
<table>
<tr><th>Situation</th><th>Reach for this first</th><th>Why it fits</th></tr>
<tr><td>A code on paper, a poster, a menu, or a screen in front of you</td><td>The Camera app</td><td>Ready at once, works in the normal photo view</td></tr>
<tr><td>A queue, a gate, or a dark room with repeated scans</td><td>The dedicated scanner shortcut</td><td>Opens straight to scanning, flashlight at hand</td></tr>
<tr><td>Nothing happens in the Camera app</td><td>The Quick Settings scanner tile</td><td>Bypasses camera modes and goes straight to reading</td></tr>
<tr><td>A code already on your own screen or in a photo</td><td>The saved-image method for your phone</td><td>A camera cannot point at its own screen</td></tr>
<tr><td>A code that is small, damaged, or partly in shadow</td><td>Google Lens, or a second phone</td><td>A different reader sometimes succeeds where the first failed</td></tr>
</table>

<h2>On iPhone: Camera, Scan Code, and the lock screen</h2>
<p><strong>Method 1 — the Camera app.</strong> Open Camera, hold the phone so the whole code appears in the frame, and wait a moment. You do not need to take a picture. A link or action appears; tap it to open the destination. Apple describes exactly this flow — open Camera or Code Scanner, hold the device so the code appears, then tap the link — in its support guide for scanning a QR code with an iPhone or iPad. Keep the whole square in view, including the three large corner squares. If part of the code is cut off by the edge of the frame, the reader has to guess, and guessing is where failures start. Hold the phone steady and roughly parallel to the surface.</p>
<p><strong>Method 2 — the Scan Code control in Control Center.</strong> Open Control Center and tap the Scan Code button to open a dedicated scanner view. If you do not see it, touch and hold the background of Control Center, tap the Add a Control button, and choose Scan Code from the gallery. Set it up once and forget it until you need it: in a ticket line or a dim restaurant, one swipe and one tap puts you in a scanner with nothing else in the way, and the scanner view includes a flashlight. The Camera app is better when you might also want a photo; the Scan Code control is better when scanning is the whole job. Both use the same built-in reading, so the difference is speed, not capability. You can also open Camera from the lock screen, which matters at a gate or checkout where a scan is a one-handed, time-pressured job — though the preview rule still applies, even in a hurry.</p>

<h2>On Pixel: Camera suggestions and Quick Settings</h2>
<p><strong>Method 1 — the Camera app.</strong> Open the Camera app and point it at the code, making sure the entire code shows on screen. You do not need to take a picture; the camera recognises the code and shows a bubble or link, which you tap to open. Google's Pixel guide adds one setting worth checking if nothing appears: in the Camera app, open Settings, then More settings, and make sure Camera scan suggestions is turned on. That single toggle is the most common reason a Pixel camera stays silent in front of a perfectly good code, and it is worth checking before you conclude the code is at fault.</p>
<p><strong>Method 2 — the Quick Settings scanner.</strong> Swipe down from the top of the screen to open Quick Settings and tap Scan QR code. If you do not see the tile, swipe left for more buttons or tap the pencil icon to add it. A dedicated scanner opens; point it at the code. This is the fastest fallback when the Camera app is being stubborn. Google's troubleshooting advice is short: hold steady, use good light without glare, wipe a smudged lens, and move closer while keeping the whole square in frame. One more mode detail: on cameras built on Google's camera software, a code is read in the normal photo view, not in portrait or video mode, so switch back to the normal view first if you opened the camera to film something.</p>

<h2>On Samsung Galaxy: Camera, Quick Settings, and Gallery</h2>
<p>Samsung's support guide, updated in October 2026, lists several doors into the same scanner; in practice, start with the Camera app, keep Quick Settings as the fast backup, and use Gallery for a saved picture.</p>
<p><strong>Method 1 — the Camera app.</strong> Open Camera, point it at the code, and wait for the pop-up message; tap the pop-up to go to the code's information. You do not need to take a picture. If nothing appears, open Camera settings with the gear icon and make sure the Scan QR codes toggle is on. As with Pixel, this toggle is the first thing to check when a Samsung camera ignores a code, and Samsung's guide names it explicitly as the fix for a camera that will not scan.</p>
<p><strong>Method 2 — the Quick Settings panel.</strong> Swipe down from the top of the screen to open Quick Settings and tap Scan QR code; the Camera app launches into scanning. This scanner view gives quick access to the flashlight, which is genuinely useful in a dark venue: a code under a dim bar light is often a lighting problem, not a code problem. If the tile is missing, add it to the panel so it is there the next time you are standing in a queue. <strong>Method 3 — Gallery.</strong> If you have already photographed a code, open it in the Samsung Gallery app, select the image, and tap the Bixby Vision button; the phone reads the image and offers to open the link or copy it. The Quick Settings scanner offers a similar path: open it, tap the gallery image icon, choose the photo, and confirm. See <a href="/blog/scan-qr-code-from-image/">the guide to scanning a QR code from a picture</a> for these paths in full.</p>

<h2>Other Android phones: the same pattern, different labels</h2>
<p>Android has no single scanner, because each phone maker arranges the same pieces differently. The pattern, however, is consistent: a Camera app that reads codes in its normal photo view, a Scan QR code tile in Quick Settings, and Google Lens as the universal backup. If your phone is not a Pixel or a Samsung, work through the pattern in that order. First, open the Camera app and point it at a code in the normal photo view. If nothing appears, look in the camera's settings for a scanning toggle — the name varies by maker, so look for wording about QR codes, scanning, or suggestions — and switch it on. If there is no such toggle, or it is already on and nothing happens, swipe down for Quick Settings and look for the Scan QR code tile. If that is missing too, open Google Lens from the Google app or from inside the camera and point it at the code. Lens also reads saved images in Google Photos.</p>
<p><strong>A note on older phones.</strong> A phone old enough to lack any built-in reader is the one case where a separate scanner app is a reasonable answer. Pick one from the official app store with a clear, narrow permission request — camera access, and nothing else it does not need — and be wary of any scanner that asks for contacts, location, or an account before it will read a single code. Alternatively, skip the install entirely and use <a href="/scan/">the free scanner in your browser</a>, which reads a code from your camera or from an uploaded image with no install at all, and leaves nothing behind on the phone when you are done.</p>

<h2>Scenarios: matching the method to the moment</h2>
<p><strong>At a restaurant table,</strong> use the Camera app; the code is close and you want the menu in one tap, tilting the phone if a glossy laminated card glares under a downlight. <strong>At a gate or ticket check,</strong> use the dedicated scanner shortcut and have it open before you reach the front of the queue, since ticket codes are often time-sensitive. <strong>On a poster or shop window,</strong> step back until the whole code fits comfortably in the frame, and remember the sizing rule from the <a href="/blog/qr-code-print-size-guide/">print size guide</a>: as a rule of thumb, a code should be at least one-tenth as wide as the distance you scan it from. A code you cannot fit in the frame from where you stand is a code printed too small for its spot, and no phone setting fixes that. <strong>On a TV, laptop, or another phone's screen,</strong> point your camera at the other screen the same way you would point it at paper, but watch for glare on the glass and for the screen's own shimmer; tilt slightly for glare, hold steady for shimmer, and scan a login or pairing code promptly, since a refreshed code replaces the old one.</p>

<h2>When nothing happens: the phone-side checklist</h2>
<ol>
<li><strong>Whole code in frame?</strong> Pull back until all four corners and the quiet margin around the code are visible.</li>
<li><strong>Right camera mode?</strong> Use the normal photo view, not portrait or video; use the dedicated scanner shortcut if your camera offers one.</li>
<li><strong>Scanning switched on?</strong> Check the toggle: Camera scan suggestions on Pixel, Scan QR codes in Samsung's camera settings, the Scan Code control on iPhone.</li>
<li><strong>Lens clean?</strong> Wipe it with a soft cloth; a smudged lens blurs every code equally.</li>
<li><strong>Light helping or hurting?</strong> Add light in a dark room, remove glare in a bright one, keep your shadow off the code.</li>
<li><strong>Code itself readable?</strong> Check the three corner squares, the contrast, and any damage, fading, or curve that distorts the grid.</li>
<li><strong>Second phone test:</strong> if another phone reads the code and yours does not, the problem is your phone's settings, lens, or light — not the code.</li>
</ol>
<p>If the code reads but the destination fails — a dead link, a moved page, a form that no longer exists — that is a different failure with a different owner. The code did its job; the page behind it did not. The full chain of code-side failures is covered in <a href="/blog/why-is-my-qr-code-not-working/">why your QR code won't scan</a>, and blurry print in particular in <a href="/blog/why-is-my-qr-code-blurry/">why your QR code is blurry</a>. If none of the seven steps above helps, the next step is a different reader or a different phone, not more fiddling with your own.</p>

<h2>The honest comparison: built-in scanning versus scanner apps</h2>
<p>Scanner apps exist, and for a phone with no built-in reader they are a genuine solution. For everyone else, they are a worse version of something the phone already does. The built-in camera reads standard codes, shows the same preview, and opens the same destinations, without an account, without a subscription screen, and without a feed of ads between you and a menu. A scanner app adds a middleman to a transaction that does not need one, and that middleman is usually paid for with attention, data, or both. The case for an app is narrow but real: an older phone with no built-in reader needs one, or a browser scanner, and a person who scans codes all day for work may want a history or bulk reading. The case against an app, for everyday scanning, is just as concrete: many scanner apps show ads, and some ask for permissions far beyond the camera — contacts, location, or an account that ties your scanning history to an identity. The built-in camera, by contrast, reads the code and moves on; it does not keep a diary of your scans.</p>

<h2>Safety: the preview is the whole defence</h2>
<p>A QR code hides its destination by design. You cannot read a URL from looking at the pattern, which is exactly why a code is such an effective vehicle for a link you would never tap if you could see it. The defence is not to avoid codes — it is to read the preview, every time, and to treat the preview as a decision, not a formality. The United States Federal Trade Commission warned about this pattern in a consumer alert dated December 6, 2023: scammers cover genuine codes with their own stickers — on parking meters, for example — or send codes in unexpected messages, and a scanned code can lead to a spoofed site that looks real, where anything entered can be stolen, or to malware. The FTC's advice in that alert is the same habit this guide recommends: inspect the URL before opening it, look for misspellings or a switched letter in a familiar name, and do not scan a code in an unexpected message, especially one urging immediate action. Read the preview, check for tampering such as a sticker pasted over another code, and check the context: did you expect this code, in this place, for this purpose? Failing any one of those checks is enough to stop.</p>

<h2>Make a code and test it on your own phone</h2>
<p>The fastest way to learn all of this is to make a code and scan it yourself. FreeQrly's generator covers 17 types — links, Wi-Fi, contact cards, events, and more — and a static code made there is free with no sign-up, no watermark, and no expiry, so a test code costs nothing and keeps working. Print it, place it where you would use it, and scan it with the Camera app, then with the dedicated scanner shortcut, then from a saved photo. If it reads in all three, your size, contrast, and quiet zone are right. If the destination behind your code may change, a dynamic code is the right tool instead: it stays editable after printing and reports scan statistics, with a free account. Dynamic codes are free for 20 codes, currently with unlimited availability during the promotional period, and with unlimited scans. For a batch of codes, <a href="/batch-qr-code/">batch generation</a> makes one code per link and downloads them together. Start with one static test code, scan it on your own phone, and build from a result you have actually seen work.</p>""",
  faq=[
  ('How do I scan a QR code on my iPhone?', 'Open the Camera app, hold the phone so the whole code is in frame, and tap the link that appears. Alternatively, open Control Center and tap the Scan Code button for a dedicated scanner view; if the button is missing, add it from the Control Center gallery.'),
  ('How do I scan a QR code on a Pixel phone?', "Open the Camera app and point it at the code, making sure the whole square shows on screen. If nothing appears, check that Camera scan suggestions is turned on in the Camera app's Settings, then More settings. The Quick Settings Scan QR code tile is the fastest fallback."),
  ('How do I scan a QR code on a Samsung Galaxy phone?', 'Open the Camera app and point it at the code, then tap the pop-up. If nothing appears, open Camera settings and make sure the Scan QR codes toggle is on. You can also swipe down for Quick Settings and tap Scan QR code, or read a saved picture in the Gallery app with Bixby Vision.'),
  ('Do I need to download a QR scanner app?', 'No, not for standard codes on a modern phone. The built-in camera reads them with the same preview as any app. A separate scanner is a reasonable answer only for a phone with no built-in reader, or for work that genuinely needs a scan history or bulk reading.'),
  ("Why won't my phone scan the QR code?", 'Work the phone-side checklist in order: whole code in frame, normal photo view rather than portrait or video, scanning switched on, clean lens, good light without glare, intact corner squares and contrast, and finally a second-phone test. If another phone reads it, the problem is your phone; if none does, it is the code.'),
  ("Can I scan a QR code that is on my own phone's screen?", 'Not with the camera, since a camera cannot point at its own screen. Screenshot the code or save the image, then read it from the image — see the guide to scanning a QR code from a picture.'),
  ('Is it safe to scan a QR code in a public place?', 'Read the preview before you tap, and check that the domain matches the sign in front of you, that the code shows no sign of tampering such as a sticker pasted over another code, and that you expected this code in this place. Failing any one of those checks is enough to stop.'),
],
  sources=[
  ('http://www.iso.org/standard/83389.html', 'ISO/IEC 18004:2024', 'RETAINED from the original post. The QR Code symbology specification; the original description states it defines the four error-correction levels (L 7%, M 15%, Q 25%, H 30%). The body uses only those four percentages, plus the 4-module quiet zone from the same standard. Page accessed 2026-11-03; the ISO listing itself carries no public summary with the figures, which were corroborated against standard explainers during verification.'),
  ('https://support.apple.com/en-us/102680', 'Apple Support: Scan a QR code with your iPhone or iPad', 'ADDED. Published September 14, 2026 (shown on the page, verified by opening it 2026-11-03). Supports: open Camera or Code Scanner, hold the device so the code appears, tap the link; adding the Scan Code control by touching and holding the Control Center background and tapping Add a Control.'),
  ('https://support.google.com/pixelphone/answer/16561572?hl=en', 'Google Support: Scan QR codes with your Pixel phone', 'ADDED. Page accessed 2026-11-03; no publication date shown on the page. Supports: Camera scan suggestions toggle (Settings, then More settings), the Quick Settings Scan QR code tile, and the troubleshooting list (hold steady, good light without glare, clean lens, move closer while keeping the whole square in frame).'),
  ('https://www.samsung.com/uk/support/mobile-devices/how-to-scan-qr-code-on-your-galaxy-phone-or-tablet/', 'Samsung Support: How to scan QR codes on your Samsung phone', "ADDED. Updated October 6, 2026 (shown on the page, verified by opening it 2026-11-03). Supports: Camera app scanning, the Quick Settings Scan QR code tile, the Camera settings Scan QR codes toggle, Gallery with Bixby Vision, and the Quick Settings scanner's gallery image icon for saved pictures."),
  ('https://consumer.ftc.gov/consumer-alerts/2023/12/scammers-hide-harmful-links-qr-codes-steal-your-information', 'FTC: Scammers hide harmful links in QR codes to steal your information', 'ADDED. Consumer alert dated December 6, 2023 (FTC listing; page verified by opening it 2026-11-03). Supports: scammers covering genuine codes with their own stickers, including on parking meters, and sending codes in unexpected messages; a scanned code can lead to a spoofed site or malware; inspect the URL before opening it and do not scan a code in an unexpected message urging immediate action.'),
  ('https://support.google.com/camerafromgoogle/answer/12033278?hl=en', 'Google Support: Scan QR codes on Camera from Google', 'ADDED. Page accessed 2026-11-03 via search result; no publication date shown. Supports only the single mode note used in the body: a QR code cannot be scanned in portrait and video mode on Camera from Google.'),
],
  cta=dict(title="Try a scan right now",
           text="Point your phone at any QR code — or decode one from a photo, free, in your browser.",
           href="/scan/", btn="Open the scanner"),
 ),
 dict(
  slug="get-google-reviews-with-qr-code",
  title="How to Get More Google Reviews with a QR Code | FreeQrly",
  desc="More Google reviews with a QR code: find your review link, generate a free review QR code, and place it where customers actually scan — receipt, table, checkout.",
  h1="Get more Google reviews with <span class='hl hl-blush'>a QR code</span>",
  lede="The best time to ask for a review is the moment a happy customer is standing in front of you. A QR code makes that moment one scan long.",
  date="October 19, 2026", updated="November 3, 2026", dateModified="2026-11-03", sources=[
  ('https://support.google.com/business/answer/16816815?hl=en', 'Google Business Profile Help — Create a Google link or QR code to request reviews', 'Supports the steps (Business Profile, Read reviews, Get more reviews, Copy), the note that review QR codes can only be generated on a computer browser, sharing via email, WhatsApp, or Facebook, and the note that offering incentives for reviews is fake engagement and strictly prohibited. Page shows no publication date; accessed 2026-11-03.'),
  ('https://support.google.com/business/answer/7400114?hl=en&visit_id=639259422779627628-1285679715&rd=1', 'Google Business Profile Help — Prohibited & restricted content', 'Supports: reviews must reflect a genuine experience and be genuine and unbiased; reviews paid for directly or in kind are fake engagement; merchants may not offer incentives (payment, discounts, free goods/services) for posting, revising, or removing a review; merchants may not discourage or prohibit negative reviews or selectively solicit positive reviews; merchants should not require or pressure users to review on the premises or request specific content (including staff quotas); incentivized or biased reviews are removed from Maps; soliciting genuine content without incentives or influence is allowed. Page crawled 2026-10-16, no publication date shown; accessed 2026-11-03.'),
  ('https://support.google.com/business/answer/3474122?hl=en-GB', 'Google Business Profile Help — Tips to get more reviews', 'Supports the note that offering incentives (free or discounted goods or services) for posting, changing, or removing reviews is fake engagement and strictly prohibited, and the reply guidance: keep replies professional, polite, short, and specific, and move complex complaints to a private channel. Page shows no publication date; accessed 2026-11-03.'),
  ('https://Business.FTC.gov/system/files/ftc_gov/pdf/2025-Fake-Review-Warning-Template.pdf', 'FTC — Consumer Review Rule warning letter template', 'Supports: the Trade Regulation Rule on the Use of Consumer Reviews and Testimonials (16 CFR Part 465) became fully effective October 21, 2024; it prohibits providing compensation or other incentives expressly or implicitly conditioned on a review expressing a particular sentiment, and authorizes the FTC to seek civil penalties for knowing violations. Document dated December 22, 2025.'),
  ('https://support.apple.com/en-us/102680', 'Apple Support — Scan a QR code with your iPhone or iPad', 'Supports the test-scan method described in the body: open Camera or the Control Center Scan Code control, hold the phone so the code appears in frame, and tap the link that appears. Published September 14, 2026.'),
],
  datePublished="2026-10-19",
  mascot="success",
  body="""<p>Google reviews decide who gets picked — and the businesses with the most reviews did not get them by luck. They asked, at the right moment, with zero friction. A QR code pointing straight at your Google review form turns “please leave us a review” into a single scan. Get the link Google itself issues, turn it into a code, put it where a satisfied customer is already standing, and ask once, plainly. Everything else in this guide is detail around that sequence.</p>
<p>The reason a code works where a follow-up email often does not is timing. A request that arrives days later competes with everything else in an inbox. A code on the table, the receipt, or the card handed over at the end of a visit meets the customer while the experience is still fresh. The code does not persuade anyone. It removes the steps between “I would review this place” and the review form: no searching for the business name, no picking the right listing among lookalikes, no hunting for the review button.</p>
<h2>Where each placement earns its scan</h2>
<p>Placement is the whole game, and different placements catch customers at different moments. Use this table to pick placements for your business rather than printing the same sign everywhere.</p>
<table>
<tr><th>Placement</th><th>Customer moment</th><th>What to print beside the code</th><th>Static or dynamic</th></tr>
<tr><td><strong>Table tent (restaurants and cafés)</strong></td><td>During the meal, satisfaction still building</td><td>“Enjoyed your meal? Scan to review us on Google.”</td><td>Static, unless you run several sites</td></tr>
<tr><td><strong>Receipt</strong></td><td>At payment, the visit just concluded</td><td>“Tell us how we did — scan to review us on Google.”</td><td>Static for a single site; dynamic if you want to compare receipt scans with counter scans</td></tr>
<tr><td><strong>Checkout counter</strong></td><td>At purchase, satisfaction peaks</td><td>“Love it? Scan to review us on Google.”</td><td>Static</td></tr>
<tr><td><strong>Business card handed over at the end of a visit</strong></td><td>Services: plumber, tutor, clinic, salon</td><td>“Thanks for having us — scan to review us on Google.”</td><td>Static, or dynamic if the card design is reprinted rarely and the link might change</td></tr>
<tr><td><strong>Invoice sticker</strong></td><td>After the work, when the bill is in hand</td><td>“Happy with the job? Scan to review us on Google.”</td><td>Static</td></tr>
<tr><td><strong>Delivery and takeaway packaging</strong></td><td>At home, with the food in front of them</td><td>“Enjoying it? Scan to review us on Google.”</td><td>Static</td></tr>
<tr><td><strong>Email signature</strong></td><td>Every routine email, with no extra ask</td><td>A short link line: “Review us on Google”</td><td>A link, not a code — signatures travel by email, so a clickable link beats a printed code</td></tr>
</table>
<p>Two notes on that table. A business card code is easy to print too small: a code crammed into a corner gets ignored, while a 5 cm code on a table tent gets scanned. And an email signature is the one placement where the code itself is the wrong tool — the reader is already on a screen, so give them the review link as text they can tap. The link goes where people read, the code goes where people stand.</p>
<h2>Step 1 — get your Google review link</h2>
<p>You need the direct link to your review form, not just your business listing. Google issues this link from your Business Profile, and its current help page gives these steps:</p>
<ol>
<li>On a computer, go to your <a href="https://support.google.com/business/answer/16816815?hl=en">Business Profile</a> while signed in to the Google account that manages it.</li>
<li>Select <strong>Read reviews</strong>, then <strong>Get more reviews</strong>.</li>
<li>Select <strong>Copy</strong> to copy the review link. The link looks like <code>g.page/r/…/review</code> — a short link that opens your review form directly.</li>
</ol>
<p>Two details matter here. First, the same panel also holds a QR code you can save by right-clicking it and choosing “Save image as” — but Google notes that review QR codes can only be generated on a computer browser, not on a mobile device, so do this step at a desk. Second, Google's own code is plain: no branding, no frame, no instruction line. For a counter sign or table tent, generating a styled code from the same link — logo, frame, and a line telling people what happens when they scan — is usually worth the extra minute. The destination is identical either way.</p>
<p>Test the link before anything goes to print. Open it in a private browser window and confirm it lands on your business's review form, not on a general listing or a similarly named business. A printed code with the wrong destination teaches customers that your codes lead nowhere useful.</p>
<h2>Step 2 — turn it into a QR code</h2>
<p>Paste the link into a <a href="/google-review-qr-code/">Google review QR code generator</a> — it takes seconds, it is free, and a static code never expires. Print it at a decent size, keep dark ink on a light background, and leave a clear quiet margin around the code. The <a href="/blog/qr-code-print-size-guide/">print size guide</a> covers sizing in detail; the short version is that a code people have to lean in to read is a code people will not scan.</p>
<p>Now choose between static and dynamic, because the choice is harder to reverse once hundreds of cards are printed:</p>
<ul>
<li><strong>Static is the default for most shops.</strong> The review link lives inside the pattern itself, the code needs no account, and it keeps working as long as your Business Profile exists. One static code, printed well and placed well, is all most single-site businesses need.</li>
<li><strong>Dynamic earns its keep in two situations.</strong> First, when the destination might change: if Google ever changes your review link, or you move the request to a different page, a dynamic code lets you change the destination from your Dashboard without reprinting. Second, when you want to compare placements: give the counter, the receipt, and the delivery bag each their own dynamic code, and the scan statistics show which placement actually gets scanned. Dynamic codes are free to start with a sign-in, editable after printing, and come with scan statistics, with 20 codes on the free account and unlimited scans during the limited-time promotion. The trade-off is honest: a dynamic code points at a short link on a server, so it depends on that service staying up, while a static code depends on nothing but the printed pattern and the destination.</li>
</ul>
<p>If you run several locations, do not share one code across them. Each location has its own Business Profile and its own review link, so make one code per location, label the files by location name, and check each one before printing.</p>
<h2>Step 3 — put it where the moment happens</h2>
<p>The code has to be in front of a satisfied customer <em>before</em> they leave. Work through your own customer journey and mark every point where someone is happy, unhurried, and holding their phone — those are your placements, and everywhere else is decoration.</p>
<h3>Restaurants and cafés</h3>
<p>Table tents and the receipt are the two placements that matter. The table tent catches people mid-meal, when they are relaxed and the phone is already on the table. The receipt catches them at the end, when the whole visit is fresh. A code on the front door, by contrast, is scanned by people arriving — the one moment when they have nothing to review yet. Match the wording to the moment: “Enjoyed your meal? One scan.”</p>
<h3>Retail and salons</h3>
<p>The checkout counter is the natural spot — satisfaction peaks at purchase, and the customer is already standing there with their phone in hand while the card payment goes through. Put the code at eye level, not flat on the counter where bags cover it, and not behind the till where only staff can see it. A small standing sign next to the card reader outperforms a poster on the far wall.</p>
<h3>Services: plumbers, tutors, clinics, salons</h3>
<p>For work done at a customer's home or in an appointment, the handover moment is everything. A card handed over at the end of the visit — or a sticker on the invoice — travels home and sits on the kitchen counter as a reminder. The spoken ask matters as much as the card: “If you were happy with the work, this card takes you straight to our Google reviews.” Without that sentence, the card is just another piece of paper.</p>
<h3>Delivery and takeaway</h3>
<p>A sticker on the bag or box puts the code in front of the customer at the exact moment they open the food. The food is the reminder, and the code is already in their hands. Keep the wording to one line: a delivery bag has limited space and a short attention window.</p>
<h3>Email signatures and follow-up messages</h3>
<p>For businesses that already email customers — invoices, booking confirmations, thank-you notes — the signature is a quiet, permanent placement. Add the review link as a short text line rather than a code image, since the reader is already on a screen. The same applies to a follow-up message after the visit: one short message, one link, sent the same day while the visit is still fresh.</p>
<h2>What to write next to it</h2>
<p>A bare code gets fewer scans than a code with a reason. Keep it short and specific:</p>
<ul>
<li>“Love your visit? Scan to review us on Google.”</li>
<li>“Enjoyed your meal? One scan to review us.”</li>
<li>“Happy with the job? This code takes you to our Google reviews.”</li>
</ul>
<p>Asking for <em>Google</em> reviews by name matters — customers default to whichever platform is easiest. Wording that hints at a star rating (“Leave us five stars”) crosses from asking into steering, and Google's policy treats steering as a violation, as the compliance section below explains.</p>
<h2>The compliance rules, verified against Google's own pages</h2>
<p>This section only states policy points that appear on Google's official support pages, because review policy is exactly the kind of topic where secondhand summaries drift. Google's <a href="https://support.google.com/business/answer/7400114?hl=en&amp;visit_id=639259422779627628-1285679715&amp;rd=1">prohibited and restricted content</a> page and its <a href="https://support.google.com/business/answer/3474122?hl=en-GB">tips for getting more reviews</a> page agree on the following:</p>
<ul>
<li><strong>Reviews must reflect a genuine experience, and be genuine and unbiased.</strong> That is the foundation everything else hangs from. A review from someone who never visited, or a review written at the business's dictation, fails this test no matter how it was obtained.</li>
<li><strong>Never offer incentives for a review.</strong> Google does not allow merchants to offer payment, discounts, free goods, or free services in exchange for posting a review, revising a review, or removing a negative review. Incentivized or biased reviews are removed from Maps. This covers the obvious cases — a discount for a review, a free dessert for a review — and the less obvious ones, like an entry into a prize draw for reviewers or a benefit offered to take a negative review down.</li>
<li><strong>Do not discourage negative reviews, and do not ask only the customers you expect to be happy.</strong> Google's policy lists both as rating manipulation: discouraging or prohibiting negative reviews, and selectively soliciting positive reviews. The compliant version is simple and also better business: ask every customer, the same way, at the same point in the journey. A review profile built only from hand-picked happy customers is both a policy risk and a credibility problem — readers can tell.</li>
<li><strong>Do not require or pressure people to review while they are on the premises, and do not script the content.</strong> Google's policy says merchants should not require or pressure users to leave ratings or write reviews while on the premises, and should not request that specific content be included — including staff quotas or reviews mentioning a particular staff member. The practical line: one visible code plus one spoken, voluntary ask is compliant; standing over a customer until they post is not.</li>
<li><strong>Asking itself is allowed.</strong> Google expressly allows merchants to solicit or encourage content that does represent a genuine experience, provided no incentive is offered and no attempt is made to influence the rating or the contents. The QR code is simply the lowest-friction form of that allowed ask.</li>
</ul>
<p>Beyond Google's own rules, United States businesses should know that the Federal Trade Commission's Consumer Reviews rule, in effect since October 21, 2024, prohibits providing compensation or other incentives conditioned on a review expressing a particular sentiment, and authorizes civil penalties for knowing violations. Note the difference in scope: the FTC rule targets incentives tied to a sentiment, while Google's wording bars incentives for posting a review at all.</p>
<p>Compliance is not just about avoiding removal. A business that answers its reviews gets more of them, because reviewers can see they are read. Google's tips page advises keeping replies professional, polite, short, and specific rather than sending the same thank-you to everyone, and moving a complex complaint to a private channel rather than arguing in public. Reply to the negative reviews too, calmly and without sharing the reviewer's private information.</p>
<h2>The honest comparison: what a review code cannot do</h2>
<p>A review code is a friction remover, not a reputation machine, and it is worth stating its limits plainly before you print a hundred cards:</p>
<ul>
<li><strong>It cannot create satisfaction.</strong> A code in front of an unhappy customer produces, at best, nothing, and at worst an honest negative review. Fix the experience first.</li>
<li><strong>It cannot replace asking.</strong> The code is passive. In every placement above, it works best paired with one spoken sentence at the right moment, and then silence.</li>
<li><strong>It cannot target only happy customers.</strong> Any system that filters — a code shown only after a good outcome, a request sent only to customers who smiled — breaks Google's rule against selective solicitation. Ask everyone and reply to all of it.</li>
<li><strong>It cannot fix a broken link by itself.</strong> A static code holds the link it was printed with. If your review link changes, a static code keeps pointing at the old destination. That is the one case where a dynamic code pays for itself: change the destination once in the Dashboard and every printed copy follows.</li>
</ul>
<h2>A few honest tips</h2>
<ul>
<li><strong>Ask, don't beg.</strong> One visible code plus a spoken “we'd love a review” outperforms five signs.</li>
<li><strong>Start with one placement, not five.</strong> Put the code where your happiest moment already happens and run it for a few weeks before printing it everywhere.</li>
<li><strong>Reply to reviews.</strong> A business that answers reviews gets more of them; reviewers can see you read them. Keep replies short, specific, and human.</li>
<li><strong>Track what works.</strong> If you want to know which placement drives scans, use a dynamic code for one location and compare.</li>
</ul>
<p>Ready to make yours? Copy your review link from your Business Profile, paste it into the <a href="/google-review-qr-code/">Google review QR code generator</a>, and print it for the place your happiest customers already stand. Static codes are free, need no sign-up, and never expire. If the destination might change or you want to compare placements, make it dynamic instead — free with a sign-in, editable after printing, with scan statistics and unlimited scans.</p>""",
  faq=[
  ('How do I create a QR code for Google reviews?', 'Copy your Google review link from your Business Profile (Read reviews, then Get more reviews, then Copy), paste it into a free QR code generator, and print the code. Static codes are free and never expire. Note that Google generates its own review QR code only on a computer browser, not on a mobile device.'),
  ('Where should I put my Google review QR code?', 'Wherever a satisfied customer stands before leaving: restaurant tables and receipts, retail checkout counters, service invoices, or delivery packaging. For email, use the review link as a clickable text line in your signature instead of a code image, since the reader is already on a screen.'),
  ('Do Google review QR codes expire?', 'A static QR code never expires — it holds your review link directly. As long as your Google Business Profile exists, the code keeps working. A dynamic code keeps working too, as long as the service behind its short link stays up and you do not delete the code.'),
  ('Should I offer a discount for a Google review?', 'No. Google prohibits offering payment, discounts, free goods, or free services in exchange for posting, revising, or removing a review, and incentivized or biased reviews are removed from Maps. In the United States, the FTC Consumer Reviews rule also prohibits incentives conditioned on a review expressing a particular sentiment. Ask at the right moment instead — that is what the QR code is for.'),
  ('Should I use a static or a dynamic code for Google reviews?', 'Static for most single-site businesses: free, no sign-up, never expires. Dynamic when the destination might change or when you want to compare placements — give the counter, the receipt, and the delivery bag each their own dynamic code and compare their scan statistics. Dynamic codes are free with a sign-in, editable after printing, and come with scan statistics.'),
  ('Can I ask customers for a review while they are still in my shop?', "Yes, with one spoken, voluntary ask — but do not require or pressure anyone to review while on the premises, and do not hand them wording to copy. Google's policy bars requiring or pressuring users to leave ratings or reviews on the premises and bars requesting specific content, including staff review quotas."),
  ('What if my Google review link changes after I printed cards?', 'A static code keeps pointing at the old link, so you would need to reprint. A dynamic code can be repointed in the Dashboard without reprinting: change the destination once and every printed copy follows. If you print static codes, keep a note of which link each batch carries and re-test the link after any change to your Business Profile.'),
],
  cta=dict(title="Make your review QR code",
           text="Paste your Google review link, get a printable code in seconds. Free, no sign-up for static codes.",
           href="/google-review-qr-code/", btn="Create review code"),
 ),
]

POSTS += [
 dict(
  slug="share-wifi-with-qr-code",
  title="How to Share WiFi with a QR Code | FreeQrly",
  desc="Share your WiFi password with a QR code: guests scan and join, no spelling, no typing. Free and private — for a static code, the password never leaves your browser.",
  h1="Share your WiFi with <span class='hl hl-mint'>a QR code</span>",
  lede="Guests ask for the password. You point at the fridge. One scan and they're online — no spelling, no typos, no reading it off the router sticker.",
  date="October 28, 2026",
  datePublished="2026-10-28",
  mascot="wifi",
  body="""
<p>Every host knows the ritual: a guest arrives, asks for the WiFi password, and you recite a string of capitals, numbers, and symbols while they mistype it twice. A WiFi QR code ends it. You print one code, stick it where guests look, and their phone joins the network the moment they scan — no typing at all.</p>

<h2>What a WiFi QR code holds</h2>
<p>Three things: the network name (SSID), the password, and the security type — usually WPA or WPA2 on a home router, WEP on very old hardware, or nothing at all for an open network. A phone that scans the code reads all three and joins directly, instead of opening settings and typing.</p>

<h2>Make one in three steps</h2>
<ol>
<li><b>Find your network details.</b> The name and password are usually on a sticker on the router. If you changed them, use the ones you set — the code has to match the router exactly, including capitals.</li>
<li><b>Generate the code.</b> In the <a href="/wifi-qr-code/">WiFi QR code generator</a>, pick the WiFi type, enter the network name, password, and security type. The code appears instantly.</li>
<li><b>Print it and put it where guests look.</b> Fridge door at home, counter card in a café, the welcome book in an Airbnb, the reception desk in an office. At least 2 × 2 cm on print so phones read it at arm's length.</li>
</ol>

<h2>Which phones join from a scan?</h2>
<p>iPhones on iOS 11 and later join straight from the Camera app — point, tap the notification, done. Most Android phones on Android 10 and later do the same from the camera or from WiFi settings. No extra app needed on either side, and guests never see the password itself.</p>

<h2>The honest security note</h2>
<p>A static WiFi code is convenient because the password lives inside the pattern — which also means anyone who photographs the code can join your network. For a home, a café, or a rental, that is exactly the trade you want: guests are supposed to be online. Two rules keep it sane:</p>
<ul>
<li><strong>Generate it privately.</strong> A static code is drawn entirely in your browser — your password is never uploaded or stored anywhere. For extra peace of mind, load the page, disconnect from the internet, then type.</li>
<li><strong>If the code leaks somewhere it shouldn't, change the password and reprint.</strong> A static code can't be edited after printing, but making a new one is free and takes a minute.</li>
</ul>

<h2>Hidden networks and tricky routers</h2>
<p>Hidden networks work the same way — enter the exact network name and the phone connects without ever seeing it in a list. For WPA3 routers, pick the WPA2/WPA option if WPA3 isn't listed; most WPA3 routers accept WPA2 clients. And if a guest's phone refuses to join, check the password's capitals first — that is the cause almost every time.</p>

<p>Want the code itself? <a href="/wifi-qr-code/">Make your WiFi QR code</a> — free, no sign-up for static codes, and it never expires.</p>
""",
  howto=[
    ("Find your network details",
     "Network name and password from the router sticker, or the ones you set yourself. Capitals must match exactly."),
    ("Generate the code",
     "In the WiFi QR code generator, pick the WiFi type and enter the name, password, and security type."),
    ("Print it at least 2 × 2 cm",
     "PNG at 1024 px or higher. Stick it where guests look: fridge, counter, welcome book."),
    ("Test-scan before guests arrive",
     "Point your own phone at the print. If it joins on the first try, you're done."),
  ],
  faq=[
    ("Is my WiFi password safe in a QR code?",
     "For a static code, yes — it is drawn entirely in your browser and never uploaded or stored. Anyone who photographs the printed code can join, so treat it like a guest key: fine for homes, cafés, and rentals, and reprint if it leaks."),
    ("Which phones can scan a WiFi QR code?",
     "iPhones on iOS 11+ join straight from the Camera app; most Android phones on Android 10+ do the same from the camera or WiFi settings. No extra app needed."),
    ("Does it work with WPA3 or hidden networks?",
     "Choose the security type that matches your router (WPA, WPA2, WEP, or open). Enter a hidden network's name exactly and it connects the same way."),
    ("What if I change my WiFi password later?",
     "A static code can't be edited, so print a fresh one — it's free and takes a minute. That's also why the code is best for networks whose password rarely changes."),
  ],
  cta=dict(title="Make your WiFi QR code",
           text="Guests scan and they're online. Free, no sign-up for static codes.",
           href="/wifi-qr-code/", btn="Open the studio"),
 ),
 dict(
  slug="bulk-qr-codes",
  title="Bulk QR Codes: Generate Dozens at Once, Free | FreeQrly",
  desc="Generate QR codes in bulk: paste up to 50 links, get 50 print-ready codes, download them as one ZIP. Free, no sign-up for static codes, no watermark.",
  h1="Dozens of codes, <span class='hl hl-honey'>one download</span>",
  lede="Fifty product pages, fifty codes, one afternoon you don't have to spend making them one by one. Paste the links, download a ZIP, done.",
  date="October 28, 2026",
  datePublished="2026-10-28",
  mascot="batch",
  body="""
<p>Making one QR code takes seconds. Making fifty, one at a time, takes an afternoon — and the fiftieth always has a typo. Bulk generation exists for exactly this job: you paste a list of links, every link becomes its own code, and you download the whole set in one ZIP.</p>

<h2>How it works</h2>
<ol>
<li><b>Paste your links, one per line.</b> Up to 50 at a time in the <a href="/batch-qr-code/">batch QR code generator</a>.</li>
<li><b>Hit Generate all.</b> Every link becomes its own QR code, previewed in a grid.</li>
<li><b>Download the ZIP.</b> One click packs them all as print-ready PNGs at 1024 px, named qr-1.png, qr-2.png, and so on. Need more than 50? Run another batch — there's no daily cap and no account to hit.</li>
</ol>

<h2>Where bulk codes earn their keep</h2>
<ul>
<li><strong>Product packaging and labels.</strong> One code per product page, manual, or reorder link — printed straight onto the pack.</li>
<li><strong>Events.</strong> One code per ticket or per check-in point, generated in a single pass instead of a long evening of clicking.</li>
<li><strong>Real estate and retail.</strong> One code per listing or per shelf item, each opening its own page.</li>
<li><strong>Menus and locations.</strong> One code per branch or per table, all from the same list.</li>
</ul>

<h2>Three habits that save reprints</h2>
<p><strong>Check the list before you generate.</strong> A wrong link becomes a wrong code, fifty times over if it's repeated. Skim the list once — especially the first and last lines, where paste errors hide.</p>
<p><strong>Test-scan the first and last codes.</strong> If those two read on the first try, the middle ones will too — they're rendered the same way. Test on a print, not just on screen, if they're going to paper.</p>
<p><strong>Keep the print size honest.</strong> A code on a label still needs at least 2 × 2 cm and dark ink on a light background, with its quiet margin clear. Batch output is print-ready, but a tiny label undoes that.</p>

<h2>What bulk codes are — and aren't</h2>
<p>Batch codes are static: the link lives inside each pattern, so they never expire and need no sign-up. That also means a batch code can't be edited after printing — if a link changes, regenerate that one code (or the batch) and reprint. Want a logo on every code? Upload it once and it applies across the batch, with error correction raised automatically so every code stays scannable.</p>

<p>Ready? <a href="/batch-qr-code/">Generate your batch</a> — free, no watermark, no account for static codes.</p>
""",
  howto=[
    ("Paste your links, one per line",
     "Up to 50 at a time in the batch QR code generator. Skim the list once for paste errors."),
    ("Hit Generate all",
     "Every link becomes its own QR code, previewed in a grid."),
    ("Download the ZIP",
     "One click packs print-ready 1024 px PNGs, named qr-1.png, qr-2.png, and so on."),
    ("Test-scan first and last",
     "If those two read on the first try, the rest will too. Test on print if they're going to paper."),
  ],
  faq=[
    ("How many QR codes can I make at once?",
     "Up to 50 per batch. Need more? Run another batch — there's no daily cap or account to hit."),
    ("Is batch generation really free?",
     "Yes. Many generators charge a subscription for bulk export; here it's the same free tool, no watermark, no sign-up for static codes."),
    ("What format do the downloads come in?",
     "A single ZIP containing high-resolution PNGs (1024 px), each named qr-1.png, qr-2.png, and so on — ready for print."),
    ("Can I add my logo to batch codes?",
     "Upload your logo once and it applies across the batch, with error correction raised automatically so every code stays scannable."),
    ("Can I edit a batch code after printing?",
     "Batch codes are static, so no — if a link changes, regenerate that code and reprint. For editable codes, use a dynamic code instead."),
  ],
  cta=dict(title="Generate your batch",
           text="Paste up to 50 links, download one ZIP of print-ready codes. Free.",
           href="/batch-qr-code/", btn="Open batch mode"),
 ),
 dict(
  slug="add-logo-to-qr-code",
  title="How to Add a Logo to a QR Code (and Keep It Scannable) | FreeQrly",
  desc="Put your logo in the center of a QR code: upload a square PNG, keep it under ~30% of the code, let error correction do its job. Free, no watermark, still scans.",
  h1="Your logo, <span class='hl hl-blush'>in the middle</span> — still scannable",
  lede="A logo makes a code yours. It also covers up part of the pattern. Here's how to have both: logo dead center, code still scanning on the first try.",
  date="October 28, 2026", updated="November 3, 2026", dateModified="2026-11-03",
  datePublished="2026-10-28",
  mascot="logo-customize",
  body="""<p>A logo in the middle of a QR code works when three things are true: the logo stays small, the code's error correction is set high, and nothing important is covered. In practice that means a square logo with a transparent background, centered, kept under about 30% of the code area as a ceiling — and smaller if you want a safety margin — printed dark on light, with a clear margin around the whole code. Do that, test the printed piece on two phones, and the code reads on the first try while still looking unmistakably like your brand.</p>

<p>That short version hides one honest tension, and this guide does not dodge it: 30% is a ceiling, not a target. The highest error-correction level can rebuild about 30% of the data, so a logo approaching that limit leaves almost nothing in reserve for a scuffed print, a dim room, or an older phone. Many design guides therefore advise keeping a centered logo around 20–25% of the code area, so wear and tear still has room to be absorbed. If your logo must be large, the rest of this guide shows what to trade away — shorter content, a bigger print, or a simpler mark — instead of hoping the ceiling will save you.</p>

<h2>Why a logo can work at all: error correction</h2>

<p>A QR code is not just a picture of your link. It is a grid of dark and light squares, called modules, plus redundant data woven through the grid so a reader can rebuild missing pieces. That redundancy is set by the error-correction level, defined in the QR code standard, ISO/IEC 18004:</p>

<table>
<tr><th>Level</th><th>Recovers about</th><th>Use it for</th></tr>
<tr><td>L (Low)</td><td>7%</td><td>Clean, screen-only codes with no logo</td></tr>
<tr><td>M (Medium)</td><td>15%</td><td>Plain printed codes; a good default</td></tr>
<tr><td>Q (Quartile)</td><td>25%</td><td>Print exposed to wear, dirt, or scuffing</td></tr>
<tr><td>H (High)</td><td>30%</td><td>Any code with a logo, or a rough surface</td></tr>
</table>

<p>When you add a logo, the covered middle counts as damage, and the reader reconstructs it from the redundant data spread across the rest of the code. That is why the error-correction level matters more than the logo file itself: on level L or M, a logo eats most of your safety margin before the code ever reaches a printer, while on level H the same logo sits inside a much larger budget. FreeQrly raises error correction automatically when a logo is added, so you do not set the level by hand — but you still have to respect what it buys you. A higher level also adds modules, making the same content denser: a short address that fits in a 29 × 29 grid at level M needs 37 × 37 at level H, so each module gets smaller at the same print size. Keep the destination short, and print logo codes a little larger than plain ones.</p>

<h2>Logo size: the ceiling, the safer zone, and the area-versus-width trap</h2>
<style>
.prose .qr-fig{background:#fff;border:1px solid #E8E0CE;border-radius:20px;padding:40px 44px;margin:36px 0}
.prose .qr-fig-eyebrow{font-size:12px;letter-spacing:2.5px;font-weight:bold;color:#8a6a1d;margin:0 0 12px}
.prose .qr-fig-title{font-size:28px;line-height:1.25;font-weight:bold;color:#1E2A32;margin:0 0 6px;letter-spacing:-.2px}
.prose .qr-fig-sub{font-size:15px;color:#666;line-height:1.7;margin:0 0 8px}
.prose .qr-fig-rule{width:48px;height:3px;background:#D9A441;margin:16px 0 28px}
.prose .qr-fig-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.prose .qr-fig-scroll svg{display:block;width:100%;min-width:620px;height:auto}
.prose .qr-fig-foot{font-size:13px;color:#777;line-height:1.7;margin:26px 0 0}
@media (max-width:640px){.prose .qr-fig{padding:24px 20px}.prose .qr-fig-title{font-size:22px}}
</style>
<figure class="qr-fig">

    <p class="qr-fig-eyebrow">DIAGRAM</p>
    <div class="qr-fig-title">How big can the logo be?</div>
    <p class="qr-fig-sub">Area, not width — and 30% is a ceiling, not a target.</p>
    <div class="qr-fig-rule"></div>
    <div class="qr-fig-scroll"><svg viewBox="0 0 900 480" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">
      <!-- QR square with logo zones -->
      <rect x="20" y="60" width="280" height="280" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
      <g transform="translate(55,95) scale(2.8)" fill="#1E2A32">
<rect x="0" y="0" width="5" height="5"/>
<rect x="5" y="0" width="5" height="5"/>
<rect x="10" y="0" width="5" height="5"/>
<rect x="15" y="0" width="5" height="5"/>
<rect x="20" y="0" width="5" height="5"/>
<rect x="25" y="0" width="5" height="5"/>
<rect x="30" y="0" width="5" height="5"/>
<rect x="40" y="0" width="5" height="5"/>
<rect x="45" y="0" width="5" height="5"/>
<rect x="50" y="0" width="5" height="5"/>
<rect x="55" y="0" width="5" height="5"/>
<rect x="60" y="0" width="5" height="5"/>
<rect x="65" y="0" width="5" height="5"/>
<rect x="70" y="0" width="5" height="5"/>
<rect x="0" y="5" width="5" height="5"/>
<rect x="30" y="5" width="5" height="5"/>
<rect x="40" y="5" width="5" height="5"/>
<rect x="70" y="5" width="5" height="5"/>
<rect x="0" y="10" width="5" height="5"/>
<rect x="10" y="10" width="5" height="5"/>
<rect x="15" y="10" width="5" height="5"/>
<rect x="20" y="10" width="5" height="5"/>
<rect x="30" y="10" width="5" height="5"/>
<rect x="40" y="10" width="5" height="5"/>
<rect x="50" y="10" width="5" height="5"/>
<rect x="55" y="10" width="5" height="5"/>
<rect x="60" y="10" width="5" height="5"/>
<rect x="70" y="10" width="5" height="5"/>
<rect x="0" y="15" width="5" height="5"/>
<rect x="10" y="15" width="5" height="5"/>
<rect x="15" y="15" width="5" height="5"/>
<rect x="20" y="15" width="5" height="5"/>
<rect x="30" y="15" width="5" height="5"/>
<rect x="40" y="15" width="5" height="5"/>
<rect x="50" y="15" width="5" height="5"/>
<rect x="55" y="15" width="5" height="5"/>
<rect x="60" y="15" width="5" height="5"/>
<rect x="70" y="15" width="5" height="5"/>
<rect x="0" y="20" width="5" height="5"/>
<rect x="10" y="20" width="5" height="5"/>
<rect x="15" y="20" width="5" height="5"/>
<rect x="20" y="20" width="5" height="5"/>
<rect x="30" y="20" width="5" height="5"/>
<rect x="40" y="20" width="5" height="5"/>
<rect x="50" y="20" width="5" height="5"/>
<rect x="55" y="20" width="5" height="5"/>
<rect x="60" y="20" width="5" height="5"/>
<rect x="70" y="20" width="5" height="5"/>
<rect x="0" y="25" width="5" height="5"/>
<rect x="30" y="25" width="5" height="5"/>
<rect x="40" y="25" width="5" height="5"/>
<rect x="70" y="25" width="5" height="5"/>
<rect x="0" y="30" width="5" height="5"/>
<rect x="5" y="30" width="5" height="5"/>
<rect x="10" y="30" width="5" height="5"/>
<rect x="15" y="30" width="5" height="5"/>
<rect x="20" y="30" width="5" height="5"/>
<rect x="25" y="30" width="5" height="5"/>
<rect x="30" y="30" width="5" height="5"/>
<rect x="40" y="30" width="5" height="5"/>
<rect x="45" y="30" width="5" height="5"/>
<rect x="50" y="30" width="5" height="5"/>
<rect x="55" y="30" width="5" height="5"/>
<rect x="60" y="30" width="5" height="5"/>
<rect x="65" y="30" width="5" height="5"/>
<rect x="70" y="30" width="5" height="5"/>
<rect x="0" y="40" width="5" height="5"/>
<rect x="5" y="40" width="5" height="5"/>
<rect x="10" y="40" width="5" height="5"/>
<rect x="15" y="40" width="5" height="5"/>
<rect x="20" y="40" width="5" height="5"/>
<rect x="25" y="40" width="5" height="5"/>
<rect x="30" y="40" width="5" height="5"/>
<rect x="40" y="40" width="5" height="5"/>
<rect x="45" y="40" width="5" height="5"/>
<rect x="55" y="40" width="5" height="5"/>
<rect x="65" y="40" width="5" height="5"/>
<rect x="70" y="40" width="5" height="5"/>
<rect x="0" y="45" width="5" height="5"/>
<rect x="30" y="45" width="5" height="5"/>
<rect x="45" y="45" width="5" height="5"/>
<rect x="50" y="45" width="5" height="5"/>
<rect x="55" y="45" width="5" height="5"/>
<rect x="60" y="45" width="5" height="5"/>
<rect x="65" y="45" width="5" height="5"/>
<rect x="0" y="50" width="5" height="5"/>
<rect x="10" y="50" width="5" height="5"/>
<rect x="15" y="50" width="5" height="5"/>
<rect x="20" y="50" width="5" height="5"/>
<rect x="30" y="50" width="5" height="5"/>
<rect x="40" y="50" width="5" height="5"/>
<rect x="45" y="50" width="5" height="5"/>
<rect x="65" y="50" width="5" height="5"/>
<rect x="0" y="55" width="5" height="5"/>
<rect x="10" y="55" width="5" height="5"/>
<rect x="15" y="55" width="5" height="5"/>
<rect x="20" y="55" width="5" height="5"/>
<rect x="30" y="55" width="5" height="5"/>
<rect x="40" y="55" width="5" height="5"/>
<rect x="50" y="55" width="5" height="5"/>
<rect x="55" y="55" width="5" height="5"/>
<rect x="60" y="55" width="5" height="5"/>
<rect x="65" y="55" width="5" height="5"/>
<rect x="0" y="60" width="5" height="5"/>
<rect x="10" y="60" width="5" height="5"/>
<rect x="15" y="60" width="5" height="5"/>
<rect x="20" y="60" width="5" height="5"/>
<rect x="30" y="60" width="5" height="5"/>
<rect x="40" y="60" width="5" height="5"/>
<rect x="55" y="60" width="5" height="5"/>
<rect x="65" y="60" width="5" height="5"/>
<rect x="70" y="60" width="5" height="5"/>
<rect x="0" y="65" width="5" height="5"/>
<rect x="30" y="65" width="5" height="5"/>
<rect x="40" y="65" width="5" height="5"/>
<rect x="50" y="65" width="5" height="5"/>
<rect x="55" y="65" width="5" height="5"/>
<rect x="65" y="65" width="5" height="5"/>
<rect x="70" y="65" width="5" height="5"/>
<rect x="0" y="70" width="5" height="5"/>
<rect x="5" y="70" width="5" height="5"/>
<rect x="10" y="70" width="5" height="5"/>
<rect x="15" y="70" width="5" height="5"/>
<rect x="20" y="70" width="5" height="5"/>
<rect x="25" y="70" width="5" height="5"/>
<rect x="30" y="70" width="5" height="5"/>
<rect x="50" y="70" width="5" height="5"/>
      </g>
      <rect x="83.5" y="123.5" width="153" height="153" rx="4" fill="none" stroke="#2F4A62" stroke-width="2" stroke-dasharray="6 4"/>
      <rect x="97.5" y="137.5" width="125" height="125" rx="4" fill="none" stroke="#D9A441" stroke-width="2" stroke-dasharray="6 4"/>
      <!-- legend under QR -->
      <line x1="20" y1="372" x2="60" y2="372" stroke="#D9A441" stroke-width="2" stroke-dasharray="6 4"/>
      <text x="70" y="377" font-size="13" fill="#1E2A32">Up to 20% of area — comfortable, room for wear</text>
      <line x1="20" y1="402" x2="60" y2="402" stroke="#2F4A62" stroke-width="2" stroke-dasharray="6 4"/>
      <text x="70" y="407" font-size="13" fill="#1E2A32">30% of area — the ceiling, no reserve left</text>
      <!-- width trap panel -->
      <rect x="560" y="60" width="320" height="280" rx="12" fill="#FBF6EC" stroke="#E5DCC8" stroke-width="1.5"/>
      <text x="580" y="92" font-size="12" font-weight="bold" letter-spacing="1.5" fill="#2F4A62">THE WIDTH TRAP</text>
      <text x="580" y="128" font-size="14" fill="#1E2A32">Logo spans 30% of width</text>
      <rect x="580" y="140" width="200" height="20" rx="4" fill="#E5DCC8"/>
      <rect x="580" y="140" width="60" height="20" rx="4" fill="#2F4A62"/>
      <text x="580" y="183" font-size="14" font-weight="bold" fill="#1E2A32">= only 9% of area</text>
      <text x="580" y="222" font-size="14" fill="#1E2A32">Logo covers 30% of area</text>
      <rect x="580" y="234" width="200" height="20" rx="4" fill="#E5DCC8"/>
      <rect x="580" y="234" width="110" height="20" rx="4" fill="#D9A441"/>
      <text x="580" y="277" font-size="14" font-weight="bold" fill="#1E2A32">= 55% of width</text>
      <text x="580" y="312" font-size="13" fill="#777">This guide always means area.</text>
    </svg></div>
    <p class="qr-fig-foot">Why 30%? Level H error correction rebuilds about 30% of codewords (ISO/IEC 18004) — so a logo at the ceiling leaves nothing for scuffs, dim light, or older phones.</p>
</figure>

<p>Logo-size advice is easy to misread, because guides quote it two different ways. A logo spanning 30% of the code's <em>width</em> covers only about 9% of its <em>area</em>, while a logo covering 30% of the <em>area</em> spans about 55% of the width. When this guide says "under about 30% of the code area," it means area — the share of the whole square the logo hides — and that is the ceiling the FreeQrly generator uses. Treat anything near that ceiling as a code with no reserve left.</p>

<table>
<tr><th>Logo share of code area</th><th>What it means in practice</th></tr>
<tr><td>Up to about 20%</td><td>Comfortable. Room left for print variation, glare, and wear.</td></tr>
<tr><td>About 20–25%</td><td>The range most design guides recommend as a practical maximum for branded codes.</td></tr>
<tr><td>Approaching 30%</td><td>The ceiling. It can scan in clean conditions, but a scuff or dim light can finish it.</td></tr>
<tr><td>Over 30%</td><td>Past what error correction can rebuild. Shrink the logo or shorten the content.</td></tr>
</table>

<p>Two other placement rules are absolute, not matters of taste. First, the logo goes dead center. The center holds no positioning data, making it the safest place to cover, and centering keeps the mark away from the three large finder patterns in the corners — the squares a camera looks for first to find, orient, and straighten the code. Covering even one finder pattern can stop a scan entirely, no matter the error-correction level. Second, the logo must never touch the quiet zone, the blank margin around the code, which the standard sets at a minimum of four modules wide on every side. A logo edge bleeding into that margin can keep the camera from finding the code's edges at all.</p>

<p>If the logo must be big — a wide wordmark, a detailed crest — you have three honest levers. Shorten the destination, because less data means a roomier pattern with larger modules. Print the code bigger, because larger modules forgive more damage; the <a href="/blog/qr-code-print-size-guide/">print size guide</a> works through the sizes for cards, flyers, and posters. Or simplify the mark: use the compact symbol rather than the full lockup, and save the full version for the packaging around the code.</p>

<h2>Preparing the logo file</h2>

<p>The file you upload decides how clean the result looks at small sizes. A square PNG with a transparent background sits cleanest in the middle: no white box fighting the pattern, no wasted corners. A rectangular logo stretched into a square distorts the mark; crop a balanced, square version of your symbol instead of forcing the whole horizontal lockup into the center.</p>

<ul>
<li><strong>Simplify before you upload.</strong> Fine lettering and tiny details vanish when a mark is reduced to the center of a code. If your logo has a tagline, drop it from the code version.</li>
<li><strong>Give the logo a white pad.</strong> A small light backing around the mark separates it from the surrounding modules so the camera does not read logo edges as code data.</li>
<li><strong>Use the dark version of your mark.</strong> A pale logo on a light code confuses cameras. If your brand mark is light, place it on a contrasting white panel.</li>
</ul>

<h2>Color and contrast: the rules that matter more than the logo</h2>

<p>A logo code fails on color far more often than on logo size. The rule never changes: dark modules on a light background, with strong contrast. Brand colors are welcome, but only if the dark side stays clearly dark and the light side stays clearly light. Practitioner guides commonly use a contrast ratio of 4.5:1 or higher as a starting point, and the plainer the pairing, the wider the range of phones and lighting it survives.</p>

<ul>
<li><strong>Gradients are a risk.</strong> The light end of a gradient often loses contrast, and phones expose colors differently. Check that its lightest part still reads as clearly light, and test the printed piece, not just the screen preview.</li>
<li><strong>Inverted codes are a gamble.</strong> Light modules on a dark background are permitted by the standard and most current phone cameras read them, but some older scanner apps do not. Unless you can test on the devices your audience actually uses, keep the modules dark.</li>
<li><strong>Never recolor the finder patterns into invisibility.</strong> You can style the three corner squares — rounded corners and dotted eyes usually scan fine — but filling in the light ring between the outer and inner square, or coloring the eyes lighter than the rest of the code, breaks what the camera searches for first.</li>
<li><strong>Busy backgrounds are a second fight.</strong> A logo code on a photo forces the camera to separate background, logo, and pattern at once. Give the code a clean, light patch to sit on, with its quiet margin clear.</li>
</ul>

<h2>Shape, frames, and borders</h2>

<p>Rounded modules and dot-style patterns are fine, because the grid itself stays regular. What breaks scanning is distortion of the grid: stretching a code so the squares stop being square, warping it to follow a design, or wrapping it around a tight curve such as a small bottle. Scale evenly, keep the code square, and if a curved surface is unavoidable, print larger and test on the actual object.</p>

<p>Frames and borders belong outside the quiet zone, never inside it. A rounded frame, a brand-colored border, or a "Scan me" caption can all work, provided they sit beyond the four-module margin and do not touch the pattern. The same applies to folds and seams on packaging: if a fold runs through the code or its margin, move the code to a flat panel.</p>

<h2>Step by step</h2>

<ol>
<li><strong>Make the code.</strong> Any type works with a logo: a link, a vCard, a WiFi network, and every other type FreeQrly offers. Shorter destinations make roomier patterns.</li>
<li><strong>Upload a square PNG.</strong> Transparency works best. Keep the logo under about 30% of the code area as a ceiling, and nearer 20–25% for a safety margin.</li>
<li><strong>Let error correction adjust.</strong> It rises automatically when a logo is added, so the covered middle does not stop the scan. Check that the finder patterns and quiet zone are untouched before you export.</li>
<li><strong>Test-scan before printing.</strong> Two phones, one iPhone and one Android, on the print itself — not just the screen. If both read on the first try, ship it. If either hesitates, shrink the logo a notch, raise the contrast, or print larger, and test again.</li>
</ol>

<p>For print, download PNG up to 2048 px, or SVG for a banner or trade-show wall. The <a href="/blog/qr-code-print-size-guide/">print size guide</a> covers the full sizing table, including why logo codes need a 3 × 3 cm minimum in print rather than the 2 × 2 cm plain codes can use.</p>

<h2>How to test a logo code properly</h2>

<p>Testing on your own new phone, in good light, on a screen, proves almost nothing. A printed logo code meets worse conditions: ink spread, laminate glare, dim rooms, and older cameras. A useful test method is deliberately unkind:</p>

<ul>
<li><strong>Test the printed piece, at final size, on the final material.</strong> A code that scans on screen can fail on gloss laminate or textured card, where glare and ink spread change the contrast.</li>
<li><strong>Test two phones at minimum — one iPhone, one Android — and an older phone if you can borrow one.</strong> New flagships forgive a lot; the phone your customer owns may not.</li>
<li><strong>Test from the real distance and angle, in the real lighting.</strong> A table card is scanned from a seat, under restaurant lighting; a poster from meters away, possibly through glass.</li>
<li><strong>Test the destination, not just the decode.</strong> The code should open the right page and load quickly on mobile data.</li>
<li><strong>Treat hesitation as failure.</strong> If a scan takes several seconds or needs multiple attempts, the code is marginal. Shrink the logo, raise the contrast, or print larger — then test again.</li>
</ul>

<p>If a code still refuses to scan, the cause is usually one of the four original mistakes: a logo past the ceiling, low contrast, a crowded background, or a stretched grid. The <a href="/blog/why-is-my-qr-code-not-working/">troubleshooting guide</a> walks through them, and the <a href="/blog/why-is-my-qr-code-blurry/">blurry-code guide</a> covers resolution.</p>

<h2>Where logo codes earn their keep</h2>

<p>A logo code is worth the extra care wherever the code itself is part of the brand surface, not just a utility. On packaging, putting the mark inside the code makes the whole pack read as one design. On a business card, a logo code turns a forgettable square into a recognizable one, and the card is scanned at close range, where a logo code is most forgiving. At events, a logo code on a badge or poster is recognizable from across a room, which matters when ten exhibitors all have plain black squares. On menus, the logo reassures guests the code belongs to the restaurant.</p>

<p>Batch use is where consistency pays off. A product line with twenty variants should carry the same mark, the same colors, and the same quiet zone on every code — applied once across the batch rather than rebuilt per item. If the destination behind those codes ever needs to change, a dynamic code keeps the printed piece valid: its destination is editable after printing, and it carries scan statistics. Static codes, by contrast, need no sign-up, carry no watermark, and never expire — the right choice when the destination is fixed, such as a homepage or a product manual.</p>

<h2>The honest comparison: logo code versus plain code</h2>

<p>A plain code is more forgiving than a logo code in every dimension: it tolerates smaller print, lower contrast, denser data, and rougher surfaces, because no part of its pattern is deliberately hidden. A logo code trades some of that forgiveness for recognition. That trade is worth making when the code is a brand surface and the print is controlled — packaging, cards, posters, menus. It is a bad trade in four situations:</p>

<ul>
<li><strong>Tiny print.</strong> On a 2 cm code, a logo leaves very little pattern, and each module is already small. Either print larger or drop the logo.</li>
<li><strong>Dense data.</strong> A long URL or a full vCard already makes a dense grid. Adding a logo on top is two squeezes at once — shorten the content first.</li>
<li><strong>Harsh environments.</strong> Outdoor signage and workshop labels need their full error-correction budget for survival, not for decoration.</li>
<li><strong>Uncontrolled reproduction.</strong> If a code will be photocopied, faxed, shrunk by a partner, or reprinted by someone else at a size you did not choose, a plain code survives the journey better.</li>
</ul>

<p>There is also a brand-consistency argument against over-designing: one simplified mark, one color pairing, one quiet-zone rule, reused across the whole run, reads as a system. A different logo treatment on every code reads as noise, and noise is exactly what a scanner struggles with.</p>

<h2>Brand consistency across a whole run</h2>

<p>Decide the system once, then repeat it: the same simplified square mark, the same dark-on-light pairing even when the surrounding packaging changes color, the same quiet zone and minimum print size, on every surface. When a code appears on both a card and a poster, the poster version is not a stretched card version; it is the same code generated at the poster's size, with the same logo share. Generate many codes as a batch with the logo applied across all of them, then proof-scan one from each surface type before committing to the run. FreeQrly's batch mode and API cover that workflow, with unlimited scans on every code.</p>

<p>Try it: <a href="/qr-code-with-logo/">make a QR code with your logo</a> — free, no sign-up for static codes, no watermark. Start with the mark at about a fifth of the code, print a proof, scan it on two phones, and only then decide whether the logo earns more room. For sizing, the <a href="/blog/qr-code-print-size-guide/">print size guide</a> has the full table, from business cards to billboards.</p>""",
  howto=[
    ("Make the code",
     "Any type works with a logo: a link, a vCard, a WiFi network."),
    ("Upload a square PNG",
     "Transparency works best. Keep the logo under ~30% of the code area."),
    ("Let error correction adjust",
     "It rises automatically when a logo is added, so the code still scans."),
    ("Test-scan before printing",
     "Two phones, iPhone and Android, on the print itself. If both read first try, ship it."),
  ],
  faq=[
  ('Will my logo break the QR code?', 'Not if it stays under about 30% of the code area, which is the ceiling the generator uses, and nearer 20–25% if you want a safety margin. Error correction is raised automatically when a logo is added, so the covered middle does not stop the scan.'),
  ('What logo file works best?', 'A square PNG with a transparent background. Rectangular logos and white-boxed logos waste space and fight the pattern. Simplify the mark first: fine lettering and taglines vanish at code-center size.'),
  ('Can I use a logo with any QR code type?', 'Yes — link, vCard, WiFi, and every other type. The same logo can also be applied across a whole batch.'),
  ('PNG or SVG for print?', 'PNG up to 2048 px for most print jobs, or SVG when you need it infinitely scalable, like a banner.'),
  ('Why must the logo stay in the center?', 'The center holds no positioning data, so it is the safest place to cover, and centering keeps the mark away from the three finder patterns in the corners. Covering even one finder pattern can stop a scan entirely.'),
  ('How big should a logo code be in print?', 'At least 3 × 3 cm, rather than the 2 × 2 cm a plain code can use, and larger if the code holds a lot of data or will be scanned in poor light. The print size guide has the full table.'),
  ('How should I test a logo code before printing?', 'Scan the printed piece, at final size and on the final material, with at least two phones — one iPhone, one Android — from the real distance and in the real lighting. Treat hesitation as failure: shrink the logo, raise the contrast, or print larger, and test again.'),
  ('When should I skip the logo?', 'On tiny print, on very dense codes, on surfaces that will be scuffed or weathered, or when the code will be reproduced at a size you did not choose. In those cases a plain code is more forgiving.'),
],
  sources=[
  ('http://www.iso.org/standard/83389.html', 'ISO/IEC 18004:2024', 'The QR Code symbology specification, published 2024-08 (Edition 4). Supports the four error-correction levels (L 7%, M 15%, Q 25%, H 30%) and the 4-module quiet zone.'),
  ('https://pretty-qr.com/blog/qr-design-best-practices', 'Pretty QR — QR Code Design Rules: 10 Rules for Beautiful Codes That Still Scan', 'No publication date shown on the page; accessed 2026-11-03. Supports the 20–25% logo-area guidance, the 4.5:1 contrast starting point, intact finder patterns, and testing on real phones.'),
  ('https://www.qrcodebarn.com/blog/qr-code-size-guide.html', 'QRCodeBarn — QR Code Size Guide: How to Resize a QR Code Properly', 'Published 13 October 2026. Supports the 2 cm practical minimum, the distance ÷ 10 rule of thumb, the 4-module quiet zone, and the 29 × 29 (level M) to 37 × 37 (level H) example for a 40-character address.'),
  ('https://www.notraqr.com/qr-codes-technical.html', 'NoTraQR — QR Code Technical Guide: Error Correction, File Formats and Barcode Comparison', 'No publication date shown on the page; accessed 2026-11-03. Supports the error-correction table (L 7%, M 15%, Q 25%, H 30%), level H for logo overlays, and the 2 cm / 3 cm rules of thumb.'),
],
  cta=dict(title="Make your logo QR code",
           text="Upload your logo, keep it centered, keep it scannable. Free.",
           href="/qr-code-with-logo/", btn="Open the studio"),
 ),
]


POSTS += [
 dict(
  slug="qr-code-troubleshooting-guide",
  title="QR Code Troubleshooting Guide: Find and Fix Any Scan Failure | FreeQrly",
  desc="QR code won't scan? One hub for all eleven causes \u2014 size, blur, contrast, quiet zone, logo, damage, dead links, light, and camera \u2014 with the fix for each.",
  h1="QR code <span class='hl hl-mint'>troubleshooting</span>, start to finish",
  lede="Won't scan, scans sometimes, or scans to nowhere? Find your failure in the table, follow its fix, and test again \u2014 most codes are fixed without reprinting.",
  date="November 3, 2026",
  datePublished="2026-11-03",
  mascot="error",
  cta=dict(title="Try it yourself — free", text="Everything in this article works in the FreeQrly studio right now. Static codes, all 17 content types, PNG and SVG export.", href="/#studio", btn="Open the studio"),
  body="""<p>A QR code that will not scan is rarely a mystery. Most failures come down to one of eleven causes, and they split into three questions: is the pattern unreadable, is the phone struggling, or did the code scan fine and the destination let you down? Answer those first, and you will not reprint a sound code — or fix a pattern when the link is dead.</p>


<style>
.prose .qr-fig{background:#fff;border:1px solid #E8E0CE;border-radius:20px;padding:40px 44px;margin:36px 0}
.prose .qr-fig-eyebrow{font-size:12px;letter-spacing:2.5px;font-weight:bold;color:#8a6a1d;margin:0 0 12px}
.prose .qr-fig-title{font-size:28px;line-height:1.25;font-weight:bold;color:#1E2A32;margin:0 0 6px;letter-spacing:-.2px}
.prose .qr-fig-sub{font-size:15px;color:#666;line-height:1.7;margin:0 0 8px}
.prose .qr-fig-rule{width:48px;height:3px;background:#D9A441;margin:16px 0 28px}
.prose .qr-fig-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.prose .qr-fig-scroll svg{display:block;width:100%;min-width:620px;height:auto}
.prose .qr-fig-foot{font-size:13px;color:#777;line-height:1.7;margin:26px 0 0}
@media (max-width:640px){.prose .qr-fig{padding:24px 20px}.prose .qr-fig-title{font-size:22px}}
</style>
<figure class="qr-fig">

    <p class="qr-fig-eyebrow">FLOWCHART</p>
    <div class="qr-fig-title">Why won't this code scan?</div>
    <p class="qr-fig-sub">Work through the checks in order — each “No” points to one fix.</p>
    <div class="qr-fig-rule"></div>
    <div class="qr-fig-scroll"><svg viewBox="0 0 860 900" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">
      <defs>
        <marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
          <path d="M0,0 L9,3 L0,6 Z" fill="#2F4A62"/>
        </marker>
      </defs>
      <g font-size="17">
        <rect x="170" y="20" width="260" height="52" rx="26" fill="#2F4A62"/>
        <text x="300" y="53" text-anchor="middle" fill="#fff" font-weight="bold">Code won't scan?</text>
        <line x1="300" y1="72" x2="300" y2="108" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <polygon points="300,112 450,165 300,218 150,165" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="158" text-anchor="middle" fill="#1E2A32" font-weight="bold">Big enough?</text>
        <text x="300" y="182" text-anchor="middle" fill="#666" font-size="14">≥ 1/10 of the distance</text>
        <line x1="450" y1="165" x2="552" y2="165" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="498" y="152" text-anchor="middle" fill="#999" font-size="13">NO</text>
        <rect x="560" y="138" width="260" height="54" rx="12" fill="#D9A441"/>
        <text x="690" y="171" text-anchor="middle" fill="#1E2A32" font-weight="bold">Reprint it larger</text>
        <line x1="300" y1="218" x2="300" y2="254" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="244" fill="#999" font-size="13">YES</text>
        <polygon points="300,258 450,311 300,364 150,311" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="304" text-anchor="middle" fill="#1E2A32" font-weight="bold">Contrast ≥ 4:1?</text>
        <text x="300" y="328" text-anchor="middle" fill="#666" font-size="14">dark code, light background</text>
        <line x1="450" y1="311" x2="552" y2="311" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="498" y="298" text-anchor="middle" fill="#999" font-size="13">NO</text>
        <rect x="560" y="284" width="260" height="54" rx="12" fill="#D9A441"/>
        <text x="690" y="317" text-anchor="middle" fill="#1E2A32" font-weight="bold">Dark code, light background</text>
        <line x1="300" y1="364" x2="300" y2="400" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="390" fill="#999" font-size="13">YES</text>
        <polygon points="300,404 450,457 300,510 150,457" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="450" text-anchor="middle" fill="#1E2A32" font-weight="bold">Quiet zone kept?</text>
        <text x="300" y="474" text-anchor="middle" fill="#666" font-size="14">≥ 4 modules of margin</text>
        <line x1="450" y1="457" x2="552" y2="457" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="498" y="444" text-anchor="middle" fill="#999" font-size="13">NO</text>
        <rect x="560" y="430" width="260" height="54" rx="12" fill="#D9A441"/>
        <text x="690" y="463" text-anchor="middle" fill="#1E2A32" font-weight="bold">Add a clear margin</text>
        <line x1="300" y1="510" x2="300" y2="546" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="536" fill="#999" font-size="13">YES</text>
        <polygon points="300,550 450,603 300,656 150,603" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="609" text-anchor="middle" fill="#1E2A32" font-weight="bold">Glare or curved surface?</text>
        <line x1="450" y1="603" x2="552" y2="603" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="498" y="590" text-anchor="middle" fill="#999" font-size="13">YES</text>
        <rect x="560" y="576" width="260" height="54" rx="12" fill="#D9A441"/>
        <text x="690" y="609" text-anchor="middle" fill="#1E2A32" font-weight="bold">Matte finish, flat surface</text>
        <line x1="300" y1="656" x2="300" y2="692" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="682" fill="#999" font-size="13">NO</text>
        <rect x="150" y="696" width="300" height="56" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="731" text-anchor="middle" fill="#1E2A32" font-weight="bold">Try another phone</text>
        <line x1="300" y1="752" x2="300" y2="788" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <rect x="130" y="792" width="340" height="56" rx="12" fill="#2F4A62"/>
        <text x="300" y="827" text-anchor="middle" fill="#fff" font-weight="bold">Still fails? Regenerate the code</text>
      </g>
    </svg></div>
</figure><h2>Check these three first</h2>
<ol>
<li><strong>Try a second phone.</strong> If another phone reads the code, the pattern is fine. Skip to the phone checks below.</li>
<li><strong>Look at the code, not the screen.</strong> Is it small, pale, crowded by nearby text, covered by a logo, scratched, or faded? Any one of those can make a pattern unreadable. Also try a fresh copy of the original file: if the fresh copy scans, the original print failed, not the data.</li>
<li><strong>Read what the scan returns.</strong> If the phone recognises the code but the page never loads or lands somewhere unexpected, the pattern did its job. The destination is the problem: a deleted page, a mistyped link, or a switched-off dynamic code.</li>
</ol>
<p>One distinction matters throughout: a code that <em>never</em> scans has a pattern or camera problem, while a code that scans <em>sometimes</em> — in bright light but not dim light, up close but not at arm's length — is a borderline code. Borderline codes pass at your desk and fail in a customer's hands: treat a sometimes-code as broken.</p>

<h2>The cause table: every common failure at a glance</h2>
<table>
<tr><th>Cause</th><th>Symptom</th><th>Quick test</th><th>Fix</th><th>Deep dive</th></tr>
<tr><td><strong>Too small</strong></td><td>Only scans from very close</td><td>Scans closer up? Size is the fault</td><td>Print larger</td><td><a href="/blog/qr-code-print-size-guide/">Size guide</a></td></tr>
<tr><td><strong>Blurry / low resolution</strong></td><td>Soft edges, smudged squares</td><td>Soft in the file? Bad export</td><td>Re-export as PNG or SVG</td><td><a href="/blog/why-is-my-qr-code-blurry/">Blur fixes</a></td></tr>
<tr><td><strong>Low contrast</strong></td><td>Scans in bright light, fails in dim light</td><td>Would it read in black and white?</td><td>Dark code on a light background</td><td><a href="/blog/why-is-my-qr-code-not-working/">Diagnosis</a></td></tr>
<tr><td><strong>Quiet zone crowded</strong></td><td>Scans cropped, fails in design</td><td>Cover nearby text: scans now?</td><td>Restore a clear margin, 4 modules wide</td><td><a href="/blog/why-is-my-qr-code-not-working/">Diagnosis</a></td></tr>
<tr><td><strong>Logo too big</strong></td><td>Scanned before the logo, fails after</td><td>Regenerate without the logo</td><td>Smaller logo, higher error correction</td><td><a href="/blog/add-logo-to-qr-code/">Logo codes</a></td></tr>
<tr><td><strong>Damage or dirt</strong></td><td>Worked when new, fails after handling</td><td>Compare with a fresh print</td><td>Clean, protect, or reprint</td><td><a href="/blog/why-is-my-qr-code-not-working/">Diagnosis</a></td></tr>
<tr><td><strong>Dead link</strong></td><td>Scans, but page missing or wrong</td><td>Open the link on a computer</td><td>Restore or repoint the destination</td><td><a href="/blog/do-qr-codes-expire/">Do codes expire?</a></td></tr>
<tr><td><strong>Light and glare</strong></td><td>Scans at one angle, fails at another</td><td>Tilt away from the light</td><td>Move the light, use matte finish</td><td><a href="/blog/why-is-my-qr-code-not-working/">Diagnosis</a></td></tr>
<tr><td><strong>Camera permission / focus</strong></td><td>Fails on one phone only</td><td>Second-phone test, plus a lens wipe</td><td>Allow access, clean lens, hold steady</td><td><a href="/blog/how-to-scan-a-qr-code/">How to scan</a></td></tr>
<tr><td><strong>Dynamic code switched off</strong></td><td>Scans to an error page</td><td>Check the code in its Dashboard</td><td>Reactivate or replace it</td><td><a href="/blog/do-qr-codes-expire/">Do codes expire?</a></td></tr>
<tr><td><strong>Code on its own screen</strong></td><td>Camera cannot face its own display</td><td>Expected, not a fault</td><td>Decode the image file instead</td><td><a href="/blog/scan-qr-code-from-image/">From an image</a></td></tr>
</table>

<h2>The pattern itself: six ways a code becomes unreadable</h2>

<h3>1. Too small for the scanning distance</h3>
<p>Small codes fail because cameras cannot resolve the individual modules — the little squares — when they are tiny in the frame. As a rule of thumb, keep printed codes at least 2 × 2 cm, and scale up with distance: the code's width should be at least one-tenth of the expected scanning distance. A table card scanned from 50 cm needs a code around 5 cm wide; a poster scanned from 5 metres needs one around 50 cm wide. Dense codes holding long links need more room than short links. The full sizing tables are in the <a href="/blog/qr-code-print-size-guide/">print size guide</a>.</p>

<h3>2. Blurry or low resolution</h3>
<p>Blur means too few pixels stretched across too much space, so module edges smear together. The usual culprits are a low-resolution export, a JPEG save that softens sharp edges, a screenshot of a screenshot, or a file stretched out of proportion so squares become rectangles. Fix it at the source file: re-export as high-resolution PNG, or as SVG, which scales without blur, resizing only proportionally. An already-blurry print cannot be sharpened back — reprint from the clean file. The five causes and their fixes are in <a href="/blog/why-is-my-qr-code-blurry/">why your QR code is blurry</a>.</p>

<h3>3. Low contrast</h3>
<p>Scanners look for dark modules on a light background. Light grey on white, pastel brand colours, a code over a photograph, or dark modules on a dark background all remove the difference the camera needs. This is the most common design-driven failure, and the most avoidable: black on white always works, and any colour pair should still read in black and white. Watch out for inverted codes and codes over busy images, where the background competes with the pattern. If a code scans in bright light but not in a dim room, contrast is the first suspect.</p>

<h3>4. Quiet zone crowded or cropped</h3>
<p>The blank margin around a code is not decoration. Scanners use it to find the edges of the pattern, and the standard specifies a quiet zone at least 4 modules wide — four of the code's own little squares — on all four sides, as defined in ISO/IEC 18004. Text or patterns crowding into that margin confuse detection, so the phone never reads the data. This failure is easy to miss because the code itself looks perfect. Test it by covering everything around the code: if it scans clean, restore the margin and keep it empty.</p>

<h3>5. A logo covering too much of the pattern</h3>
<p>A centre logo works only because error correction rebuilds the covered data. ISO/IEC 18004 defines four error-correction levels — L, M, Q, and H — with approximate codeword recovery of 7%, 15%, 25%, and 30% respectively. Those percentages describe recovery of codewords, not a guaranteed share of visible area you may cover. As a rule of thumb, keep the logo small — the print size guide suggests under about 30% of the code's area — use the highest error-correction level, print larger than for a plain code, and never cover the three large corner squares, which the scanner needs to orient the pattern. Test-scan on two phones first. See <a href="/blog/add-logo-to-qr-code/">how to add a logo to a QR code</a> and the <a href="/qr-code-with-logo/">logo code generator</a>.</p>

<h3>6. Damage, dirt, and fading</h3>
<p>Creases, scratches, spills, fading, and worn stickers all eat into the pattern, and error correction can only rebuild so much. Damage to the corner squares is especially fatal: without them, the scanner cannot locate the code at all. For real-world codes — menus, labels, outdoor signs — prevention beats repair: laminate the surface, choose a higher error-correction level, print a spare, and inspect the oldest copies first. If the pattern itself is worn away, reprint from the original file rather than patching the damaged copy.</p>

<h2>The destination: when the code scans but nothing good happens</h2>
<p>A scan that returns an error page, a missing page, or a landing page you did not expect is a successful scan of a broken destination. Open the link on a computer and read it character by character: a moved or deleted page, a mistyped address, a site that is down, or a short link whose owner changed its destination are the usual causes.</p>
<p>One structural version decides whether a fix is even possible. A static code holds the destination directly in its pattern, so it works as long as the link works — and if the link dies, only the page behind it can be restored or the code reprinted. A dynamic code holds a short redirect instead, so its owner can change the destination without reprinting — but the code then depends on that account and service staying active. If that account lapses or the service switches the redirect off, the printed code stops leading anywhere useful, even though the pattern is flawless. That is the mechanism behind most "my code expired" stories, explained in <a href="/blog/do-qr-codes-expire/">do QR codes expire?</a>. Check first whether the destination can be restored or repointed before reprinting.</p>

<h2>The phone and the moment: permission, focus, light, and screens</h2>
<ul>
<li><strong>Camera permission.</strong> A scanner never granted camera access cannot see anything at all. Allow camera access, then try again. FreeQrly's scanner decodes in your browser on your own device — see the <a href="/scan/">scanner page</a> — but the browser still needs permission to open the camera.</li>
<li><strong>A dirty lens.</strong> Wipe the lens with a soft cloth. A smeared lens blurs exactly the fine detail a QR code is made of.</li>
<li><strong>Focus and distance.</strong> Hold the phone steady, keep the whole code and its quiet zone in frame, and move slowly until focus locks. Very close is not always better: most cameras cannot focus a few centimetres away.</li>
<li><strong>Light and glare.</strong> Glossy lamination, a screen, or a spotlight can reflect light back into the camera and wash out the modules. Tilt the code or phone, move out of direct light, or switch to matte finish. Glare that moves when you tilt is glare, not damage.</li>
<li><strong>Curved or angled surfaces.</strong> A code wrapped around a bottle or shot at a steep angle is distorted, and scanners tolerate only so much of that. Flatten what you can and shoot as straight-on as possible.</li>
<li><strong>A code on the phone's own screen.</strong> You cannot point a phone's camera at its own display. For a code in a photo, screenshot, or message on the same phone, decode the image file instead: on iPhone, long-press the code in Photos; on Android, use Lens in Photos; on a computer, upload it to a decoder such as FreeQrly's <a href="/scan/">scanner</a>. The full steps are in <a href="/blog/scan-qr-code-from-image/">how to scan a QR code from an image</a>, and the phone-by-phone camera steps are in <a href="/blog/how-to-scan-qr-code-on-phone/">how to scan a QR code on your phone</a>.</li>
</ul>
<p>Apple's own guide confirms the baseline: on iPhone, open the Camera app or the Code Scanner in Control Center, hold the phone so the code appears in frame, and tap the link that appears. If that path does nothing on a code other phones read, suspect permission, focus, and light — not a missing scanner app. The general steps for both iPhone and Android are in <a href="/blog/how-to-scan-a-qr-code/">how to scan a QR code</a>.</p>

<h2>By scene: print, screen, and outdoors</h2>
<h3>Printed codes: flyers, cards, menus, packaging</h3>
<p>Print failures are usually size, resolution, contrast, or wear — in that order. Test at final size, not on screen: print one copy, step back to the real viewing distance, and scan it with two phones. Check the quiet zone in the finished layout, not just the preview, because layout tools crop margins. Laminate handled codes and keep the original export.</p>
<h3>Codes on screens: slides, TV, video calls, websites</h3>
<p>Screen codes fail on glare, refresh flicker, and size relative to the viewer's distance. Make the code large on the slide, hold it on screen for several seconds rather than flashing it past, and avoid placing it over a moving background. For phone-to-phone display, raise brightness and tilt away from overhead lights.</p>
<h3>Outdoor codes: posters, signs, vehicles, shop windows</h3>
<p>Outdoor codes face every failure at once: distance, sunlight, glare, weather, and fading. Size up generously on the one-tenth rule, print high-contrast on matte stock, weatherproof it, and test at real passers-by distance and angle. Shop-window codes need a special check: scan from outside the glass, in daylight, because reflections invisible from inside can wash the code out.</p>

<h2>An honest comparison: free codes, paid codes, and "expired" codes</h2>
<p>A static code from any honest generator has the same property: the destination is baked into the pattern, so there is nothing to expire, nothing to renew, and no account that can lapse and take the code with it. FreeQrly's static codes are free, need no registration, carry no watermark, and never expire. Paying for a static code buys you nothing about its lifespan: a subscription for a code that never needed a server is not keeping it alive.</p>
<p>A dynamic code is a different product, and the honest trade is this: you gain editing after printing and scan statistics, and you accept a dependency on an account and a service. FreeQrly's dynamic codes are free to start — sign in, and you get 20 free dynamic codes, currently unlimited during the limited-time promotion — with editing, statistics, and unlimited scans. The dependency is real even at zero price: delete the account and the codes go with it, so a dynamic code should never be the only copy of a destination that must outlive its owner. For anything that must last with no maintenance — a WiFi password, a business card, a plaque — static is structurally safer.</p>
<p>The same logic applies to paid dynamic codes elsewhere: when one stops working, the pattern is almost never the problem — the subscription, account, or redirect is. Before reprinting, check the vendor's Dashboard, the account status, and the destination the redirect points to. For a print run that cannot be reprinted cheaply, ask first: if I stop paying, does the printed code keep working? The answer tells you whether you are buying a code or renting one.</p>

<h2>Remake, reprint, or fix the destination?</h2>
<ul>
<li><strong>Fix the destination</strong> when the code scans but the page is wrong or missing, and you control the page or redirect. No reprint needed.</li>
<li><strong>Reprint from the original file</strong> when the fresh copy scans but the installed copy does not: the print, surface, or placement failed.</li>
<li><strong>Remake the code</strong> when the fresh copy also fails, the data is wrong, or the design — size, contrast, logo, margin — is at fault. Generate a clean code, test it on two phones, and only then print.</li>
<li><strong>Switch code type</strong> for recurring structural failures: a changing destination belongs in a dynamic code; one that must never depend on an account belongs in a static one.</li>
</ul>
<p>If a code still fails on two phones from a fresh, large, black-on-white print with a clear margin, suspect the data itself — an over-long link, or a mistyped address. Shorten the link and regenerate.</p>

<h2>Make a clean replacement</h2>
<p>When the verdict is "remake it," start from a clean export rather than patching the old file. Generate the replacement in the <a href="/">free generator</a> — all 17 content types are available as static codes with no registration, and dynamic codes with editing and statistics are free after sign-in. If the code needs a logo, use the <a href="/qr-code-with-logo/">logo generator</a> and keep the logo small with a high error-correction level; if you need many codes at once, <a href="/batch-qr-code/">batch generation</a> makes one per link. Before printing, test it with the <a href="/scan/">scanner</a> and on a second phone. The deep dives linked above — the <a href="/blog/why-is-my-qr-code-not-working/">step-by-step diagnosis</a>, the <a href="/blog/why-is-my-qr-code-blurry/">blur fixes</a>, and the <a href="/blog/qr-code-print-size-guide/">print size guide</a> — each take one cause further.</p>""",
  faq=[
  ('Why does my QR code scan on one phone but not another?', 'Then the code and the link are both fine — the failing phone is the problem. Wipe its lens, allow camera access, hold steady with the whole code in frame, and try in better light. If it still fails on that phone alone, use the built-in camera path rather than a third-party scanner app.'),
  ('My QR code scans sometimes but not always — is it fine?', "No. A sometimes-code is a borderline code: it passes at your desk and fails in a customer's hands. Treat it as broken and fix the underlying cause — usually size, contrast, glare, or a crowded quiet zone — rather than hoping for good light."),
  ('How big should a printed QR code be?', 'As a rule of thumb, at least 2 x 2 cm, and at least one-tenth of the expected scanning distance: a table card scanned from 50 cm needs a code around 5 cm wide, and a poster scanned from 5 metres needs one around 50 cm wide. Dense codes holding long links need more room than short links.'),
  ('How much of a QR code can a logo cover?', "Keep it small. Use the highest error-correction level, print larger than for a plain code, and never cover the three large corner squares, which the scanner needs to orient the pattern. As a rule of thumb, the print size guide suggests under about 30% of the code's area — and always test-scan the finished code on two phones before printing."),
  ('My code scans but the page is gone — is the code broken?', 'No. The pattern decoded perfectly; the destination failed. A page that was moved or deleted, a mistyped address, or a dynamic code whose account or redirect was switched off all look like this. If you control the page or the dynamic redirect, restore or repoint it — no reprint is needed. A static code cannot be repointed; only the page behind it can be restored.'),
  ('Do I need a scanner app to test my code?', "No. On iPhone, use the Camera app or the Code Scanner in Control Center; on Android, use the built-in camera or Lens. For a code that is already on the phone's own screen — in a photo or screenshot — decode the image file instead of pointing the camera at its own display."),
],
  sources=[
  ('http://www.iso.org/standard/83389.html', 'ISO/IEC 18004:2024', 'Edition 4, published 2024-08; standard identity, edition, and publication date verified on the ISO page 2026-11-03, whose abstract confirms the standard specifies error-correction rules. Supports the error-correction levels L 7%, M 15%, Q 25%, H 30% (approximate codeword recovery) and the quiet zone of at least 4 modules on all sides, as defined in that standard.'),
  ('https://support.apple.com/en-us/102680', 'Apple Support: Scan a QR code with your iPhone or iPad', 'Published September 14, 2026, as shown on the page and verified 2026-11-03. Supports the built-in scanning steps cited in the post: open the Camera app or the Code Scanner in Control Center, hold the phone so the code appears in frame, and tap the link that appears. No numerical claim is taken from this page.'),
  ('https://freeqrly.com/blog/qr-code-print-size-guide/', 'FreeQrly: QR Code Print Size Guide', "Site-internal source, not an external standard. Supports the figures the hub page explicitly labels as rules of thumb: minimum print size 2 x 2 cm, the 1:10 distance rule (code width at least one-tenth of scanning distance), and a logo under about 30% of the code's area."),
],
 ),
  dict(
  slug="qr-codes-for-laundromats",
  title="QR Codes for Laundromats: What to Put on Every Machine, Wall, and Receipt | FreeQrly",
  desc="A laundromat needs about eight QR codes, each doing one job in one place — pay for a specific machine, report that machine when it breaks, check opening hours, join the Wi-Fi, drop off wash-and-fold, find a lost sock, earn a loyalty reward, and leave a review on the way out.",
  h1="QR Codes for Laundromats: What to Put on Every Machine, Wall, and Receipt",
  lede="a laundromat needs about eight QR codes, each doing one job in one place — pay for a specific machine, report that machine when it breaks, check opening hours, join the Wi-Fi, drop off wash-and-fold, find a lost sock, earn a loyalty reward, and leave a review on the way out. The codes that save the most staff time are the ones tied to a machine number, because \"washer 4 ate my quarters\" is a problem you can fix, and \"a washer ate my quarters\" is a conversation.",
  date="November 4, 2026", updated="November 19, 2026", dateModified="2026-11-19",
  datePublished="2026-11-04",
  mascot="scanner",
  body="""<p>Static codes suit anything that never changes, like Wi-Fi; dynamic codes suit anything that might, like prices — and a dynamic code can be edited after printing.</p>
<p>In a self-service laundromat the customer does the work, staff are often not on the floor, and the visit lasts long enough for small problems to become big frustrations. QR codes fit here because they answer questions at the exact spot where the question happens — but only if each code does one job, says so in plain words, and opens a page that does what the sign promised.</p>
<h2>The visit, minute by minute</h2>
<p>Plan codes around the customer's visit rather than a list of features. A typical self-service visit has five phases, and each one produces different questions:</p>
<table>
<tr><th>Phase</th><th>What the customer is doing</th><th>What they ask</th><th>The code that answers it</th></tr>
<tr><td>Arrival</td><td>Walking in with a basket, choosing a machine</td><td>Is this place open? Which machine fits my load? How much is a wash?</td><td>Opening-hours code on the door; price-board code on the wall; a load-size guide on each machine row</td></tr>
<tr><td>Loading</td><td>Sorting, loading, paying, starting</td><td>How do I pay? Which cycle? Did it start?</td><td>A code on each machine for payment and cycle help</td></tr>
<tr><td>Waiting</td><td>Sitting with a phone for 30–40 minutes</td><td>What is the Wi-Fi password? Anywhere to get coffee? How long is left?</td><td>Wi-Fi code at the seating area; a \"while you wait\" code with nearby cafés and order-ahead links</td></tr>
<tr><td>Folding</td><td>Moving laundry to a dryer, then folding</td><td>The dryer stopped — who do I tell? I left a sock in washer 4 — where do I report it?</td><td>A fault-report code on every machine; a lost-and-found code at the counter and the exit</td></tr>
<tr><td>Leaving</td><td>Carrying a folded load out the door</td><td>That was a good visit — where do I say so? When is my wash-and-fold ready?</td><td>A review code by the exit; a pickup-status code on the claim ticket</td></tr>
</table>
<p>The codes that matter most are the ones whose question you hear staff answer three times a day.</p>
<h3>What a code cannot do</h3>
<p>A printed code is a shortcut to a page, a form, or a payment step. It cannot start a washer by itself, and it cannot tell a customer how many minutes are left unless it links to a connected laundry system that tracks that machine. Some payment systems offer scan-to-start: scan the code, pick a cycle, pay, and the machine starts. If yours does, the machine code is the front door to it; if not, do not promise live status on your signs.</p>
<h2>Paying for a machine without the coin-slot panic</h2>
<p>Payment is the first place a laundromat visit can go wrong, and the moment when a customer is least patient — they are standing in front of a machine with a full basket, and the payment step is between them and clean laundry. Most laundromats today take some mix of coins, cards, and a laundry app or mobile wallet. The code's job is to remove the fumbling, not to add a new step:</p>
<ul>
<li><strong>Scan to pay for this machine.</strong> The code on washer W-04 opens a payment page for W-04 — and says so on the page, in the same large type as the label. The customer sees the machine number, the cycle options, and the amount before confirming anything.</li>
<li><strong>Scan for help paying.</strong> Coins jam, cards decline, apps ask for updates at the worst moment. A small second code on the machine that opens a short \"payment not working?\" guide covers the failure without a queue forming behind the customer.</li>
</ul>
<p>Two rules apply to every payment code. First, <strong>never put payment credentials, card details, or a payment instruction inside the code itself</strong> — the code should open a trusted checkout step where the customer can see the business name, the machine number, and the amount before confirming. Second, <strong>test the whole journey yourself on a real phone</strong> before the code goes on a machine.</p>
<h3>When a machine takes the money and does nothing</h3>
<p>This is the most common refund question in any laundromat, and the code is what makes it answerable. A fault-report code on the machine should open a form that already knows which machine it is — the machine number pre-filled — and asks only three things: what happened, whether the machine is safe to use, and a contact detail if the customer wants a reply about a refund. A report that takes thirty seconds gets sent; a report that demands an account and a password does not.</p>
<h2>How big is this load? A code per machine row</h2>
<p>Not every machine is the same, and customers know it — they just cannot tell from the outside which washer takes a king-size duvet and which one is for a quick load of gym clothes. A short load-size guide saves both the customer and the machine: overloaded washers wash badly and break sooner. The simplest version is a sign at the end of each row: small washers for everyday loads, large washers for bedding and bulky items, with a code linking to a one-screen guide — capacity in plain words (\"about two laundry baskets\"), suitable cycles, and the price for each size.</p>
<p>Clear labels matter more than design: <strong>put the machine number in large print next to the code — W-04, D-12 — and make sure the page the code opens shows the same number.</strong></p>
<h2>The 35-minute wait is a business asset</h2>
<p>A wash cycle lasts roughly half an hour, and drying adds more — 30 to 45 minutes in which your customer is sitting in your store, looking at their phone, with nothing to do. That is the most valuable time you have.</p>
<p>A Wi-Fi code lets a customer join the network by scanning, without typing a long password from a faded sign. Put the code where people sit — by the folding tables and the chairs — not only by the door they walk past on the way in. Wi-Fi is the clearest example of a job for a static code: your network name and password rarely change, and if they do, reprinting one or two waiting-area signs is a small job. Put the Wi-Fi on a guest network, separate from your payment system.</p>
<p>A \"while you wait\" code turns dead time into a small service. One short page can hold the Wi-Fi details for customers who prefer to type the password, nearby cafés and order-ahead links — the coffee shop two doors down, the bakery across the street — with opening hours and how long the walk takes, and an honest note on cycle timing: if your system offers live status, link to it; if it does not, say how long a typical wash and dry take and suggest a phone alarm.</p>
<h2>Wash-and-fold: a second business inside the store</h2>
<p>Wash-and-fold is a different kind of transaction: a self-service customer pays and leaves, while a wash-and-fold customer hands over their laundry and trusts you with it. Every handover is a chance for something to go missing: bags without names, special instructions nobody wrote down, pickup times nobody remembers. Two codes cover the whole handover:</p>
<ul>
<li><strong>Drop-off.</strong> A code at the counter opens a form asking for a name, a contact method, the number of bags, and any instructions — cold wash, no scented detergent, hang-dry the delicates — before the customer leaves. Keep personal details out of the QR code itself: the code opens a form or a login-protected order page; it never encodes a customer name or phone number in the printed pattern.</li>
<li><strong>Pickup.</strong> The claim ticket or receipt carries a code that opens a page showing pickup hours, what to bring, and how to contact the store if a pickup time needs to change. If your system can show order status, link to that; if not, give the counter phone number instead. <strong>The goal is fewer calls asking \"is my laundry ready?\", not a status page that guesses.</strong></li>
</ul>
<p>Because wash-and-fold services, hours, and promotions change over time, these codes should be dynamic: one edit updates the destination behind the printed code instead of reprinting every ticket template and counter sign. The same logic applies to the price board.</p>
<h2>Lost socks, found phones, and the shelf nobody checks</h2>
<p>Every laundromat has a lost-and-found shelf, and most of it stays there because nobody knows what to do about a single sock, a phone charger, or a jacket left in a dryer. A code at the counter and by the exit can open a simple lost-property form: what was lost, which machine it may have been in, and how to contact the owner. Keep that form private to staff — do not post photos or descriptions of found items on a public page, where anyone could claim them — and do not encode personal details in the code itself. On the same page, state plainly how long items are kept and when they can be collected.</p>
<h2>Regulars: loyalty that survives a soggy pocket</h2>
<p>A laundromat lives on regulars — the same faces every Tuesday night, the same family every Sunday morning. Paper stamp cards work until they go through the wash, which, in a laundromat, is not a rare accident. A QR code can replace the card with a link to your loyalty page, where customers can see the current offer and how to claim it. A simple example is \"every tenth wash free\" — treat that as an illustration, not a rule. Pick a threshold your margins can carry, write it in plain words on the sign, and keep the same wording on the page the code opens.</p>
<p>Be honest about what the code does here. Scan statistics can tell you how many times a loyalty page was opened; on their own, they do not identify individual customers or count one person's visits. True per-customer loyalty needs a loyalty account or app behind the page, with the QR code as the easiest way to reach it. Loyalty offers rotate, which is why this code should be dynamic.</p>
<h2>The exit: reviews at the moment they are earned</h2>
<p>The best moment to ask for a review is when the job is done well — clean machines, a folded load, a helpful staff member — not while a customer is still loading a washer. Put a review code on the folding tables, on the receipt, or by the exit, with a short, honest invitation such as \"Had a good visit? Tell others about it here.\" The code should open your Google review page directly, so the customer does not have to search for your business and pick the right branch — Google Business Profile provides a review-request link for this purpose.</p>
<p>Do not offer a discount, a free wash, or any other incentive in exchange for a review. Google's policy prohibits incentives for posting, changing, or removing a review.</p>
<h2>Owners with more than one store</h2>
<p>A single-store owner can remember which sign is where. An owner with three or five locations cannot — and a multi-location laundromat is where QR codes either save real money or create real confusion.</p>
<ul>
<li><strong>One template, every store.</strong> The same machine-label layout, the same wording, the same code sizes. A customer who learns the system at your first store should be able to use the second store without relearning it.</li>
<li><strong>One code per machine per store, never shared across stores.</strong> Washer W-04 in the Maple Street store and washer W-04 in the Riverside store must open different pages. A fault report for the wrong branch is worse than no report at all. Batch generation — creating many codes at once from a list of links — is the practical way to produce a full set per store.</li>
<li><strong>One master list.</strong> Machine number, store, code destination, and date printed, in a single sheet. When a machine is replaced or a price changes, the list tells you exactly which signs to check.</li>
<li><strong>Review codes per branch.</strong> Each store's exit code must open that store's review page. Check it after every reprint, not just the first one.</li>
</ul>
<p>For a chain, dynamic codes prove their value many times over: one price change, one promotion, one form improvement, applied once, reaches every printed sign in every store. The free tier covers 20 dynamic codes; a multi-store rollout will outgrow that quickly, and Pro — $9 a month or $90 a year, whose only difference from the free tier is unlimited dynamic codes — covers it. During the current limited-time offer, free dynamic codes are unlimited; after the offer ends, the free plan includes 20 dynamic codes.</p>
<h2>Static or dynamic? Two questions decide it</h2>
<p>For each sign, ask two questions: <strong>will this page, price, or offer ever need to change?</strong> and <strong>do I need to know how often it is scanned?</strong> If the answer to either is yes, use a dynamic code. If the answer to both is no, a static code is simpler and has nothing behind it that can lapse.</p>
<table>
<tr><th>Use in a laundromat</th><th>Best choice</th><th>Why</th></tr>
<tr><td>Wi-Fi network and password</td><td>Static</td><td>Rarely changes; no tracking needed</td></tr>
<tr><td>Opening hours on the door</td><td>Static, unless hours change often</td><td>Permanent information suits a fixed code</td></tr>
<tr><td>Machine payment and cycle pages</td><td>Dynamic</td><td>Prices and cycles change; reprinting every machine label is costly</td></tr>
<tr><td>Price board</td><td>Dynamic</td><td>Prices change; one edit updates every sign</td></tr>
<tr><td>Wash-and-fold drop-off and pickup</td><td>Dynamic</td><td>Services, hours, and promotions change over time</td></tr>
<tr><td>Loyalty offers and promotions</td><td>Dynamic</td><td>Offers rotate; scan counts show which ones get opened</td></tr>
<tr><td>Fault report and lost-and-found forms</td><td>Dynamic</td><td>The form can improve while the printed code stays put</td></tr>
<tr><td>Google review link</td><td>Static or dynamic</td><td>The link rarely changes; dynamic adds scan counts for the exit placement</td></tr>
<tr><td>\"While you wait\" page</td><td>Dynamic</td><td>Cafés, offers, and reading material change seasonally</td></tr>
</table>
<p>FreeQrly follows the same split. Static codes are free, need no registration, carry no watermark, and never expire — they are generated entirely in your browser, so nothing is uploaded and nothing is tracked. Dynamic codes are free after sign-in, with 20 free on the free tier, and can be edited after printing, with scan statistics and unlimited scans.</p>
<h2>Printing for a room full of steam, heat, and wet hands</h2>
<p>Steam, damp hands, detergent splashes, and warm machines will curl, smudge, and fade an unprotected sign faster than a dry shop ever would — so test one label in the real spot before printing fifty of them.</p>
<p><strong>Size.</strong> As a rule of thumb, make a printed code at least one-tenth as wide as the distance it will be scanned from, and never go below about 2 × 2 cm. For machine labels scanned at arm's length, 3–5 cm wide is a practical minimum; counter signs and folding-table tents work at 5–10 cm; a wall poster or price board read from a metre away needs about 10 cm.</p>
<p><strong>The quiet zone.</strong> Leave a blank margin of 4 modules on every side, in the same light colour as the code background, and keep text and borders out of it.</p>
<p><strong>Contrast and file format.</strong> Print dark modules on a light background, and for print work use a vector file such as SVG, or a PNG at 300 pixels per inch at the final size, so module edges stay sharp.</p>
<p><strong>Durability.</strong> Laminate machine labels or print them on a wipe-clean stock, and choose a matte finish where you can: gloss finishes can reflect light straight into the camera and make scanning harder. Keep codes off the hottest surfaces and away from direct steam and detergent dispensers. Put the label where a customer naturally looks: next to the payment slot or start button, with the machine number beside it.</p>
<p><strong>Test like a customer.</strong> Before a full print run, print one proof at the real size, on the real material, laminate it as planned, and scan it with at least one iPhone and one Android phone, from the real distance, in the store's real lighting.</p>
<h2>Rolling it out: one week, not one day</h2>
<p>Do not relabel the whole store on day one. Start with a pilot: two or three machines, the counter code, and the Wi-Fi sign. Watch for a week — ask staff what customers asked about, which codes were scanned most, and which labels peeled, fogged, or confused people. Fix the wording and placement first, because a code that opens the right page but sits in the wrong place will still be ignored. Then roll out machine by machine, in batches, using the same template every time: machine number in large print, one short line saying what the code does, and the code itself. Finally, add the review code by the exit and the lost-and-found code at the counter, and check every code again after the first wash-day rush.</p>
<p>A suggested first-week checklist:</p>
<ol>
<li><strong>Walk the floor</strong> and list every question staff answer repeatedly. Each one is a candidate code.</li>
<li><strong>Label the machines</strong> — large numbers first, codes second.</li>
<li><strong>Build the destination pages</strong> — short, mobile-friendly, and honest about what they can and cannot do.</li>
<li><strong>Choose static or dynamic</strong> for each sign using the two questions above.</li>
<li><strong>Generate the set</strong> — batch generation for a full machine row, SVG export for print.</li>
<li><strong>Print a pilot set and test it</strong> on two phones, at real distance, in real lighting.</li>
<li><strong>Roll out in batches, keep the master list, and recheck after the first busy weekend.</strong></li>
</ol>
<p>Done well, the codes disappear into the visit. Customers pay without queuing, report a fault in thirty seconds, join the Wi-Fi without asking, and leave a review on the way out. You can create the set from the <a href=\"/\">FreeQrly homepage</a> — 17 QR code types, batch generation, logo codes, and 10 languages — and test a scan from the <a href=\"/scan/\">free scanner page</a> before you print.</p>""",
  faq=[
  ("Should every machine in a laundromat have its own QR code?", "Yes. A code per machine, matched to a large printed machine number, avoids payments and fault reports going to the wrong machine."),
  ("Can a QR code start a washing machine?", "Not on its own. A QR code is a shortcut to a page, form, or payment system. It can start a machine only when it links to a connected laundry payment system that supports scan-to-start."),
  ("What should I do if a machine takes my money and does not start?", "Scan the fault-report code on that machine and send a short report: what happened, and a contact detail if you want a reply about a refund. The form already knows the machine number, so staff can check that exact machine."),
  ("Should laundromat price codes be static or dynamic?", "Dynamic. Prices, promotions, and services change, and a dynamic code lets you edit the destination behind the printed code instead of reprinting every sign. It also shows scan counts, so you can see which placements customers actually use."),
  ("What is the best QR code for laundromat Wi-Fi?", "A static code. A Wi-Fi network name and password rarely change, and you do not need scan statistics for it, so a fixed code is simpler and has nothing behind it that can lapse. Put the code where people sit, on a guest network."),
  ("Can I offer a free wash for a Google review?", "No. Google's policy prohibits offering incentives in exchange for posting, changing, or removing a review. Invite an honest review of a real visit instead, with a code by the exit."),
  ("I run three laundromats — can I use the same QR codes in all of them?", "No — not the machine codes. Each store's washer W-04 must open that store's page, or fault reports and payments will go to the wrong branch. Use one template and one master list across all stores, and give each store its own review code pointing at its own Google Business Profile listing."),
  ],
 ),
  dict(
  slug="qr-codes-for-car-washes",
  title="QR Codes for Car Washes: Memberships, Loyalty, Scan-to-Wash Entry, and Signs That Survive Soap and Rain | FreeQrly",
  desc="A QR code at a car wash does one of four jobs: it sells a wash package or a membership, it lets a driver into the tunnel or bay, it records a loyalty visit, or it turns a finished wash into a review or a repeat visit.",
  h1="QR Codes for Car Washes: Memberships, Loyalty, Scan-to-Wash Entry, and Signs That Survive Soap and Rain",
  lede="A QR code at a car wash does one of four jobs: sell a wash package or a membership, let a driver into the tunnel or bay, record a loyalty visit, or turn a finished wash into a review or a repeat visit. The best codes do exactly one of those jobs, sit where a driver can scan them without holding up the queue, and open a page that finishes the task fast.",
  date="November 4, 2026", updated="November 19, 2026", dateModified="2026-11-19",
  datePublished="2026-11-04",
  mascot="scanner",
  body="""<p>This guide covers three kinds of car wash: the automatic tunnel, the self-serve bay, and the detailing studio. Examples use fictional names and prices, all labelled SAMPLE DATA.</p>
<h2>Three wash formats, three different QR jobs</h2>
<table>
<tr><th>Format</th><th>Customer situation</th><th>QR jobs that pay off</th></tr>
<tr><td>Automatic tunnel</td><td>In the car, idle in the queue, seconds at the pay station</td><td>Membership signup, scan-to-enter, exit review code</td></tr>
<tr><td>Self-serve bay</td><td>On foot, wet hands, controls the timer</td><td>Bay timer top-up, extras, vacuum and air</td></tr>
<tr><td>Detailing studio</td><td>Books ahead, leaves the car for hours, pays the most per visit</td><td>Package comparison, booking, maintenance-wash follow-up</td></tr>
</table>
<h2>Wash packages and membership: selling the plan from the queue</h2>
<p>Membership is the most valuable thing a QR code can sell at a car wash, because a member is a visit you do not have to win again. The queue is the place to sell it: a driver in line has two or three empty minutes, a phone in hand, and a dirty car in front of them — and a code on the entrance board or pay station turns that wait into a signup.</p>
<p>The destination page has to do the selling: show the plans side by side, in plain language, and let the driver compare and pay on their phone before the pay station. Keep the signup form short: name, phone or email, payment details, and nothing else.</p>
<p>A typical three-tier structure looks like this (prices invented for illustration).</p>
<table>
<tr><th>Plan (SAMPLE DATA)</th><th>Monthly price (SAMPLE DATA)</th><th>What is included (SAMPLE DATA)</th></tr>
<tr><td>Basic</td><td>$19/month</td><td>Unlimited exterior tunnel washes, basic soap and rinse</td></tr>
<tr><td>Plus</td><td>$29/month</td><td>Everything in Basic, plus undercarriage wash, wheel cleaner, and tyre shine</td></tr>
<tr><td>Premium</td><td>$39/month</td><td>Everything in Plus, plus ceramic spray wax, rain repellent, and one free vacuum token per visit</td></tr>
</table>
<p>The table answers the only question a queuing driver is asking: which plan covers what my car needs? The undercarriage wash matters after a salty winter road; the ceramic spray matters to a driver who parks under trees. State the cancellation and pause policy on the signup page — members who can see it sign up faster.</p>
<p>Use a dynamic code for membership and packages: prices and offers change, and a dynamic code lets you change the destination after printing. With FreeQrly, dynamic codes are free after sign-in, editable after printing, and show scan statistics — so you can see which placement sells. The free tier allows 20 dynamic codes; Pro is $9/month or $90/year, and its only difference is unlimited dynamic codes. During the current limited-time offer, free dynamic codes are unlimited; after the offer ends, the free plan includes 20 dynamic codes. Static codes are genuinely free with no sign-up, no watermark, and no expiry — but the destination is fixed forever, so they are the wrong tool for a changing price list.</p>
<h2>Scan-to-wash: how a code on a receipt or a bay wall starts a wash</h2>
<p>Scan-to-wash is the closest a car wash gets to a ticket. A member or prepaid customer scans a code, the wash system confirms the entitlement, and the gate or bay timer starts — no fumbling for a card number or a manual lookup.</p>
<p>Here is how it works, at a fictional tunnel wash, \"Parkway Tunnel Wash\":</p>
<ol>
<li>The driver scans the code on the receipt, membership card, or pay station screen — one scan, from the driver's seat.</li>
<li>The phone opens the wash's validation page, showing the member's name and the wash they are entitled to.</li>
<li>The system checks the entitlement: the membership is active or the prepaid credit exists.</li>
<li>The gate is released: \"Premium wash ready — pull forward.\"</li>
<li>The driver pulls in.</li>
</ol>
<p>The critical point is the third step. A QR code is a convenient front door, not a lock: a static code printed on a card contains the same destination forever, so anyone who photographs it could open the same page. The wash system must check membership and entitlement on its own records — a member login, a plate-number lookup, or a one-time validation — and treat the code as an identifier, never as proof.</p>
<p>The receipt is the most underused place for a scan-to-wash code. It is already in the customer's hand and already proves a purchase, and a driver keeps it until the next visit — or photographs it, which still works. Print the code large on the receipt, with \"Scan to start your next wash\" beside it, and the receipt becomes the entry ticket for the return visit. At a self-serve site, the same idea works on the bay wall: a code beside the bay controls opens the timer and the extras menu. Keep a staff-assisted fallback — a plate-number lookup or a manual override — for dead phones and soaked receipts.</p>
<h2>Loyalty that survives a wet pocket: every 10th wash free</h2>
<p>Paper loyalty cards fail at car washes: they live in a wet pocket or glove box, and they get lost, soaked, or left in the other car. A QR loyalty system replaces the card with a scan, and the scan replaces the stamp.</p>
<p>The structure most drivers understand instantly is a count toward a free wash. \"Every 10th wash free\" works because the rule fits in one sentence and the reward is a wash — what the customer already buys. At a fictional self-serve site, \"Bayview Self-Serve Car Wash\", it runs like this: the driver pays, then scans a code on the receipt or at the pay station; the scan records the visit, and the confirmation screen says, \"Wash 6 of 10 — 4 more visits until your free wash.\" On the tenth visit, the screen says the free wash is ready, and the count resets.</p>
<p>State the rules in one short paragraph on the loyalty page: which washes count, whether extras count, whether the free wash expires, and how it is redeemed — including whether the free wash matches the tier the customer usually buys or the basic tier only.</p>
<p>Use a dynamic code for the loyalty poster, so the same poster can point at the next offer without reprinting. Keep loyalty and membership separate on the signs: membership is a subscription (pay monthly, wash as often as you like); loyalty is a reward for repeat single purchases (buy nine, get the tenth free).</p>
<h2>Paying without touching the pay station</h2>
<p>The pay station is the bottleneck of every car wash: the queue forms there, wet hands meet a touchscreen, and a driver who cannot find the right button holds up everyone behind them. Moving payment to the driver's own phone clears it.</p>
<p>The most useful version is contactless payment by phone. A code at the entrance or on the pay station opens a payment page for the chosen wash, and the driver pays with Apple Pay, Google Pay, or a saved card, without touching the shared screen. The page shows the wash name, the price, and a single large pay button — nothing else.</p>
<p>Prepaid wash credit is the second useful pattern. A driver buys a block of washes — five or ten — and each visit uses one. A code on the receipt or the membership card opens the balance page and starts the wash, and the confirmation shows how many washes remain. This suits self-serve bays and the operator too: prepaid credit is money in hand, and a customer with three washes left will come back three more times.</p>
<p>Keep cash and the pay station working too — the QR route is the fast lane, not the only lane.</p>
<h2>The self-serve bay: the code on the wall earns its keep</h2>
<p>The self-serve bay is where QR codes are most useful and most often done badly. The driver is on foot, has time to read, and is standing less than a metre from the sign — but their hands are wet, they are holding a wand and watching a timer count down, so a bay-wall code has to be readable at a glance, at hand height, and on a surface that survives spray.</p>
<table>
<tr><th>Code</th><th>Where it goes</th><th>What it does</th></tr>
<tr><td>Start code</td><td>Beside the bay controls</td><td>Opens the timer, shows the price per minute, starts or tops up bay time from the phone</td></tr>
<tr><td>Extras code</td><td>Beside the selector dial</td><td>Explains each extra in one line — what it does, when to use it, what it costs (\"Foam brush: thick foam for stuck-on dirt — use before the rinse\")</td></tr>
<tr><td>Help code</td><td>At eye level on the bay wall</td><td>Short troubleshooting for the three most common problems (no pressure, stuck selector, timer stopped early) plus a way to contact staff</td></tr>
<tr><td>Problem-report code</td><td>Near the bay exit</td><td>Reports a broken bay, flooded drain, or damaged vacuum: bay number, one-line description, optionally a photo</td></tr>
</table>
<p>All four codes belong on flat, matte, waterproof surfaces at hand height, away from direct spray — never on the floor, a moving door, or a curved post, and never where scanning means standing in the path of the next vehicle entering.</p>
<h2>Vacuum and air stations: the small codes that pay for themselves</h2>
<p>Vacuum and air stations are the most overlooked revenue at a car wash. A driver has just finished washing the car and has a phone in hand — but many do not know whether the vacuum is coin-operated, card-operated, or included in their membership, or how long a token lasts.</p>
<p>A code on the vacuum post should answer three questions in order: how do I start it, how long do I get, and what does it cost. \"Scan to start — $2 for 4 minutes, or free with a Premium membership\" (SAMPLE DATA) is the entire message. The code can sell a token, open the payment page, or — for members — confirm the membership and start the vacuum without payment.</p>
<p>The tyre-air station deserves its own code: drivers use it when a dashboard warning light comes on, so they want a fast answer. A code there should open a page with the recommended pressure — or a prompt to enter the car model — and a one-line instruction for the inflator. Both stations share one rule: the code must be on the post or the machine, not on a board ten metres away.</p>
<h2>Fleet and business customers: one account, many vehicles</h2>
<p>Fleet customers — delivery vans, taxis, rental cars, tradespeople, and small business fleets — want one account, many vehicles, and a bill that is easy to reconcile at month's end.</p>
<p>A QR code is the front door to that account, not the account. A fleet enquiry code — on the wash's website, on an office sign, or on a card handed to a fleet manager — opens a short form: company name, number of vehicles, how often they wash, and a contact for a quote. A fleet manager who must wade through consumer membership plans to find business pricing will close the page.</p>
<p>The fleet destination must be separate from the consumer membership page, and the wording must speak to a manager: \"Fleet washing? Scan for business rates\" works; \"Scan to join\" does not. Fleet billing — vehicle lists, driver authorisation, invoicing — belongs in the wash system or a business account page, not in a QR code.</p>
<h2>Seasonal promotions: the wash calendar writes itself</h2>
<p>A car wash has a natural calendar, and a QR code is the cheapest way to ride it: the promotion changes four times a year, the sign does not.</p>
<table>
<tr><th>Season</th><th>What drivers worry about</th><th>What the code promotes</th></tr>
<tr><td>Winter</td><td>Road salt eating paint and undercarriages</td><td>Undercarriage wash, or a winter package with undercarriage and wheel cleaning</td></tr>
<tr><td>Spring</td><td>Pollen on paintwork, mud on wheel arches</td><td>Wax top-up or a full exterior package</td></tr>
<tr><td>Summer</td><td>Bug residue after long road trips</td><td>Bug-removal pre-soak or a premium wash with a bug treatment</td></tr>
<tr><td>Autumn</td><td>Leaves blocking drains, rain making a dirty car look worse</td><td>Gift wash cards — a wash bought now and given at the holidays</td></tr>
</table>
<p>One dynamic code on the entrance board can carry all four promotions: update the destination when the season changes, and the same board sells the winter undercarriage wash in January and the summer bug treatment in July. A static code cannot do that — the destination is fixed, so the board would need reprinting four times a year.</p>
<h2>Reviews and complaints: the exit code and the \"something went wrong\" code</h2>
<p>The exit is the right place to ask for a review, because the car is clean, the experience is finished, and the customer is about to leave. A review code on the receipt, on a small card at the exit, or on a sign in the drying area catches that moment; a review code at the entrance asks before the wash has happened. Get the link from your Google Business Profile — Read Reviews, then Get more reviews, on a computer browser — and turn it into a branded code with FreeQrly, logo in the centre. Ask for an honest review, and never offer a free wash or discount in exchange — Google prohibits incentives for reviews.</p>
<p>Complaints need their own code. A driver whose wash went wrong should not be funnelled into a public review form: give them a private route — a code in the drying area or on the receipt saying \"Something not right? Scan to tell us\", opening a short form with the bay number, a one-line description, and a contact for a reply. A complaint handled quickly and privately often keeps a customer; a complaint with nowhere to go becomes a one-star review.</p>
<h2>Finding the wash: location, hours, and \"are you open?\"</h2>
<p>The most scanned code at some washes is the location and hours code. Put it on the wash's website and social profiles, on a road-facing sign, and on the receipt, where a returning driver can save it. The destination should show the address, a map link, the opening hours, and the current status — open, closed, or closed for maintenance. A driver who reaches a closed wash will try the competitor next time. Hours suit a dynamic code, since holiday hours and closures change; a static code suits the permanent address and map link.</p>
<h2>Printing for a wet, soapy, sunlit site</h2>
<p>A car wash is one of the harshest places for a printed code: rain, sun, soap spray, grime, steam, and frequent cleaning. Paper signs that survive indoors will fade, peel, or warp outdoors, and a faded code loses contrast — what a phone camera actually reads. Choose durable materials — laminated prints, vinyl, acrylic, metal, or PVC — with a waterproof laminate or UV-resistant film, and prefer matte finishes: gloss creates glare in daylight. Keep the code flat, and check outdoor codes on a regular walk-round, replacing any faded, scratched, peeling, or covered.</p>
<p>Size follows distance: a code should be at least one-tenth as wide as the distance it will be scanned from:</p>
<table>
<tr><th>Scanning distance</th><th>Minimum code width</th><th>Where it is used</th></tr>
<tr><td>30 cm (receipt in hand, bay wall)</td><td>3 cm</td><td>Receipt codes, bay-wall help codes, vacuum post codes</td></tr>
<tr><td>1 metre (pay station)</td><td>10 cm</td><td>Pay station codes, membership cards</td></tr>
<tr><td>2 metres (entrance board)</td><td>20 cm</td><td>Entrance board codes</td></tr>
</table>
<p>Keep a clear quiet zone of at least four modules around the code. A logo in the centre is fine if it stays small and clear of the corner squares; FreeQrly lets you add a logo and export SVG for large signs or high-resolution PNG for smaller prints.</p>
<h2>Static or dynamic? Decide by the job</h2>
<p>The choice follows from one question: could the destination change while the sign is on the wall? If yes, use a dynamic code. If no, a static code is simpler and costs nothing.</p>
<table>
<tr><th>QR job</th><th>Choose</th><th>Why</th></tr>
<tr><td>Membership plans and prices</td><td>Dynamic</td><td>Prices and offers change</td></tr>
<tr><td>Seasonal promotion</td><td>Dynamic</td><td>The promotion changes four times a year</td></tr>
<tr><td>Loyalty poster</td><td>Dynamic</td><td>The reward or redemption page may change</td></tr>
<tr><td>Receipt scan-to-wash</td><td>Dynamic</td><td>Scan statistics show return visits</td></tr>
<tr><td>Fleet enquiry page</td><td>Dynamic</td><td>Business rates change</td></tr>
<tr><td>Opening hours page</td><td>Dynamic</td><td>Holiday hours and closures change</td></tr>
<tr><td>Wi-Fi in the waiting room</td><td>Static</td><td>The network rarely changes</td></tr>
<tr><td>Permanent address and map link</td><td>Static</td><td>The address does not move</td></tr>
</table>
<p>With FreeQrly, static codes are genuinely free — no sign-up, no watermark, never expire, and generated entirely in the browser, so nothing uploaded, nothing tracked. Dynamic codes are free after sign-in, editable after printing, with scan statistics and unlimited scans; the free tier allows 20 dynamic codes, and Pro at $9/month or $90/year adds only unlimited dynamic codes.</p>
<h2>A starting set: five codes, in order</h2>
<ol>
<li><strong>A dynamic membership code on the entrance board</strong> — where drivers wait in the queue, readable from the car.</li>
<li><strong>A dynamic scan-to-wash code on the receipt</strong> — every receipt becomes a return ticket.</li>
<li><strong>A dynamic loyalty code at the pay station and the exit</strong> — one scan per visit, with a clear count to the free wash.</li>
<li><strong>A dynamic review code at the exit and on the receipt</strong> — ask while the car is clean; keep the complaint route separate.</li>
<li><strong>A static Wi-Fi code in the waiting room</strong> — the network rarely changes, and the code never expires.</li>
</ol>
<p>Add the bay-wall, vacuum, fleet, and seasonal codes once these five work. Create them all on FreeQrly, test them with the built-in scanner, and update the dynamic ones without reprinting the signs that work.</p>""",
  faq=[
  ("Should a car wash use a dynamic or a static QR code?", "Use a dynamic code for anything that might change — prices, plans, promotions, loyalty rewards, hours, fleet rates — because the destination can be updated after printing. Use a static code for permanent information like Wi-Fi or a fixed address."),
  ("Where should a car wash put its QR codes?", "Membership codes on the entrance board and pay station; scan-to-wash codes on the receipt and membership card; bay codes at hand height on the bay wall; vacuum and air codes on the machine itself; review codes at the exit and on the receipt. Always add wording saying what the scan does."),
  ("How does a QR code on a receipt start a wash?", "The driver scans the code, the phone opens the wash's validation page, and the wash system checks the membership or prepaid credit on its own records before releasing the gate or starting the bay timer. The code is the shortcut, not the proof."),
  ("Can a QR code replace a membership card or a paper loyalty card?", "It can replace a paper loyalty card and open the door to a membership system — but the wash system must check entitlement on its own records, with a staff-assisted fallback for dead phones and wet receipts."),
  ("How big should a printed car wash QR code be?", "At least one-tenth as wide as the scanning distance: 10 cm for a code scanned from 1 metre, 3 cm for one scanned from 30 cm. Keep a quiet zone of at least four modules around it."),
  ("How do I make a QR code survive rain, sun, and soap spray?", "Print on laminated vinyl, acrylic, metal, or PVC with a waterproof laminate or UV-resistant film, prefer matte finishes to avoid glare, and replace any code that is faded, scratched, peeling, or covered."),
  ("Can one QR code handle membership, loyalty, reviews, and booking?", "It is better to use separate codes for separate jobs. A single generic link forces every customer through the same page, while separate codes with clear wording also let you see, through dynamic scan statistics, which placement is being used."),
  ("What should I check before printing a batch of car wash signs?", "Print one proof at final size on the final material, scan it from the exact spot customers will stand using two different phones, and check that it opens the correct offer and page. Check the quiet zone, contrast, glare, and wording — and only print the batch after that proof passes."),
  ],
 ),
  dict(
  slug="qr-codes-for-gyms",
  title="QR Codes for Gyms and Fitness Studios: From First Visit to 30-Day Challenge | FreeQrly",
  desc="A gym does not need QR codes everywhere — it needs one code for each moment a member is standing still with a phone in hand: a guest pass on the window, a signup code at reception, class-booking codes outside studio doors, trainer-booking codes, equipment codes, a 30-day challenge code, and a bring-a-friend code at the exit.",
  h1="QR Codes for Gyms and Fitness Studios: From First Visit to 30-Day Challenge",
  lede="A gym does not need QR codes everywhere — it needs one code for each moment a member is standing still with a phone in hand: a guest pass on the window, a signup code at reception, class-booking codes outside studio doors, trainer-booking codes, equipment codes, a 30-day challenge code, and a bring-a-friend code at the exit. Almost all should be dynamic: timetables, prices, trainers, and challenge dates change constantly, and a dynamic code can be updated after printing instead of being reprinted.",
  date="November 4, 2026", updated="November 19, 2026", dateModified="2026-11-19",
  datePublished="2026-11-04",
  mascot="scanner",
  body="""<p>Only permanent information, such as Wi-Fi details, belongs on a static code. FreeQrly static codes are free with no sign-up, no watermark, and no expiry; dynamic codes are free after sign-in, with 20 free codes, scan statistics, unlimited scans, and editing after printing (Pro at $9/month or $90/year adds only unlimited dynamic codes). During the current limited-time offer, free dynamic codes are unlimited; after the offer ends, the free plan includes 20 dynamic codes.</p>
<p>This guide follows one member through that journey.</p>
<h2>Stage 1: The first visit — turn a walk-past into a trial</h2>
<p>A first visit starts before anyone walks in — someone passes the window or follows a friend's recommendation. The gym's job is to remove friction: the person should be able to start a trial without phoning, emailing, or waiting at the desk.</p>
<p><strong>The guest pass on the window.</strong> Put a large guest-pass code on the window or the entrance poster, big enough to scan from the pavement. It should open one page with one offer: what the trial includes, how long it lasts, what to bring, and whether booking is required. A trial page that only says \"contact us for details\" wastes the scan — the person is standing outside, ready to come in, and you have asked them to go away and send an email. Make it dynamic: every trial campaign has different dates, and a code still advertising a January open weekend in April is worse than no code. A dynamic code ends a campaign by changing the destination; the printed sign never changes.</p>
<p><strong>What the trial page must answer in under a minute.</strong> The page should answer, in this order: what is included (for example, three classes and full gym-floor access for seven days), what it costs, what to bring (workout clothes, a water bottle, a towel, photo ID if required), whether to book or just turn up, and where to go on arrival. Anything else belongs one click deeper.</p>
<h2>Stage 2: Joining — the signup code at reception</h2>
<p>Once someone has tried the gym, the next friction point is joining — and this is where many gyms lose people they have already won: the prospect is at reception, interested, and then waits for a paper form or is told to \"sign up on the website later.\" Later usually means never.</p>
<p><strong>One code, three membership paths.</strong> A signup code at reception should open the membership page, not the homepage. It should show the plans side by side — for example, monthly rolling, off-peak, and class-only — with the price of each, what each includes, and a join button. A prospect comparing plans on their own phone at reception, where staff can answer questions, is far more likely to join than one who must remember to do it at home. Use a dynamic code: prices change and offers end. Dynamic also gives you scan statistics — if the code is scanned often but few people complete signup, the problem is the page, not the code.</p>
<p><strong>The induction booking, not just the sale.</strong> Joining is not finished when the payment goes through: a new member who never gets an induction uses three machines badly, feels out of place, and quietly stops coming. Put a second code beside the signup code — or on the confirmation page and welcome email — that books the induction, showing available times, the coach, and what it covers: a tour, safety basics, and a first workout plan. The same code works on a printed welcome card: \"Scan to book your induction — 30 minutes, and we will show you the gym.\"</p>
<h2>Stage 3: The first weeks — class schedules that never go stale</h2>
<p>New members depend on the class timetable more than anything else — it is the most changeable thing in a gym: classes move, fill up, get a cover instructor, or are cancelled at short notice. A printed timetable is out of date the moment it is pinned up.</p>
<p><strong>One code per studio door, not one code for the gym.</strong> The most common class-code mistake is a single code on the main timetable board that opens the whole gym schedule. A member outside the spin studio does not want to scroll through yoga, Pilates, and strength classes to find the spin class in front of them. Give each studio its own dynamic code, labelled with the room name and the action: \"Scan for today's spin classes and bookings.\" The code opens that room's classes only — today's sessions, instructor, remaining places, and a booking button. The page must show those four things and nothing else before the fold; if it asks for an account before showing the time, members will walk to the desk instead.</p>
<p><strong>Cancellations and cover instructors: where dynamic codes pay for themselves.</strong> A class code proves its worth on bad days: when an instructor calls in sick, the dynamic code already points at the live schedule, so members see the cover instructor automatically. A printed timetable would still show the original instructor, and the desk would spend the morning correcting people — the practical difference between dynamic and static in a gym: a sign that stays true versus one that quietly starts lying.</p>
<h2>Stage 4: The regular routine — trainer booking, lockers, and equipment</h2>
<p><strong>Personal-trainer booking: from wall card to booked session.</strong> Members often wonder who a trainer is before they book — specialties, experience, availability, and price. Asking a stranger about prices at the desk feels awkward, so many people simply never ask. A trainer wall card with a QR code removes that awkwardness: the scan opens their profile, specialties, available times, and a booking page. Keep each trainer's code dynamic: trainers change hours, take holidays, and leave, and a static link to a departed trainer's page is a dead end. With a dynamic code, the same card can point at a general personal-training page until a new card is ready. The profile should also state session length, price, whether the first session is a consultation, and the cancellation policy.</p>
<p><strong>Lockers and amenities.</strong> Every gym has instructions members only need at the exact moment they are stuck: how the lockers work, where the showers are, how to use the sauna, what the pool rules are. A code at the locker bank or changing-room entrance can open a short \"first-time here\" page: how to lock and unlock a locker, what to do if one jams, where lost property goes, and sauna or pool opening times. Static is genuinely fine here — locker instructions rarely change, and the destination needs no scan statistics. The exception: if the page includes pool or sauna times that change seasonally, make it dynamic, or the code will quietly give wrong times. Keep the page short: a member standing in a towel with wet hands wants three lines, not a three-page PDF.</p>
<p><strong>Equipment codes: form videos and fault reporting.</strong> A small code on a machine solves two familiar problems: members using a machine incorrectly, and broken equipment going unreported because nobody wants to hunt for staff. The code should open one of two things, and the label should say which: a short form video specific to that machine, or a short fault-reporting form. For form videos, keep the video short and specific to that machine — a member at a cable station needs seat adjustment, weight setting, and safe form, not a general workout video. Use a dynamic code so you can replace a video without reprinting every machine label. For fault reporting, keep the form minimal: machine name pre-filled, issue type (broken, needs cleaning, needs adjustment), optional photo, and optional contact detail. A long form will not be completed by a member mid-workout. Print equipment codes on waterproof vinyl or laminated labels, placed flat, away from moving parts and grip points.</p>
<h2>Stage 5: Staying and sharing — challenges, feedback, and bring-a-friend</h2>
<p>Retention is where gyms make their money — and where QR codes are most often wasted. The codes in this section work because they arrive at the right moment and ask for one small action.</p>
<p><strong>Fitness challenges: the 30-day challenge that runs itself.</strong> A 30-day challenge is the most natural fit for QR codes in a gym: it needs the same small action every day — log today's workout. The rule is one scan per visit: the member scans the challenge code once when they arrive, and that single scan logs one day — a second scan the same day does not count, so the streak means something. A challenge card or entrance poster carries the code that opens the challenge page, where members log each workout, see their own progress — days completed, days left, current streak — and check the leaderboard ranking everyone taking part. The leaderboard is what keeps people coming back after the novelty wears off.</p>
<p><strong>Member feedback: ask where the answer is fresh.</strong> Feedback codes fail when they ask at the wrong moment. A code at the entrance collects complaints about last week, when the memory has faded; one in the stretching area, or at the exit after a class, collects opinions while the experience is fresh. Keep the form to three questions: what went well, what could be better, and one optional contact detail. A member cooling down after a class will answer three questions, not fifteen. Make the code dynamic, so you can rotate questions without reprinting. If a code is scanned often but the form is rarely completed, the form is too long.</p>
<p><strong>Bring a friend and referrals: the code at the exit.</strong> The best moment to ask a member to bring a friend is on the way out, after a good workout or a good class — not on the way in, when they are thinking about their own session. Put a referral code at the exit, on a small card or the receipt: \"Bring a friend free next week — scan to send them a guest pass.\" The scan opens a page where the member sends the pass, and the friend receives a trial with the referring member's name attached. Referral offers change, so this is a dynamic code: one month a free week for a friend, the next a free class. One rule matters most: the page must work for the friend, not just the member. If the friend must create an account before seeing the offer, most will leave. Show the offer first, then ask for details.</p>
<p><strong>Reviews: ask at the high point, never pay for them.</strong> Reviews work like referrals — timing matters more than placement. The best moment is after a good class, a helpful induction, or a personal-training session that went well. A review code at the exit, on a receipt, or on a card handed over after a session opens your Google review page directly. Google's help page explains how to create a review link or QR code from your Business Profile, noting that review QR codes can currently only be generated in a computer browser, not on a mobile device. Keep the ask short and voluntary, and never offer a discount, a free item, or any other incentive for a review — Google treats incentives for reviews as fake engagement and strictly prohibits them. Reply to reviews, including critical ones, so future members can see feedback is read and acted on.</p>
<h2>Which code type for which job</h2>
<p>If the destination could change during the life of the printed sign, choose dynamic. If it will never change and you do not need scan data, static is fine. Most gym codes should be dynamic.</p>
<table>
<tr><th>Job</th><th>Static or dynamic</th><th>Why</th></tr>
<tr><td>Class schedule and booking</td><td>Dynamic</td><td>Timetables, instructors, and booking links change often</td></tr>
<tr><td>Membership signup and prices</td><td>Dynamic</td><td>Prices and plans change; offers end</td></tr>
<tr><td>Trial and guest pass</td><td>Dynamic</td><td>Each campaign has its own dates and terms</td></tr>
<tr><td>Personal-trainer booking</td><td>Dynamic</td><td>Trainers change hours, take holidays, and leave</td></tr>
<tr><td>30-day challenge</td><td>Dynamic</td><td>Each challenge has its own dates, rules, and leaderboard</td></tr>
<tr><td>Referral / bring a friend</td><td>Dynamic</td><td>Offers change by campaign</td></tr>
<tr><td>Feedback form</td><td>Dynamic</td><td>Questions rotate; you may replace the form</td></tr>
<tr><td>Equipment form video / fault report</td><td>Dynamic</td><td>Videos and forms are updated without reprinting labels</td></tr>
<tr><td>Locker and amenity instructions</td><td>Static</td><td>Rules rarely change; no scan data needed</td></tr>
<tr><td>Wi-Fi details</td><td>Static</td><td>Network name and password rarely change</td></tr>
<tr><td>Permanent opening information</td><td>Static</td><td>Location and basic contact details stay put</td></tr>
</table>
<p>With FreeQrly, static codes are free, need no sign-up, carry no watermark, never expire, and are generated entirely in the browser — nothing is uploaded and nothing is tracked. Dynamic codes need a free sign-in, and the free tier allows 20 — enough for a small gym's full set, with spares for challenges and campaigns. Pro at $9/month or $90/year adds only unlimited dynamic codes. All 17 QR code types are available in the free generator, and batch generation covers a code for every machine or trainer at once.</p>
<h2>Where each code goes in the building</h2>
<table>
<tr><th>Location</th><th>Code</th><th>What the member scans for</th><th>Watch out for</th></tr>
<tr><td>Window / outside</td><td>Guest-pass trial</td><td>Start a trial without coming in</td><td>Sun glare; code too small for pavement distance</td></tr>
<tr><td>Entrance</td><td>Check-in / challenge</td><td>Check in; log today's challenge workout</td><td>Queues blocking the sign; glare from glass doors</td></tr>
<tr><td>Reception</td><td>Membership signup; induction booking</td><td>Join; book an induction</td><td>Desk clutter hiding the stand</td></tr>
<tr><td>Studio doors</td><td>That room's classes</td><td>Today's classes and bookings for this room</td><td>A general timetable link that forces extra scrolling</td></tr>
<tr><td>Gym floor</td><td>Equipment form video; fault report</td><td>How to use this machine; report a fault</td><td>Cleaning spray, sweat, peeling edges; moving parts</td></tr>
<tr><td>Lockers / changing rooms</td><td>Locker instructions; feedback</td><td>How the lockers work; leave feedback</td><td>Codes placed where members are rushing or carrying bags</td></tr>
<tr><td>Exit</td><td>Referral; Google review</td><td>Bring a friend; leave a review</td><td>Asking on the way in instead of the way out</td></tr>
</table>
<h2>Print basics for a sweaty, busy building</h2>
<p>Gyms are harder on printed signs than offices: humidity, sweat, cleaning spray, sunlight, and touching hands wear a code down. Print on waterproof vinyl, laminated card, or acrylic, and avoid plain paper near the gym floor, changing rooms, or pool area.</p>
<p>Size follows distance: make the code at least one tenth of the scanning distance — about 3 centimetres wide at 30 centimetres, and about 10 centimetres wide for a poster scanned from a metre away. Go larger for wall and entrance signs.</p>
<p>Leave a clear quiet zone — the blank margin around all four sides — of at least four modules wide, and do not crop it away. Scanners use that margin to find the code's edges. Keep the code dark on a light background with strong contrast, keep the three corner finder patterns intact, and avoid coloured mood lighting, where phones struggle to read codes.</p>
<p>Test every printed code at its real location, from the real distance, in the real light, on more than one phone, before you print the full run. Print one proof at final size on the final material, scan it from the exact spot members will stand, and check it opens the correct page. Only print the batch after that proof passes.</p>
<h2>What the scan numbers can tell you</h2>
<p>Scan statistics are useful only if each placement has its own code: one code for the whole gym tells you nothing, while one code per placement tells you which parts of the building are working. Here is what a sample week might look like for the fictional \"Meridian Fitness\" gym — SAMPLE DATA, invented only to show the pattern.</p>
<table>
<tr><th>Placement</th><th>Scans in one sample week (SAMPLE DATA)</th><th>What it suggests</th></tr>
<tr><td>Entrance challenge code</td><td>214</td><td>The daily habit is working; the challenge is part of members' routine</td></tr>
<tr><td>Spin studio door</td><td>96</td><td>Strong demand; check whether classes are filling up</td></tr>
<tr><td>Reception signup code</td><td>41</td><td>Prospects are reaching reception; check how many complete signup</td></tr>
<tr><td>Yoga studio door</td><td>38</td><td>Lower than spin; check whether the sign is visible or the class times suit members</td></tr>
<tr><td>Equipment fault-report code</td><td>12</td><td>Low is normal — members only report when something is wrong</td></tr>
<tr><td>Locker-room feedback code</td><td>9</td><td>Very low; check the label and the form length before moving the sign</td></tr>
<tr><td>Window guest-pass code</td><td>7</td><td>Low, but each scan is a potential new member; check the offer wording</td></tr>
</table>
<p>Read the pattern, not the raw total. A fault-report code with 12 scans is not failing — it is used only when something breaks. A feedback code with 9 scans and a long form is failing: the members who scanned it were willing to give feedback, and the form lost them. A studio-door code with far fewer scans than its neighbour may be around a corner, or its label may not name the room.</p>
<h2>A rollout order that follows the member journey</h2>
<p>Start with the codes that remove the most desk work: the entrance check-in code, the main timetable code, and one equipment fault-report form. Then add the guest-pass code on the window, the signup code at reception, and the induction-booking code on the welcome card, then one code per studio door and one per trainer card. Finally, add the retention codes: the 30-day challenge poster, the feedback code in the stretching area, and the referral and review codes at the exit. These only work once the earlier codes are trusted — nobody scans a challenge poster in a gym whose class codes lead to dead pages. Review scan statistics weekly at first, then monthly, and update dynamic destinations whenever timetables, prices, trainers, or challenge dates change — a two-minute edit, not a reprint.</p>""",
  faq=[
  ("Should gym QR codes be dynamic or static?", "Use dynamic codes for anything that can change — timetables, prices, offers, trainer pages, guest passes, challenges, referral campaigns — because you can update the destination without reprinting. Use static codes only for destinations that will not change, such as Wi-Fi details or locker instructions. Most gym codes should be dynamic."),
  ("Can a QR code check members in by itself?", "No. A QR code opens a page; your membership or booking system records the visit and applies your access rules. A shared entrance code can open check-in, but individual access and payment status should come from your membership system, not a poster anyone can photograph."),
  ("How do I use a QR code for a 30-day fitness challenge?", "Put one dynamic code on the challenge poster or card. It opens the challenge page, where members log each day's workout, see their streak, and check the leaderboard. Keep logging to one tap, and make it dynamic so the next challenge can reuse the same poster."),
  ("How do I get members to book a personal trainer with a QR code?", "Put a dynamic code on each trainer's wall card, opening their profile, specialties, available times, and booking page, with session length, price, and cancellation policy. Keep it dynamic — trainers change hours, take holidays, and leave, and a static link to a departed trainer's page is a dead end when a member is ready to book."),
  ("What material should gym QR codes be printed on?", "Waterproof vinyl, laminated card, or acrylic, rather than plain paper — especially near the gym floor, changing rooms, or pool area. Paper curls and smudges in humid air, and a damaged code teaches members to ignore your other codes."),
  ("Can I track which gym QR codes get scanned?", "Yes, if you use dynamic codes and give each placement its own code. Scan statistics show which entrances, rooms, machines, and campaigns get the most use, so you can move, relabel, or retire codes based on evidence — give the spin and yoga studio doors separate codes, or you will never know which sign is working."),
  ],
 ),
  dict(
  slug="qr-codes-for-coworking-spaces",
  title="QR Codes for Coworking Spaces: The 10 Codes That Run the Whole Day | FreeQrly",
  desc="A coworking space needs about ten QR codes, each tied to one moment in a member's or visitor's day — getting in, getting online, booking a desk or a room, finding a package, joining an event, or reporting a broken printer.",
  h1="QR Codes for Coworking Spaces: The 10 Codes That Run the Whole Day",
  lede="a coworking space needs about ten QR codes, each tied to one moment in a member's day — getting in, getting online, booking a desk or room, finding a package, joining an event, or reporting a broken printer. Codes for things that never change (guest WiFi, house rules) can be static and printed once.",
  date="November 4, 2026", updated="November 19, 2026", dateModified="2026-11-19",
  datePublished="2026-11-04",
  mascot="scanner",
  body="""<p>Codes for things that change weekly (room availability, events, day-pass offers, feedback forms) should be dynamic, so the printed sign never needs reprinting.</p>
<h2>A day in the space: where the codes get used</h2>
<p>Follow one person through the building: Maya, a freelance designer, bought a day pass online last night — her first visit.</p>
<p><strong>8:30 — check-in.</strong> A stand by the door says <strong>\"Check in — scan, 30 seconds\"</strong>. The code opens a short form (name, host, arrival time); the confirmation gives her WiFi, desk area, and coffee location.</p>
<p><strong>9:00 — WiFi.</strong> A tent card on the desk cluster says <strong>\"Guest WiFi — scan to join\"</strong>. One scan and her phone offers to join. The network name is printed underneath, as a fallback.</p>
<p><strong>11:00 — meeting room.</strong> Each door has a code: <strong>\"Is this room free? Scan to check or book\"</strong>. She scans the quiet room, sees it free until 12:30, and books it — the code opened that room's availability page, not a general calendar. A smaller card on the table covers video-call setup.</p>
<p><strong>13:00 — events.</strong> The kitchen board has one code, <strong>\"This week at the space\"</strong>, opening the current calendar. The poster never changes; the page behind it does, every Monday.</p>
<p><strong>16:00 — parcel.</strong> Maya scans the mailroom shelf code, <strong>\"Collect a parcel — scan to confirm pickup\"</strong>, logging who collected what and when. Reception drops the paper list.</p>
<p><strong>18:00 — feedback.</strong> By the exit: <strong>\"How was today? 30 seconds\"</strong>. Four stars, one line, and she is gone.</p>
<p>Six scans, no queues, no passwords read aloud, no app installed. That is the test every code here has to pass: <strong>does it remove a question, a queue, or a search at the moment someone has it?</strong></p>
<h2>The 10-code starter set</h2>
<p>Most spaces do not need a code on every surface. They need the ten below, in roughly this order: arrival and connectivity first, then booking, then community and upkeep.</p>
<table>
<tr><th>#</th><th>Code</th><th>Where it lives</th><th>Static or dynamic</th><th>What it opens</th></tr>
<tr><td>1</td><td>Guest WiFi</td><td>Reception, meeting rooms, desk clusters</td><td>Static</td><td>WiFi join details</td></tr>
<tr><td>2</td><td>Visitor check-in</td><td>Reception door or stand</td><td>Dynamic</td><td>Check-in form</td></tr>
<tr><td>3</td><td>Day pass</td><td>Website, partner pages, reception poster</td><td>Dynamic</td><td>Day-pass page</td></tr>
<tr><td>4</td><td>Welcome guide and house rules</td><td>Reception, welcome pack</td><td>Static</td><td>House rules</td></tr>
<tr><td>5</td><td>Desk booking</td><td>Hot-desk area entrance</td><td>Dynamic</td><td>Desk availability and booking</td></tr>
<tr><td>6</td><td>Meeting-room booking</td><td>Each room door</td><td>Dynamic</td><td>Room availability and booking</td></tr>
<tr><td>7</td><td>In-room help</td><td>Meeting-room table</td><td>Static or dynamic</td><td>Video-call setup, report a fault</td></tr>
<tr><td>8</td><td>Events and workshops</td><td>Lounge, event board, kitchen</td><td>Dynamic</td><td>Events and registration</td></tr>
<tr><td>9</td><td>Mail and package pickup</td><td>Mailroom shelf or reception</td><td>Dynamic</td><td>Parcel confirmation and pickup log</td></tr>
<tr><td>10</td><td>Feedback and issue reporting</td><td>Exit, meeting rooms, kitchen, printer</td><td>Dynamic</td><td>One-minute feedback form</td></tr>
</table>
<p>A small space with one floor and three rooms can run on this set alone. A larger space adds copies — one room-booking code per room, one WiFi card per desk cluster.</p>
<h2>Static or dynamic: the one decision that decides your reprint budget</h2>
<p>A <strong>static code</strong> stores its destination inside the printed pattern. Once printed, it never changes — exactly right for information that will still be true next year. A <strong>dynamic code</strong> stores a short redirect instead, so you can change where it points without touching the printed sign. That is right for information that might change next week.</p>
<p>The rule of thumb: <strong>if the answer could change before the sign wears out, make it dynamic.</strong> The common mistake is printing forty static codes for pages that were always going to change, then reprinting all forty.</p>
<p>With FreeQrly, static codes are free, need no sign-up, carry no watermark, and never expire — and because they are generated entirely in your browser, nothing uploaded, nothing tracked. Dynamic codes are free after sign-in: the free tier allows 20 dynamic codes, editable after printing, recording scan statistics, with unlimited scans. Pro is $9 a month or $90 a year, and its only difference is unlimited dynamic codes. During the current limited-time offer, free dynamic codes are unlimited; after the offer ends, the free plan includes 20 dynamic codes.</p>
<p>One discipline matters for every dynamic code: keep the account you created it with, and a simple register — code, location, type, destination, last-checked date. That register stops a code from quietly pointing at last season's page.</p>
<h2>WiFi: the first code, and the one most often done wrong</h2>
<p>WiFi is usually the first code a space prints. A WiFi code stores the network name, security type, and password in a recognised text format, so a phone camera offers to join instead of asking the visitor to type every character. The usual format is <code>WIFI:T:WPA;S:network-name;P:password;;</code>, where <code>S</code> is the network name, <code>T</code> the security type, and <code>P</code> the password. Copy them exactly as on the router — one wrong character creates a code that looks perfect and never connects.</p>
<p>Before printing anything, split the networks. <strong>Do not put guests on the same network as staff systems, printers with sensitive documents, or internal tools.</strong> Set up a separate, isolated guest network first, then make the code for that network. In most small spaces, members and guests can share it; the split that matters is guest versus internal.</p>
<p>WiFi codes are the clearest example of a static code with a maintenance cost. The code itself never expires, but it stops working when you rotate the password or rename the network. Keep a short replacement list — reception, each meeting room, each desk cluster, every welcome pack — and update every copy the day you change the credentials. One old card left in a meeting room generates more questions than no card at all. Keep the network name printed beside the code as a fallback.</p>
<h2>Booking a desk, a day pass, or a meeting room: one system, three doors</h2>
<p>Booking fails in a coworking space in two familiar ways: a room looks empty but is booked, or booked but nobody arrives. Both come from the same cause — the person at the door cannot see whether the room is free. A code on the door fixes it, but only if it opens that room's live booking page, not a general calendar. Label it plainly, with the room name: \"Check or book the Quiet Room.\"</p>
<p>This is a dynamic-code job: availability changes by the hour, prices by the season, and a printed timetable is outdated before lunch. A dynamic code lets you change the booking link without reprinting every room sign.</p>
<p>The same logic covers desks and day passes, with one difference: <strong>keep \"Buy a day pass\" and \"Check in\" as two separate scans.</strong> A code on your website or a reception poster can open the day-pass page directly, with price, hours, and what is included visible before payment. At the door, a second code opens check-in — merging them creates a queue of confused people. Keep the check-in form short: name, host or purpose, arrival time.</p>
<p>Inside the room, a second, smaller code handles the next task: extend the booking, report a fault, or find video-call instructions. Keep the door code and the in-room code visually different, with different labels, so people do not scan the booking code when they need help with the screen. For rooms often used by guests, add the WiFi code to the table card. Keep a paper fallback at reception for the day the phone has no signal — a check-in code that fails during a busy event morning has not saved time.</p>
<h2>The mailroom: the code most spaces forget</h2>
<p>Mail and parcels are a quiet headache in any coworking space. Members get deliveries to the space address, drivers leave parcels at reception, and a slow chain begins: a note on a desk, a message in a chat channel, a parcel sitting unclaimed for a week.</p>
<p>A code on the mailroom shelf turns that chain into one scan. The member scans <strong>\"Collect a parcel — scan to confirm pickup\"</strong>, and the code opens a one-tap confirmation recording who collected what and when. Unclaimed parcels become visible — a shelf tag unscanned for a week is a parcel someone forgot.</p>
<p>The destination should be dynamic, since parcel systems change. Two details make it work: the confirmation page should show the member their own parcels only, never a list of everyone else's deliveries; and the code should sit at the shelf, not the front door. For heavy delivery volume, add a second code at reception for couriers: <strong>\"Delivering to a member? Scan for drop-off instructions\"</strong>.</p>
<h2>Events, workshops, and the community board</h2>
<p>A coworking event board has a short shelf life: workshops, socials, pitch nights, and member talks appear, fill, and disappear within days. A single dynamic code, <strong>\"This week at the space\",</strong> can point to the current calendar, so the poster, screen, or hallway sign never needs reprinting. When the week changes, only the destination changes. For a one-off event, a separate code on the flyer opens registration directly.</p>
<p>Keep the label specific enough to earn the scan: \"This week's workshops and socials\" beats a bare \"Events\". On a screen, avoid a code that moves in a rotating slideshow before people can scan it; a fixed poster beside the screen works better.</p>
<p>The community layer goes further than events. A member directory should help people find collaborators without making personal details public signage. The practical approach is a code opening a member-only directory or a short \"who does what\" page, rather than printing names, phone numbers, or email addresses on a wall. Members choose what they share and opt out without anyone reprinting a poster. Use a dynamic code so the directory link can move when the platform changes.</p>
<p>Community perks work the same way: a code near the coffee area or noticeboard can open current member offers without turning the wall into expired coupons. <strong>Label perks by benefit, not by partner name alone.</strong> \"Member perks this month\" tells a new member why to scan; a logo with no explanation does not.</p>
<p>For introductions, a personal code on a member's business card or desk card can still help — but keep it opt-in. FreeQrly offers 17 QR code types, plus batch generation and a logo in the center, so a member card, a room sign, and a reception poster share one visual style.</p>
<h2>When something breaks: feedback and issue reporting</h2>
<p>Feedback codes fail when they ask too much at the wrong moment. A code beside the exit, in a meeting room, or near the coffee machine should open a form taking less than a minute: one rating, one open question, and an optional contact field. If the form needs more detail, say so — \"Two-minute room feedback\" beats a bare \"Feedback\" sign.</p>
<p>The same form pattern covers issue reporting, where coworking codes earn their keep most quietly. A printer that jams, a meeting-room screen that will not connect, a phone booth door that will not lock — each is a small problem that grows when nobody reports it, because nobody knows who to tell. A code on the equipment itself — <strong>\"Printer not working? Scan to report it\"</strong> — opens a form that knows which printer it is, because the code is unique to that machine. The member types one line, and the report reaches whoever fixes it.</p>
<p>Use a dynamic code for feedback and reporting. <strong>Close the loop visibly:</strong> when feedback leads to a change — better lighting, a new room rule, a fixed printer — say so on the noticeboard. Members keep scanning only when it visibly changes something.</p>
<h2>Printer and amenity instructions: the code on the machine</h2>
<p>Every coworking space has equipment that confuses first-time users: the printer, the coffee machine, the podcast booth. The instructions are usually a laminated sheet nobody reads, or a verbal explanation from a member nearby.</p>
<p>A small code on the machine itself does the job better: it appears at the moment of confusion. The printer code opens a short page: connecting from a laptop or a phone, where the paper and toner live, what to do when it jams, and who to tell if it stays broken. The coffee machine code opens a 30-second guide and the cleaning routine.</p>
<p>These are mostly static-code jobs — printer instructions do not change weekly — but make them dynamic when the setup steps depend on a changing system, such as the printer's network address. Either way, keep the destination page short and visual: numbered steps, one photo of the buttons, no paragraphs.</p>
<p>One rule covers all equipment codes: put the code where the user's eyes already are — the control panel on a printer, above the buttons on a coffee machine. Print them on material that survives the location: laminated or vinyl near coffee and printers.</p>
<h2>What scan data tells a space manager</h2>
<p>Dynamic codes record scan statistics, and in a coworking space those numbers are an operations tool, not a marketing score: which room is hardest to book, which printer confuses people, which event board gets read.</p>
<p>Consider a sample week (SAMPLE DATA — illustrative numbers, not measured results): the Quiet Room door code is scanned 42 times, the Boardroom code 18 times, the printer-help code spikes to 25 scans on Monday, falling to 4 by Friday, and the event-board code peaks on Wednesday when the new week's calendar goes up. Each number is a prompt, not a verdict. The Quiet Room may need more available hours, or a clearer sign than the Boardroom's. A Monday spike on the printer code usually means the printer was reset over the weekend — worth a one-line reminder in the Monday message, not a new poster.</p>
<p>Look at the pattern, not the total. A code with zero scans for a month is either perfectly placed where nobody needs help — the welcome guide, for example — or invisible, broken, or pointing at something unwanted. Check the destination, stand where the code is, and scan it yourself.</p>
<h2>Print and placement: size, height, and material</h2>
<p>Size follows distance: make the printed code at least one-tenth as wide as the distance it will be scanned from. Treat 2 × 2 cm as a practical minimum for close-up use, and go larger for dense codes, poor light, or glossy surfaces.</p>
<table>
<tr><th>Placement</th><th>Typical scan distance</th><th>Minimum code width</th><th>Note</th></tr>
<tr><td>Desk tent card</td><td>25–40 cm</td><td>3 cm</td><td>Flat, visible from every seat</td></tr>
<tr><td>Meeting-room door sign</td><td>50 cm–1 m</td><td>5–10 cm</td><td>Beside the handle side</td></tr>
<tr><td>Reception stand</td><td>50 cm–1 m</td><td>5–10 cm</td><td>Eye level, one label per code</td></tr>
<tr><td>Mailroom shelf label</td><td>30–50 cm</td><td>3–5 cm</td><td>At shelf height</td></tr>
<tr><td>Lounge or event-board poster</td><td>1–2 m</td><td>10–20 cm</td><td>Beside the board</td></tr>
<tr><td>Exit or corridor sign</td><td>1–2 m</td><td>10–20 cm</td><td>One code only</td></tr>
</table>
<p>Height and angle matter as much as size. Place door and reception codes where a standing person can scan without crouching or stretching, keep desk codes flat and unobstructed, and avoid curved surfaces and codes behind glass that reflects the ceiling lights. Leave a quiet zone — a blank margin around the code — and print dark modules on a light background. Near printers and coffee machines, use laminated or vinyl stock; paper will not survive repeated wipe-downs.</p>
<p>If a code will not scan, do not simply print it bigger and hope. Work through size, contrast, quiet zone, damage, and destination. Keep it to one action per sign, and no more than three codes on a reception stand.</p>
<h2>A rollout plan: three weeks, not one big launch</h2>
<table>
<tr><th>Week</th><th>What to do</th><th>What \"done\" looks like</th></tr>
<tr><td>Week 1 — Arrival</td><td>Create the WiFi, check-in, day-pass, and welcome-guide codes. Print proofs, test them as a first-time visitor on iPhone and Android, and fix the labels first.</td><td>A stranger can arrive, check in, join WiFi, and find a desk unaided.</td></tr>
<tr><td>Week 2 — Booking</td><td>Add one room-booking code per meeting room, one desk-booking code per hot-desk area, and in-room help cards. Start the register.</td><td>Every bookable space has its own code.</td></tr>
<tr><td>Week 3 — Community and upkeep</td><td>Add the events, mailroom pickup, exit feedback, and printer and equipment codes.</td><td>Members can find events, collect parcels, and report a fault unaided.</td></tr>
</table>
<p>After week three, review scan statistics monthly and the register whenever passwords rotate, events end, prices change, or a form moves. That review is the difference between a space that feels effortless and one that fills with codes pointing at last season's pages. When the basics work, create the next batch with FreeQrly — static codes free with no sign-up, dynamic codes free after sign-in up to 20 on the free tier — and keep the design consistent across rooms with batch generation and PNG or SVG export. FreeQrly is available in 10 languages.</p>
<h2>Five mistakes that fill a space with dead codes</h2>
<ol>
<li><strong>One code for everything.</strong> A single code opening the homepage, booking, events, and feedback opens none well. One scan, one action, one label.</li>
<li><strong>Static codes for changing pages.</strong> The day-pass offer, event calendar, and booking link will all change; printing them static guarantees a reprint — or a dead code nobody replaces.</li>
<li><strong>Labels that describe the technology, not the outcome.</strong> \"Scan QR code\" tells nobody anything. \"Scan to join WiFi\" tells people why to bother.</li>
<li><strong>Codes where nobody stands still.</strong> A code on a rotating slideshow, a swinging door, or a corridor people walk past will never be scanned.</li>
<li><strong>No owner and no register.</strong> Codes without an owner become orphans. Give the register to one person — usually the community manager.</li>
</ol>
<p><em>Create the codes in this guide with FreeQrly: static QR codes are free with no sign-up, no watermark, and no expiry; dynamic codes are free after sign-in (20 dynamic codes on the free tier, unlimited with Pro at $9/month or $90/year), editable after printing, with scan statistics and unlimited scans. 17 QR code types, batch generation, a logo in the center, and 10 languages.</em></p>""",
  faq=[
  ("Should coworking WiFi use a static or dynamic code?", "Use a static code for the guest network details, because the network name and password are fixed until you rotate them. Rotating the password means replacing every printed copy that day, so keep a replacement list."),
  ("Should meeting-room codes be static or dynamic?", "Use dynamic codes. Availability, prices, and booking links change too often for a printed timetable, and a dynamic code lets you update the destination without reprinting."),
  ("How do I handle mail and package pickup with QR codes?", "Put a dynamic code on the mailroom shelf opening a one-tap pickup confirmation. It records who collected what and when. Show each member only their own parcels, never a list of everyone else's deliveries."),
  ("What should a printer QR code link to?", "A short, visual how-to page for that exact machine: how to connect, where paper and toner live, what to do when it jams, and how to report it. Put the code on the control panel, where the user's eyes already are."),
  ("Where should the WiFi code go in a coworking space?", "At reception, in meeting rooms, and at desk clusters, with a clear guest WiFi label. Keep guests on a separate, isolated network, and print the network name beside the code as a fallback."),
  ("What size should a printed coworking QR code be?", "Make it at least one-tenth as wide as the scanning distance, with 2 × 2 cm as a practical minimum for close-up use. Go larger for posters, poor light, glossy surfaces, and dense codes."),
  ("How do I stop coworking codes going out of date?", "Keep a register of every code — location, type, destination, last-checked date. Review it when passwords rotate, events end, prices change, or a form moves, and assign one owner — usually the community manager."),
  ("Do visitors need an app to scan a coworking QR code?", "In most cases, no. Modern phone cameras can scan a QR code and offer the next step, whether joining WiFi, opening a booking page, or opening a form. Keep a paper option at reception for visitors without a working phone."),
  ],
 ),
  dict(
  slug="qr-codes-for-breweries",
  title="QR Codes for Breweries: What a Guest Actually Scans, From the Door to the Fridge at Home | FreeQrly",
  desc="Put a QR code everywhere a guest has a question and a phone in their hand — what's pouring, what's in this beer, what's on tonight, what the food truck is serving, how to take it home.",
  h1="QR Codes for Breweries: What a Guest Actually Scans, From the Door to the Fridge at Home",
  lede="Put a QR code everywhere a guest has a question and a phone in their hand — what's pouring, what's in this beer, what's on tonight, what the food truck is serving, how to take it home. The only decision that really matters is which codes must stay editable after printing.",
  date="November 4, 2026", updated="November 19, 2026", dateModified="2026-11-19",
  datePublished="2026-11-04",
  mascot="qly-menu",
  body="""<p>Anything that changes weekly — the tap list, the event lineup, the food-truck schedule — needs a dynamic code you can update without reprinting. Anything that never changes — guest WiFi, the brewery story, a permanent tour stop — can be a static code.</p>
<p>A brewery is not a shop with a fixed catalogue: a keg kicks at 7 PM, a small-batch sour sells out before the food truck arrives, a band cancels and trivia takes its place. This guide follows one guest's night in the taproom, then one beer's life from brew day to the fridge at home.</p>
<h2>The taproom code map: every code, in one place</h2>
<table>
<tr><th>Where the guest is</th><th>What they scan</th><th>What it opens</th><th>Static or dynamic</th></tr>
<tr><td>Door or window</td><td>Tonight at the taproom</td><td>Tonight's taps, hours, and event</td><td>Dynamic</td></tr>
<tr><td>Bar top or table tent</td><td>Today's tap list</td><td>Live tap list with sold-out states</td><td>Dynamic</td></tr>
<tr><td>Table card</td><td>Rate this beer</td><td>Untappd page for the beer in their glass</td><td>Static or dynamic</td></tr>
<tr><td>Food-truck window</td><td>Tonight's food</td><td>The truck's menu and ordering page</td><td>Dynamic</td></tr>
<tr><td>Bar or till</td><td>Take it home</td><td>To-go cans, crowlers, and gift cards</td><td>Dynamic</td></tr>
<tr><td>Mug shelf</td><td>Join the mug club</td><td>Signup page with perks and member nights</td><td>Dynamic</td></tr>
<tr><td>Bill folder or takeout bag</td><td>Leave a review</td><td>Google review form</td><td>Static or dynamic</td></tr>
<tr><td>Any seat</td><td>Guest WiFi</td><td>WiFi login, no typing</td><td>Static</td></tr>
</table>
<p>Almost everything here is dynamic, because almost everything in a taproom changes. And every code needs a plain-language label — the label, not the code, earns the scan.</p>
<h2>Act one: the door — tonight's taps before they sit down</h2>
<p>The first scan happens before the guest orders anything. They are standing in the doorway, deciding whether this is the place for tonight, and the question is simple: what's pouring, and is anything happening? A code on the door, the window, or the A-board should answer exactly that — tonight's taps, today's hours, tonight's event — and nothing else.</p>
<p>This is a dynamic code: when trivia replaces a cancelled band, you update the destination, not the poster. One person per shift owns the update. A dynamic code removes the reprint, not the need to update.</p>
<h2>Act two: the bar — the tap list that never lies</h2>
<p>The tap list is why most breweries reach for QR codes first. A printed tap list is wrong the moment a keg kicks. Print the code once — on table tents, the bar top, a wall board, the flight paddle — and point it at a page showing every pouring beer with five things: name, style, ABV, pour sizes with prices, and a clear sold-out state. The sold-out state matters most: mark a kicked keg as sold out immediately, instead of deleting the beer silently. A guest who can see a beer is gone chooses another beer.</p>
<p>Here is that page for a fictional taproom, Northbridge Brewing. All names, prices, and numbers are fictional SAMPLE DATA.</p>
<table>
<tr><th>Tap</th><th>Beer</th><th>Style</th><th>ABV</th><th>Pour &amp; price (SAMPLE DATA)</th><th>Status</th></tr>
<tr><td>1</td><td>Northbridge Pale Ale</td><td>American pale ale</td><td>5.2%</td><td>12 oz — $6</td><td>Pouring</td></tr>
<tr><td>2</td><td>Northbridge Hazy IPA</td><td>Hazy IPA</td><td>6.4%</td><td>12 oz — $7</td><td>Pouring</td></tr>
<tr><td>3</td><td>Northbridge Oatmeal Stout</td><td>Oatmeal stout</td><td>6.0%</td><td>10 oz — $7</td><td>Sold out</td></tr>
</table>
<p>A rotating small batch is why the code must be dynamic: breweries that release a new experimental beer every few weeks often give it a batch number, and the tap-list page carries the story of what went into it and how long it will last. The flight paddle works the same way on a smaller scale: a code on the paddle can open the tasting notes for exactly the four beers on it.</p>
<h2>Act three: the glass in their hand — Untappd and the rating moment</h2>
<p>Nobody rates a beer in the abstract. They rate the glass in front of them, in the first few sips, while the impression is fresh. That is the moment a QR code should catch — and Untappd is where most of that rating happens. A small code on the table card, flight card, or coaster can open the Untappd page for the exact beer the guest is drinking, so checking in takes one scan instead of a search. One code per beer is the right granularity: a guest drinking the hazy IPA should land on the hazy IPA's page, not the brewery's general profile.</p>
<p>Three rules keep this honest. <strong>Ask for the check-in, not for a score.</strong> \"Rate this beer on Untappd\" is a fair ask; asking for five stars, or only handing the card to guests who are smiling, is not. <strong>Do not pay for ratings.</strong> No free pour, discount, or prize draw entry in exchange for a rating — bought praise is noise. <strong>Read the low scores like a brewer.</strong> If the same complaint shows up three times — too sweet, too thin, over-carbonated — that is the most useful feedback the taproom will produce all month. Put the code on the flat card next to the glass, not on curved glass that will not scan.</p>
<p>A dynamic code behind each beer also shows which beers guests look up, not just which ones sell — treat those counts as a trend over weeks, not a verdict on one night.</p>
<h2>Act four: the table — event nights that fill the room on a Tuesday</h2>
<p>A taproom's hardest problem is not Friday. It is Tuesday. Event nights exist to solve Tuesday, and a QR code exists to make the event findable after the poster goes up. Trivia, live music, and new-release nights each need a slightly different code, because each asks the guest to do a different thing. A <strong>trivia</strong> code opens the night's details — start time, team size, how to join — and, once the night starts, the answer sheet or score form. A <strong>live music</strong> code opens the artist, the set time, and the cover charge. A <strong>new-release night</strong> code opens the release itself — what the beer is, what it costs, whether cans are available — and a pre-order link turns a tasting into a take-home sale.</p>
<p>A week of event nights for a fictional taproom (all details fictional SAMPLE DATA):</p>
<table>
<tr><th>Night</th><th>Event</th><th>What the code opens</th><th>What changes week to week</th></tr>
<tr><td>Tuesday</td><td>Trivia</td><td>Tonight's sign-up and answer form</td><td>Questions, team size, start time</td></tr>
<tr><td>Thursday</td><td>Live music</td><td>Artist page and set times</td><td>Artist, cover charge, start time</td></tr>
<tr><td>Friday</td><td>New-release night</td><td>The release page and can pre-orders</td><td>The beer itself, can availability</td></tr>
</table>
<p>One code per event, not one code for all events: a poster saying \"Trivia this Thursday\" should open this Thursday's trivia. When the night ends, point the code at the next event, so the square on the wall never goes stale.</p>
<h2>Act five: the truck outside — food-truck tie-ins and pairings</h2>
<p>Many taprooms have no kitchen. They have a truck, or a rotation of trucks, parked outside — a second menu that changes even faster than the tap list. The guest's question is always the same: what is that truck serving, and what beer goes with it? A code at the door, on the table tent, and on the truck's window should open tonight's food menu with an ordering link, if the truck takes orders by phone. This is a dynamic code, updated every time the truck changes.</p>
<p>The pairing note is the part worth writing properly: a short line under each food item naming the beer it suits. Match intensity first, then complement, contrast, or cut richness with carbonation and bitterness. For a fictional taproom with a rotating truck (SAMPLE DATA):</p>
<table>
<tr><th>Tonight's truck dish (SAMPLE DATA)</th><th>Pair it with</th><th>Why, in one line</th></tr>
<tr><td>Fried chicken sandwich</td><td>Northbridge Pale Ale</td><td>Bitterness and carbonation cut the fry</td></tr>
<tr><td>Smoked brisket plate</td><td>Northbridge Oatmeal Stout</td><td>Roast meets roast</td></tr>
<tr><td>Spicy pork tacos</td><td>Northbridge Hazy IPA</td><td>Sweet malt softens the heat</td></tr>
<tr><td>Chocolate brownie</td><td>Northbridge Oatmeal Stout</td><td>Dark beer, dark dessert</td></tr>
</table>
<p>The pairing page lives behind the same dynamic code as the truck menu, so when the truck changes, one update changes both.</p>
<h2>Act six: last call — to-go orders, cans, and gift cards</h2>
<p>The last scan of the night is the one that makes money after the guest leaves. A guest who loved a beer wants to take it home, and the moment to ask is while they are still holding the glass — not the next morning, when they have forgotten the name. A code on the bar, on the till, and on the takeout bag should open the to-go page: which cans and crowlers are available tonight, what they cost, and how to order. To-go must be dynamic: can availability changes daily. Keep the page short: beer, size, price, order button.</p>
<p>Gift cards deserve a code of their own, on the merch shelf and the takeout bag. The buyer is not the drinker, and needs to know what the card covers before paying: amounts, what it can be used for, and whether it expires. Crowlers — large cans filled and sealed at the bar — are the to-go item most worth a code: a crowler has no label beyond what the bar writes on it, so a code on the crowler can carry the beer's name, style, ABV, tasting notes, and the date it was filled.</p>
<h2>The beer after it leaves: merch that keeps working</h2>
<p>Match the destination's lifespan to the item's lifespan: a <strong>can, drunk within weeks</strong>, can point to that specific release — its tasting notes, its story, the food it pairs with. A <strong>glass or hoodie, used for years</strong>, should point to something durable — the homepage, the online shop, or the events page, kept current through a dynamic code. A glass that points at a release from two years ago advertises a dead beer. A <strong>gift card</strong> should point to the gift-card page; a <strong>sticker</strong> to the brewery story or tap list.</p>
<p>One clear code with a plain label beats three unexplained squares. On a can, leave the legally required label information on the label itself and let the code add detail. On a shirt, put the code where it can be scanned flat, not across a seam, and test it on the finished garment — fabric moves, and a code printed across a fold will not scan.</p>
<h2>Regulars and the mug club: loyalty without an app</h2>
<p>Mug clubs live or die on friction. The classic version — a numbered mug on a shelf and a paper list behind the bar — works until it grows, and then it becomes a chore for staff and a mystery for members. A QR code does not run the club, but it removes the two most common friction points: joining, and knowing what members get. Put a code on the bar, the mug shelf, and the member card that opens one page: how to join, what membership includes, member nights, and how to claim a perk.</p>
<p>Signup has to be where the regular already is, at the moment they are enjoying the beer. A signup form behind a code on the back of a coaster — something a guest keeps rather than throws away — works because the guest finds it in their hand at exactly the right time. A dynamic membership page lets you update perks and prices without reprinting. Keep the QR code as the front door, not the whole system: it should get a guest to signup or a perk in one scan, not demand an app download.</p>
<h2>Reviews at the right moment — and the line not to cross</h2>
<p>A QR code makes leaving a review easy: instead of asking a guest to search for your name and find the review button, a scan takes them directly to the review form. The link comes from your Google Business Profile (Read reviews, then Get more reviews). Put the code on the bill folder, the takeout bag, or a small table card — never pushed at a guest mid-meal. Word it plainly — \"Share an honest review on Google\" — and ask every guest, not only those who praised the beer.</p>
<p>The line matters. Google prohibits incentives in exchange for reviews, and also prohibits asking only happy customers. Never offer a discount, a free pour, or a prize for a review, and never ask for a particular star rating or wording. An honest review saying the stout was too thin tells you what to fix; ten bought five-star reviews tell you nothing.</p>
<h2>The wet, dim, loud reality: printing a code that still scans</h2>
<p>A taproom is a hard place for a QR code: dim light, condensation, greasy hands, curved glasses, guests scanning at arm's length or across a bar. The rule of thumb is 10:1: make the code at least one tenth as wide as the scan distance. A code read from 25 centimetres should be about 2.5 centimetres wide; a poster read from 3 metres needs about 30 centimetres. Never go below about 2 by 2 centimetres in print, and make denser codes larger.</p>
<table>
<tr><th>Placement</th><th>Scan distance</th><th>Minimum code width</th><th>Taproom hazard to beat</th></tr>
<tr><td>Coaster or flight card</td><td>20–30 cm</td><td>2–3 cm</td><td>Condensation rings, wet hands</td></tr>
<tr><td>Table tent or menu</td><td>30–50 cm</td><td>3–5 cm</td><td>Low light, clutter, leaning glasses</td></tr>
<tr><td>Wall poster or window</td><td>1–2 m</td><td>10–20 cm</td><td>Glare from glass and sun</td></tr>
</table>
<p>Four more rules. <strong>Leave a quiet zone:</strong> a blank margin at least four modules wide on all four sides. <strong>Print dark on light, and prefer matte:</strong> gloss and foil reflect light straight into the camera. <strong>Print for water:</strong> paper tents will not survive wipe-downs and spills, so use vinyl or polyester stock, or laminate with a sealed edge, and pigment-based or laser printing rather than dye-based ink, which smears when wet. <strong>Export sharp, test real:</strong> export SVG where your printer accepts it, or PNG at 300 pixels per inch, and test a proof at real size with an iPhone and an Android phone, in the real lighting. A dynamic code can rescue a wrong destination after printing; it cannot rescue a code that is too small, too low-contrast, or physically damaged.</p>
<h2>The one decision that decides your reprint bill: static or dynamic</h2>
<p>A static code stores its data directly in the pattern itself. Once printed, that data does not change. A dynamic code stores a short redirect instead, so the destination can be edited without replacing the printed pattern, and scans can be counted. The test: <strong>could you replace every copy of this code if the destination changed tomorrow?</strong> If not, print a code whose destination can change.</p>
<table>
<tr><th>If you print…</th><th>…where the destination changes</th><th>The cost of the mistake</th></tr>
<tr><td>Static</td><td>Tap list, event page, truck menu, to-go page</td><td>Reprinting every tent, coaster, and poster</td></tr>
<tr><td>Dynamic</td><td>WiFi login, brewery story, permanent tour stop</td><td>A small account to maintain for a page that never changes</td></tr>
<tr><td>Static</td><td>WiFi, history, tour route</td><td>No mistake — the right tool, nothing to expire</td></tr>
<tr><td>Dynamic</td><td>Tap list, events, releases, mug-club perks</td><td>No mistake — the code survives every change behind it</td></tr>
</table>
<p>Printing dynamic where static would do costs a little maintenance; printing static where dynamic was needed costs a reprint run. When in doubt, choose dynamic.</p>
<p>With FreeQrly, static codes are free, need no sign-up, carry no watermark, and never expire — generated entirely in your browser, so nothing is uploaded or tracked. Dynamic codes are free to create after sign-in: editable after printing, with scan statistics and unlimited scans. The free tier allows 20 dynamic codes, which covers the taproom map above several times over; Pro is $9 a month or $90 a year, and its only difference is unlimited dynamic codes. During the current limited-time offer, free dynamic codes are unlimited; after the offer ends, the free plan includes 20 dynamic codes. You can also generate codes in batches, add your logo to the centre, and work in 10 languages, across 17 QR code types.</p>
<h2>A rollout plan for one brewery: four weeks, no big print run</h2>
<p>Keep each week's print run small until the codes are proven. <strong>Week 1 — the tap list:</strong> one dynamic code for the live tap list, on table tents and the bar top. <strong>Week 2 — the door and events:</strong> a dynamic code for tonight's event page on the door poster, starting with Tuesday trivia. <strong>Week 3 — the glass and the truck:</strong> a rating code for each pouring beer, a dynamic code for the food-truck menu, and the to-go page code at the till. <strong>Week 4 — the regulars and the review:</strong> the mug-club signup code, the review code, and the WiFi code where guests sit down.</p>
<p>Then watch the scan counts for a month: codes that get scanned earn better placement; codes that don't get removed. Keep a list of your codes — where each is printed, what it points to, static or dynamic — so one person can update the right destination in minutes. Fewer, clearer codes beat a wall of squares guests learn to ignore. Print once, update often, and let the beer do the rest.</p>""",
  faq=[
  ("Should a brewery tap list use a dynamic or a static QR code?", "Dynamic. Tap lists, prices, and sold-out states change constantly, and a dynamic code lets you update the linked page without reprinting. A static code would need a full reprint every time a keg kicks."),
  ("What should a tap-list page show for each beer?", "Name, style, ABV, pour sizes with prices, and a clear sold-out state. Mark a kicked keg as sold out immediately, rather than deleting the beer silently."),
  ("Do I need a different QR code for each beer?", "Not for the tap list — one code that opens the full list is simpler. Use a separate code per beer only where one beer genuinely needs its own page, most commonly its Untappd rating page or a limited-release page."),
  ("Can a QR code take to-go and gift-card orders?", "Yes. A code at the bar or till can open a to-go page with tonight's cans, crowlers, and prices — that one must be dynamic, because can availability changes daily. A code on the merch shelf or takeout bag can open the gift-card page, which rarely changes, so a static code works for that one."),
  ("Can I offer a free drink for a Google review?", "No. Google prohibits incentives in exchange for reviews and selectively asking only happy customers. Ask every guest for an honest review, never request a particular star rating or wording, and never offer a discount, a free pour, or a prize for a review."),
  ("How big should a QR code be on a coaster or table tent?", "Use the 10:1 rule: make the code at least one tenth as wide as the scan distance — about 2 to 3 centimetres for a coaster scanned from 20 to 30 centimetres, and never below about 2 by 2 centimetres in print."),
  ("How do I make a taproom QR code survive spills and condensation?", "Print on vinyl or polyester stock, or laminate with a sealed edge, and use pigment-based or laser printing rather than dye-based ink, which smears when wet. Prefer matte over gloss, keep a four-module quiet zone, and test a proof at real size with an iPhone and an Android phone before the full run."),
  ("Which brewery QR codes can be static?", "Anything whose destination will never change: the guest WiFi login, the permanent brewery-history page, and a fixed tour route. Static codes are free with FreeQrly, need no sign-up, carry no watermark, and never expire. When in doubt, choose dynamic."),
  ],
 ),
  dict(
  slug="qr-codes-for-food-trucks",
  title="QR Codes for Food Trucks: The Truck Moves Every Day — Your Printed Codes Should Keep Up | FreeQrly",
  desc="Use dynamic QR codes for everything that changes — today's location, today's menu, today's prices — and static codes only for things that never change, like your homepage.",
  h1="QR Codes for Food Trucks: The Truck Moves Every Day — Your Printed Codes Should Keep Up",
  lede="A restaurant prints a menu board once and it stays true for a season. A food truck prints one on Monday, and by Tuesday the truck is in a different car park, the pork belly has sold out, and the board is already wrong.",
  date="November 4, 2026", updated="November 19, 2026", dateModified="2026-11-19",
  datePublished="2026-11-04",
  mascot="qly-menu",
  body="""<p>Use dynamic codes for everything that changes — today's location, today's menu, today's prices — and static codes only for things that never change, like your homepage. A dynamic code can be re-aimed at a new web page after printing, so the sign on the side of your truck stays correct every day. With FreeQrly, static codes are free with no sign-up and never expire, and dynamic codes are free after sign-in — 20 on the free tier, unlimited on Pro at $9 a month or $90 a year. During the current limited-time offer, free dynamic codes are unlimited; after the offer ends, the free plan includes 20 dynamic codes.</p>
<p>The truck moves, the print does not, so the code in between has to do the moving.</p>
<h2>The daily location change is the problem</h2>
<p>Take the week of a fictional truck, \"Dumpling House\":</p>
<table>
<tr><th>Day</th><th>Where the truck is (SAMPLE DATA)</th><th>Hours (SAMPLE DATA)</th><th>What changes behind the codes that day</th></tr>
<tr><td>Monday</td><td>Office park, Northgate</td><td>11:00–14:00</td><td>Lunch menu only; no evening service</td></tr>
<tr><td>Tuesday</td><td>Riverside farmers' market</td><td>09:00–15:00</td><td>Market special; two items off</td></tr>
<tr><td>Wednesday</td><td>University campus, South Lawn</td><td>11:00–19:00</td><td>Student discount; late service</td></tr>
<tr><td>Thursday</td><td>Brewery courtyard, Hop Lane</td><td>16:00–22:00</td><td>Evening menu; beer pairings</td></tr>
<tr><td>Friday</td><td>Downtown food-truck rally</td><td>11:00–21:00</td><td>Rally-only combo; event prices</td></tr>
<tr><td>Saturday</td><td>Wedding catering, private venue</td><td>Closed to the public</td><td>Page shows \"closed today — see you Sunday\"</td></tr>
<tr><td>Sunday</td><td>Lakeside park, East Gate</td><td>10:00–16:00</td><td>Family menu; kids' portion</td></tr>
</table>
<p>Seven days, five public locations, three different menus, one private booking, and a Saturday closed to walk-up customers. Now imagine every printed sign pointing at a fixed web address. The Monday office workers scan the code on Wednesday and land on Monday's office-park address; the customer who loved the dumplings at the market drives to the office park on Thursday because that is where the flyer says the truck is — and the truck is at a brewery six miles away.</p>
<p>That is what a fixed printed code does when the business it advertises changes location every day. A restaurant can afford a printed code that points at one address forever; a food truck cannot, because the address is the one thing that is never the same twice. So the location question comes first: if a customer cannot find the truck today, nothing else matters.</p>
<h2>What \"dynamic\" means when your address changes daily</h2>
<p>A static code bakes its destination into the printed pattern: if the address changes, the pattern is wrong, and the only fix is a reprint. A dynamic code points at a short redirect you control — change the destination in your dashboard and every printed copy, on the truck, the bags, and last month's flyers, follows instantly.</p>
<p>For a fixed shop, that is a convenience; for a food truck, it is the difference between a sign that works and a sign that lies. The board on the truck can stay up for a year while the destination behind its code changes every morning — and again at lunchtime if a pitch is rained off.</p>
<p>Make it a morning routine: before the truck rolls out, spend two minutes checking that the schedule page leads with today, the menu marks sold-outs and shows the special, and the order-ahead code opens the right page. With a static code, the same morning means reprinting the board, the queue sign, and the flyers — or accepting that the print is wrong.</p>
<p>FreeQrly makes the routine cheap. Static codes are genuinely free: no sign-up, no watermark, generated entirely in your browser, and they never expire. Dynamic codes are free to create after sign-in, stay editable after printing, and come with scan statistics and unlimited scans. The free tier allows 20 dynamic codes; Pro ($9 a month or $90 a year) changes exactly one thing — the number becomes unlimited.</p>
<p>One discipline comes with dynamic codes: they depend on the account that created them. Keep that login safe and reachable by whoever runs service that day — the morning routine dies the first time the owner is sick and nobody else can log in.</p>
<h2>The \"Find us today\" code: the most important code on the truck</h2>
<p>If you print only one code, print this one — it answers the question every food truck hears most: \"Where are you today?\"</p>
<p>Point a dynamic code at your schedule page — one page that always leads with today and tomorrow — and put it everywhere a customer might meet you after you have left: the truck side, the bag, the cup, the receipt, the flyer. The page has one job: answer three things in under five seconds for a stranger.</p>
<ul>
<li><strong>Where are you today, exactly?</strong> Place name, street address, and a landmark (\"next to the library steps\"). A postcode alone is not enough at a market, where five trucks share one.</li>
<li><strong>When are you there?</strong> Opening time, closing time, and when you stop serving — often earlier than when you pack up. State both.</li>
<li><strong>What if it changed?</strong> If a pitch is cancelled or rained off, the schedule page is the first thing you update, before any social post. The code on last week's flyer still leads here, so the flyer is never wrong.</li>
</ul>
<p>Do not point this code at a map pin for a single past pitch: a pin looks authoritative long after you have driven away, and a customer who follows it to an empty car park will not give you a second chance. Do not point it at a social media profile either: a feed buries today's location under yesterday's photos within hours.</p>
<p>The schedule page also earns its keep on days you are not serving the public: Dumpling House's Saturday is a private wedding, and the page says so — \"Closed to the public today, back at Lakeside Park on Sunday, 10:00–16:00.\" A closed day handled well is a customer kept.</p>
<h2>The menu code that survives sold-outs</h2>
<p>The menu code is the second code to print. It is not there to show a beautiful menu — it is there to show today's menu to a hungry person in a queue with one hand free and sixty seconds to decide. So the page behind the code matters more than the code itself:</p>
<ul>
<li><strong>Today's items first.</strong> The full menu can live further down, but the top is today: what is on, what is off, the special.</li>
<li><strong>Sold out means marked, not deleted.</strong> When the pork belly runs out at 13:00, mark it \"Sold out\" rather than deleting it: deleting confuses the customer who saw it on the board five minutes ago; marking tells the truth and nudges them to the next choice.</li>
<li><strong>Prices, allergens, and dietary notes in plain language.</strong> Put the price next to the item, every time — a queue is no place to guess whether the dumplings contain shellfish.</li>
<li><strong>No downloads, no pinching, no sign-in.</strong> If your menu is a PDF, it must open in the browser and show the first page immediately, on a phone, on mobile data — if it forces a download, half your queue gives up. If it lives as a social media post, it slides down the feed and is unfindable by tomorrow. A page on your own site, or your ordering platform's menu page, is the right home, and a dynamic code lets you swap it without reprinting.</li>
</ul>
<p>Do not print a separate menu code for every day of the week. One menu code, updated daily, beats seven codes nobody can tell apart.</p>
<h2>Ordering from the queue: let waiting time do the work</h2>
<p>A queue outside a food truck is good news until it starts turning people away. The person at the back of a twenty-person line is wondering how long this will take — and every minute without information makes leaving likelier. An order-ahead code gives them something useful to do with the wait: browse, choose, pay, and collect at the window when their name or number is called.</p>
<p>The code does not take the order; it removes the steps between a hungry person and the ordering page you use. So put it at the back of the queue, not only at the window — by the time a customer reaches the window, the ordering opportunity is gone. Put it on the queue sign, a standing board halfway down the line, and the menu board, with a label that promises the benefit: \"Order ahead from the queue — skip the wait at the window.\"</p>
<p>Three details make or break order-ahead. <strong>Say how pickup works</strong>, on the sign and on the page — order number, name called out, or a text when ready; pick one and stick to it. <strong>Say how long the wait is, honestly</strong>: at busy times, put the current wait on the ordering page or the queue sign. <strong>Keep window ordering open</strong>: a customer without phone battery or mobile data, or who wants to talk to a human, should still be able to order at the window.</p>
<p>Test the whole journey yourself, on mobile data, from the back of your own queue — and at the rally, not just the quiet weekday pitch, where the queue is longest and the signal is worst.</p>
<h2>Turning one visit into the next visit: loyalty and social follow</h2>
<p>A food truck's hardest marketing problem is not the first visit. It is the second: the truck moves, the customer forgets, and next time they go to the place they can find. Loyalty and social follow codes close that gap.</p>
<p><strong>Loyalty without an app.</strong> Nobody wants to install an app in the middle of a food queue, and a loyalty scheme that demands one will be ignored. A code that opens a simple sign-up — an email or phone form, a stamp-card page, or your existing loyalty platform — asks for almost nothing and gives the customer a reason to return. Keep the reward simple enough to state in one line: \"Buy nine, get the tenth free.\" A points scheme that needs a paragraph of explanation is homework, not loyalty. Collect only what you need to recognise the customer next time, state the reward on the sign, and place the code where the customer is already satisfied and unhurried: the pickup window, the receipt, the bag — not the back of the queue.</p>
<p><strong>Social follow, done once and done right.</strong> A code that opens your Instagram or TikTok profile has one job: turn a one-time eater into a follower who sees tomorrow's location post. Put it on the bag and the receipt, with a reason, not just a logo: \"Follow us to see where we are tomorrow.\" Keep it to one platform per code — a page of six social icons forces a choice, and most will choose none.</p>
<p>Do not combine loyalty and social into one \"follow and join\" code. The customer who wants the loyalty stamp and the one who wants to follow you on Instagram are doing two different things, and one code serving both serves neither well.</p>
<h2>Reviews and catering: the codes that work while you drive away</h2>
<p>Both belong on packaging, because packaging is the only part of the truck that travels home with the customer.</p>
<p><strong>Reviews at the moment of maximum happiness.</strong> The best time to ask is when the food is in the customer's hands and they are pleased with it. A code opening your Google review form directly turns that moment into one scan. Get the direct link from your Google Business Profile and place the code at the pickup window, on the receipt, and on the bag.</p>
<p>Ask everyone the same way, once. Never offer anything in exchange for a review, and never ask only the customers you expect to be happy — review platforms treat incentives and selective asking as manipulation. One visible code plus one spoken, voluntary ask is enough. A static code is fine: a Google review link rarely changes. Use dynamic if you want scan counts per placement.</p>
<p><strong>Catering: turn a festival crowd into future work.</strong> Festivals and markets are where catering enquiries happen, and they happen in a hurry: an organiser tastes your food at a rally, has a company party in three weeks, and wants to capture the idea before the crowd carries them away. A catering code opening a short form — date, location, guest numbers, contact detail — lets them do it in under a minute, on a phone.</p>
<p>Keep the form short enough to finish standing up; every extra field is an enquiry you will never receive. Say when you will reply — \"We reply within one working day\" — and mean it. Print the catering code separately, labelled \"Catering and private events — scan to enquire,\" as a dynamic code, so the printed cards keep working if your form moves. Put it where organisers stand: the festival banner, the business cards at the window, the flyers — not buried on the menu board.</p>
<h2>What goes where: a placement map for the whole truck</h2>
<p>A code on the truck and a code on packaging look identical, but they work at different moments: the truck code is scanned by someone standing in front of you, deciding now; the packaging code is scanned later, at home, by someone who has already eaten and may want to find you again or book you.</p>
<table>
<tr><th>Placement</th><th>Code</th><th>What the customer gets</th><th>Words to print beside it</th></tr>
<tr><td>Back of the queue / queue sign</td><td>Order ahead</td><td>The ordering page, to browse while waiting</td><td>\"Order ahead from the queue — skip the wait at the window\"</td></tr>
<tr><td>Menu board</td><td>Today's menu</td><td>Today's items, prices, sold-out marks</td><td>\"Scan for today's menu\"</td></tr>
<tr><td>Side of the truck</td><td>Find us today</td><td>This week's locations and hours</td><td>\"Where are we this week? Scan to find us\"</td></tr>
<tr><td>Serving window</td><td>Loyalty sign-up</td><td>The loyalty form and the reward</td><td>\"Buy nine, get the tenth free — join here\"</td></tr>
<tr><td>Pickup window</td><td>Google reviews</td><td>The review form, one tap from done</td><td>\"Enjoyed it? Scan to review us\"</td></tr>
<tr><td>Cups, bags, and boxes</td><td>Find us today + reviews</td><td>Tomorrow's location, or the review form</td><td>\"Find us again — scan for this week's locations\"</td></tr>
<tr><td>Receipts and flyers</td><td>Reviews + catering</td><td>The review form, or the catering form</td><td>\"Catering? Scan to enquire\"</td></tr>
</table>
<p>Two rules govern the table. Never crowd one sign with five codes, and never print a code without a label saying what the customer gets for scanning it — if you cannot write that sentence, the code does not belong there.</p>
<h2>Printing for a vehicle that lives outdoors</h2>
<p>A food truck is a moving billboard that gets rained on, sun-bleached, and bumped by trolleys. Its codes fail for ordinary, fixable reasons: too small, a crowded margin, low contrast, glare, or a faded surface.</p>
<p><strong>Size is a distance decision, not a design decision.</strong> As a rule of thumb, never print smaller than 2 by 2 cm, and make the code at least one-tenth as wide as the scanning distance: a cup code scanned from 50 cm needs to be around 5 cm wide; a truck-side code scanned from 5 metres, around 50 cm. When in doubt, print larger — a bigger code costs almost nothing, a reprint costs the whole run.</p>
<p><strong>The quiet zone is not decoration.</strong> The blank margin around the code — at least four modules wide on all four sides, in the same light colour as the background — is how a phone finds the edges of the pattern. Text, borders, and logos must stay outside it, or a perfect-looking code will not scan. Keep the code dark on a light background, and keep the three corner squares uncovered.</p>
<p><strong>Materials matter.</strong> Use vinyl or laminated stock, a matte finish where sunlight or spotlights cause glare, and a flat panel, not a curved surface. Proof it at final size on the final material, scan it with more than one phone in daylight and dim light, and check it again after rain and cleaning. A code that scans only sometimes is broken.</p>
<p>Export properly and keep the files: SVG, which scales without blur, or a high-resolution PNG — never a low-quality JPEG. Keep each export labelled by placement, so a damaged sign can be reprinted exactly. FreeQrly exports PNG and SVG, supports batch generation, and lets you place your logo in the centre of the code, as long as it stays small and the corner squares stay clear.</p>
<h2>Your first six codes: a starter set you can print this week</h2>
<p>Start with six, each with one job; add more only once these are working and labelled well.</p>
<table>
<tr><th>Code</th><th>Static or dynamic</th><th>Why this choice</th></tr>
<tr><td>Find us today (schedule page)</td><td>Dynamic</td><td>The location changes daily; the print must not</td></tr>
<tr><td>Today's menu</td><td>Dynamic</td><td>Items sell out and specials change daily</td></tr>
<tr><td>Order ahead</td><td>Dynamic</td><td>The ordering page may move; scan counts show if the queue sign works</td></tr>
<tr><td>Loyalty sign-up</td><td>Dynamic</td><td>The form or reward may change with the season</td></tr>
<tr><td>Google reviews</td><td>Static</td><td>The review link rarely changes</td></tr>
<tr><td>Catering enquiries</td><td>Dynamic</td><td>The form may move; printed cards must keep working</td></tr>
</table>
<p>Six codes, and only one static — the honest ratio for a business whose location, menu, prices, and specials all change daily. The free tier's 20 dynamic codes cover this set three times over. Pro's unlimited codes matter when you run several trucks or a code per event — not on day one.</p>
<p>Before a big print run, preflight: scan every code from the real distance, on two phones, on mobile data; confirm each destination opens and shows today's information; check the quiet zone; keep a spare of each sign in the truck. Put the morning routine on the same checklist as the gas and the stock count.</p>
<h2>The truck moves. Let the codes move with it.</h2>
<p>A food truck's whole business is movement — new pitch, new crowd, new menu, new day. The printed signs cannot move, so the codes on them have to: one for where you are today, one for today's menu, one for ordering from the queue, and one each for loyalty, reviews, and catering. Six codes, six jobs, one two-minute morning routine.</p>
<p>Start with the \"Find us today\" code: print it, point it at a schedule page that leads with today, and put it on the truck, the bags, and the flyers. Then add the menu code, and the rest in the order your customers ask for them. Everything here works in the <a href=\"https://freeqrly.com/\">FreeQrly generator</a> right now.</p>""",
  faq=[
  ("Should my food truck's codes be static or dynamic?", "Dynamic, for almost everything: the location, menu, prices, and specials change daily, and a dynamic code can be re-aimed after printing. Static codes are for things that never change, like your homepage. With FreeQrly, dynamic codes are free after sign-in — 20 on the free tier."),
  ("What happens if my truck moves after I have printed the code?", "If the code is dynamic, nothing breaks: update the destination in your dashboard, or edit the schedule page, and every printed copy follows. If it is static, the pattern still points to the old address, so you must reprint the sign or restore the old page."),
  ("Can one QR code handle the menu, ordering, reviews, and catering?", "It can point to one page linking to all of them, but a hungry person in a queue will not hunt for the right link. Give each job its own code and label."),
  ("Where should the order-ahead code go?", "At the back of the queue, on the queue sign and a standing board halfway down the line. A code that only appears at the window arrives too late. Keep window ordering open too, so the code is the faster option, not the only option."),
  ("What should I check every morning before service?", "Three things, in two minutes: the schedule page leads with today; the menu marks sold-outs and shows the special; the order-ahead code opens the right page."),
  ],
 ),
  dict(
  slug="qr-code-scam-safety-checklist",
  title="QR Code Scam Safety Checklist: Spot a Fake Code Before You Scan | FreeQrly",
  desc="A practical checklist for spotting fake or tampered QR codes before and after you scan, plus what to do if you already scanned a bad one.",
  h1="Spot a fake QR code <span class='hl hl-mint'>before you scan it</span>",
  lede="A QR code is a link you cannot read with your eyes, which is exactly why scammers like it. This checklist gives you two pauses that stop most QR scams: a quick inspection before you scan, and a careful read of the preview after you scan.",
  date="November 4, 2026",
  datePublished="2026-11-04",
  mascot="scanner",
  body="""<p>A QR code is a link you cannot read with your eyes. That is what makes it convenient, and that is also what makes it useful to scammers. A code on a parking meter, a poster, a parcel, or in a message can look ordinary while pointing to a fake login page, a payment page you never meant to visit, or a download you never asked for. Most QR scams fail if you slow down at two moments: before you scan, and after your phone shows you the destination.</p>
<h2>How a QR code scam usually works</h2>
<p>Most QR scams, often called <strong>quishing</strong> — QR phishing — follow the same pattern. A scammer hides a harmful link inside a code, then gives you a reason to scan it in a hurry. The Federal Trade Commission (FTC) warned in its December 2023 consumer alert that scammers cover up real codes on parking meters with codes of their own, and send codes by text message or email with invented stories: a package that could not be delivered, a problem with an account, or suspicious activity that supposedly requires a password change. Each story is designed to create urgency, so that you scan the code and open the link without thinking about it.</p>
<p>Once you scan, the trap is usually the page behind the code rather than the code itself. The FTC describes a spoofed site that looks real but is not: if you log in there, the scammers can steal whatever you enter, and a bad code can also try to install malware. ESET, writing about quishing, makes a related point: because the destination is encoded in a visual pattern rather than written out as readable text, it stays hidden until you scan, and some traditional email filters cannot inspect it the way they inspect a visible link. None of this means QR codes are unsafe in themselves. It means the check has to happen after the scan, in the preview your phone shows you, before you tap through.</p>

<style>
.prose .qr-fig{background:#fff;border:1px solid #E8E0CE;border-radius:20px;padding:40px 44px;margin:36px 0}
.prose .qr-fig-eyebrow{font-size:12px;letter-spacing:2.5px;font-weight:bold;color:#8a6a1d;margin:0 0 12px}
.prose .qr-fig-title{font-size:28px;line-height:1.25;font-weight:bold;color:#1E2A32;margin:0 0 6px;letter-spacing:-.2px}
.prose .qr-fig-sub{font-size:15px;color:#666;line-height:1.7;margin:0 0 8px}
.prose .qr-fig-rule{width:48px;height:3px;background:#D9A441;margin:16px 0 28px}
.prose .qr-fig-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.prose .qr-fig-scroll svg{display:block;width:100%;min-width:620px;height:auto}
.prose .qr-fig-foot{font-size:13px;color:#777;line-height:1.7;margin:26px 0 0}
@media (max-width:640px){.prose .qr-fig{padding:24px 20px}.prose .qr-fig-title{font-size:22px}}
</style>
<figure class="qr-fig">

    <p class="qr-fig-eyebrow">FLOWCHART</p>
    <div class="qr-fig-title">Should I scan this code?</div>
    <p class="qr-fig-sub">Five checks before you scan, one after. Any failed check ends the same way: don't scan.</p>
    <div class="qr-fig-rule"></div>
    <div class="qr-fig-scroll"><svg viewBox="0 0 860 1040" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">
      <defs>
        <marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
          <path d="M0,0 L9,3 L0,6 Z" fill="#2F4A62"/>
        </marker>
      </defs>
      <g font-size="17">
        <rect x="170" y="20" width="260" height="52" rx="26" fill="#2F4A62"/>
        <text x="300" y="53" text-anchor="middle" fill="#fff" font-weight="bold">A code you didn't expect?</text>
        <line x1="300" y1="72" x2="300" y2="108" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <polygon points="300,112 450,165 300,218 150,165" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="158" text-anchor="middle" fill="#1E2A32" font-weight="bold">Sticker or overlay?</text>
        <text x="300" y="182" text-anchor="middle" fill="#666" font-size="14">raised edges, peeling corners</text>
        <line x1="450" y1="165" x2="552" y2="165" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="498" y="152" text-anchor="middle" fill="#999" font-size="13">YES</text>
        <rect x="560" y="133" width="260" height="64" rx="12" fill="#D9A441"/>
        <text x="690" y="160" text-anchor="middle" fill="#1E2A32" font-weight="bold">Do not scan</text>
        <text x="690" y="183" text-anchor="middle" fill="#444" font-size="13">official app or meter instead</text>
        <line x1="300" y1="218" x2="300" y2="254" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="244" fill="#999" font-size="13">NO</text>
        <polygon points="300,258 450,311 300,364 150,311" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="304" text-anchor="middle" fill="#1E2A32" font-weight="bold">Print quality off?</text>
        <text x="300" y="328" text-anchor="middle" fill="#666" font-size="14">blur or mismatched print</text>
        <line x1="450" y1="311" x2="552" y2="311" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="498" y="298" text-anchor="middle" fill="#999" font-size="13">YES</text>
        <rect x="560" y="279" width="260" height="64" rx="12" fill="#D9A441"/>
        <text x="690" y="306" text-anchor="middle" fill="#1E2A32" font-weight="bold">Do not scan</text>
        <text x="690" y="329" text-anchor="middle" fill="#444" font-size="13">find the service another way</text>
        <line x1="300" y1="364" x2="300" y2="400" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="390" fill="#999" font-size="13">NO</text>
        <polygon points="300,404 450,457 300,510 150,457" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="450" text-anchor="middle" fill="#1E2A32" font-weight="bold">No name or purpose?</text>
        <text x="300" y="474" text-anchor="middle" fill="#666" font-size="14">no business, no explanation</text>
        <line x1="450" y1="457" x2="552" y2="457" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="498" y="444" text-anchor="middle" fill="#999" font-size="13">YES</text>
        <rect x="560" y="425" width="260" height="64" rx="12" fill="#D9A441"/>
        <text x="690" y="452" text-anchor="middle" fill="#1E2A32" font-weight="bold">Leave it alone</text>
        <text x="690" y="475" text-anchor="middle" fill="#444" font-size="13">verify through a known channel</text>
        <line x1="300" y1="510" x2="300" y2="546" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="536" fill="#999" font-size="13">NO</text>
        <polygon points="300,550 450,603 300,656 150,603" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="596" text-anchor="middle" fill="#1E2A32" font-weight="bold">Urgency, threats, prizes?</text>
        <text x="300" y="620" text-anchor="middle" fill="#666" font-size="14">a story you can't verify</text>
        <line x1="450" y1="603" x2="552" y2="603" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="498" y="590" text-anchor="middle" fill="#999" font-size="13">YES</text>
        <rect x="560" y="571" width="260" height="64" rx="12" fill="#D9A441"/>
        <text x="690" y="598" text-anchor="middle" fill="#1E2A32" font-weight="bold">Pause</text>
        <text x="690" y="621" text-anchor="middle" fill="#444" font-size="13">contact via details you trust</text>
        <line x1="300" y1="656" x2="300" y2="692" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="682" fill="#999" font-size="13">NO</text>
        <rect x="150" y="696" width="300" height="56" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="731" text-anchor="middle" fill="#1E2A32" font-weight="bold">Scan with your built-in camera</text>
        <line x1="300" y1="752" x2="300" y2="788" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <polygon points="300,792 450,845 300,898 150,845" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="838" text-anchor="middle" fill="#1E2A32" font-weight="bold">Preview URL matches?</text>
        <text x="300" y="862" text-anchor="middle" fill="#666" font-size="14">what you expected to see</text>
        <line x1="450" y1="845" x2="552" y2="845" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="498" y="832" text-anchor="middle" fill="#999" font-size="13">NO</text>
        <rect x="560" y="813" width="260" height="64" rx="12" fill="#D9A441"/>
        <text x="690" y="840" text-anchor="middle" fill="#1E2A32" font-weight="bold">Don't tap</text>
        <text x="690" y="863" text-anchor="middle" fill="#444" font-size="13">close it, verify another way</text>
        <line x1="300" y1="898" x2="300" y2="934" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="924" fill="#999" font-size="13">YES</text>
        <rect x="170" y="938" width="260" height="56" rx="12" fill="#2F4A62"/>
        <text x="300" y="973" text-anchor="middle" fill="#fff" font-weight="bold">Safe to proceed</text>
      </g>
    </svg></div>
</figure><h2>Before you scan: the five-second inspection</h2>
<p>Your phone camera cannot tell you whether a printed code has been tampered with. Your eyes can help. Run through these checks before you point your camera at anything.</p>
<h3>1. Look for a sticker placed over the real code</h3>
<p><strong>Feel and look at the edges.</strong> A sticker laid over a printed sign often has a visible border, a slightly raised edge, a different gloss or paper texture, or corners that are peeling. If the code sits on top of another code, a logo, or printed text, treat it as suspect. This is the classic parking-meter trick the FTC describes: the real payment code is covered, and the payment goes to the scammer instead. If anything looks layered, do not scan it. Pay through the official app, the meter itself, or the venue website you already know instead.</p>
<h3>2. Check for damaged, mismatched, or sloppy printing</h3>
<p><strong>Compare the code with the rest of the sign.</strong> A genuine code printed as part of a sign usually matches its surroundings: same print quality, same alignment, same style. Be cautious if the code is blurry while the rest of the sign is sharp, if it is crooked or oddly sized for its frame, or if it looks like a home printout stuck onto a professional display. Damage alone does not prove a scam — a weather-worn poster can simply be old — but damage combined with an unexpected payment or login request should stop you. Our <a href=\"/blog/qr-code-troubleshooting-guide/\">troubleshooting guide</a> explains how to tell a printing problem from a tampering problem.</p>
<h3>3. Ask whether the code belongs in this place at all</h3>
<p><strong>A code in an unexpected place is a red flag on its own.</strong> A code taped to a lamppost, a cash machine, or a random flyer, with no business name, no context, and no explanation of where it leads, has not earned your trust. The same goes for a code inside an unexpected parcel or in a message from a sender you do not recognise. Legitimate businesses tell you what the code is for — view the menu, pay for parking, join the Wi-Fi — and where it should take you. If neither is clear, leave it alone.</p>
<h3>4. Read the message around the code, not just the code</h3>
<p><strong>Urgency is the scammer's favourite tool.</strong> Watch for messages that demand immediate action: an account will be closed, a parcel will be returned, or a payment is overdue. Watch for threats, for prizes you did not enter, and for requests that do not match anything you actually ordered. A genuine company will almost always give you another way to check — its own app, its official website, or a phone number you already trust — and will not insist that scanning is the only option.</p>
<h3>5. Decide how you will scan before you scan</h3>
<p><strong>Use your phone's built-in camera or a scanner you trust, and plan to read the preview.</strong> Your built-in camera typically shows the destination address before opening it, which is exactly the pause this checklist relies on. Avoid installing a new scanner app at the moment you need to scan, especially one promoted by the very sign or message carrying the code. Our guide to <a href=\"/blog/how-to-scan-a-qr-code/\">how to scan a QR code</a> walks through the preview step on common phones.</p>
<table>
<tr><th>Before-scan check</th><th>What to look for</th><th>If it fails the check</th></tr>
<tr><td>Sticker or overlay</td><td>Raised edges, peeling corners, a code sitting on top of print</td><td>Do not scan; use the official app or meter instead</td></tr>
<tr><td>Print quality</td><td>Blur, mismatch, or a home printout on a professional sign</td><td>Do not scan; find the service another way</td></tr>
<tr><td>Place and context</td><td>A code with no business name, purpose, or explanation</td><td>Leave it alone and verify through a known channel</td></tr>
<tr><td>Message around it</td><td>Urgency, threats, prizes, or a story you cannot verify</td><td>Pause; contact the company using details you already trust</td></tr>
<tr><td>Scanning method</td><td>An unfamiliar scanner app pushed by the sign or message</td><td>Use your built-in camera and read the preview</td></tr>
</table>
<h2>After you scan: read the preview before you tap</h2>
<p>Scanning is not the dangerous step. Tapping through without reading is. When your camera recognises a code, it shows a preview — usually the address, sometimes a short description. <strong>That preview is your inspection window. Use it every time.</strong></p>
<h3>Check the spelling of the address, letter by letter</h3>
<p><strong>Look for misspellings, switched letters, and extra words.</strong> The FTC's central advice for an unexpected code is to inspect the URL before opening it, and if it looks like a familiar address, to make sure it is not spoofed. A single swapped letter, a hyphen where there should be none, an extra word such as secure or verify, or a well-known brand name attached to an unfamiliar domain can all signal a fake. Read the domain — the part of the address that identifies the site — rather than the brand name in the page title or logo, because logos are easy to copy and domains are harder to fake convincingly. If you expected a particular company and the domain is not that company, close the preview.</p>
<h3>Be suspicious of hidden destinations</h3>
<p><strong>A shortened link hides the real destination, so treat it as unproven.</strong> If the preview shows a short link service or a long string of random characters instead of a recognisable domain, you cannot tell where it really leads until you open it — which is precisely the risk. When the destination is hidden, choose the known route instead: type the company's address yourself, or open its app.</p>
<h3>Never enter passwords or payment details on an unexpected page</h3>
<p><strong>This is the rule that stops most QR scams cold.</strong> If you reached a login or payment page only because you scanned a code — especially one from a message you were not expecting — do not enter your password, card number, bank details, or verification code there, however convincing the page looks. Spoofed pages are built to look identical to the real thing. Instead, close the page and go to the service directly: open its app, type its address yourself, or call a number you already trust. If the message claimed there was a problem with your account, checking through the official app will tell you whether that problem is real, without handing your credentials to anyone.</p>
<h3>Watch for urgency tricks on the page itself</h3>
<p><strong>Countdown timers, warnings, and pop-ups are pressure tactics, not evidence.</strong> A page that says your account will be locked in minutes or that you must act before a timer runs out is trying to rush you past the checks above. Close the tab. Genuine account problems do not disappear if you take five minutes to verify them through a separate channel.</p>
<h3>Do not download files or join networks from a scanned code without a reason</h3>
<p><strong>A QR code can point to more than a website.</strong> It can trigger a download, or offer to connect you to a Wi-Fi network. Do not install an app or accept a download just because a scanned code asked you to, and be especially careful with apps offered outside your phone's official store. Do not join an unfamiliar Wi-Fi network offered by a code on a poster without confirming with the venue that the network is theirs.</p>
<h2>If you already scanned a bad code</h2>
<p>Scanning a bad code does not automatically mean you have been harmed, and even entering details on a bad page is recoverable if you act promptly. Work through these steps in order, and do not let embarrassment slow you down — scammers rely on people staying quiet.</p>
<p><strong>First, stop and disconnect.</strong> Close the tab or app, do not enter anything further, and do not follow any further instructions from the page, such as calling a number it displays or installing anything it offers. If a download started, do not open it.</p>
<p><strong>Second, change any passwords you entered, from a device and route you trust.</strong> Open the real service's app or type its address yourself, change the password there, and turn on multi-factor authentication if it is not already on. If you used the same password anywhere else, change it there too, starting with your email account, since email is often the key to resetting everything else.</p>
<p><strong>Third, contact your bank or card provider promptly if you entered payment details.</strong> Tell them what happened, ask them to watch for unauthorised transactions, and ask about blocking or replacing the card. Check your statements over the following days for transactions you do not recognise.</p>
<p><strong>Fourth, report it.</strong> In the United States, report the scam to the FTC at ReportFraud.ftc.gov, with as much detail as you can give: where you saw the code, what the message said, and the address it led to. Reporting helps authorities track patterns, such as a run of tampered codes in one area. If you are elsewhere, report it to your national consumer protection or fraud reporting service, and to the company being impersonated, through its official channels.</p>
<p><strong>Finally, check your device.</strong> Make sure your phone's operating system is up to date and remove any app or file the code led you to install. If anything behaves strangely afterwards, seek help from the phone maker's official support rather than from any number shown by the suspicious page.</p>
<table>
<tr><th>What happened</th><th>What to do first</th></tr>
<tr><td>You scanned, but did not tap or enter anything</td><td>Close the preview; no further action is usually needed</td></tr>
<tr><td>You entered a password</td><td>Change it through the real app or site, and turn on multi-factor authentication</td></tr>
<tr><td>You entered payment details</td><td>Contact your bank or card provider promptly and watch your statements</td></tr>
<tr><td>You downloaded something</td><td>Do not open it; delete it and update your phone's operating system</td></tr>
<tr><td>You are unsure what happened</td><td>Report it to the FTC and check your accounts and device</td></tr>
</table>
<h2>For businesses: protect your own customers from fake codes</h2>
<p>If your business prints QR codes, your customers' safety is partly your design problem. A customer who cannot tell your real code from a sticker over it is a customer a scammer can redirect, and the damage lands on your reputation even though you did nothing wrong. A few practical habits make tampering harder to pull off and easier to spot.</p>
<p><strong>Use branded, recognisable codes.</strong> A code that carries your logo and colours, and that leads to your own domain, is harder to imitate convincingly than a plain code pointing to a generic short link, and it gives careful customers something to recognise in the preview. Place the code as part of the printed design — under glass, behind a counter, or printed directly onto packaging or a permanent sign — rather than as a loose sticker that anyone can peel off or cover.</p>
<p><strong>Tell customers where the real code lives.</strong> State plainly, on the sign itself and on your website, where customers will find your genuine code and where it should take them. For example: our payment code is printed on the meter itself, not on a separate sticker, and it leads to our own website. That single sentence turns every sticker elsewhere into an obvious fake. If you move a code or reprint a sign, tell customers through your usual channels, and remove old codes rather than leaving them in place to be exploited.</p>
<p><strong>Prefer codes you can change without reprinting.</strong> Dynamic codes, which can be edited after printing, let you update a destination if a link changes or a code is compromised, without leaving an outdated code in circulation. FreeQrly dynamic codes are free after sign-in, with 20 free codes and currently unlimited codes during a limited-time promotion, and they can be edited after printing, with scan statistics and unlimited scans. If a printed code is reported as tampered with, you can change where the surviving codes point and reprint only what needs reprinting. A compromised static code, by contrast, has to be physically replaced.</p>
<h2>Safer codes start with a trusted generator</h2>
<p>Most of the safety advice above is about other people's codes. When you create your own, choose a generator that keeps the process simple and transparent. FreeQrly static codes are free, need no registration, carry no watermark, and never expire. You can create codes across 17 content types, export them as PNG or SVG for print, add a logo, or generate codes in batch when you need many at once. Try it on the <a href=\"/\">FreeQrly homepage</a>, or test a code you have received safely with the <a href=\"/scan/\">QR scanner</a> — reading the preview first, as this checklist describes, before you tap anything.</p>
<p>The habit to keep is short: inspect before you scan, read the preview after you scan, and never let urgency skip either step. A code that cannot survive those two pauses has not earned your password, your payment, or your trust.</p>""",
  faq=[
  ('What is quishing?', 'Quishing is QR phishing: a scam in which a QR code hides a harmful link that leads to a fake login or payment page, or to a download designed to steal information.'),
  ('Can a QR code itself infect my phone?', 'The code is only an encoded link or instruction, but the page or download behind it can try to steal information or install malware, which is why you should read the preview before tapping through.'),
  ('Is it safe to scan a QR code on a parking meter?', 'It can be, but check first that the code is printed as part of the meter or sign rather than stuck on top of it. If it looks layered, peeling, or out of place, pay through the official app or meter instead.'),
  ('Should I scan a QR code in an unexpected text or email?', 'No, especially if it urges you to act immediately. Contact the company through a phone number or website you already trust instead of following the code.'),
  ('What should I check in the preview after scanning?', 'Read the domain letter by letter, watch for misspellings or switched letters, and be suspicious of shortened links that hide the real destination. If the domain does not match the company you expected, close the preview.'),
  ('I entered my password on a page I reached by scanning. What do I do?', 'Close the page, then change that password through the real app or website, turn on multi-factor authentication, and change the same password anywhere else you used it, starting with your email account.'),
  ('Where do I report a QR code scam?', 'In the United States, report it to the FTC at ReportFraud.ftc.gov, including where you saw the code, what the message said, and where it led. Elsewhere, use your national fraud reporting service and notify the impersonated company through its official channels.'),
  ],
  howto=[
  ('Inspect the code', 'Look for stickers, raised edges, peeling corners, or print that does not match the rest of the sign.'),
  ('Check the context', 'Ask whether the code belongs in that place and whether the message around it explains what it is for.'),
  ('Scan with your built-in camera', 'Use a trusted scanner and wait for the destination preview instead of opening anything blindly.'),
  ('Read the preview address', 'Check the domain letter by letter for misspellings, switched letters, or a shortened link hiding the destination.'),
  ('Refuse unexpected logins and payments', 'Never enter a password, card number, or verification code on a page you reached only by scanning an unexpected code.'),
  ('Verify another way if unsure', 'Close the page and go to the service through its app or an address you typed yourself.'),
  ],
  sources=[
  ('https://consumer.ftc.gov/consumer-alerts/2023/12/scammers-hide-harmful-links-qr-codes-steal-your-information', 'Scammers hide harmful links in QR codes to steal your information', 'Publication date December 6, 2023, as shown on the FTC consumer alert listing; article text click-verified by the coordinator at this URL. Supports: parking-meter sticker overlays, unexpected text/email codes, urgency stories (undelivered package, account problem, suspicious activity), spoofed sites stealing entered information, malware risk, inspecting the URL for misspellings, and not scanning unexpected codes.'),
  ('https://www.welivesecurity.com/en/business-security/qr-code-phishing-slip-past-corporate-security-measures/', 'How QR-code phishing can slip past corporate security measures', 'Publication date 17 Aug 2026, as shown on the fetched page. ESET WeLiveSecurity blog. Supports: quishing as QR phishing, the destination being hidden in a visual pattern, some traditional filters being unable to inspect it, scanning moving the interaction to a phone with fewer protections, urgency pretexts, and verifying a sender through separately sourced contact details. No statistics from this article were used in the post.'),
  ('https://reportfraud.ftc.gov/', 'ReportFraud.ftc.gov (FTC fraud reporting site)', 'Accessed 2026-11-04; named in the FTC guidance text as the reporting route. Supports only the reporting step in the post.'),
  ],
 ),
 dict(
  slug='qr-code-on-business-card',
  title='QR Code on a Business Card: Layout, Size, and What It Should Link To | FreeQrly',
  desc='Put a QR code on a business card without crowding the design: choose the right destination, size it for close scanning, and test the printed card before you order a full run.',
  h1="A QR code on your business card should <span class='hl hl-mint'>save the contact</span>, not just look clever",
  lede='A business card has one job after the handshake: make the next step easy. A QR code can do that job in a single scan, but only if it links to something useful, sits where a phone can actually find it, and stays large enough to read on a small card. This guide walks through the layout, the size, and the destination, so your card works as well in a wallet a month later as it does at the event.',
  date='November 4, 2026',
  datePublished='2026-11-04',
  mascot='business-card',
  body="""<p>A business card is a small surface with a lot to prove. Name, role, company, phone, email, and website already compete for space, and a QR code can easily turn a clean card into a crowded one. The fix is to decide what the code is for before you decide where it goes. If the code only repeats the website printed in plain text beside it, it adds little. If it saves the contact, opens a booking page, or sends the reader to a page they actually need, it earns its corner of the card.</p>
<p>Start with the reader, not the design. Someone who meets you at a conference, a trade show, or a client meeting usually wants one of two things: your contact details saved correctly, or a clear next step. A vCard code is built for the first job. It stores structured contact fields such as name, phone, email, company, job title, and website in a standard format that phones recognise, and scanning it can prompt the phone to offer the details as a new contact. A link code is better for the second job, for example a portfolio, a booking page, a product page, or a short introduction page. Mixing the two jobs into one code rarely helps. A code that tries to save a contact and sell a product at the same time leaves the reader unsure what will happen when they scan.</p>
<p>The choice between a static code and a dynamic code matters more on a business card than on a flyer, because cards are printed in batches and handed out over weeks or months. A static vCard code holds the details inside the pattern itself, which means it works without an internet connection at the moment of scanning, but it cannot be changed after printing. If your phone number, email, or job title changes, the old cards become wrong in a way that is hard to fix. A dynamic link code points to a short destination that you can update later, so a new role, a new phone number, or a new landing page does not force a reprint. That flexibility is the main reason to use a dynamic code for anything that might change, and to reserve a static vCard code for details you are confident will stay stable. If you are unsure which kind of code fits, read <a href=\"/blog/static-vs-dynamic-qr-codes/\">static versus dynamic codes</a> before you send the card to print.</p>
<h2>What should the code link to?</h2>
<p>For most people, the safest default is a contact save or a single, focused page. A vCard is ideal when the meeting itself is the point: the other person wants to remember you, call you, or email you later, and spelling your name or address correctly matters. Keep the vCard lean. Name, one mobile number, one email address, company, and website cover almost every real follow-up, and every extra field makes the pattern denser and harder to read at card size. Use an international phone format with a country code, so the number still works when the card travels abroad, and use an email address you expect to keep. A personal address that disappears when you change jobs is a poor choice for a card that may sit in a drawer for a year.</p>
<p>A link code makes sense when the card is really an invitation. A designer might link to a portfolio, a consultant to a booking page, a founder to a one-page introduction, and a salesperson to a product demo. In each case, the landing page should answer the question the card raises, not dump the reader onto a generic homepage. If the card says you design restaurant menus, the scan should land on menus, not on a homepage where menus are one item among many. Add a short label beside the code, such as “Scan to save my contact” or “Scan to book a call,” so the reader knows what to expect. A bare code with no label asks for trust without giving a reason, and many people will simply not scan it.</p>
<p>There are destinations to avoid on a business card. Do not link to a page that requires an account, a long form, or a download before the reader gets any value. Do not link to a social profile that you rarely update, or to a page full of competing calls to action. And do not use a code as a substitute for the essential printed details. A card should still be readable without a phone. If the phone battery is dead, the light is poor, or the reader prefers paper, your name, company, and at least one contact method should still be visible in plain text.</p>
<h2>Layout: give the code room to breathe</h2>
<p>Business cards are commonly 3.5 by 2 inches in the United States and Canada, and 85 by 55 millimetres in the United Kingdom and much of Europe. That difference is small, but it matters when you are fitting a code, a logo, and several lines of text onto one side. Design for the market where the cards will actually be handed out, not just for the market where they will be printed, and confirm the trim size and bleed with your printer before you finalise the layout. A code placed too close to the trim edge can be clipped, and a code squeezed into a corner can lose the clear margin it needs.</p>
<p>The most reliable layout puts the code on the back of the card, or in a clear zone on the front where it does not fight the name and title. The back is often the better choice because it gives the code a full, uncluttered area and leaves the front for the person. If the code must share the front, keep it to one side, align it with the text block rather than floating it in the middle, and leave the quiet zone completely clear. The quiet zone is the blank margin around the code, at least four modules wide on every side, and scanners use it to find the edges of the symbol. Text, a border, a logo, or a background pattern inside that margin can break a scan even when the code itself is perfect. For a practical guide to that margin and to print sizes in general, see <a href=\"/blog/qr-code-print-size-guide/\">the QR code print size guide</a>.</p>
<p>Contrast and background matter as much as position. Dark modules on a light background remain the safest choice, and a white or very light patch behind the code is worth the space even on a dark or colourful card. Reversing the code, printing it in a pale colour on a dark card, or placing it over a photograph may look striking, but it asks the camera to work harder in exactly the conditions where cards are scanned: dim event halls, bright sunlight, and hurried hands. If your brand colour is essential, use it in the surrounding design and in the call to action, and keep the code itself high contrast. A logo in the centre of the code is possible, but it covers part of the pattern, so use a higher error correction level and keep the logo small and clear of the three large corner squares that scanners use to orient the symbol.</p>
<h2>Size: small card, firm minimum</h2>
<p>Business cards are scanned from close range, usually with the phone held about 15 to 25 centimetres away, and that sets the size. A widely used rule of thumb is that the code should be about one tenth of the scanning distance, which points to roughly 2 centimetres for a card held at close range. Treat that as a floor, not a target. A short link code can work at about 2 centimetres, but a fuller vCard code, or a code with a logo, should be at least 2.5 to 3 centimetres wide, because the extra data makes the pattern denser and the individual modules smaller at the same physical size. One comparison makes the point clearly: a short link may produce a code about 29 modules across, while a longer contact record can produce a code of 61 modules or more at the same error correction level, so its modules are roughly half the size when both codes are printed at the same width.</p>
<p>That density effect is why a lean destination pays off twice on a business card. A short link or a lean vCard keeps the modules larger, which helps older phones, poor light, and textured card stock. If you must encode a lot of detail, compensate by printing the code larger, by shortening the link behind a dynamic code, or by moving the extra detail to the landing page instead of into the code itself. Do not compensate by shrinking the quiet zone, lowering the print resolution, or stretching the code to fit a gap. A distorted code is not a smaller version of a good code; it is a different, less readable pattern. Export the code as a vector file or as a high-resolution image at the final print size, and check that the printer has not resampled it, recolored it, or cropped its margin when placing it in the card file.</p>
<table><tr><th>Card layout</th><th>Code size to aim for</th><th>Best destination</th></tr><tr><td>Code on the back, plenty of space</td><td>2.5 to 3 cm, larger if it carries a logo</td><td>Lean vCard, or a focused landing page</td></tr><tr><td>Code sharing the front with text</td><td>At least 2 cm for a short link; 2.5 cm or more for a full vCard</td><td>Short dynamic link to one clear next step</td></tr><tr><td>Code beside a logo or photo</td><td>Go one step larger than the minimum</td><td>Short link, with the logo kept out of the quiet zone</td></tr></table>
<h2>Proof before you print the whole batch</h2>
<p>The cheapest scan test is also the most convincing: print one card at final size, on the final stock, and scan it with more than one phone. Test it in the light where it will actually be used, at the distance where it will actually be held, and with the card slightly tilted, as people really hold cards. Test the destination too, not just the scan. Does the contact save with the right name and number? Does the landing page load quickly and read well on a phone? Does the call to action on that page match the label beside the code? A code that scans to the wrong page, a page that asks for too much, or a contact that saves with a misspelled name all undo the benefit of an otherwise perfect card.</p>
<p>Check the details that are easy to miss in a design file. Confirm that the phone number includes a country code, that the email address is spelled correctly, and that the website address uses the current domain. Confirm that the code still scans after the card is handled, because gloss, embossing, foil, and heavy texture can all change how a camera reads the pattern. If you use a special finish, proof it on that finish, not on plain paper. If the card will be printed in two sizes or two regional formats, proof each version separately, because a code that works at one size may fail at the other. For a structured run-through, use <a href=\"/blog/pre-print-qr-code-checklist/\">the pre-print QR code checklist</a> alongside your printer proof.</p>
<p>When a card fails, work through the usual causes in order: size, quiet zone, contrast, density, and distortion. Enlarge the code before you redesign the card, clear the margin before you change the colour, and shorten the destination before you add more data. If the problem persists, simplify. A card with one clear code and one clear label will outperform a card with two competing codes, a tiny code, and no explanation, however clever the design looks on screen. If a scan still fails after those fixes, see <a href=\"/blog/why-is-my-qr-code-not-working/\">why a QR code may not be working</a> and <a href=\"/blog/why-is-my-qr-code-blurry/\">why a QR code may look blurry</a> for the wider troubleshooting steps.</p>
<h2>When to reprint, and when not to</h2>
<p>A dynamic link code buys you time when details change. Update the destination, test the new page from a printed card, and keep handing out the batch. A static vCard code does not offer that escape: when the details inside it change, the honest fix is a reprint, because handing out cards you know are wrong costs more in missed follow-ups than a new batch costs in print. That is a practical reason to keep a small reserve of cards rather than printing a very large batch at once when your role, company, or contact details are likely to change soon. It is also a reason to put the most stable details in print and the most changeable details behind a dynamic link, so the card stays useful even as your work changes.</p>
<p>Finally, remember that the card is still a human object. The code should support the conversation, not replace it. Introduce yourself, write a note on the card if the moment calls for it, and let the scan handle the part humans get wrong: spelling, dialling codes, and long web addresses. A business card with a well-placed, well-sized, clearly labelled code does exactly that. It turns a brief meeting into a saved contact or a booked next step, without asking the other person to type anything, remember anything, or guess what you wanted them to do.</p>
<table><tr><th>Decision</th><th>Choose this</th><th>Watch out for</th></tr><tr><td>Save the contact</td><td>Lean static vCard, or a dynamic link to a contact page</td><td>Too many fields, which densify the code</td></tr><tr><td>Drive one next step</td><td>Dynamic link to a single focused page</td><td>A generic homepage with competing actions</td></tr><tr><td>Details may change soon</td><td>Dynamic link you can update without reprinting</td><td>A static code that locks in old details</td></tr></table>""",
  faq=[
  ('How big should a QR code be on a business card?', 'Aim for at least 2 cm for a short link code, and 2.5 to 3 cm for a fuller vCard code or a code with a logo. Cards are usually scanned from 15 to 25 cm away, so the 10-to-1 rule of thumb points to about 2 cm as a floor, and denser codes need more room.'),
  ('Should the code save my contact or link to my website?', 'Save the contact when the meeting itself is the point, and link to one focused page when the card is an invitation to a portfolio, booking page, or demo. Do not try to do both jobs with a single code, and label the code so the reader knows what will happen.'),
  ('Is a vCard code better than a link code for a business card?', 'A vCard is better for a clean contact save because the details are inside the code and can be offered as a new contact without typing. A link code is better when details may change, because a dynamic link can be updated without reprinting the cards.'),
  ('Can I change the destination after the cards are printed?', 'Only if the code is dynamic. A dynamic code points to a destination you can update later. A static vCard code holds its details inside the pattern, so a change of phone, email, or title means a reprint.'),
  ('Where should the code go on the card?', 'The back of the card is usually best, because it gives the code a clear area and leaves the front for your name and title. If it shares the front, keep it to one side, aligned with the text, with its quiet zone completely clear.'),
  ('Can I put my logo in the middle of the code?', 'Yes, if you keep the logo small, clear of the three corner squares, and use a higher error correction level such as Q or H. Test the printed card on more than one phone, because a logo that looks fine on screen can still break a small printed code.'),
  ('Should I still print my phone and email on the card?', 'Yes. The card should work without a phone. Print at least your name, company, and one contact method in plain text, so a dead battery, poor light, or a reader who prefers paper does not lose the contact.'),
  ('Why does my code scan on screen but not on the printed card?', 'The usual causes are size, a crowded quiet zone, low contrast, a denser pattern than the printed size can support, or distortion from the printer file. Proof at final size on final stock, enlarge the code, clear the margin, and shorten the destination before redesigning the card.'),
  ],
  howto=[
  ('Pick one job', 'Decide whether the code saves a contact or drives a single next step, and do not mix both jobs into one code.'),
  ('Choose static or dynamic', 'Use a lean static vCard for stable details, or a dynamic link when the destination or your details may change.'),
  ('Keep the destination lean', 'Include name, one phone number, one email, company, and website for a vCard, or one focused landing page for a link.'),
  ('Place it with room', 'Put the code on the back if you can, keep its quiet zone clear, and use dark modules on a light background.'),
  ('Size it for close scanning', 'Print at least 2 cm for a short link and 2.5 to 3 cm for a full vCard or a code with a logo.'),
  ('Proof on final stock', 'Print one card at final size, scan it with more than one phone, and check the saved contact or landing page.'),
  ('Order the batch only after the proof passes', 'Confirm spelling, country code, domain, and destination, then print, and reprint rather than hand out cards you know are wrong.'),
  ],
  sources=[
  ('https://www.printpeppermint.com/guides/sizes/business-cards', 'Business Card Size: US & European in Inches, mm, cm', 'Supports the US 3.5 by 2 inch and European 85 by 55 mm card sizes used in the layout section.'),
  ('https://www.circulateqr.com/guides/qr-code-size-guide', 'QR Code Size Guide for Print: Minimum Size and Distance, updated October 21, 2026', 'Supports the 10-to-1 rule, the 2 cm practical floor, the four-module quiet zone, and the 29-module versus 61-module density comparison.'),
  ('https://devitools.com/blogs/how-to-make-a-vcard-qr-code', 'How to Make a vCard QR Code for Your Business Card', 'Supports the vCard fields, the static nature of a vCard code, international phone format, and the 2.5 to 3 cm size for a full card.'),
  ('https://pngqr.com/guides/qr-code-error-correction-levels.html', 'QR Code Error Correction Levels Explained (L, M, Q, H)', 'Supports the L 7 percent, M 15 percent, Q 25 percent, and H 30 percent error correction levels.'),
  ('https://www.qrcode-pdf-scanner.com/qr-tips.html', 'QR Code Best Practices Guide — Size, Contrast, Error Correction & Printing Tips', 'Supports the 2 by 2 cm minimum for close-range print and the four-module quiet zone.'),
  ],
 ),
 dict(
  slug='pdf-file-qr-code',
  title='PDF File QR Code: Host It, Link It, and Replace It Without Reprinting | FreeQrly',
  desc='A QR code that opens a PDF works only if the file stays reachable, loads fast on a phone, and can be replaced when the document changes. Here is how to host, size, and update it.',
  h1="A PDF QR code is only as good as <span class='hl hl-mint'>the file behind it</span>",
  lede='A QR code on a poster, menu board, handout, or product insert can open a full PDF in one scan: a menu, a catalogue, a price list, a manual, or a brochure. The scan itself is the easy part. The hard part is everything behind it: where the file lives, how large it is, whether it opens cleanly on a phone, and what happens when the document needs a new price, a corrected page, or a seasonal update. Get those four decisions right and the code stays useful for a whole print run. Get them wrong and you have printed a shortcut to a slow, broken, or outdated file.',
  date='November 4, 2026',
  datePublished='2026-11-04',
  mascot='studio-qr',
  body="""<p>Start by asking what the PDF is for, because that answer decides almost everything else. A restaurant menu needs to open fast, read well on a small screen, and change when dishes or prices change. A product manual needs to stay accurate for the life of the product, and a reader may return to it months after buying. A price list needs a single, trustworthy version, so that no one orders from last season's prices. A conference handout may only need to live for a weekend, but it still needs to open without a login wall or a confusing download step. Write that purpose down in one sentence before you generate the code, and test the final result against it: does this scan give the reader the right document, quickly, on a phone, today and after the next update?</p>
<p>The first practical choice is between encoding the PDF itself and linking to a hosted PDF. A QR code cannot comfortably hold a whole PDF file. Codes are designed for short payloads such as links and contact records, and a long payload makes the pattern dense, slow to scan, and fragile at print size. The standard approach is therefore a link code: the code holds a short web address, and that address opens the PDF. That is also what makes the code maintainable, because the address can stay the same while the file behind it changes, provided you use a dynamic code. A static code locks in the exact address it was printed with, so moving the file to a new address breaks every printed copy. A dynamic code points to a destination you can update, which is the difference between fixing a price list in an afternoon and reprinting a whole batch of posters. For the wider comparison, see <a href=\"/blog/static-vs-dynamic-qr-codes/\">static versus dynamic QR codes</a>, and for the edit workflow, see <a href=\"/blog/how-to-edit-a-qr-code-after-printing/\">how to edit a QR code after printing</a>.</p>
<h2>Where to host the PDF</h2>
<p>Host the PDF at a stable, public address that you control, and keep the address short. Your own website, a dedicated landing page, or a file host you manage are all workable, provided the link is unlikely to move, expire, or gain a login requirement later. Avoid addresses that depend on a temporary share link, a personal drive folder with changing permissions, or a shortener you do not control, because any of those can break the printed code without warning. Use a clean file name and a stable folder, for example a documents or menus folder on your own domain, and avoid spaces, special characters, and version numbers in the public address if you plan to replace the file in place. A version number in the address forces a new address for every update, which defeats the point of a stable code.</p>
<p>Check how the PDF opens, not just whether the link works. On most phones, a PDF link opens in the browser or in a viewer, and the reader should see the first page without an extra download step, a sign-in prompt, or a warning about an unsafe file. Test the link on both major phone platforms, on a mobile connection rather than only on office Wi-Fi, and from the printed code rather than only from a typed address. If the host forces a download instead of a preview, a reader on a slow connection may abandon the scan before the file finishes. If the host adds tracking, advertising, or an interstitial page, the scan feels less trustworthy and the reader may not reach the document at all. The host is part of the user experience, not just a storage choice.</p>
<p>Keep one canonical version of the document. When a menu, catalogue, or price list exists in several places, readers and staff quickly lose track of which copy is current. Name the file clearly in your own records, keep the public address unchanged when you replace the file, and note the effective date inside the PDF itself, on the first page or in the footer, so a reader who prints it or forwards it can tell whether it is current. If an old version must stay available, give it a different address and link to it from the new document, rather than letting two competing versions share the same code. For menus in particular, a short, focused PDF that opens to the current menu will serve readers better than a large, general brochure that buries the menu several pages in.</p>
<h2>File size: make it fast before you make it pretty</h2>
<p>File size is the most common reason a PDF code disappoints. A PDF built from high-resolution photographs, uncompressed scans, or a full print layout can easily run to many megabytes, and that matters on a phone. Large files take longer to download, use more mobile data, and may stall on a weak signal in a restaurant, a hall, or a shop. Compression exists precisely for this trade-off: it reduces the file while trying to preserve visual quality, and the right setting depends on the document. Text-heavy documents usually compress well without visible loss, while image-heavy documents force a choice between a smaller file and sharper photographs. Adobe's mobile guidance describes this directly, offering high, medium, and low compression, with low compression preserving quality best and high compression giving the smallest file at some cost to quality.</p>
<p>Before you compress, reduce the file at the source. Remove pages the reader does not need, crop photographs to the size they will actually be shown at, and avoid embedding the same large image more than once. A menu does not need print-resolution photographs on every page when it will be read on a phone screen, and a price list does not need scanned images of pages that could be real text. Real text has a second benefit beyond size: it can be searched, selected, and read by accessibility tools, while a scanned image of text cannot, unless the scan has been processed to recognise the text. After compression, open the result on a phone and check the pages that matter most, especially small print, prices, and tables. If a price, an allergen note, or a footnote becomes hard to read, the compression went too far, and a slightly larger file is the better choice.</p>
<p>Set a practical size discipline for your own team, even if you do not publish a number to readers. As a working rule, aim for a file that opens promptly on a mobile connection and feels instant on Wi-Fi, and test it on a real phone rather than judging by the file size alone. Some email and upload services impose their own limits, which is a useful reminder that large files create friction everywhere: one mobile compression guide notes that Gmail caps attachments at 25 megabytes, while many job portals limit uploads to 5 megabytes and some forms demand files under 2 megabytes. Those are other services' limits, not a rule for your PDF, but they illustrate the point that a file that is awkward to send is also awkward to open from a scan. If your PDF is still large after compression, split it: a short menu and a separate detailed catalogue, linked from each other, will both open faster than one combined file.</p>
<table><tr><th>Document type</th><th>Size discipline</th><th>What to check after compression</th></tr><tr><td>Menu or price list</td><td>Keep it lean; favour real text over scanned images</td><td>Prices, small print, and tables stay legible on a phone</td></tr><tr><td>Catalogue or brochure</td><td>Compress images first; consider splitting long catalogues</td><td>Photographs still show the product clearly</td></tr><tr><td>Manual or guide</td><td>Keep the full document, but remove duplicate images</td><td>Diagrams, warnings, and page numbers stay readable</td></tr></table>
<h2>Replace the file without reprinting the code</h2>
<p>Replacing a PDF behind a dynamic code is a small workflow, but it needs a checklist so it does not create a silent error. First, prepare the new file and check it on a phone, including the pages that changed and the pages that did not. Second, replace the file at the same public address, or update the dynamic destination to the new address, and keep the old address working until you are sure the new one is correct. Third, scan a printed copy of the code, not just a screen preview, and confirm that it opens the new version. Fourth, check the effective date inside the document and any printed references to the old version, such as a footer that says the prices apply until a certain date. Finally, tell the people who hand out or display the code, such as front-of-house staff, that the document has changed, so no one keeps directing readers to a cached or printed copy of the old file.</p>
<p>Be careful with caching. A reader's phone or browser may hold an old copy of the PDF for a while after you replace it, and a staff member's phone may do the same. That is normal, but it means your test should include a fresh scan after clearing the cache, or a scan on a phone that has not opened the old file before. If you replace a file frequently, such as a weekly menu, consider adding the effective date to the first page in large type, so a reader who sees a cached copy can spot that it is old. If a change is urgent, such as a price correction or a safety note, do not rely on the code alone: update any printed copies, signs, or staff scripts that repeat the same information, and confirm the correction with the people most likely to act on it.</p>
<p>There are limits to what a dynamic code can fix. It can change the destination, but it cannot fix a PDF that was never designed for a phone, a file that is too large to open on a weak signal, or a document that buries the key information on page twelve. It also cannot fix a broken host, an expired share link, or a permissions change that locks readers out. Those are hosting and document problems, and they need to be solved at the source. A good routine is to re-scan your printed PDF codes on a schedule that matches how often the document changes: weekly for a changing menu, monthly for a price list, and before every event for a conference handout. A code that worked at print time is not guaranteed to work forever, and a short, regular check is far cheaper than discovering a broken code from a customer.</p>
<h2>Design the PDF for the phone that will open it</h2>
<p>A PDF made for print does not automatically read well on a phone. Wide tables, tiny footnotes, and dense multi-column layouts force the reader to pinch, zoom, and scroll sideways, which is a poor experience after a quick scan. If the PDF will mainly be read on phones, set generous type sizes, keep tables narrow, and put the most important information early. A menu should lead with the dishes and prices, not with a history page. A price list should lead with the current prices and the date they apply from. A manual should lead with the safety notes and the quick-start steps, with detailed reference material later. A short, phone-friendly PDF will be scanned, read, and acted on more often than a long, print-perfect PDF that no one finishes.</p>
<p>Keep the code itself scannable, because a PDF code is often printed alongside other information. Use a short link behind the code so the pattern stays sparse and the modules stay large, keep the quiet zone clear, and print the code at a size suited to the scanning distance, following <a href=\"/blog/qr-code-print-size-guide/\">the print size guide</a>. If the code sits on a menu board, a poster, or a handout, add a label that says what the scan opens, such as “Scan for the full menu (PDF)” or “Scan for the price list.” Readers are more likely to scan when they know the result, and they are less likely to be annoyed when a PDF opens if they expected it. If the PDF is long, consider linking first to a short landing page that names the document, its date, and its size, with a clear button to open the PDF, rather than opening a large file without warning.</p>
<p>Finally, plan for the end of the document's life. A menu changes with the seasons, a price list expires, and an event handout becomes irrelevant after the event. Decide in advance what the code should do when the document is no longer current: point it to the new version, point it to a page that says the document has been replaced, or retire the printed material. Leaving a code that opens an outdated price list or a past event programme is worse than having no code at all, because it teaches readers that your codes cannot be trusted. A PDF code earns its place by staying current, opening quickly, and giving the reader exactly the document they expected, in a form they can actually read on the phone in their hand.</p>
<table><tr><th>Stage</th><th>Check</th><th>If it fails</th></tr><tr><td>Before printing</td><td>Scan the printed proof on two phones, on mobile data</td><td>Shorten the link, compress the file, or enlarge the code</td></tr><tr><td>When replacing the file</td><td>Scan a printed copy and confirm the new version and date</td><td>Fix the address, clear the cache test, and tell staff</td></tr><tr><td>On a regular schedule</td><td>Re-scan codes for changing documents</td><td>Update the destination or retire the printed material</td></tr></table>""",
  faq=[
  ('Can a QR code hold a whole PDF file inside it?', 'Not practically. Codes are designed for short payloads such as links, and a long payload makes the pattern dense and hard to scan at print size. Use a link code that opens a hosted PDF instead.'),
  ('Should I use a static or dynamic code for a PDF?', 'Use a dynamic code for any document that may change. A dynamic destination can be updated without reprinting, while a static code locks in the exact address printed on it, so moving the file breaks every printed copy.'),
  ('Where should I host the PDF?', 'At a stable, public address you control, such as your own website, with a clean file name and no login requirement. Avoid temporary share links or personal folders whose permissions may change, because either can break the printed code without warning.'),
  ('How large should the PDF be?', 'As small as you can make it without harming legibility. Compress images first, remove unneeded pages, favour real text over scanned images, and test the result on a phone on a mobile connection. If prices or small print become hard to read, the compression went too far.'),
  ('How do I replace the PDF without reprinting?', 'Prepare and check the new file on a phone, replace it at the same public address or update the dynamic destination, then scan a printed copy to confirm the new version and its date. Tell staff the document has changed, and test on a phone that has not cached the old file.'),
  ('Why does the PDF open slowly from a scan?', 'The usual causes are a large file, image-heavy pages, a slow host, or a weak mobile signal. Compress the file, reduce image sizes, split a long document, and test on mobile data rather than only on office Wi-Fi.'),
  ('Should the scan open the PDF directly or a landing page first?', 'Open the PDF directly when it is short and the label says it is a PDF. Use a short landing page first when the file is large, when readers need the date and context before downloading, or when you want one page to offer several related documents.'),
  ('What happens when the PDF becomes outdated?', 'Point the dynamic code to the new version, or to a page that says the document has been replaced, and retire printed material that still points to the old version. Leaving an outdated price list or programme live teaches readers not to trust your codes.'),
  ],
  howto=[
  ("Define the document's job", 'Write one sentence for what the scan must deliver, and test the final result against it.'),
  ('Host it at a stable address', 'Put the PDF on an address you control, with a clean file name and no login wall.'),
  ('Make a short dynamic code', 'Use a short link behind a dynamic code, so the destination can be updated without reprinting.'),
  ('Slim the file for phones', 'Remove unneeded pages, compress images, favour real text, and check prices and small print on a phone.'),
  ('Label the code clearly', 'Say what the scan opens, such as the full menu or price list, so readers are not surprised by a PDF.'),
  ('Proof from print, on mobile data', 'Scan the printed proof on two phones, confirm the right version opens, and check the date inside the document.'),
  ('Replace and re-check on schedule', 'When the document changes, update the destination, scan a printed copy, and re-scan changing documents regularly.'),
  ],
  sources=[
  ('https://www.adobe.com/acrobat/hub/how-to-compress-pdfs-android.html', 'How to Compress a PDF on Any Android Device, Adobe Acrobat', 'Supports the high, medium, and low compression options and the trade-off between smallest file and preserved quality.'),
  ('https://www.pdffiller.com/en/functionality/reduce-pdf-size-on-mobile-conveniently.htm', 'Reduce PDF Size on Mobile Conveniently, pdfFiller, last updated April 7, 2026', 'Supports the point that reducing size conserves storage, speeds upload and download, and eases sharing where file size limits apply.'),
  ('https://pdfgadget.com/tutorials/compress-pdf-android/', 'How to Compress PDF on Android, PDFGadget', 'Supports the illustration that Gmail caps attachments at 25 megabytes while many portals and forms impose smaller limits.'),
  ('https://www.circulateqr.com/guides/qr-code-size-guide', 'QR Code Size Guide for Print: Minimum Size and Distance, updated October 21, 2026', 'Supports keeping the destination link short so the pattern stays sparse, and the four-module quiet zone.'),
  ('https://pngqr.com/guides/qr-code-error-correction-levels.html', 'QR Code Error Correction Levels Explained (L, M, Q, H)', 'Supports the general point that denser patterns are harder to read, via the error correction levels L, M, Q, and H.'),
  ],
 ),
 dict(
  slug='qr-code-on-packaging-label',
  title='QR Code on a Packaging Label: Space, Curves, and Small-Size Rules | FreeQrly',
  desc='A packaging QR code must share a small label with mandatory information, survive curves and handling, and still scan at shelf distance. Here is how to place and size it.',
  h1="On a pack, the QR code must <span class='hl hl-mint'>earn its square centimetres</span>",
  lede='A product label is not a poster. Every square centimetre already has a job: the product name, the ingredients or contents, the quantity, the safety or care information, and the barcode the shop needs at checkout. A QR code has to fit into what is left, without pushing mandatory information off the pack, without wrapping around a curve until it distorts, and without shrinking until only a perfect phone in perfect light can read it. This guide covers the order to plan in: what must stay printed, where the code can go, how large it must be, and how to proof it on the real pack.',
  date='November 4, 2026',
  datePublished='2026-11-04',
  mascot='scanner',
  body="""<p>Start with the label, not the code. Before you draw a QR code anywhere, list everything that must appear on the pack in print, and reserve space for it first. That list depends on the product and the market, and it is not something a QR generator can decide for you. For food, the mandatory particulars commonly include the name, the ingredient list with allergens emphasised, the net quantity, date marking, and the nutrition declaration. For other consumer products, the manufacturer and importer details, a product identifier such as a type, batch, or serial number, and safety information may be required. A QR code can add information, such as full detail, translations, recipes, or recycling guidance, but for most products it does not replace the printed label. Planning the code first and squeezing the mandatory text around it is how labels end up with tiny, unreadable print and a code that still fails.</p>
<p>The European rules illustrate the point clearly, and they are a useful discipline even if you sell elsewhere, because they draw a sharp line between supplementing and replacing. Under Regulation (EU) No 1169/2011, mandatory food information for prepacked food must appear directly on the package or on an attached label, and a QR code is generally an addition to that label, not a substitute for it. Wine in the European Union is a notable exception, where the ingredient list and the full nutrition declaration can be provided through an electronic label reached by a code, but even there the energy value, shown with the symbol “E,” and allergens stay on the physical label, and the electronic page must not carry tracking or marketing. For general consumer products, the European General Product Safety Regulation similarly allows digital labels through a QR code only as a supplement: the mandatory physical information must still appear on the product, its packaging, or an accompanying document. These are summaries for planning, not legal advice, and the current rules for your product and market should be confirmed with your compliance lead before artwork is signed off. The practical lesson is the same everywhere: keep the mandatory information printed, and let the code carry the extra value.</p>
<h2>What the code should do on a pack</h2>
<p>A packaging code works best when it does one clear job that print cannot do as well. Useful jobs include opening the full ingredient or allergen detail in another language, showing how to use, recycle, or refill the product, linking to a batch or recall page, telling the product story, or offering a refill, spare part, or compatible accessory. A code that opens a generic homepage, a social feed, or a promotion with no connection to the pack in the reader's hand wastes the scan and teaches shoppers to ignore the next code they see. Label the code with the job it does, in words that match the pack: “Scan for ingredients and allergens,” “Scan for recycling,” or “Scan for how to use.” A bare code on a pack, with no label, is easy to miss among the barcode, logos, and mandatory text, and it gives the shopper no reason to reach for a phone.</p>
<p>Decide early whether the code is for shoppers or for checkout, because the two jobs have different rules. A shopper code is scanned with a phone, at arm's length, in shop lighting, and it can link to a normal web page. A checkout code must be read by retail scanners at speed, and if it is a GS1 code it must follow GS1 sizing and placement rules, including its relationship to the existing linear barcode. Do not use the same symbol for both jobs unless you have confirmed that it meets both sets of requirements. In practice, most small brands need a shopper code first: a code that adds value after purchase, or helps a shopper choose before purchase, without interfering with the barcode the till needs. Keep the shopper code visually distinct from the checkout barcode, with enough space between them that neither scanner mistakes one for the other, and never place a shopper code where it could cover, crowd, or confuse the checkout barcode.</p>
<p>Use a dynamic code for a pack that will be printed in volume or sold over a long period. Ingredients, recycling guidance, manuals, and product pages all change, and a dynamic destination lets you update the page without reprinting every pack. That matters even more on packaging than on a flyer, because packs may sit in a warehouse, on a shelf, or in a customer's home long after printing. A static code that points to a page you later move, rename, or delete will fail silently on every pack still in circulation. A dynamic code also lets you correct a mistake, such as a wrong link or an outdated instruction, without recalling printed stock. For the edit workflow, see <a href=\"/blog/how-to-edit-a-qr-code-after-printing/\">how to edit a QR code after printing</a>, and for the underlying choice, see <a href=\"/blog/static-vs-dynamic-qr-codes/\">static versus dynamic QR codes</a>.</p>
<h2>Place it flat, clear, and findable</h2>
<p>Placement is where most packaging codes fail, and the failures are physical before they are digital. A code printed across a seam, a fold, an embossed area, or the edge of a label will distort or break, however good the artwork looks flat on screen. A code on a glossy, reflective, or metallic area may glare under shop lights. A code tucked under a flap, behind a seal, or on the base of a pack may never be found. Put the code on the flattest, smoothest panel available, away from seams, folds, embossing, and edges, and keep it where a shopper can see and reach it without turning the pack upside down or peeling anything. On a box, the back or side panel is usually the natural home; on a bottle or jar, the front or back label panel, not the neck or shoulder, is flattest.</p>
<p>Curved surfaces need special care, because a square code wrapped around a cylinder does not stay square from the camera's point of view. The modules at the edges compress horizontally, the finder patterns distort, and the camera may fail to read the whole symbol at once. The practical rules are simple: use the flattest span available, keep the code small relative to the container's diameter so it does not wrap far around the curve, and align it along the straightest axis of the container. Do not place a large code on a narrow bottle, a small tube, or a slim can and hope the camera will compensate. If the flattest panel is too small for a readable code, change the plan: use a shorter link to make a sparser code, move the code to a hang tag, an outer carton, or a leaflet inside the pack, or accept that this particular pack is not a good home for a code at all. A code that only scans when the pack is held perfectly still, at exactly the right angle, is not a working code.</p>
<p>Keep the quiet zone sacred on a pack, where artwork is dense and the temptation to fill every gap is strong. The quiet zone is the clear margin around the code, at least four modules wide on every side, and scanners use it to find the code's edges. On packaging, that margin is easily lost to a background pattern, a border, a neighbouring logo, or a fold line that runs through it. Build the quiet zone into the artwork as a solid, light-coloured patch, not as an afterthought, and do not let text, graphics, or a coloured box intrude into it. If the pack design uses a dark background, give the code a light patch large enough to hold both the code and its quiet zone. A code printed directly onto a dark, patterned, or metallic background, without that patch, is a common and avoidable failure.</p>
<h2>Size: the small-pack problem</h2>
<p>Small packs force a trade-off that must be faced honestly: the code must be large enough to scan, and the label must still hold everything else. For close-range, phone scanning, a practical floor is about 2 by 2 centimetres for the code itself, before any border, label, or quiet zone is added. On a curved bottle or can, where curvature reduces the readable area, a slightly larger code of about 2.5 to 3 centimetres wide is a safer target. Those are floors for shopper codes scanned at close range, not targets for every situation. A code scanned from further away, in poorer light, or by an older phone needs to be larger, following the widely used rule of thumb that the code should be about one tenth of the scanning distance. A code that will be scanned from 30 centimetres away should therefore be at least about 3 centimetres wide, and a code on a shelf-edge or display unit scanned from further away needs to grow accordingly.</p>
<p>GS1 sizing for retail-scannable codes gives a more precise, and stricter, picture, and it is worth understanding even if your code is only for shoppers, because it shows how module size drives the whole calculation. GS1 specifies a permitted X-dimension, the width of one module, of 0.396 to 0.990 millimetres for QR codes scanned at retail point of sale. At the smallest X-dimension, a code 29 modules across, plus the required four-module quiet zone on each side, measures 14.6 by 14.6 millimetres in total. That is a minimum for that particular module count, not a universal target: a longer payload produces more modules, and more modules at the same X-dimension produce a larger code. GS1's own guidance for retail packaging also notes that printing larger, for example 20 to 25 millimetres, may improve scanning performance, so minimums should be treated as floors, not goals. The calculation to remember is simple: count the modules across, add eight for the quiet zone, four on each side, and multiply by the module width. If the result does not fit the flat panel you have, shorten the destination or move the code, rather than shrinking the modules below a readable size.</p>
<table><tr><th>Pack situation</th><th>Size to aim for</th><th>Why</th></tr><tr><td>Flat box or pouch, phone scan at close range</td><td>At least 2 by 2 cm for the code alone</td><td>Modules stay large enough for ordinary phones</td></tr><tr><td>Curved bottle, jar, or can</td><td>2.5 to 3 cm, on the flattest panel</td><td>Curvature compresses edge modules and shrinks the readable area</td></tr><tr><td>Retail-scannable GS1 code, 29 modules</td><td>At least 14.6 by 14.6 mm including the quiet zone; larger is better</td><td>GS1 minimum X-dimension is 0.396 mm per module</td></tr></table>
<p>Density is the hidden variable in every small-pack decision. A short link produces a sparse code with large modules that survive small print, curves, and wear. A long link, a link full of tracking parameters, or a code that encodes a lot of text directly produces a dense code with small modules that need more physical size to stay readable. On a small label, the most effective size increase is often not a larger code at all, but a shorter destination. Use a short, stable address behind a dynamic code, strip unnecessary tracking parameters from the printed link, and put the extra detail on the landing page, not inside the code. If you add a logo to the centre of the code, use a higher error correction level, such as Q or H, keep the logo small and clear of the corner squares, and enlarge the code to compensate, because the logo consumes part of the error correction budget. Error correction levels run from L, which recovers about 7 percent, through M at about 15 percent and Q at about 25 percent, to H at about 30 percent, and those percentages are ceilings for damage, not a budget to spend carelessly on decoration.</p>
<h2>Materials, handling, and proof on the real pack</h2>
<p>Packaging lives a harder life than paper. It is handled, stacked, chilled, wetted, rubbed, and exposed to light, and each of those conditions can degrade a code that scanned perfectly on a design proof. Glossy films glare, matte films read more evenly, condensation on a chilled bottle can blur the surface, and a code printed on a flexible pouch can crease along a fold. Choose materials and finishes with scanning in mind: favour matte over high gloss where you can, keep the code away from areas that crease or stretch, and confirm the print process and resolution with your printer. Export the code as a vector file, and confirm the printer has not resampled, recolored, or cropped it. For a wider pre-print run-through, use <a href=\"/blog/pre-print-qr-code-checklist/\">the pre-print QR code checklist</a> alongside your physical proof.</p>
<p>Proof on the real pack, filled, sealed, and handled as a customer will handle it. Print a sample label, apply it to the actual container, fill the container if weight or shape changes how it sits, and scan it with more than one phone, in shop-like light, at the distance a shopper will actually stand. Test it with condensation if the product is chilled, test it after the pack has been handled and stacked, and test it at a slight angle, because shoppers rarely hold a pack perfectly square to the camera. If the code is for retail scanning, verify it with a barcode verifier or a GS1 check service where available, rather than relying only on a phone scan, because a phone that reads a code slowly is not the same as a checkout scanner that must read it at speed. If any test fails, fix the cause in order: shorten the destination, enlarge the code, clear the quiet zone, improve contrast, move the code to a flatter panel, or change the finish. Do not fix a failing code by adding a second code beside it, which only confuses both shoppers and scanners.</p>
<p>Finally, plan for the pack's whole life, not just its launch. A dynamic code lets you update the destination when ingredients, instructions, or recycling guidance change, but it does not excuse a pack that was never proofed or a mandatory label squeezed to make room. Keep a record of what each code links to and the printer proof that passed, so a reprint does not silently reintroduce a failed layout. When a product is reformulated or discontinued, update the destination or retire the code deliberately, rather than leaving packs in circulation that open an outdated page.</p>
<table><tr><th>Check</th><th>Pass looks like</th><th>Common failure</th></tr><tr><td>Mandatory label space</td><td>All required text stays printed and legible</td><td>Code crowds out ingredients, allergens, or safety text</td></tr><tr><td>Flat panel and quiet zone</td><td>Code sits flat, clear of seams, folds, and artwork</td><td>Code wraps a curve or loses its margin to graphics</td></tr><tr><td>Size and density</td><td>Short link, modules large enough for the panel</td><td>Long link shrunk onto a tiny, dense code</td></tr><tr><td>Real-pack proof</td><td>Scans on two phones, filled and handled, in shop light</td><td>Code only ever tested flat on screen</td></tr></table>""",
  faq=[
  ('Can a QR code replace mandatory information on a pack?', 'For most products, no. A code can add detail, translations, or recycling guidance, but mandatory particulars generally stay printed on the pack. EU food and product safety rules draw this line explicitly, with wine e-labels as a narrow exception where energy and allergens still stay printed.'),
  ('How small can a QR code be on packaging?', 'For a phone scan at close range, treat about 2 by 2 cm for the code alone as a floor, and 2.5 to 3 cm on a curved bottle or can. For a retail-scannable GS1 code of 29 modules, the GS1 minimum is 14.6 by 14.6 mm including the quiet zone, and printing larger improves performance.'),
  ('Why do codes fail on curved bottles and cans?', 'Curvature compresses the modules at the edges and distorts the finder patterns, so the camera cannot read the whole symbol at once. Use the flattest panel, keep the code small relative to the container diameter, align it along the straightest axis, and proof it on a filled container.'),
  ('Where should the code go relative to the checkout barcode?', 'Keep them clearly separate, with enough space that neither scanner mistakes one for the other, and never let a shopper code cover or crowd the checkout barcode. If a code is for retail scanning, follow GS1 placement rules for that symbol, including its position relative to the linear barcode.'),
  ('Should a packaging code be static or dynamic?', "Dynamic, for any pack printed in volume or sold over a long period. Ingredients, instructions, and recycling pages change, and a dynamic destination can be updated without reprinting packs still in warehouses, on shelves, or in customers' homes."),
  ('Does a logo in the code affect small-label scanning?', 'Yes. A logo covers part of the pattern and consumes error correction, so use level Q or H, keep the logo small and clear of the corner squares, and enlarge the code to compensate. On a very small label, a plain code with a short link usually scans more reliably than a decorated one.'),
  ('How do I proof a packaging code properly?', 'Print a sample on the real label material, apply it to the actual filled container, and scan it with more than one phone in shop-like light, at a realistic distance and angle. Test chilled or handled packs too, and use a verifier or GS1 check service for retail-scannable codes.'),
  ('What should the code link to?', 'One clear job the pack cannot do in print: full ingredients or allergens, how to use or recycle, a batch or recall page, or a refill or spare part. Label the code with that job, and avoid a generic homepage or an unrelated promotion.'),
  ],
  howto=[
  ('Reserve mandatory space first', 'List everything that must stay printed, and plan the code into what is left, not the other way round.'),
  ('Pick one job and label it', 'Choose a single shopper job, such as ingredients, recycling, or how to use, and write that job beside the code.'),
  ('Use a short dynamic link', 'Keep the destination short so the pattern stays sparse, and use a dynamic code so the page can be updated without reprinting packs.'),
  ('Place it flat and clear', 'Put the code on the flattest panel, away from seams, folds, embossing, and the checkout barcode, with its quiet zone intact.'),
  ('Size it for the real distance', 'Aim for at least 2 cm on flat packs and 2.5 to 3 cm on curved packs, and follow GS1 minimums for retail-scannable codes.'),
  ('Proof on the real filled pack', 'Scan a sample label on the actual container, with more than one phone, in shop light, including chilled or handled conditions.'),
  ('Record and maintain it', 'Note what the code links to and when the artwork passed, and update or retire the destination when the product changes.'),
  ],
  sources=[
  ('https://www.gs1uk.org/knowledge-hub/qr-codes-powered-by-gs1/how-big-should-a-qr-code-powered-by-gs1-be', 'How Big Should a QR Code Powered by GS1 Be?, GS1 UK, last reviewed February 4, 2025', 'Supports the 0.396 to 0.990 mm X-dimension range and the 14.6 by 14.6 mm minimum for a 29-module code including the quiet zone.'),
  ('https://www.gs1uk.org/knowledge-hub/my-numberbank/qr-code-sizing-through-my-numberbank-a-guide-for-users', 'QR Code Sizing Through My Numberbank, GS1 UK', 'Supports the 14.6 mm minimum including the quiet zone and the point that printing larger, for example 20 to 25 mm, may improve performance.'),
  ('https://digital-link.com/guides/qr-codes-on-food-packaging/', 'How to Add QR Codes to Food Packaging for Regulatory Info', 'Supports the EU Regulation 1169/2011 position that mandatory particulars stay printed, and the wine exception where energy and allergens stay on the label.'),
  ('https://euverify.com/resource/gpsr-labelling-requirements/', 'GPSR Labelling Requirements: EU Product Safety Label Guide, updated September 25, 2026', 'Supports the General Product Safety Regulation position that digital labels supplement, but do not replace, mandatory physical labelling.'),
  ('https://pageloot.com/qr-codes-on/bottles-and-cans/', 'How to Use QR Codes on Bottles & Cans, Pageloot', 'Supports the curved-surface guidance, the 2.5 to 3 cm size for bottles and cans, avoiding seams and necks, and the 10-to-1 distance rule.'),
  ('https://pngqr.com/guides/qr-code-error-correction-levels.html', 'QR Code Error Correction Levels Explained (L, M, Q, H)', 'Supports the L 7 percent, M 15 percent, Q 25 percent, and H 30 percent error correction levels.'),
  ],
 ),
 dict(
  slug='video-qr-code',
  title='Video QR Code: Link a Video Without Making People Type a URL | FreeQrly',
  desc='A practical guide to video QR codes — when to link straight to YouTube or Vimeo, when to use a landing page instead, and how to test the code before you print it.',
  h1="Video QR Codes That <span class='hl hl-mint'>Actually Play</span> When Scanned",
  lede='A video QR code is not a video squeezed into a square. It is a short, scannable link to a video that already lives somewhere watchable. Get the hosting and privacy settings right first, and the code itself becomes the easy part.',
  date='November 4, 2026',
  datePublished='2026-11-04',
  mascot='studio-qr',
  body="""<p>A poster, a product box, a handout, or a trade-show banner can only hold so much text. A video QR code solves a very specific problem: it lets someone standing in front of that printed surface watch a video without typing a long address, searching for a title, or guessing which result is yours. One scan should take them straight to play. When it does not, the fault is almost never the square itself. It is usually the link behind it, the privacy setting on the video, or a print choice that made a perfectly good code hard for a phone camera to read.</p>
<p>That is why this guide starts before the generator. First, decide where the video lives and who is allowed to watch it. Then decide whether the scan should land directly on the video or on a page that introduces it. Only then should you generate, style, and test the code. Done in that order, a video QR code is reliable, cheap, and easy to update. Done in reverse, you can end up reprinting a flyer because a private video refused to play, or because a direct link sent viewers into a feed of unrelated recommendations when a simple landing page would have kept them on your message.</p>
<h2>Why a QR code cannot contain the video itself</h2>
<p>It helps to be blunt about the limit, because it shapes every later decision. A QR code holds text, not media. At its largest size, version 40 with the lowest error-correction level, a standard QR code holds up to 2,953 bytes of binary data, or 4,296 alphanumeric characters. That is roughly 3 kilobytes. Even a short, heavily compressed video clip is thousands of times larger. No generator can honestly put a video file inside a code, and any tool that claims otherwise is really uploading the video somewhere and linking to it on your behalf.</p>
<p>The practical consequence is simple: the video must have a home with a playable link before you make the code. YouTube, Vimeo, Google Drive, Dropbox, or a page on your own website can all serve as that home, provided the link opens the video without asking the viewer for access they do not have. If the video only exists in your camera roll, on a private hard drive, or inside an editing project, it has no address yet, and there is nothing useful for a QR code to point to. Upload first, copy the share link second, and generate the code third.</p>
<h2>Direct link or landing page: the decision that matters most</h2>
<p>There are two honest routes, and neither is right for every use. A direct link sends the scanner straight to the video on YouTube, Vimeo, or another host. A landing-page link sends the scanner to a page you control, where the video sits alongside a title, a short description, related links, and a clear next step. The direct route is faster. The landing-page route gives you context, branding, and control over what happens after the video ends.</p>
<p>Choose the direct link when the video is the whole message and the viewer already knows why they are watching it. A how-to clip on a product box, a trailer on a poster, a welcome video at a venue entrance, or a demo at a trade-show booth all fit this pattern. The viewer scans, the video plays, and nothing else needs explaining. The fewer taps between scan and play, the better, and a direct link removes an entire page from that path.</p>
<p>Choose a landing page when the video needs an introduction, when one scan should offer more than one video, or when you do not want the host platform to decide what viewers see next. On YouTube, for example, a direct link can lead viewers toward recommendations and related videos once yours ends. That is fine for discovery, but poor for a sales page, a training module, or a fundraiser where the next step should be a form, a booking button, or a second video in a series. A landing page keeps the viewer in your frame, with your headline, your call to action, and your links, rather than handing the ending to an algorithm.</p>
<p>A landing page is also the safer choice when the video itself might change. A product demo gets re-shot, a speaker recording gets replaced by a cleaner edit, or a seasonal video gets swapped for a new one. With a dynamic code pointing at your own landing page, you can swap the embedded video without reprinting anything. With a static code pointing directly at a single video address, a deleted or replaced video means a dead code and, in print, a dead flyer. If the video is likely to be updated, or if the printed material will live for months, that flexibility alone can justify the extra page.</p>
<table>
<tr><th>Route</th><th>Best for</th><th>Watch out for</th></tr>
<tr><td>Direct link to YouTube or Vimeo</td><td>One video, one clear purpose, fastest path to play</td><td>Privacy setting must allow anyone with the link to watch; recommendations may follow on YouTube</td></tr>
<tr><td>Landing page you control</td><td>Series, context, calls to action, videos you may replace</td><td>Needs one extra tap to play; keep the page fast and the play button obvious</td></tr>
<tr><td>Direct file link, such as Drive or Dropbox</td><td>Internal or simple sharing where a host page is unnecessary</td><td>Sharing must be set to anyone with the link, and the file format must play in a phone browser</td></tr>
</table>
<h2>Direct links done right: YouTube and Vimeo</h2>
<p>On YouTube, start from the video itself and use the Share button under the player, then copy the link it gives you. That share link is designed to open the video directly, and it is shorter and cleaner than copying the address bar with extra parameters attached. Before you generate anything, check the visibility setting, because it decides who can actually watch. YouTube offers Public, Unlisted, and Private. Public videos can be viewed by anyone on YouTube and shared with anyone. Unlisted videos can be viewed and shared by anyone with the link, without needing a Google account, but they do not appear on your channel page or in search results unless someone adds them to a public playlist. Private videos can be seen only by you and the people you choose, so a private video is the wrong choice for a public QR code: most scanners will hit an error instead of a play button.</p>
<p>For most printed video codes, Unlisted is the sweet spot when you want sharing without search discovery. A workshop handout, a product insert, or a private event program can use an Unlisted link so that only people who scan the code, or receive the link from someone who did, can watch. Just remember that Unlisted is not locked down: anyone with the link can reshare it. If the content is confidential, paid, or shows people who have not agreed to be public, do not rely on Unlisted. Use Private with named invitations, or put the video behind a page with its own access control, and accept that a simple public QR code is not the right tool for that job.</p>
<p>On Vimeo, the same principle applies with different labels. Copy the video share link from the player, then check the privacy setting so that anyone with the link can watch. Vimeo also suits cases where YouTube's recommendations are a drawback: a client presentation, a portfolio piece, or a brand film where you do not want the viewer swept into unrelated videos afterward. If you use a password on Vimeo, remember that the password is a second step the scanner must complete, so print it near the code only if you genuinely need that gate, and test the full flow, password included, before printing.</p>
<p>Two small details prevent common failures. First, test the link in a private or incognito browser window, signed out of your accounts, before you encode it. If it plays there, it will play for a stranger. If it asks you to sign in, the privacy setting is wrong. Second, if the code should open at a particular moment, set the start time before you copy the link, rather than hoping viewers will scrub to the right spot. A short clip that starts at the right moment feels intentional; a long video that starts at the beginning feels like homework.</p>
<h2>When a landing page earns its extra tap</h2>
<p>Use the landing page to solve problems a direct link cannot. Offer a playlist or a series in order, rather than a single clip. Add captions, a transcript, or a downloadable handout beside the video for viewers who cannot play sound. Include a booking link, a product link, or a feedback form directly under the video, so the moment of attention does not evaporate once the clip ends. For events, a landing page can also hold the schedule, the venue map, and the contact details that a single video cannot carry. In each case, the QR code is still doing one job — getting the person to the right place — but the page does the rest of the work.</p>
<h2>Design and print: making the code easy to scan</h2>
<p>Video codes are often printed where people are moving, holding a phone one-handed, or standing farther away than the designer imagined. Size is therefore the first design decision, not an afterthought. A widely used rule of thumb is the 10:1 ratio: the code should be at least one tenth as wide as the distance it will be scanned from. A code scanned from 30 centimetres away should be at least 3 centimetres wide; a poster read from 1 metre away needs a code at least 10 centimetres wide. These are minimums, not targets, and denser codes, poor light, and glossy surfaces all argue for going larger.</p>
<p>Leave a quiet zone — a blank margin at least four modules wide on all four sides — around the code. Scanners use that empty border to find where the pattern starts and ends, so text, logos, or decorative borders pressed against the edge can confuse detection. Print dark modules on a light background, and aim for a contrast ratio of at least 4:1 between the code and its background. Black on white always works. Dark navy on cream can work. Light modules on a dark background, pale colours on pale paper, and busy photographs behind the code are the usual suspects when a code looks fine but scans slowly or not at all.</p>
<p>If you add a logo or a play-button icon in the centre, use a higher error-correction level, because the logo deliberately covers part of the pattern. QR codes offer four levels: L recovers about 7 percent, M about 15 percent, Q about 25 percent, and H about 30 percent of damaged or obscured data. Level H is the usual choice for a code with a centre logo, while M is a sensible default for a clean code. Higher correction makes the code denser, so a logo code usually needs to be printed slightly larger than a plain code carrying the same link. For a deeper look at sizing and contrast, see the <a href=\"/blog/qr-code-print-size-guide/\">print size guide</a> and the <a href=\"/blog/qr-code-troubleshooting-guide/\">troubleshooting guide</a> before you commit to a print run.</p>
<p>For print, export a vector file such as SVG or PDF when you can, or a high-resolution PNG at 300 pixels per inch at final size. A small PNG stretched onto a large banner softens the module edges and can turn a sharp code into a blurry one. For screens, the same rules apply in miniature: keep the code large enough on the slide or display, keep it on a light panel rather than over a photograph, and do not animate it, fade it, or place it where a presenter will stand in front of it. A video code on a presentation slide should be shown long enough, and large enough, for the back row to scan it, not flashed for two seconds at the end.</p>
<h2>Test the whole journey, not just the square</h2>
<p>Testing a video QR code means testing the journey a stranger will take, not just whether your own phone reads the pattern. Start on screen: scan the code with two different phones, ideally an iPhone and an Android phone, and ideally with one older device in the mix. Older cameras focus more slowly and struggle with dense codes, so a code that only works on a flagship phone is not ready for print. Open the link in a private browser window, signed out, and confirm the video plays without a sign-in prompt, a permission request, or a \"video unavailable\" message.</p>
<p>Then test a real printed proof at the real size, on the real material, at the real distance, and in the real light. Glossy paper glares under venue lights, curved packaging distorts the pattern, and a code that scanned perfectly on your desk can fail on a sunlit window or a dim corridor wall. Walk the distance a viewer will stand at, hold the phone the way they will hold it, and time how long it takes from scan to play. If it takes more than a few seconds, or only works at one angle, make the code larger, raise the contrast, shorten the link, or move it to a flatter, better-lit spot. Fixing any of those on a proof costs minutes; fixing them after a print run costs the whole run.</p>
<h2>Common mistakes, and how to avoid them</h2>
<p>The most common mistake is encoding a private video and discovering the problem after printing. The second is encoding a long, parameter-heavy link that makes the code dense and fragile, when a short link or a dynamic redirect would have kept it simple. The third is printing too small for the viewing distance. All three are preventable with the same habit: test the link signed out, test the proof at real distance, and treat the 10:1 size rule as a floor.</p>
<p>For related how-to guides, see <a href=\"/blog/how-to-scan-a-qr-code/\">how to scan a QR code</a> <a href=\"/blog/how-to-create-a-dynamic-qr-code/\">how to create a dynamic QR code</a> and <a href=\"/blog/qr-codes-for-events/\">QR codes for events</a> if the video is part of a larger event experience. FreeQrly supports all 17 QR code types, but the video itself still needs a host, a playable link, and a matching privacy setting.</p>""",
  faq=[
  ('Can a QR code store a video file directly?', 'No. A standard QR code holds at most about 3 kilobytes of binary data at its largest size, far less than any video file. Host the video on YouTube, Vimeo, Drive, or your own site, and encode the playable link instead.'),
  ('Should I link directly to YouTube or use a landing page?', 'Link directly when the video is the whole message and speed matters. Use a landing page when you need context, multiple videos, a call to action, or the ability to swap the video later without reprinting.'),
  ('What YouTube privacy setting should I use for a public QR code?', 'Public or Unlisted. Unlisted videos can be viewed and shared by anyone with the link, without a Google account, but they stay out of search and your channel page. Private videos only play for people you invite, so they fail for general scanners.'),
  ('Can I change the video after printing the QR code?', 'Only if the code is dynamic, or if it points to a landing page you control. A static code encodes its destination permanently, so replacing the video means reprinting. Use a dynamic code for anything that may be updated.'),
  ('How big should a printed video QR code be?', 'At least one tenth of the scanning distance, as a minimum. A code scanned from 30 centimetres away should be at least 3 centimetres wide, and a poster read from 1 metre away needs at least 10 centimetres. Go larger in poor light or on glossy material.'),
  ('Why does my video QR code scan but not play?', 'The usual causes are a private video, a sharing setting that requires sign-in, a deleted or region-restricted video, or a file format that will not play in a phone browser. Test the link in a private browser window signed out before printing.'),
  ('Can I put a logo or play icon in the centre of a video QR code?', 'Yes, if you use high error correction, level H, and print the code slightly larger. Test the styled code on more than one phone, because a logo covers data modules by design and a dense or low-contrast code may fail after styling.'),
  ('Does the viewer need a special app to scan a video QR code?', 'No. A phone camera reads the code and opens the link in the YouTube or Vimeo app, or in the browser, depending on the host. The video host, not a QR app, handles playback.'),
  ],
  howto=[
  ('Host the video first', 'Upload the video to YouTube, Vimeo, Drive, or your own site, and confirm it has a playable link before you generate anything.'),
  ('Set the privacy setting', 'Choose Public or Unlisted on YouTube, or the equivalent anyone-with-the-link setting on Vimeo, and test the link in a private browser window signed out.'),
  ('Choose direct or landing page', 'Link directly for a single video with one purpose, or point a dynamic code at a landing page when you need context, multiple videos, or future swaps.'),
  ('Generate a short, dynamic code', 'Paste the short share link, prefer a dynamic code so the destination can change, and keep the pattern as simple as the link allows.'),
  ('Size and style it for print', 'Apply the 10:1 distance rule, keep a four-module quiet zone and at least 4:1 contrast, use level H error correction if you add a logo, and export SVG or high-resolution PNG.'),
  ('Test the full journey', 'Scan a real printed proof with two phones, including an older one, at the real distance and light, and watch through to the ending and next step.'),
  ('Print and keep a record', 'Only approve the full run after the proof passes, and note which printed items point to which video or landing page so future updates are easy.'),
  ],
  sources=[
  ('https://bitly.com/blog/how-much-data-can-a-qr-code-store/', 'How Much Data Can a QR Code Store?', 'Accessed 2026-11-04; supports the 2,953-byte, 4,296-character, and 7,089-digit capacity limits at version 40, level L.'),
  ('https://support.google.com/youtube/answer/157177?hl=en-GB&co=GENIE.Platform%3DAndroid', 'Change video privacy settings - YouTube Help', 'Accessed 2026-11-04; supports the Public, Unlisted, and Private definitions, including that Unlisted videos can be viewed and shared by anyone with the link.'),
  ('https://replug.io/blog/how-to-make-a-qr-code-for-a-video', 'QR Code for a Video: How to Make One (YouTube, Drive, MP4)', 'Accessed 2026-11-04; supports that a QR code holds a link, not a video file, and that private videos will not play for scanners.'),
  ('https://pageloot.com/video-qr-code-generator/', 'Video QR Code Generator', 'Accessed 2026-11-04; supports the host, copy, create flow and that a direct file in an unusual format may not play in a phone browser.'),
  ('https://www.circulateqr.com/guides/qr-code-size-guide', 'QR Code Size Guide for Print: Minimum Size and Distance', 'Updated October 21, 2026; supports the 10:1 distance rule, the 2 x 2 cm practical minimum, and the four-module quiet zone.'),
  ('https://www.cwtch.es/guide-qr-codes.html', 'QR Codes: Size, Error Correction and Making One That Scans', 'Last updated November 2, 2026; supports error-correction levels L 7 percent, M 15 percent, Q 25 percent, H 30 percent, and testing with more than one phone.'),
  ('https://www.uniqode.com/blog/qr-code-best-practices/qr-code-printing-guideline', 'How to Print a QR Code: File Format, Materials and Checklist (2026)', 'Accessed 2026-11-04; supports the at least 4:1 contrast ratio, vector SVG or EPS export, and error correction M or higher for print.'),
  ],
 ),
 dict(
  slug='qr-code-event-ticket-entry',
  title='QR Code Event Ticket Entry: One Code Per Ticket, Without Door Chaos | FreeQrly',
  desc='How one-code-per-ticket entry works — issuing unique ticket codes, running the door scan, handling duplicates and re-entry, and surviving weak Wi-Fi.',
  h1="Event Entry Where <span class='hl hl-mint'>One Ticket Means One Scan</span>",
  lede='A ticket QR code is not a poster code. It is a single-use key tied to one ticket record, and the door scan is a lookup, not just a link. Get uniqueness, duplicate handling, and the offline backup right, and entry becomes the calmest part of the event.',
  date='November 4, 2026',
  datePublished='2026-11-04',
  mascot='batch',
  body="""<p>Every organiser knows the door moment. A queue forms, phones are fumbled, screens are dim, and a volunteer is trying to find a name on a list while the next person waits in the rain. QR code ticket entry exists to replace that scramble with a single action: show a code, scan it, and get a clear answer. But the code only helps if it is unique to one ticket, if the scanner checks it against a live record, and if the team knows exactly what to do when the answer is not a clean green tick. A shared event code that anyone can copy will not do that job, however nicely it is printed.</p>
<p>This guide covers the system, not just the square. It explains how one-code-per-ticket entry works, how to issue codes, how to run the door on the day, how to handle duplicates, re-entry, and the guest whose phone has died, and how to keep entry moving when the venue Wi-Fi fails. It assumes you are using a ticketing or check-in tool for validation, because a free QR generator alone cannot mark a ticket as used. FreeQrly can create the codes and the event pages around them, but the used-or-not decision must live in a ticket record that every gate can see, or at least reconcile.</p>
<h2>One ticket, one code, one record</h2>
<p>The core rule is simple: every ticket carries its own QR code and its own ticket identifier, and no two tickets share the same code. When an attendee registers or buys a ticket, the ticketing platform assigns that unique code and ties it to their ticket record. The code itself almost never contains personal details. It usually holds a unique reference string, often encrypted or signed, that points to a single ticket record in the platform database. The scanner reads the reference, the platform looks it up, and the answer comes back as one of a small set of results: Valid, Invalid, Duplicate, or Expired.</p>
<p>That distinction matters, because it separates two kinds of QR code that organisers often confuse. An event QR code shares the same content with everyone: the schedule, the venue map, the registration page. An event ticket QR code is unique to each attendee, and its job is validation, duplicate prevention, and attendance tracking. Use the shared code to tell people about the event. Use the unique code to let them in. If you print the same code on every ticket, you have built a poster, not a ticket, and anyone who photographs it can walk in with it.</p>
<h2>What the scanner should return, and why four answers beat two</h2>
<style>
.prose .qr-fig{background:#fff;border:1px solid #E8E0CE;border-radius:20px;padding:40px 44px;margin:36px 0}
.prose .qr-fig-eyebrow{font-size:12px;letter-spacing:2.5px;font-weight:bold;color:#8a6a1d;margin:0 0 12px}
.prose .qr-fig-title{font-size:28px;line-height:1.25;font-weight:bold;color:#1E2A32;margin:0 0 6px;letter-spacing:-.2px}
.prose .qr-fig-sub{font-size:15px;color:#666;line-height:1.7;margin:0 0 8px}
.prose .qr-fig-rule{width:48px;height:3px;background:#D9A441;margin:16px 0 28px}
.prose .qr-fig-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.prose .qr-fig-scroll svg{display:block;width:100%;min-width:620px;height:auto}
.prose .qr-fig-foot{font-size:13px;color:#777;line-height:1.7;margin:26px 0 0}
@media (max-width:640px){.prose .qr-fig{padding:24px 20px}.prose .qr-fig-title{font-size:22px}}
</style>
<figure class="qr-fig">

    <p class="qr-fig-eyebrow">DIAGRAM</p>
    <div class="qr-fig-title">What the scanner should return</div>
    <p class="qr-fig-sub">Not yes or no — four answers, each with its own response.</p>
    <div class="qr-fig-rule"></div>
    <div class="qr-fig-scroll"><svg viewBox="0 0 900 480" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">
      <defs>
        <marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
          <path d="M0,0 L9,3 L0,6 Z" fill="#2F4A62"/>
        </marker>
      </defs>
      <!-- scanner box -->
      <rect x="20" y="240" width="170" height="70" rx="12" fill="#2F4A62"/>
      <text x="105" y="269" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">Scanner reads</text>
      <text x="105" y="291" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">the code</text>
      <!-- fan-out lines -->
      <line x1="190" y1="275" x2="262" y2="105" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
      <line x1="190" y1="275" x2="262" y2="205" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
      <line x1="190" y1="275" x2="262" y2="305" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
      <line x1="190" y1="275" x2="262" y2="405" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
      <!-- row 1: Valid -->
      <rect x="270" y="73" width="150" height="64" rx="32" fill="#2F4A62"/>
      <text x="345" y="112" text-anchor="middle" font-size="16" font-weight="bold" fill="#fff">Valid</text>
      <text x="440" y="103" font-size="15" font-weight="bold" fill="#1E2A32">Welcome them in</text>
      <text x="440" y="126" font-size="13" fill="#666">first scan of a real ticket</text>
      <!-- row 2: Invalid -->
      <rect x="270" y="173" width="150" height="64" rx="32" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
      <text x="345" y="212" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">Invalid</text>
      <text x="440" y="203" font-size="15" font-weight="bold" fill="#1E2A32">Check carefully, send to help desk</text>
      <text x="440" y="226" font-size="13" fill="#666">matches no ticket — likely fake or wrong event</text>
      <!-- row 3: Duplicate -->
      <rect x="270" y="273" width="150" height="64" rx="32" fill="#fff" stroke="#D9A441" stroke-width="2"/>
      <text x="345" y="312" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">Duplicate</text>
      <text x="440" y="303" font-size="15" font-weight="bold" fill="#1E2A32">Stop, verify identity, escalate</text>
      <text x="440" y="326" font-size="13" fill="#666">ticket already scanned</text>
      <!-- row 4: Expired -->
      <rect x="270" y="373" width="150" height="64" rx="32" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
      <text x="345" y="412" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">Expired</text>
      <text x="440" y="403" font-size="15" font-weight="bold" fill="#1E2A32">Explain the window, offer rebooking</text>
      <text x="440" y="426" font-size="13" fill="#666">real ticket, outside its valid window</text>
    </svg></div>
    <p class="qr-fig-foot">Train staff on the exact wording and colour of each result in your chosen tool — and rehearse the duplicate case.</p>
</figure>
<p>A good door scanner does not just say yes or no. It distinguishes Valid, meaning a first scan of a real ticket; Invalid, meaning the code matches no ticket on file and is likely fake, photoshopped, or for a different event; Duplicate, meaning the ticket has already been scanned; and Expired, meaning the ticket is real but outside its valid date or time window. Staff need those distinctions, because each one calls for a different response. A Valid scan means welcome them in. An Invalid scan means check the ticket carefully and send the guest to the help desk, not into an argument at the gate. A Duplicate scan means stop, verify identity, and escalate. An Expired scan means explain the window and offer the correct session or a rebooking route if one exists.</p>
<p>Train staff on the exact wording and colour of each result in your chosen tool, and rehearse the duplicate case specifically. In the moment, a volunteer who has only practised the happy path will hesitate, wave someone through, or argue. A volunteer who has practised the duplicate script — pause, keep the guest politely to one side, call a supervisor, check name and order reference — will protect both the event and the guest, including the guest who is the victim of a forwarded screenshot rather than the person who forwarded it. The supervisor, not the gate volunteer, should make the final call on contested duplicates, and that rule should be written down before doors open.</p>
<h2>Issuing tickets that survive the real world</h2>
<p>Issue codes early enough that guests can find them, but keep the ticket design simple enough to scan under pressure. The QR code should be large on the ticket, on a light background, with a clear quiet zone around it, and with the ticket identifier printed in human-readable text nearby. That text is the fallback when a code will not scan: staff can type or search the identifier, the surname, the email address, or the order reference. A ticket that only works when its code scans perfectly is a ticket designed for a demo, not a door.</p>
<p>Support both phone screens and printouts. A meaningful share of any audience will print, and older audiences especially, and any scanner that reads a phone screen reads paper more reliably. Do not require guests to download an app to show a ticket. Guests should only need the code from their email or printout; only the door team needs the scanning app. If your flow forces every guest through an app install, account creation, or login at the gate, you have added a queue before the queue.</p>
<h2>Running the door: lanes, devices, and the help desk</h2>
<p>Door design is queue design. Separate the main scan lanes from the help desk, so that walk-ins, name changes, guests without a phone, and disputed tickets do not block guests who have a working code ready. Put signs before the check-in desk telling guests to have their QR code ready and to turn up screen brightness. That single sign, repeated in the confirmation email, prevents a surprising amount of delay, because dim screens scan slowly, especially outdoors and in bright sunlight.</p>
<p>Use dedicated scanning devices where you can. Staff phones receive calls, notifications, and run out of battery, and a phone that dies mid-rush takes a lane with it. If you must use staff phones, put them in a mode that silences interruptions, charge them fully, and keep power banks at every lane. Keep the camera lens clean, ask guests to hold the code steady in the centre of the scanner frame, and keep the scanner app as the only task on that device during entry. A rehearsal that includes a flat battery, a cracked screen, and a guest with a dead phone will teach the team more than a rehearsal where everything works.</p>
<table>
<tr><th>Door role</th><th>Job on the day</th><th>What they need</th></tr>
<tr><td>Scan lane staff</td><td>Scan, read the result, admit or redirect</td><td>Charged device, scanner app, clear Valid, Invalid, Duplicate, and Expired wording</td></tr>
<tr><td>Help desk staff</td><td>Walk-ins, name changes, dead phones, disputed duplicates</td><td>Guest list search by name, email, and order reference, plus supervisor contact</td></tr>
<tr><td>Supervisor</td><td>Final calls on duplicates, re-entry, and exceptions</td><td>Live attendance view across all gates, and authority to override</td></tr>
</table>
<h2>Duplicates, re-entry, and the screenshot problem</h2>
<p>Duplicate handling is where ticket entry earns its keep, and where it most often goes wrong. The rule for a single-entry event is that the code is marked used on first scan and refused afterwards. That single control stops reprints and forwarded tickets at the door, provided all gates share the same live record. If two gates scan independently without syncing, the same code can enter twice, once at each gate, before anyone notices. Multi-gate scanning must therefore sync to one live dashboard, or the event must accept that risk and plan a reconciliation step.</p>
<p>Decide the re-entry policy before you sell tickets, and state it on the ticket. Some events are single-entry by design: a concert, a theatre show, a timed exhibition. Others need re-entry: a multi-day festival, a trade show where attendees leave for lunch, a conference with off-site sessions. Many platforms make re-entry a toggle per event, so a concert can disable it and a festival can enable it. Whatever you choose, the scanner behaviour must match the promise. If re-entry is allowed, the scanner should record an exit and a re-entry, not flag the second scan as a duplicate. If re-entry is not allowed, staff need a clear exception process for genuine cases, such as a medical exit, handled by a supervisor rather than by waving the guest through.</p>
<p>Screenshots deserve a specific policy, because they are both a legitimate backup and a fraud vector. A guest who screenshots their own ticket so it is available without signal is being sensible. A guest who forwards that screenshot to someone else is creating a duplicate. The system cannot tell those two cases apart from the image alone, which is why the first scan wins and the second scan is flagged. Communicate that plainly: the first person to scan the code enters, and sharing the code risks losing the ticket. For high-value tiers, add a name check at the gate, so a code alone is not enough. For general admission, accept that first-scan-wins is the control, and staff the help desk to handle the disputes it will occasionally create.</p>
<p>When a duplicate is flagged, follow a short, calm script. Keep the guest to one side so the lane keeps moving. Ask for the order confirmation, the name on the booking, and identification if your event requires it. Check the scan history: when was the code first scanned, at which gate, and under what name? If the first scan was minutes ago at another gate, the guest may have entered, left, and returned without an exit record. If the first scan was hours ago, or at a gate the guest has not visited, treat it as a possible forwarded code and escalate. Never accuse a guest of fraud at the gate. State what the system shows, explain the next step, and let the supervisor decide. The goal is to protect the event without humiliating a guest who may be the victim.</p>
<h2>When the network fails: offline scanning and paper backup</h2>
<p>Venue Wi-Fi degrades exactly when thousands of phones arrive, and any check-in system that requires a live connection for every scan will stall at the worst moment. Before you commit to a tool, check whether its scanning app holds the full guest list locally and can check in a guest with the network off. Some tools offer offline mode in the app only, while their web dashboard needs a connection, and offline mode usually has to be started while still connected. Test that flow in rehearsal, not on the day.</p>
<p>Offline mode has a trade-off you must plan for: two lanes offline cannot both know a ticket was already used. One guide describes exactly this case, where two devices scanning the same code offline both accept it, and an error only shows when offline mode ends and scans are reconciled. Mitigations include assigning ticket ranges to lanes, so the same code is unlikely to appear at two offline lanes, accepting that duplicates will be flagged on sync and handled by a supervisor, and uploading scans from each device before it goes back online, since scans not uploaded before reconnection can be lost in some tools. The honest summary is that offline mode keeps entry moving, but it weakens duplicate protection until sync. For a high-fraud-risk event, that trade-off may argue for a backup mobile router, a wired connection at the help desk, or a smaller offline footprint, rather than full offline operation.</p>
<p>Keep a paper backup even if you expect a digital flow. A printed alphabetical list, a printed VIP or special-access list, and blank badges or wristbands for manual issue give the help desk a way to admit guests when devices fail, batteries die, or the network drops. Keep the list current: a guest list exported an hour before doors and already out of date is a known failure mode. If the ticketing system and the door app come from the same platform, that export problem largely disappears, because the door list updates as sales update. If they do not, assign one person to refresh the backup list at a fixed time before doors, and note that time on the list itself, so staff know how fresh it is.</p>
<p>Also plan for the guest whose phone has died, whose code will not load, or whose ticket email cannot be found. The help desk should be able to search by surname, email, or order reference, not just by scan, and should be able to re-send a ticket or issue a replacement. That search path is also the accessibility path and the dispute path, so staff it with experienced people, not with whoever is spare. A help desk that can solve a problem in a minute will save a scan lane from a five-minute blockage.</p>
<h2>After the doors: attendance, reconciliation, and learning</h2>
<p>When entry closes, reconcile. Compare the scanned count against the sold count, list the duplicates flagged, the invalid scans attempted, and the manual admissions from the help desk. That reconciliation is both a fraud check and a planning tool: it shows which gates were busiest, when the peak arrived, and where the help desk was most needed. Share a short summary with the team while the memory is fresh, and note any scanner wording, lane layout, or signage that confused staff or guests. The next event will inherit those notes, or it will inherit the same queue.</p>
<p>For the surrounding pieces, see <a href=\"/blog/qr-codes-for-events/\">QR codes for events</a> for registration and schedule codes, <a href=\"/blog/how-to-scan-a-qr-code/\">how to scan a QR code</a> for the guest side, and <a href=\"/blog/qr-code-troubleshooting-guide/\">QR code troubleshooting</a> when a code will not scan at all. FreeQrly supports all 17 QR code types, and event pages, schedule links, and feedback codes can all sit alongside ticket entry in one event workflow, but the ticket validation itself must live in a ticketing record where one code maps to one ticket, and where a second scan is a decision, not a surprise.</p>""",
  faq=[
  ('Should every ticket have the same QR code or a unique one?', 'A unique one. Each ticket should carry its own QR code and ticket identifier, tied to one ticket record. A shared code can be copied by anyone and cannot be marked as used.'),
  ('What does the scanner show when a ticket is scanned twice?', 'A good scanner returns Duplicate, distinct from Valid, Invalid, and Expired. Staff should pause the guest to one side, check the scan history and order details, and let a supervisor make the final call.'),
  ('Can QR ticket entry work without Wi-Fi?', 'It depends on the tool. Some scanning apps hold the guest list locally and sync later, but offline mode usually must be started while connected, and two offline devices can both accept the same code until they sync. Keep a paper backup and test offline mode in rehearsal.'),
  ('Should guests be allowed to re-enter with the same ticket?', 'Decide before selling and state it on the ticket. Single-entry events should refuse a second scan, while festivals and trade shows may enable re-entry as a deliberate setting, recording exits and re-entries rather than flagging them as duplicates.'),
  ("What if a guest's phone dies or the code will not scan?", 'Send them to the help desk, not back to the end of the queue. Staff should search by surname, email, or order reference, using the human-readable ticket identifier printed on the ticket, and re-send or reissue the ticket if needed.'),
  ('Why should guests not share screenshots of their tickets?', 'Because the first scan wins. Anyone who copies the code and scans it first will enter, and the original holder can be locked out. Guests should keep the code private and only share it through the official transfer or reissue route if one exists.'),
  ('Do guests need to install an app to use a QR ticket?', 'No. Guests only need to show the code from email or a printout. Only the door team needs the scanning app, which keeps entry fast and avoids an app-install queue at the gate.'),
  ('Can a free QR generator alone run ticket entry?', 'No, not safely. A generator can create the square, but it cannot mark a ticket as used or flag a duplicate across gates. Validation must live in a ticketing or check-in record that every gate checks or reconciles.'),
  ],
  howto=[
  ('Issue one code per ticket', 'Create a unique QR code and ticket identifier for each ticket in your ticketing platform, tied to one attendee record, and never reuse a code across tickets.'),
  ('Deliver with clear instructions', 'Send the code by email or message, tell guests to bring it, turn up screen brightness, and never post the code publicly, since the first scan wins.'),
  ('Set the entry rules in advance', 'Decide single-entry versus re-entry, define the Valid, Invalid, Duplicate, and Expired responses, and write the duplicate script and supervisor escalation rule.'),
  ('Rehearse on site with real devices', 'Scan a valid, invalid, and duplicate ticket at each gate, test each ticket type, test a dead phone and a dim screen, and time your lanes at peak arrival.'),
  ('Run separate scan and help lanes', 'Keep scan lanes moving with dedicated charged devices, and staff a help desk for walk-ins, name changes, dead phones, and disputes.'),
  ('Plan for network failure', 'Confirm offline mode, start it while connected, assign ticket ranges to offline lanes if needed, upload scans before reconnecting, and keep a current printed list as backup.'),
  ('Reconcile after entry', 'Compare scanned against sold counts, review duplicates and manual admissions, confirm reissued tickets in writing, and note lane and signage fixes for the next event.'),
  ],
  sources=[
  ('https://ticket-generator.com/blog/qr-code-check-in', 'QR Code Check-In for Events: Faster Entry, Real-Time Data', 'Accessed 2026-11-04; supports one unique QR code per ticket and the Valid, Invalid, Duplicate, and Expired scan results.'),
  ('https://www.qrcodechimp.com/qr-codes-for-event-management/', 'QR Codes for Events: Placement, What to Link, and Tracking', 'Accessed 2026-11-04; supports the distinction between a shared event QR code and a unique event ticket QR code, and that the ticket code enables duplicate-scan prevention.'),
  ('https://blog.tickera.com/event-ticket-qr-code-guide/', 'QR-Code Tickets Explained: How They Work', 'Accessed 2026-11-04; supports that a ticket code usually holds a unique reference string pointing to one ticket record, and is marked used on first scan.'),
  ('https://hkdfestival.com/fan-guide/', 'Fan Guide and Ticket Safety - HKD Festival', 'Accessed 2026-11-04; supports the one-ticket, one-scan warning and that a copied code scanned first can lock out the original holder.'),
  ('https://help.showpass.com/hc/en-us/articles/44546817472151-Organizer-guide-Check-in-new-Dashboard', 'Organizer guide: Check-in (new Dashboard) - Showpass', 'Accessed 2026-11-04; supports offline scanning in the app only, starting offline mode while connected, and that two devices scanning the same code offline both accept it until reconciliation.'),
  ('https://kredosys.com/blog/event-check-in-access-control.html', 'Event Check-In and Access Control: A Practical Guide', 'Accessed 2026-11-04; supports planning for venue Wi-Fi failure, offline-capable scanning, dim screens, and manual lookup by surname.'),
  ('https://tickts.co.uk/blog/how-to-manage-event-queues-entry-flow', 'How to Manage Event Queues and Entry Flow', 'Published March 17, 2026; supports roughly 300 to 400 people per hour per QR scanning lane, falling to about 200 with bag searches, as a planning guide figure.'),
  ],
 ),
 dict(
  slug='pre-print-qr-code-checklist',
  title='Pre-Print QR Code Checklist: Test on Real Paper Before You Print Thousands | FreeQrly',
  desc='A step-by-step pre-print checklist for QR codes — size, quiet zone, contrast, error correction, two-phone testing, light, distance, and material proofs.',
  h1="Print It Once, <span class='hl hl-mint'>Because You Tested It First</span>",
  lede='The cheapest time to find a broken QR code is on a single proof, not in a warehouse full of printed stock. This checklist walks the proof through two phones, real light, real distance, and real material, before the full run is approved.',
  date='November 4, 2026',
  datePublished='2026-11-04',
  mascot='scanner',
  body="""<p>A QR code that scans on a designer's screen can still fail on paper. Screens are backlit, perfectly flat, and viewed at arm's length. Paper is not. It glares, curves, absorbs ink, fades in sunlight, gets scuffed in handling, and is read from distances the designer never stood at. That gap is why pre-print testing exists, and why it should be a checklist rather than a glance. A glance catches a code that is obviously broken. A checklist catches a code that works in the studio and fails at the venue, on the shelf, or in a customer's hand.</p>
<p>This guide is written for the moment before approval: the proof is printed, the full run has not started, and there is still time to fix the size, the contrast, the material, or the link without wasting stock. It assumes you have already chosen the destination and generated the code. If you have not, start with the destination and the link, because no amount of print testing can fix a private video, an expired page, or a mistyped address. Once the link is right, work through the checks below in order, and do not approve the run until every must-pass item has a tick from a real proof, not from a screen preview.</p>
<h2>Start with the file, not the proof</h2>
<p>Before printing anything, check the file you are handing to the printer. For print, use a vector file such as SVG or PDF when you can, because vector edges stay sharp at any size, from a business card to a banner. A small PNG stretched onto a large format softens the module edges into staircases, and softened edges are a common cause of scan failures on large prints. If you must use a PNG, export it at 300 pixels per inch at the final printed size, and at 600 pixels per inch for codes under 25 millimetres, so the modules stay crisp rather than blurred.</p>
<p>Check the colour mode and the contrast in the final file, not just in the design tool. A code designed in RGB can shift when converted to CMYK for print, and a dark brand colour that looked strong on screen can turn muddy on paper. Aim for a contrast ratio of at least 4:1 between the code modules and the background, with dark modules on a light background as the safe default. Black on white always works. Dark navy on cream can work. Light modules on a dark background, pale colours on pale paper, gradients behind the code, and busy photographs underneath it are the usual suspects when a code looks stylish but scans slowly. If the brand demands a dark background, put the code inside a white or light-tinted panel and put the brand colour everywhere else.</p>
<p>Check the data itself. Shorter content makes a simpler, more forgiving code, because each extra character can push the code up a version, adding modules and shrinking each one at the same printed size. A short link, or a dynamic code that stores a short redirect, keeps the pattern sparse. A long address with tracking parameters, a full contact card, or a paragraph of text does the opposite. If the code looks dense — a tight grid of tiny squares — consider shortening the link, raising the printed size, or both, before you test anything else. Density is not a defect by itself, but dense codes need larger sizes, better light, and newer phones, and those are exactly the things a printed code cannot guarantee.</p>
<h2>Size, quiet zone, and error correction: the three numbers to set first</h2>
<p>Size comes from distance. A widely used rule of thumb is the 10:1 ratio: the code should be at least one tenth as wide as the distance it will be scanned from. A code scanned from 30 centimetres away should be at least 3 centimetres wide. A poster read from 1 metre away needs a code at least 10 centimetres wide. A wall graphic read from 3 metres needs about 30 centimetres. These are minimums, not targets, and they assume good light and a decent camera. Poor light, glossy material, a dense code, or an older phone all argue for going larger. Never go below about 2 by 2 centimetres for close-range print, even on a business card, because below that size even close-range scanning becomes unreliable on many phones.</p>
<p>The quiet zone is part of the code, not padding you can trim to fit a layout. The QR specification calls for a blank margin at least four modules wide on all four sides, and scanners use that empty border to find where the pattern starts and ends. Text, rules, logos, or photographs pressed against the edge can confuse detection, even when the code itself is perfect. In practical terms, keep at least half a centimetre clear around a small code, and more around a large one, and do not let a border, a fold, or a die-cut edge eat into that margin. Check the quiet zone on the proof, not just in the artwork, because trimming, folding, and binding can all shift the code closer to an edge than the designer intended.</p>
<p>Error correction is the code's insurance. QR codes offer four levels: L recovers about 7 percent, M about 15 percent, Q about 25 percent, and H about 30 percent of damaged or obscured data. M is a sensible default for most printed material. Q suits outdoor or handled material that may get scuffed, and H is the usual choice when a logo sits in the centre, because the logo deliberately covers data modules. Higher correction makes the code denser for the same content, so a logo code usually needs to be printed slightly larger than a plain code. If you are adding a logo, set the correction first, generate the code, and then size and test that exact version, not a plain preview.</p>
<table>
<tr><th>Check</th><th>Rule of thumb</th><th>Proof test</th></tr>
<tr><td>Size for distance</td><td>Code width at least scanning distance divided by 10; never below 2 by 2 cm for close range</td><td>Stand at the real viewing distance and scan; if you must step closer, enlarge the code</td></tr>
<tr><td>Quiet zone</td><td>Blank margin at least four modules wide on all four sides</td><td>Check the trimmed, folded proof, not just the artwork, for text or edges touching the code</td></tr>
<tr><td>Contrast</td><td>Dark on light, at least 4:1 ratio</td><td>Scan in bright and dim light; if it only works in one, raise the contrast</td></tr>
<tr><td>Error correction</td><td>M by default, Q for harsh handling, H for a centre logo</td><td>Scuff or cover a small corner of a spare proof and confirm it still scans</td></tr>
</table>
<h2>The two-phone test: why one phone is not enough</h2>
<p>Test with at least two different phones, and make one of them older. A flagship phone with a fast camera and strong low-light performance will forgive a small, dense, or low-contrast code that an older phone cannot read at all. Guides on printing QR codes repeatedly make the same recommendation: test the final printed result with more than one phone, with one of them older, and test it at the real size and on the real material. That advice exists because the audience does not all carry the newest device, and the code must work for the weakest phone in the audience, not the strongest phone in the studio.</p>
<p>Use the native camera on each phone, not just a single QR app, because most viewers will scan with the camera they already have. On each phone, note three things: whether the code is recognised at all, how long recognition takes, and at what distance and angle it works. A code that is recognised instantly at arm's length but only after several seconds of hunting is not a pass. It is a warning that the size, contrast, or density is marginal, and marginal codes fail first in poor light, on curved surfaces, or when the viewer's hands are unsteady. If the two phones disagree, trust the weaker result and fix the code, rather than averaging them into a pass.</p>
<h2>Light, distance, and angle: test where it will actually live</h2>
<p>Light is the most underestimated variable in pre-print testing. A proof checked under bright studio lights tells you little about a code that will live on a sunlit window, a dim corridor wall, a glossy menu under spotlights, or an outdoor sign at dusk. Test the proof in the brightest and dimmest light it will plausibly face, and test it with glare. Glossy lamination, glass, and shiny packaging reflect light into the camera and can defeat a scanner even when the code is large and high-contrast. If glare is a problem, specify a matte finish, move the code away from the light source, tilt the proof, or place the code on a matte panel rather than directly on the glossy surface.</p>
<p>Distance and angle matter just as much. Stand where the viewer will stand, not where the designer stood. A table tent is scanned from a seated position, roughly 40 to 60 centimetres away. A poster is scanned from standing distance, often 1 to 2 metres. A storefront sign may be scanned from the pavement, at an angle, through glass. Test at the far end of that range, not the near end, and test at a slight angle, because viewers rarely stand square-on to a sign. If the code only works when you step closer or square up, it is too small or too low-contrast for its placement, and moving it, enlarging it, or adding a short instruction to step closer is better than hoping viewers will work it out.</p>
<h2>Material: paper, plastic, metal, and fabric behave differently</h2>
<p>Material changes the rules, and the proof material should match the final material. Paper and cardboard work best with matte or uncoated stock. Glossy finishes cause glare, so increase code size by 15 to 20 percent if glossy stock is required, according to one printing guide. Corrugated cardboard, with its uneven surface, needs a larger code and higher error correction, with level Q or H recommended. Vinyl and plastic need matte lamination and UV-resistant ink for outdoor use, with level H for outdoor exposure, and a plan to replace or re-laminate as sun and weather degrade the print. Metal and aluminium, where laser etching gives lower contrast, need a size increase of 30 to 40 percent and level H, tested on the actual surface finish.</p>
<p>Fabric, wood, and textured surfaces add their own problems. Ink spreads on absorbent material, blurring module edges, while rough textures break the clean grid the scanner expects. On those materials, print larger, use higher error correction, and test a sample that has been handled, washed, or weathered if the item will face that treatment. A code on a tote bag that scans when new but fails after one wash has not passed, even if the first proof looked perfect. The same applies to labels that will be frozen, heated, or handled with wet hands: test the treated sample, not just the fresh print.</p>

<style>
.prose .qr-fig{background:#fff;border:1px solid #E8E0CE;border-radius:20px;padding:40px 44px;margin:36px 0}
.prose .qr-fig-eyebrow{font-size:12px;letter-spacing:2.5px;font-weight:bold;color:#8a6a1d;margin:0 0 12px}
.prose .qr-fig-title{font-size:28px;line-height:1.25;font-weight:bold;color:#1E2A32;margin:0 0 6px;letter-spacing:-.2px}
.prose .qr-fig-sub{font-size:15px;color:#666;line-height:1.7;margin:0 0 8px}
.prose .qr-fig-rule{width:48px;height:3px;background:#D9A441;margin:16px 0 28px}
.prose .qr-fig-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.prose .qr-fig-scroll svg{display:block;width:100%;min-width:620px;height:auto}
.prose .qr-fig-foot{font-size:13px;color:#777;line-height:1.7;margin:26px 0 0}
@media (max-width:640px){.prose .qr-fig{padding:24px 20px}.prose .qr-fig-title{font-size:22px}}
</style>
<figure class="qr-fig">

    <p class="qr-fig-eyebrow">FLOWCHART</p>
    <div class="qr-fig-title">Ready to print?</div>
    <p class="qr-fig-sub">Work the proof in order. Fail a step, fix that one variable, and re-proof.</p>
    <div class="qr-fig-rule"></div>
    <div class="qr-fig-scroll"><svg viewBox="0 0 860 840" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Arial, Helvetica, sans-serif">
      <defs>
        <marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
          <path d="M0,0 L9,3 L0,6 Z" fill="#2F4A62"/>
        </marker>
      </defs>
      <g>
        <rect x="130" y="20" width="340" height="64" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="47" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">1 · File</text>
        <text x="300" y="69" text-anchor="middle" font-size="13" fill="#666">SVG, PDF, or 300 dpi PNG</text>
        <line x1="300" y1="84" x2="300" y2="108" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <rect x="130" y="112" width="340" height="64" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="139" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">2 · Size, quiet zone, error correction</text>
        <text x="300" y="161" text-anchor="middle" font-size="13" fill="#666">10:1 rule · 2×2 cm min · 4-module margin</text>
        <line x1="300" y1="176" x2="300" y2="200" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <rect x="130" y="204" width="340" height="64" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="231" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">3 · Two-phone test</text>
        <text x="300" y="253" text-anchor="middle" font-size="13" fill="#666">one phone is not enough</text>
        <line x1="300" y1="268" x2="300" y2="292" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <rect x="130" y="296" width="340" height="64" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="323" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">4 · Light, distance, angle</text>
        <text x="300" y="345" text-anchor="middle" font-size="13" fill="#666">test where it will actually live</text>
        <line x1="300" y1="360" x2="300" y2="384" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <rect x="130" y="388" width="340" height="64" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="415" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">5 · Material</text>
        <text x="300" y="437" text-anchor="middle" font-size="13" fill="#666">paper, plastic, metal, fabric differ</text>
        <line x1="300" y1="452" x2="300" y2="476" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <rect x="130" y="480" width="340" height="64" rx="12" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="507" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">6 · Proof vs reference</text>
        <text x="300" y="529" text-anchor="middle" font-size="13" fill="#666">first sheets vs the signed proof</text>
        <line x1="300" y1="544" x2="300" y2="576" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <polygon points="300,580 460,640 300,700 140,640" fill="#fff" stroke="#2F4A62" stroke-width="2"/>
        <text x="300" y="632" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">Only works with</text>
        <text x="300" y="654" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">special effort?</text>
        <line x1="460" y1="640" x2="552" y2="640" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="503" y="627" text-anchor="middle" fill="#999" font-size="13">YES</text>
        <rect x="560" y="608" width="260" height="64" rx="12" fill="#D9A441"/>
        <text x="690" y="635" text-anchor="middle" font-size="16" font-weight="bold" fill="#1E2A32">Stop and rethink</text>
        <text x="690" y="657" text-anchor="middle" font-size="13" fill="#444">redesign the layout, don't tweak</text>
        <line x1="300" y1="700" x2="300" y2="736" stroke="#2F4A62" stroke-width="2" marker-end="url(#ah)"/>
        <text x="318" y="726" fill="#999" font-size="13">NO</text>
        <rect x="170" y="740" width="260" height="56" rx="12" fill="#2F4A62"/>
        <text x="300" y="775" text-anchor="middle" font-size="16" font-weight="bold" fill="#fff">Print the run</text>
      </g>
    </svg></div>
    <p class="qr-fig-foot">Fail any step? Fix that one variable and re-proof — even if only one variable changed. A code that only works when viewers step closer, tilt the card, and shield it from glare is not a working code.</p>
</figure><h2>The proof checklist, in order</h2>
<p>Work through the proof in the order below, and record a pass or fail for each item, with the phone models, distances, and light conditions used. A checklist with notes is useful when the printer asks what changed, when a colleague reprints the item, or when a code fails in the field and you need to know what was actually tested. Keep one approved proof, signed and dated, as the reference for the full run, and compare the first sheets off the press against it, because press conditions can drift from proof conditions.</p>
<table>
<tr><th>Step</th><th>What to check</th><th>Pass means</th></tr>
<tr><td>1. File</td><td>Vector SVG or PDF, or 300 dpi PNG at final size; CMYK contrast still at least 4:1</td><td>Edges sharp at final size, no blur or colour shift after conversion</td></tr>
<tr><td>2. Size and quiet zone</td><td>10:1 distance rule, minimum 2 by 2 cm, four-module margin on the trimmed proof</td><td>Scans from the far end of the real viewing distance</td></tr>
<tr><td>3. Link and destination</td><td>Short link, correct page, plays or loads on a phone without sign-in</td><td>Stranger test passes in a private browser session</td></tr>
<tr><td>4. Two phones</td><td>Native camera on a newer and an older phone, at real size and material</td><td>Both recognise the code quickly, not just the newer phone</td></tr>
<tr><td>5. Light and angle</td><td>Bright, dim, glare, and angled views at the real placement</td><td>Scans in all plausible light, not just studio light</td></tr>
<tr><td>6. Material and handling</td><td>Final stock, finish, curve, fold, and expected wear</td><td>Scans after handling, on the curved or finished surface</td></tr>
<tr><td>7. Press check</td><td>First sheets off the press against the approved proof</td><td>No drift in size, contrast, or trimming before the run continues</td></tr>
</table>
<p>If any must-pass item fails, fix it and re-test the full chain, not just the item that failed. Enlarging a code can change its density and its quiet zone. Raising contrast can change the colour balance. Changing material can change glare. A fix in one place can break another, so the re-test should repeat the two-phone, light, distance, and material checks on the new proof, even if only one variable changed. That discipline feels slow on a single proof, and it is dramatically faster than reprinting a full run.</p>
<h2>When to stop and rethink, rather than tweak</h2>
<p>Some proofs should not be tweaked; they should be redesigned. If the code must be tiny to fit the layout, and enlarging it breaks the design, the layout is wrong for a QR code, not the code for the layout. Consider a larger format, a different placement, a shorter link that allows a sparser code, or a different call to action entirely, such as a short memorable address for a business card. A code that only works when the viewer already knows to step closer, tilt the card, and shield it from glare is not a working code, whatever the proof sheet says.</p>
<p>For related guides, see <a href=\"/blog/qr-code-print-size-guide/\">QR code print size guide</a>, <a href=\"/blog/why-is-my-qr-code-not-working/\">why a QR code is not working</a>, and <a href=\"/blog/why-is-my-qr-code-blurry/\">why a QR code is blurry</a>. FreeQrly supports all 17 QR code types, but no generator can rescue a code approved on screen and never tested on paper.</p>""",
  faq=[
  ('How many phones should I test a printed QR code with?', 'At least two, with one older phone in the mix, using the native camera on each. A code that only works on a flagship phone is not ready for a general audience.'),
  ('What is the smallest size I can print a QR code?', 'About 2 by 2 centimetres for close-range print, as a floor, and at least one tenth of the scanning distance for anything read farther away. A poster read from 1 metre away needs at least 10 centimetres.'),
  ('What is the quiet zone, and can I trim it to fit a layout?', 'It is the blank margin at least four modules wide on all four sides, required by the QR specification so scanners can find the pattern edges. Do not trim it, and check it on the trimmed and folded proof, not just the artwork.'),
  ('Should I use PNG or SVG for print?', 'SVG or PDF vector files when you can, because their edges stay sharp at any size. If you use PNG, export at 300 pixels per inch at final size, and 600 for codes under 25 millimetres.'),
  ('What error-correction level should I choose for print?', 'M as a default, Q for outdoor or heavily handled material, and H when a logo sits in the centre. Higher correction makes the code denser, so print a logo code slightly larger.'),
  ('Why does my code scan on screen but not on paper?', 'Common causes are glare from glossy stock, ink spread on absorbent material, curvature, a size too small for the viewing distance, or contrast lost in CMYK conversion. Test a proof on the final material, in real light, at real distance.'),
  ('What if the code scans but opens the wrong page?', 'That is a destination failure, not a scan failure. Check the link in a private browser session signed out, confirm the page loads on a phone, and use a dynamic code or landing page if the destination may change after printing.'),
  ('Do I need to re-test after fixing one problem?', 'Yes. Enlarging, recolouring, or changing material can affect size, contrast, density, and glare. Repeat the two-phone, light, distance, and material checks on the new proof before approving the run.'),
  ],
  howto=[
  ('Check the print file', 'Confirm a vector SVG or PDF, or a 300 dpi PNG at final size, and that CMYK conversion still leaves at least 4:1 dark-on-light contrast.'),
  ('Set size, quiet zone, and correction', 'Apply the 10:1 distance rule with a 2 by 2 cm floor, keep a four-module quiet zone, and choose M by default, Q for harsh handling, or H for a centre logo.'),
  ('Verify the link and destination', 'Shorten the link if needed, open it in a private browser session signed out, and confirm it loads and plays on a phone without extra sign-in.'),
  ('Print a real proof on final material', 'Print at final size on the final stock and finish, including folds, curves, and trimming, not just a flat screen preview.'),
  ('Test with two phones in real conditions', 'Scan with a newer and an older phone using the native camera, at the real viewing distance and angle, in bright, dim, and glaring light.'),
  ('Test handling and wear', 'Scuff, curve, or handle a spare proof as the real item will be handled, and confirm it still scans after that treatment.'),
  ('Approve against a signed proof', 'Keep one signed, dated proof as the reference, compare the first press sheets against it, and only then approve the full run.'),
  ],
  sources=[
  ('https://www.circulateqr.com/guides/qr-code-size-guide', 'QR Code Size Guide for Print: Minimum Size and Distance', 'Updated October 21, 2026; supports the 10:1 rule, the 2 x 2 cm practical minimum, the four-module quiet zone, and vector SVG or PDF for print.'),
  ('https://www.uniqode.com/blog/qr-code-best-practices/qr-code-printing-guideline', 'How to Print a QR Code: File Format, Materials and Checklist (2026)', 'Accessed 2026-11-04; supports the at least 4:1 contrast ratio, CMYK checking, glossy size increase of 15 to 20 percent, corrugated cardboard at Q or H, and metal size increase of 30 to 40 percent with H.'),
  ('https://www.cwtch.es/guide-qr-codes.html', 'QR Codes: Size, Error Correction and Making One That Scans', 'Last updated November 2, 2026; supports error-correction levels L 7 percent, M 15 percent, Q 25 percent, H 30 percent, and testing with at least two phones including an older one on the real material.'),
  ('https://qrcode.co.uk/blog/qr-code-printing-guidelines/', 'QR Code Printing Guidelines: Definitive Guide 2026', 'Accessed 2026-11-04; supports vector SVG or PDF, minimum 2 x 2 cm, dark-on-light contrast with a 4:1 minimum, error correction M or higher, and test-scanning a physical proof on three or more devices.'),
  ('https://www.qrcode-pdf-scanner.com/qr-tips.html', 'QR Code Best Practices Guide', 'Accessed 2026-11-04; supports the four-module quiet zone under ISO 18004, the 7 to 30 percent recovery range, and the 10:1 distance ratio.'),
  ('https://qrcode.typrun.com/guide.html', 'QR Code Guide - Error Correction, SVG for Print, Scan Troubleshooting', 'Accessed 2026-11-04; supports that SVG edges stay sharp at any size while stretched PNG edges blur, and that a real-size proof should be test-scanned with several phone models.'),
  ('https://bitly.com/blog/how-much-data-can-a-qr-code-store/', 'How Much Data Can a QR Code Store?', 'Accessed 2026-11-04; supports the 2,953-byte capacity at version 40, level L, and that shorter content keeps codes simpler and easier to scan.'),
  ],
 ),
 dict(
  slug='printable-table-card-template',
  title='Printable Table Card Template: WiFi, Review & Menu Cards | FreeQrly',
  desc='Three free printable table cards for your café or restaurant — scan for WiFi, scan to leave a review, or scan to see the menu — each sized 105 × 148 mm, ready to print and cut.',
  h1="Printable table cards <span class='hl hl-mint'>for WiFi, reviews & menus</span>",
  lede='Print one card, stand it on the table, and let guests scan instead of asking. This template gives you three ready-made cards — pick the one you need, drop in your own QR code, and print.',
  date='November 4, 2026',
  datePublished='2026-11-04',
  mascot='qly-menu',
  body="""<p>Table cards work because guests are already sitting down with a phone in hand. A short line of text and one clear QR code is all it takes — no app to install, nothing to explain. This template covers the three requests cafés and restaurants hear most: the WiFi password, a review, and the menu.</p>
<p>Each card below is 105 × 148 mm (A6), so it fits a standard table stand or a folded card holder. To use it: generate your QR code, paste it into the dashed slot on the card you want, print on card stock, and cut along the edge. Print only the card you need — there is no need to print all three. If your WiFi details might change, see <a href=\"/blog/share-wifi-with-qr-code/\">how to share WiFi with a QR code</a>; for the review card, <a href=\"/blog/get-google-reviews-with-qr-code/\">getting Google reviews with a QR code</a> covers linking straight to your review page. More ideas for using codes in a dining room are in <a href=\"/blog/qr-codes-for-restaurants/\">QR codes for restaurants</a>, and run through <a href=\"/blog/pre-print-qr-code-checklist/\">the pre-print checklist</a> before a big print run.</p>
<p>Tip: use a dynamic QR code for the menu card if your menu changes. That way the printed card never needs reprinting — see <a href=\"/blog/how-to-edit-a-qr-code-after-printing/\">how to edit a QR code after printing</a>.</p>
<button type=\"button\" onclick=\"window.print()\" class=\"tpl-print-btn\">Print this template</button>
<style>
.tpl-table-card { display: flex; flex-wrap: wrap; gap: 8mm; font-family: Arial, Helvetica, sans-serif; color: #222; }
.tpl-table-card .tcard { width: 105mm; height: 148mm; border: 1px solid #bbb; border-radius: 4mm; overflow: hidden; box-sizing: border-box; display: flex; flex-direction: column; align-items: center; text-align: center; padding: 8mm 7mm 6mm 7mm; break-inside: avoid; page-break-inside: avoid; background: #fff; }
.tpl-table-card .tcard-head { width: 100%; border-radius: 3mm; padding: 4mm 3mm; box-sizing: border-box; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
.tpl-table-card .tcard-head-wifi { background: #d3e9d2; }
.tpl-table-card .tcard-head-review { background: #fde9a8; }
.tpl-table-card .tcard-head-menu { background: #cfe0f4; }
.tpl-table-card .tcard-kicker { font-size: 10pt; letter-spacing: 1px; text-transform: uppercase; margin: 0 0 1mm 0; }
.tpl-table-card .tcard-title { font-size: 20pt; line-height: 1.2; margin: 0; }
.tpl-table-card .tcard-sub { font-size: 11pt; line-height: 1.4; margin: 4mm 0 0 0; }
.tpl-table-card .qr-slot { width: 30mm; height: 30mm; border: 2px dashed #888; border-radius: 2mm; display: flex; flex-direction: column; align-items: center; justify-content: center; margin: 6mm 0 4mm 0; box-sizing: border-box; }
.tpl-table-card .qr-slot-text { font-size: 10pt; line-height: 1.3; margin: 0; }
.tpl-table-card .qr-slot-size { font-size: 8.5pt; color: #555; margin: 1mm 0 0 0; }
.tpl-table-card .tcard-foot { font-size: 10pt; line-height: 1.4; margin: auto 0 0 0; color: #444; }
.tpl-table-card .tcard-name { font-size: 10pt; color: #555; margin: 3mm 0 0 0; }
@media print {
  body * { visibility: hidden; }
  body { height: 0 !important; overflow: hidden !important; }
  .tpl-table-card, .tpl-table-card * { visibility: visible; }
  .tpl-table-card { position: absolute; top: 0; left: 0; width: 100%; }
  @page { size: A4; margin: 12mm; }
}
</style>
<div class=\"tpl-table-card\">
  <div class=\"tcard\">
    <div class=\"tcard-head tcard-head-wifi\">
      <p class=\"tcard-kicker\">Free WiFi</p>
      <p class=\"tcard-title\">Scan to join our WiFi</p>
    </div>
    <p class=\"tcard-sub\">Point your phone camera at the code — no password to type.</p>
    <div class=\"qr-slot\">
      <p class=\"qr-slot-text\">Your QR code here</p>
      <p class=\"qr-slot-size\">30 × 30 mm</p>
    </div>
    <p class=\"tcard-foot\">Network name and password are encoded in the code, so guests connect in one scan.</p>
    <p class=\"tcard-name\">Your business name</p>
  </div>
  <div class=\"tcard\">
    <div class=\"tcard-head tcard-head-review\">
      <p class=\"tcard-kicker\">Enjoyed your visit?</p>
      <p class=\"tcard-title\">Scan to leave a review</p>
    </div>
    <p class=\"tcard-sub\">It takes less than a minute, and it really helps a small business.</p>
    <div class=\"qr-slot\">
      <p class=\"qr-slot-text\">Your QR code here</p>
      <p class=\"qr-slot-size\">30 × 30 mm</p>
    </div>
    <p class=\"tcard-foot\">Link this code straight to your review page so guests land in the right place.</p>
    <p class=\"tcard-name\">Your business name</p>
  </div>
  <div class=\"tcard\">
    <div class=\"tcard-head tcard-head-menu\">
      <p class=\"tcard-kicker\">Today's menu</p>
      <p class=\"tcard-title\">Scan to see the menu</p>
    </div>
    <p class=\"tcard-sub\">Browse dishes, allergens, and today's specials on your own phone.</p>
    <div class=\"qr-slot\">
      <p class=\"qr-slot-text\">Your QR code here</p>
      <p class=\"qr-slot-size\">30 × 30 mm</p>
    </div>
    <p class=\"tcard-foot\">Update the menu behind the code any time — the printed card stays the same.</p>
    <p class=\"tcard-name\">Your business name</p>
  </div>
</div>""",
  faq=[
  ('What paper should I print table cards on?', 'Plain paper works for a quick test, but card stock (around 250–300 gsm) stands up in a holder and survives a busy service. If the card will sit near drinks, laminate it — and then test-scan it, since gloss can glare under spotlights.'),
  ('Can I print these in black and white?', 'Yes. The cards are designed so the text and QR slot read fine without color; the colored headers just print as grey. What matters is contrast: a dark code on a light background, never the reverse.'),
  ('How do I put my own QR code in the dashed slot?', 'Generate your code, print it at 30 × 30 mm, and paste it over the dashed box in your layout tool — or print the card, then stick a printed code label over the slot. Either way, test-scan the finished card before printing the full run.'),
  ('What size should the QR code be?', '30 × 30 mm is sized for a guest scanning from their seat, roughly 30–50 cm away. Do not shrink it to squeeze in more text; a code that is too small for its distance is the most common reason a printed code fails.'),
  ('Can I print just one of the three cards?', 'Yes — that is the point. Pick the card you need, print that page or crop to that card, and ignore the other two. Each card is a standalone 105 × 148 mm (A6) card.'),
  ('My menu changes often. Do I have to reprint every time?', 'Not if you use a dynamic QR code for the menu card: the destination behind the code can be updated while the printed card stays the same. A WiFi card can stay static unless your password changes.'),
  ],
  howto=[
  ('Pick your card', 'Choose the WiFi, review, or menu card — the one your guests actually ask about.'),
  ('Generate your QR code', 'Create the code for your WiFi network, review page, or menu link, and export it as a print file (SVG or high-resolution PNG).'),
  ('Drop it in the slot', 'Place your code over the dashed 30 × 30 mm slot on the card, keeping the clear margin around the code untouched.'),
  ('Print a single proof', "Print one card on your real paper, stand it in its holder, and scan it from a guest's seat in your actual lighting."),
  ('Print and cut', 'Once the proof scans first time, print the full run on card stock and cut each card to 105 × 148 mm.'),
  ],
  sources=[
  ('https://en.wikipedia.org/wiki/ISO_216', 'A6 paper size 105 × 148 mm', 'International paper size standard; A6 is half of A5.'),
  ],
 ),
 dict(
  slug='printable-qr-code-cheat-sheet',
  title='Printable QR Code Cheat Sheet: Size, Quiet Zone & Contrast on One Page | FreeQrly',
  desc='A free one-page printable QR code cheat sheet — scanning-distance size table, quiet-zone rule, and contrast rules — designed to fit exactly one A4 page.',
  h1="QR code cheat sheet: <span class='hl hl-mint'>one page, print-ready</span>",
  lede='Tape this next to your printer. One A4 page holds the size table, the quiet-zone rule, and the contrast rules you need before any print run — no second page, no hunting through guides.',
  date='November 4, 2026',
  datePublished='2026-11-04',
  mascot='scanner',
  body="""<p>Most printed QR codes fail for boring, preventable reasons: printed too small for the distance, the quiet zone cropped by a layout, or contrast too weak to scan in dim light. This sheet collects the three checks that catch those failures, on a single A4 page you can keep by the printer.</p>
<p>The size table uses the distance ÷ 10 rule of thumb: the code's size should be at least one-tenth of the scanning distance. Sizes below are for the code itself — the quiet zone goes on top, so the finished footprint is larger. For the full reasoning and edge cases, see <a href=\"/blog/qr-code-print-size-guide/\">the QR code print size guide</a>. If a printed code still will not scan, work through <a href=\"/blog/qr-code-troubleshooting-guide/\">the QR code troubleshooting guide</a> before reprinting, and run <a href=\"/blog/pre-print-qr-code-checklist/\">the pre-print checklist</a> on any large run.</p>
<button type=\"button\" onclick=\"window.print()\" class=\"tpl-print-btn\">Print this template</button>
<style>
.tpl-cheat-sheet { font-family: Arial, Helvetica, sans-serif; color: #222; font-size: 10.5pt; line-height: 1.35; box-sizing: border-box; }
.tpl-cheat-sheet .sheet-title { font-size: 16pt; line-height: 1.2; margin: 0 0 1mm 0; }
.tpl-cheat-sheet .sheet-sub { font-size: 10pt; color: #444; margin: 0 0 3mm 0; }
.tpl-cheat-sheet .sheet-table { width: 100%; border-collapse: collapse; margin: 0 0 3mm 0; }
.tpl-cheat-sheet .sheet-table th { background: #d3e9d2; text-align: left; padding: 1.2mm 2mm; font-size: 10pt; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
.tpl-cheat-sheet .sheet-table td { border-bottom: 0.5pt solid #ccc; padding: 1.2mm 2mm; vertical-align: top; }
.tpl-cheat-sheet .sheet-cols { display: flex; gap: 5mm; }
.tpl-cheat-sheet .sheet-col { flex: 1; }
.tpl-cheat-sheet .sheet-h { font-size: 11.5pt; line-height: 1.2; margin: 0 0 1.5mm 0; border-bottom: 1pt solid #222; padding-bottom: 1mm; }
.tpl-cheat-sheet .sheet-list { margin: 0 0 2mm 0; padding-left: 4.5mm; }
.tpl-cheat-sheet .sheet-list li { margin-bottom: 1mm; }
.tpl-cheat-sheet .sheet-note { background: #fde9a8; padding: 2mm 3mm; margin: 3mm 0 0 0; font-size: 10pt; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
.tpl-cheat-sheet .qr-slot { width: 25mm; height: 25mm; border: 2px dashed #888; border-radius: 2mm; display: flex; flex-direction: column; align-items: center; justify-content: center; box-sizing: border-box; margin-top: 2mm; }
.tpl-cheat-sheet .qr-slot-text { font-size: 9pt; line-height: 1.3; margin: 0; text-align: center; }
.tpl-cheat-sheet .qr-slot-size { font-size: 8pt; color: #555; margin: 1mm 0 0 0; }
@media print {
  body * { visibility: hidden; }
  body { height: 0 !important; overflow: hidden !important; }
  .tpl-cheat-sheet, .tpl-cheat-sheet * { visibility: visible; }
  .tpl-cheat-sheet { position: absolute; top: 0; left: 0; width: 100%; }
  @page { size: A4; margin: 10mm; }
}
</style>
<div class=\"tpl-cheat-sheet\">
  <p class=\"sheet-title\">QR Code Cheat Sheet — Size, Quiet Zone &amp; Contrast</p>
  <p class=\"sheet-sub\">Rule of thumb: code size ≥ scanning distance ÷ 10. Sizes are for the code itself; add the quiet zone on top.</p>
  <table class=\"sheet-table\">
    <tr><th>Where it is scanned</th><th>Typical distance</th><th>Minimum code size</th><th>Watch out for</th></tr>
    <tr><td>Business card, receipt, ticket</td><td>20–30 cm, in the hand</td><td>2 × 2 cm</td><td>Keep clear of the card edge; thermal print blurs fine detail.</td></tr>
    <tr><td>Flyer, menu, table tent</td><td>30–50 cm, arm's / seat length</td><td>3–5 cm</td><td>Dim light and distance — size up for table tents.</td></tr>
    <tr><td>Poster on a wall (A3/A2)</td><td>1–1.5 m</td><td>10–15 cm</td><td>Check the real viewing distance in the room.</td></tr>
    <tr><td>Shop window, noticeboard</td><td>2–3 m</td><td>20–30 cm</td><td>Glass glare — test from outside, not inside.</td></tr>
    <tr><td>Outdoor sign, banner</td><td>5 m and more</td><td>50 cm and more</td><td>Ask if people will really scan from that far.</td></tr>
    <tr><td>Code with a logo in the middle</td><td>As the plain version, or closer</td><td>3 × 3 cm minimum</td><td>Keep the logo under about 30% of the code area.</td></tr>
  </table>
  <div class=\"sheet-cols\">
    <div class=\"sheet-col\">
      <p class=\"sheet-h\">Quiet zone — the margin is part of the code</p>
      <ul class=\"sheet-list\">
        <li>Leave at least 4 modules of clear, light margin on all four sides, in the same light color as the code background.</li>
        <li>Never let text, borders, or a tight crop run into the margin — a cropped quiet zone stops the scan.</li>
        <li>A 2 cm code with its quiet zone needs more than 2 cm of clear space. Size the layout slot, not just the code.</li>
        <li>Never stretch the code: scaling must keep squares square, or phones cannot read the grid.</li>
      </ul>
      <p class=\"sheet-h\">Contrast rules</p>
      <ul class=\"sheet-list\">
        <li>Dark code on a light background. Inverted (light-on-dark) codes often fail — avoid them in print.</li>
        <li>If two colors look close on screen, they will be worse in print. When in doubt, use black on white.</li>
        <li>Gloss laminate and glass both glare: test the finished, laminated print under real light.</li>
        <li>Print proof first: one copy, real paper, real distance, real phone — before the full run.</li>
      </ul>
    </div>
    <div class=\"sheet-col\">
      <p class=\"sheet-h\">Before you print — 60-second check</p>
      <ul class=\"sheet-list\">
        <li>Size ≥ distance ÷ 10 for where it will actually be scanned?</li>
        <li>Quiet zone of 4 modules intact on all sides?</li>
        <li>Exported as SVG, or PNG at 300 DPI at final size?</li>
        <li>Short destination behind the code, so the pattern stays simple?</li>
        <li>Proof scanned first time, in the real light, from the real distance?</li>
      </ul>
      <p class=\"sheet-h\">Test your code here</p>
      <p style=\"margin: 0;\">Stick a print of your code in the box, then scan it from the distance it will be used at.</p>
      <div class=\"qr-slot\">
        <p class=\"qr-slot-text\">Your QR code here</p>
        <p class=\"qr-slot-size\">25 × 25 mm</p>
      </div>
    </div>
  </div>
  <p class=\"sheet-note\">One rule covers most failures: print one proof on the real paper, scan it from the real distance, in the real light — then print the run.</p>
</div>""",
  faq=[
  ('Does this really fit on one A4 page?', 'Yes — the sheet is laid out for A4 with tightened margins and compact type (about 10–11 pt). Print at 100% scale, not "fit to page," and check in the print preview that it stays on one page before printing.'),
  ('Can I print it in black and white?', 'Yes. The green header and yellow note print as grey on a monochrome printer and nothing essential depends on color. The rules themselves — size, quiet zone, contrast — are what matter.'),
  ('What is a "module" in the quiet-zone rule?', "One square of the code's grid. The quiet zone must be at least 4 such squares wide on every side, in the same light color as the code's background. On a small code the modules are tiny, which is why the margin looks small but still matters."),
  ('The table says 2 × 2 cm for a business card. Is that an absolute minimum?', 'Treat 2 cm as the floor for print, not a target: it assumes a clean print, good contrast, and a short destination. Dense codes, textured stock, or poor light all argue for sizing up.'),
  ('My code will be scanned from farther away than the table lists. What do I do?', 'Apply the distance ÷ 10 rule directly: divide the real scanning distance by 10 and print at least that large. If the result is impractically big, move the code closer to where people walk instead of making a giant sign.'),
  ('Can I scale this sheet down to A5?', 'You can, but the type will drop below comfortable reading size. If you need a smaller sheet, print it at A4 and cut, or keep it posted by the printer at full size.'),
  ],
  howto=[
  ('Print the sheet', 'Print at 100% scale on A4 and confirm the preview shows exactly one page.'),
  ('Post it by the printer', 'Pin it where whoever prepares print files will see it before exporting.'),
  ('Check size first', 'Find the row matching your scanning distance, or divide the distance by 10, and size the code to at least that.'),
  ('Check the quiet zone', 'Confirm 4 modules of clear, light margin on all sides in the layout — no text, borders, or crops touching it.'),
  ('Proof before the run', 'Print one copy on the real paper, scan it from the real distance in real light, and only then print the full run.'),
  ],
  sources=[
  ('/blog/qr-code-print-size-guide/', 'QR Code Print Size Guide', "FreeQrly's own size table: distance ÷ 10 rule, 4-module quiet zone, 2 cm print minimum."),
  ('https://en.wikipedia.org/wiki/ISO_216', 'A4 paper size 210 × 297 mm', 'International paper size standard.'),
  ],
 ),
 dict(
  slug='printable-review-card-template',
  title='Printable Review Card Template: Business-Card Size, 8 per Page | FreeQrly',
  desc='A free printable review-request card template at business-card size (85 × 55 mm), eight cards per A4 page — hand one to every happy customer and let them scan to review.',
  h1="Printable review cards <span class='hl hl-mint'>that fit in a wallet</span>",
  lede='The best moment to ask for a review is the moment a customer is smiling. These wallet-size cards — eight per A4 page — let you hand over the ask without a speech: one scan, straight to your review page.',
  date='November 4, 2026',
  datePublished='2026-11-04',
  mascot='qly-review',
  body="""<p>Reviews are awkward to ask for out loud, which is why most happy customers never leave one. A small card solves the timing problem: hand it over with the receipt, the bag, or the goodbye, and the customer decides later, on their own phone, with the link already in hand.</p>
<p>Each card below is 85 × 55 mm — standard business-card size — and the page lays out eight of them in a grid, so one A4 sheet gives you a stack to keep by the till. To use it: generate a QR code that links straight to your review page, paste it into the dashed slot, print, and cut. If you want the ask to land on Google specifically, <a href=\"/blog/get-google-reviews-with-qr-code/\">getting Google reviews with a QR code</a> covers the link setup. Use a dynamic code if your review link might change — then the printed cards never go stale; see <a href=\"/blog/how-to-edit-a-qr-code-after-printing/\">how to edit a QR code after printing</a>. For a larger single-card format, see <a href=\"/blog/qr-code-on-business-card/\">QR codes on business cards</a>.</p>
<button type=\"button\" onclick=\"window.print()\" class=\"tpl-print-btn\">Print this template</button>
<style>
.tpl-review-card { display: flex; flex-wrap: wrap; gap: 4mm; font-family: Arial, Helvetica, sans-serif; color: #222; }
.tpl-review-card .rcard { width: 85mm; height: 55mm; border: 1px solid #bbb; border-radius: 3mm; box-sizing: border-box; padding: 4mm; display: flex; gap: 4mm; align-items: center; break-inside: avoid; page-break-inside: avoid; background: #fff; overflow: hidden; }
.tpl-review-card .qr-slot { width: 25mm; height: 25mm; min-width: 25mm; border: 2px dashed #888; border-radius: 2mm; display: flex; flex-direction: column; align-items: center; justify-content: center; box-sizing: border-box; text-align: center; }
.tpl-review-card .qr-slot-text { font-size: 8.5pt; line-height: 1.3; margin: 0; }
.tpl-review-card .qr-slot-size { font-size: 7.5pt; color: #555; margin: 1mm 0 0 0; }
.tpl-review-card .rcard-text { flex: 1; }
.tpl-review-card .rcard-title { font-size: 12.5pt; line-height: 1.25; margin: 0 0 1.5mm 0; }
.tpl-review-card .rcard-sub { font-size: 9.5pt; line-height: 1.35; margin: 0 0 1.5mm 0; color: #444; }
.tpl-review-card .rcard-name { font-size: 9pt; color: #555; margin: 0; }
.tpl-review-card .rcard-thanks { display: inline-block; background: #fde9a8; border-radius: 2mm; padding: 1mm 2.5mm; font-size: 9pt; margin: 2mm 0 0 0; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
@media print {
  body * { visibility: hidden; }
  body { height: 0 !important; overflow: hidden !important; }
  .tpl-review-card, .tpl-review-card * { visibility: visible; }
  .tpl-review-card { position: absolute; top: 0; left: 0; width: 100%; }
  @page { size: A4; margin: 12mm; }
}
</style>
<div class=\"tpl-review-card\">
  <div class=\"rcard\">
    <div class=\"qr-slot\">
      <p class=\"qr-slot-text\">Your QR code here</p>
      <p class=\"qr-slot-size\">25 × 25 mm</p>
    </div>
    <div class=\"rcard-text\">
      <p class=\"rcard-title\">Enjoyed your visit? Scan to leave a review</p>
      <p class=\"rcard-sub\">It takes less than a minute — and it really helps us.</p>
      <p class=\"rcard-name\">Your business name</p>
      <p class=\"rcard-thanks\">Thank you!</p>
    </div>
  </div>
  <div class=\"rcard\">
    <div class=\"qr-slot\">
      <p class=\"qr-slot-text\">Your QR code here</p>
      <p class=\"qr-slot-size\">25 × 25 mm</p>
    </div>
    <div class=\"rcard-text\">
      <p class=\"rcard-title\">Enjoyed your visit? Scan to leave a review</p>
      <p class=\"rcard-sub\">It takes less than a minute — and it really helps us.</p>
      <p class=\"rcard-name\">Your business name</p>
      <p class=\"rcard-thanks\">Thank you!</p>
    </div>
  </div>
  <div class=\"rcard\">
    <div class=\"qr-slot\">
      <p class=\"qr-slot-text\">Your QR code here</p>
      <p class=\"qr-slot-size\">25 × 25 mm</p>
    </div>
    <div class=\"rcard-text\">
      <p class=\"rcard-title\">Enjoyed your visit? Scan to leave a review</p>
      <p class=\"rcard-sub\">It takes less than a minute — and it really helps us.</p>
      <p class=\"rcard-name\">Your business name</p>
      <p class=\"rcard-thanks\">Thank you!</p>
    </div>
  </div>
  <div class=\"rcard\">
    <div class=\"qr-slot\">
      <p class=\"qr-slot-text\">Your QR code here</p>
      <p class=\"qr-slot-size\">25 × 25 mm</p>
    </div>
    <div class=\"rcard-text\">
      <p class=\"rcard-title\">Enjoyed your visit? Scan to leave a review</p>
      <p class=\"rcard-sub\">It takes less than a minute — and it really helps us.</p>
      <p class=\"rcard-name\">Your business name</p>
      <p class=\"rcard-thanks\">Thank you!</p>
    </div>
  </div>
  <div class=\"rcard\">
    <div class=\"qr-slot\">
      <p class=\"qr-slot-text\">Your QR code here</p>
      <p class=\"qr-slot-size\">25 × 25 mm</p>
    </div>
    <div class=\"rcard-text\">
      <p class=\"rcard-title\">Enjoyed your visit? Scan to leave a review</p>
      <p class=\"rcard-sub\">It takes less than a minute — and it really helps us.</p>
      <p class=\"rcard-name\">Your business name</p>
      <p class=\"rcard-thanks\">Thank you!</p>
    </div>
  </div>
  <div class=\"rcard\">
    <div class=\"qr-slot\">
      <p class=\"qr-slot-text\">Your QR code here</p>
      <p class=\"qr-slot-size\">25 × 25 mm</p>
    </div>
    <div class=\"rcard-text\">
      <p class=\"rcard-title\">Enjoyed your visit? Scan to leave a review</p>
      <p class=\"rcard-sub\">It takes less than a minute — and it really helps us.</p>
      <p class=\"rcard-name\">Your business name</p>
      <p class=\"rcard-thanks\">Thank you!</p>
    </div>
  </div>
  <div class=\"rcard\">
    <div class=\"qr-slot\">
      <p class=\"qr-slot-text\">Your QR code here</p>
      <p class=\"qr-slot-size\">25 × 25 mm</p>
    </div>
    <div class=\"rcard-text\">
      <p class=\"rcard-title\">Enjoyed your visit? Scan to leave a review</p>
      <p class=\"rcard-sub\">It takes less than a minute — and it really helps us.</p>
      <p class=\"rcard-name\">Your business name</p>
      <p class=\"rcard-thanks\">Thank you!</p>
    </div>
  </div>
  <div class=\"rcard\">
    <div class=\"qr-slot\">
      <p class=\"qr-slot-text\">Your QR code here</p>
      <p class=\"qr-slot-size\">25 × 25 mm</p>
    </div>
    <div class=\"rcard-text\">
      <p class=\"rcard-title\">Enjoyed your visit? Scan to leave a review</p>
      <p class=\"rcard-sub\">It takes less than a minute — and it really helps us.</p>
      <p class=\"rcard-name\">Your business name</p>
      <p class=\"rcard-thanks\">Thank you!</p>
    </div>
  </div>
</div>""",
  faq=[
  ('What paper should I print review cards on?', "Standard card stock works well — it feels like a real business card and survives a pocket or wallet. Plain printer paper is fine for a test batch, but it creases fast in a customer's hand."),
  ('Can I print these in black and white?', 'Yes. Nothing on the card depends on color; a dark code on a light background scans just as well in monochrome. Keep the code dark-on-light either way — never invert it.'),
  ('How do I put my own QR code in the dashed slot?', 'Generate the code, print it at 25 × 25 mm, and paste it over the dashed box in your layout tool — or print the sheet and stick a printed code label over each slot. Test-scan one finished card before cutting the whole page.'),
  ('Is 25 mm big enough for the code?', 'Yes for a card held in the hand and scanned from 20–30 cm away — it sits above the 2 cm floor for print. Do not shrink it further to fit more text; a too-small code is the most common print failure.'),
  ('What if my review link changes after I print a stack?', 'Use a dynamic QR code: the destination behind the code can be updated while the printed cards stay valid. With a static code, a changed link means reprinting.'),
  ('How many cards fit on one page, and how do I cut them?', 'Eight cards per A4 page, in a 2 × 4 grid. Cut along the card borders with a trimmer for straight edges; the grid gaps give you a little cutting tolerance.'),
  ('Should I laminate them?', 'Only if they will get wet or handled roughly. Lamination adds glare under bright lights, so if you laminate, test-scan a laminated card before printing the full run.'),
  ],
  howto=[
  ('Link to your review page', 'Get the direct link customers should land on — ideally your review page, not your homepage.'),
  ('Generate the code', 'Create a QR code for that link (dynamic if the link might change) and export a print file.'),
  ('Drop it in the slot', "Place your code over the dashed 25 × 25 mm slot on each card, keeping the code's clear margin untouched."),
  ('Print a proof page', "Print one A4 page, cut one card, and scan it from hand-held distance in your shop's lighting."),
  ('Print, cut, and stack', 'Once the proof scans first time, print the run, cut into 85 × 55 mm cards, and keep the stack by the till.'),
  ('Hand it over at the right moment', 'Give the card with the receipt or the goodbye — the moment the customer is happiest — and let the card do the asking.'),
  ],
  sources=[
  ('https://en.wikipedia.org/wiki/ISO/IEC_7810', 'Card size 85.60 × 53.98 mm', 'International card size standard; this template rounds to the commonly printed 85 × 55 mm.'),
  ],
 ),
  dict(
  slug="bulk-qr-codes-guide",
  title="How to Generate 100 QR Codes at Once: From Spreadsheet to Printed Codes | FreeQrly",
  desc="Generate 100 QR codes in two batches of 50. Build the table, paste or upload it, download one ZIP, test-scan, and print — free, no sign-up, no watermark.",
  h1="How to Generate 100 QR Codes at Once: From Spreadsheet to Printed Codes",
  lede="yes — 100 codes means two batches of 50. FreeQrly's batch mode makes up to 50 QR codes at a time, so a hundred codes is two runs through the same tool: build one table of 100 rows, generate the first 50, then the second 50, download two ZIP files, test-scan, and print.",
  date="November 19, 2026",
  datePublished="2026-11-19",
  mascot="batch",
  body="""<p>It is free, needs no sign-up, and the codes carry no watermark. The rest covers the table, the input method, the checks before printing, and what to do when something looks off.</p>
<p>This guide covers static codes only, because batch mode makes only static codes. A static code holds its destination inside the pattern: it never expires, needs no account, and is generated entirely in your browser — nothing uploaded, nothing tracked. The trade-off: a static code cannot be edited after printing. If a link changes, regenerate that code and reprint it. If you need codes you can edit after printing, with scan statistics, use dynamic codes — made one at a time, not in batches.</p>
<h2>The 100-code plan at a glance</h2>
<table>
<tr><th>Step</th><th>What you do</th><th>What you get</th></tr>
<tr><td>1. Build the table</td><td>One row per code, 100 rows, columns to match the type</td><td>A clean list with no blank rows and no typos</td></tr>
<tr><td>2. Pick the input method</td><td>Paste the list, or upload a CSV or Excel file</td><td>Your list inside the batch generator</td></tr>
<tr><td>3. Generate two batches</td><td>Rows 1–50, then rows 51–100</td><td>100 codes, previewed in grids</td></tr>
<tr><td>4. Download</td><td>One ZIP per batch, or single PNGs</td><td><code>freeqrly-batch.zip</code> files with <code>qr-1.png</code> … <code>qr-50.png</code></td></tr>
<tr><td>5. Test, then print</td><td>Scan the first, last, and a random middle code — on paper</td><td>Codes you can trust on the shelf, table, or parcel</td></tr>
</table>
<p>One real-world check: on 18 November 2026, a real user generated 100 codes this way — two batch operations — and downloaded a 50-code ZIP, the first ZIP download the batch tool had ever served.</p>
<h2>Step 1: Build your table</h2>
<p>Everything that can go wrong with a hundred codes goes wrong in the table, not the generator — a typo in row 37 becomes a wrong code in row 37. Give the table ten careful minutes first.</p>
<h3>The one rule: one row, one code</h3>
<p>Every row of your table becomes exactly one QR code, in the same order. Row 1 becomes <code>qr-1.png</code>, row 2 becomes <code>qr-2.png</code>, and so on. That order is the only mapping between a code and its destination, so keep the table file next to the downloaded ZIPs and do not reorder the rows.</p>
<h3>A worked example: 100 product pages</h3>
<p>Suppose a small shop wants one code per product page, for shelf labels. The table needs only two columns for a link code: something that identifies the row, and the link itself. All values below are SAMPLE DATA.</p>
<table>
<tr><th>Row</th><th>SKU (SAMPLE DATA)</th><th>Product (SAMPLE DATA)</th><th>Link (SAMPLE DATA)</th></tr>
<tr><td>1</td><td>SKU-001</td><td>Ceramic Mug — Sand</td><td>https://example-shop.com/products/ceramic-mug-sand</td></tr>
<tr><td>2</td><td>SKU-002</td><td>Ceramic Mug — Clay</td><td>https://example-shop.com/products/ceramic-mug-clay</td></tr>
<tr><td>50</td><td>SKU-050</td><td>Stoneware Bowl</td><td>https://example-shop.com/products/stoneware-bowl</td></tr>
<tr><td>51</td><td>SKU-051</td><td>Cotton Apron</td><td>https://example-shop.com/products/cotton-apron</td></tr>
<tr><td>100</td><td>SKU-100</td><td>Enamel Kettle</td><td>https://example-shop.com/products/enamel-kettle</td></tr>
</table>
<p>Rows 1–50 are batch 1; rows 51–100 are batch 2. The SKU column only helps a human read the sheet; the generator uses the link column. If your destinations are already in a spreadsheet — an inventory export, a product list, a guest list — copy the destination column into a fresh sheet instead of uploading the whole export.</p>
<h3>Columns per type</h3>
<p>Batch mode supports 16 types: url, text, email, sms, phone, geo, wifi, vcard, event, bitcoin, coupon, appstore, review, mp3, google-form, and menu. Single-field types need one column. Multi-field types pack their fields into one line with the pipe character <code>|</code> as the separator, fields in the order shown, with a space on each side of the pipe for readability.</p>
<table>
<tr><th>Type</th><th>Fields, in order (separate with <code>|</code>)</th><th>Example (SAMPLE DATA)</th></tr>
<tr><td>url</td><td>Link</td><td><code>https://example.com/products/mug</code></td></tr>
<tr><td>text</td><td>Any words</td><td><code>Scan for today's menu</code></td></tr>
<tr><td>email</td><td>Recipient | subject | body</td><td><code>hello@example.com | Table ready | Your table for two is ready at 7 pm</code></td></tr>
<tr><td>sms</td><td>Phone number | message</td><td><code>+1 555 010 2030 | Hi, I'd like to book a table</code></td></tr>
<tr><td>phone</td><td>Phone number</td><td><code>+1 555 010 2030</code></td></tr>
<tr><td>geo</td><td>Latitude, longitude</td><td><code>40.7411, -73.9897</code></td></tr>
<tr><td>wifi</td><td>Network name | password | security type</td><td><code>MyWiFi | password | WPA</code></td></tr>
<tr><td>vcard</td><td>Name | phone | email | company | title | website | address | note</td><td><code>Ada Lovelace | +1 555 010 2040 | ada@example.com | Alder Design Studio | Designer | https://example.com | 123 Main St | Friend</code></td></tr>
<tr><td>event</td><td>Title | start | end | location | description</td><td><code>Spring Fair | 2027-04-10T10:00 | 2027-04-10T18:00 | Town Hall | Live music, food stalls, and a craft market</code></td></tr>
<tr><td>bitcoin</td><td>Address | amount | label | message</td><td><code>bc1qexampleaddress | 0.001 | Coffee stall | Thanks for the coffee</code></td></tr>
<tr><td>coupon</td><td>Code | description</td><td><code>SPRING10 | 10% off this weekend</code></td></tr>
<tr><td>appstore</td><td>iOS link | Android link (iOS is used when present, otherwise Android)</td><td><code>https://apps.apple.com/app/example | https://play.google.com/store/apps/details?id=com.example.app</code></td></tr>
<tr><td>review</td><td>Review-page link</td><td><code>https://example.com/review-us</code></td></tr>
<tr><td>mp3</td><td>Audio link</td><td><code>https://example.com/audio/welcome.mp3</code></td></tr>
<tr><td>google-form</td><td>Form link</td><td><code>https://forms.example.com/feedback</code></td></tr>
<tr><td>menu</td><td>Menu link</td><td><code>https://example.com/menu</code></td></tr>
</table>
<p>The field orders above match what the batch generator reads — the format hint under the textarea shows the same order. First, the pipe is the separator, so it cannot appear inside a field: a WiFi password containing <code>|</code> will split into the wrong fields. Second, field order is fixed. For WiFi it is network name, password, security type — <code>MyWiFi | password | WPA</code>, exactly as shown. A reversed order still generates a code, but the phone will read the fields in the wrong places. Third, keep destinations short where you can. A short link makes a roomier pattern with larger modules, which scans more reliably at small print sizes. Shorten long links before they go in the table — and test the shortened links first.</p>
<h3>Cleaning the table before you generate</h3>
<p>Run through this checklist once, on all 100 rows, before you open the generator:</p>
<ol>
<li><strong>No blank rows.</strong> A blank line in a pasted list is skipped, but the generator may still read a blank row in a spreadsheet as an empty item, so delete empty rows.</li>
<li><strong>No header row in the paste.</strong> Leave the header out of pasted text. (A CSV header row is auto-detected and skipped — see Step 2 — but pasted text gets no help.)</li>
<li><strong>No trailing spaces.</strong> A space at the end of a link becomes part of the code's content. In a spreadsheet, select the column and trim it.</li>
<li><strong>Every link opens.</strong> Spot-check the first, last, and a few middle links. A link that 404s in the browser 404s when scanned.</li>
<li><strong>One type per batch.</strong> A CSV upload uses a single type: the type selected in the generator. Do not mix WiFi rows and link rows in one batch; split mixed jobs by type, or use the Excel upload described next.</li>
</ol>
<h2>Step 2: Paste or upload — pick your input method</h2>
<p>Batch mode offers two ways in; the right one depends on where your list already lives.</p>
<table>
<tr><th></th><th>Paste</th><th>Upload a file</th></tr>
<tr><td><strong>How</strong></td><td>Copy the list, one item per line, into the textarea</td><td>Upload a CSV (<code>.csv</code>) or Excel (<code>.xlsx</code> / <code>.xls</code>) file</td></tr>
<tr><td><strong>Best for</strong></td><td>Short lists, or a list in a document or email rather than a spreadsheet</td><td>Lists already in a spreadsheet, and lists over a dozen rows</td></tr>
<tr><td><strong>Type handling</strong></td><td>The selected type applies to every line</td><td>CSV: one type per file. Excel: one sheet per type — the sheet name picks the type</td></tr>
<tr><td><strong>Header row</strong></td><td>Do not include one; it would become a code</td><td>CSV: a header row is auto-detected and skipped</td></tr>
<tr><td><strong>Limit</strong></td><td>50 codes per batch</td><td>50 codes per batch</td></tr>
</table>
<p>For 100 codes, upload is usually better: the file keeps your table intact, the generator handles the header row, and you can re-upload the same file if you spot a mistake. Paste is faster for a short list, or one that comes from somewhere other than a spreadsheet.</p>
<h3>The Excel shortcut: one sheet per type</h3>
<p>Only the Excel upload can carry several types in one file. Each sheet is one type, and the sheet name picks the type — <code>url</code>, <code>website</code>, or <code>link</code> for links; <code>text</code>; <code>email</code>; <code>sms</code>; <code>phone</code>; <code>geo</code>; <code>wifi</code>; <code>vcard</code> or <code>contact</code> for contacts; <code>event</code>. A sheet whose name is not recognized defaults to url, so check the names before uploading. Types beyond those nine sheet names are not picked by sheet name; for those, use the CSV upload or paste with the type selected.</p>
<h2>Step 3: Use the template file</h2>
<p>If you are starting from a blank sheet, not an existing export, do not build the columns from memory. FreeQrly provides a downloadable template, <code>freeqrly-batch-template.xlsx</code>, with one sheet per type, headers, and filled-in example rows. Download it, replace the example rows with your own, delete the examples you do not need, and upload the result. The template is the fastest way to get the field order right: for multi-field types like WiFi and vCard, the example row shows it. The vCard sheet has 8 columns — name, phone, email, company, title, website, address, note — and batch mode reads all eight, in template order, the same as the single-code contact form, so company and title also appear in the saved contact.</p>
<p>There is also a CSV template for the selected type only. For a mixed-type job, the Excel template is the right one.</p>
<p>Keep two copies of your finished file — the working file you upload, and an untouched original saved with the downloaded ZIPs, so the row numbers still answer \"which code is which product\" in three months.</p>
<h2>Step 4: Generate and check the codes</h2>
<p>Generation is the shortest step. Select the type, add your list — by pasting or uploading — and generate. Every item becomes its own code, previewed in a grid on the page. Then, before anything is downloaded or printed, check the grid:</p>
<ul>
<li><strong>Count the codes.</strong> Each batch should show 50. If the count is short, a row was skipped — usually a blank line. Go back to the table.</li>
<li><strong>Read the first and last codes.</strong> Scan the first code, then the last. If both open the right destination, the setup is right; the middle codes use the same settings. Still, spot-check any row you typed by hand.</li>
<li><strong>Spot-check one multi-field code.</strong> If your batch is WiFi or vCard, scan one and confirm the phone joins the network or saves the contact. A code that scans but fills the wrong field is a silent failure.</li>
</ul>
<p>Test on screen first: screen testing is free and instant. But a code that scans on a bright screen can still fail on paper, which is why the print test in Step 6 matters.</p>
<h2>Step 5: Download — one by one, or the whole ZIP</h2>
<p>Each code can be downloaded individually as a 1024 px PNG — useful for one replacement code, or when you are placing codes one at a time into a design. For a hundred codes, the ZIP is the practical choice: one click downloads <code>freeqrly-batch.zip</code> containing <code>qr-1.png</code> through <code>qr-50.png</code>, each a 1024 px PNG. There is no SVG option in batch mode.</p>
<p>Two things to get right at download time. First, keep the two ZIPs apart: both arrive with the same file name, <code>freeqrly-batch.zip</code>, so the second will overwrite the first in the same folder. Rename the first to <code>batch-1-rows-1-50.zip</code> before downloading the second, or download each into its own folder. Second, keep the mapping: the file names inside the ZIP are row numbers, not product names. If you rename the PNGs, rename them from the table — <code>qr-37.png</code> becomes <code>SKU-037-mug.png</code>, for example — and work from a copy, keeping the original ZIP untouched.</p>
<p>No login is required: batch codes are static and generated in the browser, so there is no account to create, no watermark, and no expiry.</p>
<h2>Step 6: Print — size, contrast, and the quiet zone</h2>
<p>Three things decide whether a code that scans on screen also scans on paper, where it will actually live: a shelf label under shop lights, a parcel label in a warehouse, a table card in a dim restaurant.</p>
<h3>Size</h3>
<p>FreeQrly's print-size guide covers sizes by use case — cards, flyers, posters. As a floor, a plain code should be printed at least 2 × 2 cm, as shown on the page. Denser codes need more room: at the same print size, a code with a longer destination needs more room than one with a short destination, and codes scanned from a distance need to be larger in proportion to the distance. When in doubt, print one test label and scan it from the distance your customers will stand at.</p>
<h3>Contrast and the quiet zone</h3>
<p>Contrast never changes: dark modules on a light background, with strong contrast. A code in pale grey on white, or in a brand color too light, will fail on phones you cannot test — older cameras, dim rooms, glare. Keep the modules dark and the background light and plain.</p>
<p>Around every code sits the quiet zone: the blank margin that lets a camera find the code's edges. Do not let text, a border, a fold, or a neighbouring label eat into it. Give the code its own clear patch of light background, quiet zone clear on all four sides.</p>
<h3>Paper, ink, and the print test</h3>
<p>Matte paper works better than gloss under bright lights, because gloss reflects glare. If the labels must be glossy, test-scan under the lights they will sit under. Always run a print test before the full run: print one sheet and scan the first, last, and one random middle code on the paper, with two phones if you can — one iPhone and one Android. If all three scan on the first try, print the hundred. If one hesitates, print larger, raise the contrast, or shorten the destination.</p>
<h2>Common mistakes and fixes</h2>
<table>
<tr><th>Mistake</th><th>What you see</th><th>Fix</th></tr>
<tr><td>Pasting the header row</td><td>The first code opens a page called \"Link\", or encodes the word \"Link\" as text</td><td>Paste data rows only</td></tr>
<tr><td>A blank line in the paste</td><td>Fewer codes than rows</td><td>Delete blank lines; count the grid before downloading</td></tr>
<tr><td>Mixing types in one CSV batch</td><td>WiFi rows become link codes, or vCard rows become plain text</td><td>One type per CSV batch; split mixed jobs by type, or use Excel with one sheet per type</td></tr>
<tr><td>Misspelled Excel sheet name</td><td>That sheet's codes come out as URL codes</td><td>Use the sheet names exactly as listed; an unrecognized name defaults to url</td></tr>
<tr><td>A <code>|</code> inside a field</td><td>A WiFi code with the password split across two fields</td><td>Remove the pipe from the field, or change the password</td></tr>
<tr><td>Fields in the wrong order</td><td>The code scans, but the phone joins the wrong network or saves the wrong detail</td><td>Rebuild the row in the template's field order and regenerate</td></tr>
<tr><td>Long links at tiny print size</td><td>Codes scan on screen but not on the label</td><td>Shorten the links, or print larger — test on paper</td></tr>
<tr><td>Overwriting the first ZIP</td><td>Only one <code>freeqrly-batch.zip</code> in the folder, and it is batch 2</td><td>Rename batch 1 before downloading batch 2</td></tr>
<tr><td>Printing without a paper test</td><td>Codes that read on screen fail under shop lights</td><td>Print one sheet; scan first, last, and one middle code on paper</td></tr>
<tr><td>Changing a link after printing</td><td>The printed code still opens the old page</td><td>Static codes cannot be edited — regenerate that code and reprint; for editable codes, use a dynamic code instead</td></tr>
</table>
<h2>When batch is the wrong tool</h2>
<p>Batch mode is the right tool when the destinations are settled and the quantity is the problem. It is the wrong tool in three cases. First, you need to edit codes after printing: a menu link that changes monthly needs a dynamic code, made one at a time and editable from the Dashboard. The free tier allows 20 dynamic codes; Pro is $9/month or $90/year, and its only difference from the free tier is unlimited dynamic codes. During the current limited-time offer, free dynamic codes are unlimited; after the offer ends, the free plan includes 20 dynamic codes. Second, every code needs different styling: batch mode makes the set in one consistent style, so use the main generator one at a time instead. Third, you need scan statistics per code: static codes record no scans, so use dynamic codes instead — and dynamic codes do not come in a batch of 50.</p>
<h2>The workflow, in one paragraph</h2>
<p>Build a table, one row per code, columns to match the type. Clean it: no blank rows, no header in the paste, every link checked. Upload or paste it in two halves of 50, using the template if you are starting from scratch. Count the grid, scan the first and last codes, download the ZIPs into separate folders with the table beside them. Print one sheet, scan it on paper, then print the hundred. A hundred codes is not a hundred small jobs. It is one table, two batches, and a test print.</p>""",
  faq=[
  ("How many QR codes can I generate at once?", "Up to 50 per batch, whether you paste or upload — so 100 codes means two batches: rows 1–50, then rows 51–100. Keep the row order identical in both halves so the file names map back to the table."),
  ("Do I need an account to generate QR codes in bulk?", "No. Batch codes are static and generated entirely in your browser, so no sign-up is needed, nothing uploaded, and the codes never expire and carry no watermark."),
  ("Can batch codes be dynamic or editable after printing?", "No. Batch mode is static only. If a destination changes after printing, regenerate that code and reprint it. For codes you need to edit after printing, create dynamic codes one at a time instead."),
  ("What file types can I upload?", "A CSV file (<code>.csv</code>) or an Excel file (<code>.xlsx</code> / <code>.xls</code>). A CSV carries one type per file, and the generator handles quoted fields, so commas inside a field are safe. An Excel file can carry one type per sheet, the sheet name picking the type."),
  ("How do I format WiFi and contact details in the file?", "Multi-field types use the pipe character <code>|</code> between fields, in a fixed order. WiFi is network name, password, security type — for example, <code>MyWiFi | password | WPA</code> (SAMPLE DATA). A vCard is name, phone, email, company, title, website, address, note — for example, <code>Ada Lovelace | +1 555 010 2040 | ada@example.com | Alder Design Studio | Designer | https://example.com | 123 Main St | Friend</code> (SAMPLE DATA). The template, <code>freeqrly-batch-template.xlsx</code>, shows the field order for each type, with headers and example rows."),
  ("What do I get when I download?", "Each code can be downloaded individually as a 1024 px PNG. The ZIP is <code>freeqrly-batch.zip</code> with <code>qr-1.png</code> through <code>qr-50.png</code>, each a 1024 px PNG. No SVG option in batch mode."),
  ("How do I know which PNG belongs to which product?", "By row number: <code>qr-1.png</code> is row 1, <code>qr-37.png</code> is row 37. Keep the table with the ZIPs; rename copies from the table for meaningful file names."),
  ("What size should I print the codes?", "At least 2 × 2 cm for a plain code, as shown on the page; larger for dense codes or codes scanned from a distance. FreeQrly's print-size guide covers sizes by use case — whatever size you choose, print one sheet first and scan it on paper."),
  ("Why do some of my codes fail to scan after printing?", "The usual causes, in order: the print is too small for how dense the code is; the contrast is too low; or something — text, a border, a fold — has eaten into the quiet zone. Print larger, darken the modules, clear the margin, and test again on paper."),
  ],
  howto=[
  ("Build your table", "Everything that can go wrong with a hundred codes goes wrong in the table, not the generator — a typo in row 37 becomes a wrong code in row 37."),
  ("Paste or upload — pick your input method", "Batch mode offers two ways in; the right one depends on where your list already lives."),
  ("Use the template file", "If you are starting from a blank sheet, not an existing export, do not build the columns from memory."),
  ("Generate and check the codes", "Generation is the shortest step. Select the type, add your list — by pasting or uploading — and generate."),
  ("Download — one by one, or the whole ZIP", "Each code can be downloaded individually as a 1024 px PNG — useful for one replacement code, or when you are placing codes one at a time into a design."),
  ("Print — size, contrast, and the quiet zone", "Three things decide whether a code that scans on screen also scans on paper, where it will actually live: a shelf label under shop lights, a parcel label in a warehouse, a table card in a dim restaurant."),
  ],
 ),
  dict(
  slug="how-freeqrly-stays-free",
  title="How FreeQrly Stays Free — and What's the Catch? | FreeQrly",
  desc="The free tier is sustained by Pro subscriptions — a small share of users who need more than 20 dynamic codes pay $9 a month or $90 a year, and that money pays for hosting and development.",
  h1="How FreeQrly Stays Free — and What's the Catch?",
  lede="There is no catch. That is the short answer, and it is also the whole point of this article.",
  date="November 19, 2026",
  datePublished="2026-11-19",
  mascot="scanner",
  body="""<p>FreeQrly is a free QR code generator. The free tier is sustained by Pro subscriptions — a small share of users who need more than 20 dynamic codes pay $9 a month or $90 a year, and that money pays for hosting and development. During the current limited-time offer, free dynamic codes are unlimited; after the offer ends, the free plan includes 20 dynamic codes. No advertising on the site, no selling of user data, no charge for static codes, and no expiry timer designed to force a renewal.</p>
<p>If you have used free tools for any length of time, you have good reason to be skeptical. \"Free\" usually means one of three things: free until you need the feature that matters, free in exchange for your data, or free until the code on your printed flyer quietly stops working. This article explains exactly what is free, what Pro is, how the service pays its bills, and what it does not do — so you can judge the model for yourself.</p>
<h2>What Is Free, Exactly?</h2>
<p>Start with the part that matters most: static codes are free, with no sign-up, no watermark, and no expiry date. You open the generator, type in a link or choose one of the 17 QR code types, customize the look, download the code, and you are done. No account, no email address, no ad before the download, and no logo stamped across the code that you can only remove by paying.</p>
<p>A static code is also generated entirely in your browser. Nothing you type is uploaded to make the code, and nothing about the code is tracked. The destination — a website address, a Wi-Fi password, a piece of text — is encoded directly into the pattern of squares. Once downloaded, the code is yours. It does not check in with a server when scanned, and it does not stop working because a subscription lapsed. Printed on a business card today, it will still scan years from now, as long as its destination still exists.</p>
<p>Dynamic codes are the second half of the free tier, and they work differently. A dynamic code points to a short redirect that FreeQrly hosts, and that redirect can be changed after the code is printed. That is what makes dynamic codes useful — and why they need an account, explained in the FAQ below.</p>
<p>On the free tier, dynamic codes include:</p>
<ul>
<li><strong>Free sign-in to create them.</strong> You create a free account and can create dynamic codes at no cost.</li>
<li><strong>Editing after printing.</strong> If the link behind a printed code changes — a new menu, a corrected URL — you can update the destination without reprinting.</li>
<li><strong>Scan statistics.</strong> You can see how often a dynamic code has been scanned.</li>
<li><strong>Unlimited scans.</strong> No cap on how many times a dynamic code can be scanned, free or Pro.</li>
<li><strong>20 dynamic codes.</strong> The free tier allows up to 20 dynamic codes.</li>
</ul>
<p>That last number is the one real limit on the free tier. Twenty dynamic codes is enough for a small business with a handful of menus and posters, a teacher with a set of classroom links, or a freelancer with a few campaigns. It is not enough for an agency managing codes for dozens of clients, or a retailer with a code on every product line. That gap — between 20 and unlimited — is where Pro lives, and it is the only place Pro lives.</p>
<p>Everything else sits outside the free-versus-paid question. Batch generation, adding a logo in the center of a code, and the choice of 17 QR code types are part of the generator itself, not features held back for paying users. The site is available in 10 languages. None of that changes depending on whether you pay.</p>
<h3>Free vs. Pro at a Glance</h3>
<table>
<tr><th>Feature</th><th>Free</th><th>Pro — $9/month or $90/year</th></tr>
<tr><td>Static codes</td><td>Free, no sign-up, no watermark, never expire</td><td>Same — free, no sign-up, no watermark, never expire</td></tr>
<tr><td>Dynamic codes</td><td>Up to 20</td><td>Unlimited</td></tr>
<tr><td>Edit a dynamic code after printing</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Scan statistics for dynamic codes</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Scan limits</td><td>None — unlimited scans</td><td>None — unlimited scans</td></tr>
<tr><td>Watermark on free codes</td><td>None</td><td>None</td></tr>
<tr><td>Expiry on codes</td><td>None — codes do not expire</td><td>None — codes do not expire</td></tr>
<tr><td>Ads on the site</td><td>None</td><td>None</td></tr>
</table>
<p>Read the table and notice how little changes. That is deliberate. Pro is not a better version of FreeQrly with the useful parts unlocked. It is the same product, with one number changed: the number of dynamic codes you can create.</p>
<h2>What Pro Is — and What It Is Not</h2>
<p>Pro costs $9 a month, or $90 a year if you pay annually — twelve months for the price of ten. There is no separate annual-only feature, no onboarding call, no priority support tier, and no \"Pro-only\" code style.</p>
<p>Its only difference from the free tier is unlimited dynamic codes. Pro adds no other features. It does not remove ads, because there are no ads to remove. It does not unlock scan statistics or editing after printing, because both are already included for free.</p>
<p>If you only need static codes, Pro will never be relevant to you, and that is fine. You can use FreeQrly for years, generate hundreds of static codes, and never see a paywall, a trial countdown, or an email urging you to upgrade. Static codes are not a free trial of a paid product. They are the product, free, with no time limit.</p>
<p>If you need dynamic codes, count how many. If the answer is 20 or fewer, the free tier covers you. If it is more than 20, Pro removes the cap and nothing else changes. You do not get a different dashboard or a different experience. You get more of the same thing.</p>
<p>Many free tools make pricing hard to understand on purpose: a free tier with five limits, a Pro tier with three more, an enterprise tier you have to email about, and a comparison table where the checkmarks do not quite line up. The confusion is part of the sales funnel — if you cannot tell what is free, you are more likely to pay just to be safe. FreeQrly's pricing is one line long because the decision behind it is one line long: charge the people who need a lot of dynamic codes, and leave everyone else alone.</p>
<h2>How the Business Sustains Itself</h2>
<p>A free service still has bills. Servers, domain names, and development time all cost money. A tool that pretends otherwise is either spending someone else's money or planning to charge you later in a way it has not told you about yet. So the honest question is not \"how can this possibly be free?\" but \"who pays, and for what?\"</p>
<p>The answer is: Pro subscribers pay, and they pay for hosting and development.</p>
<p>That is the entire revenue model. There is no advertising on the site — no banner ads, no sponsored results, no \"recommended\" styles that are actually paid placements. There is no sale of user data, because there is nothing to sell: static codes are generated in your browser and never uploaded, and the data attached to a free account is the minimum needed to run dynamic codes — your login, your codes, and their scan counts. There is no charge for static codes, and no expiry mechanism that would let the service hold a printed code hostage until you renew.</p>
<p>This model works because costs stay proportionate to revenue. Static codes are cheap to serve by design: they are generated in your browser, so FreeQrly's servers do not have to create, store, or track them. The part that needs servers and maintenance is the dynamic code system — the redirects, the editing, the statistics — precisely the part with a limit on the free tier and an unlimited option on Pro. The people who use the most server resources are the people who pay. Static-code users pay nothing, because they cost almost nothing to serve.</p>
<p>Be candid about the limits, too. This model does not make FreeQrly a large company, and it is not trying to. A one-feature revenue stream will never produce the growth venture-backed competitors chase — a trade-off, not an oversight. The upside is that incentives point in the right direction. When your only revenue comes from people who voluntarily pay for unlimited dynamic codes, you do not need to squeeze the free tier — no ads, no invented limit, no charging for something that used to be free. The free tier is not a loss leader tolerated while users convert; it is the product most people use, and Pro exists to support it.</p>
<p>That is also why the pricing has stayed simple. A model with one paid tier and one difference is easy to explain, easy to trust, and hard to quietly change. If Pro ever gained a second difference, it would be visible immediately, because there is only one line to check. This article is a record of that line as it stands today: Pro is unlimited dynamic codes, and nothing else.</p>
<h2>What FreeQrly Does NOT Do</h2>
<p>Skepticism about free tools is usually well earned — the traps are real and common. Here they are, named plainly, so you can check FreeQrly against each one.</p>
<p><strong>No watermark on free codes.</strong> Some free QR code tools stamp their logo across the middle of a perfectly good code, and the only way to remove it is to pay. FreeQrly does not do this. A free static code is a clean code. You can add your own logo in the center if you want to — that is your design choice.</p>
<p><strong>No forced account for static codes.</strong> Some tools require an email address before they will generate anything at all, even a one-off code for a Wi-Fi password. The account is not there because the feature needs it; it is there because an email address is valuable for marketing. FreeQrly does not require an account for static codes, because a static code does not need one. There is nothing to save, nothing to sync, and no reason to know who you are.</p>
<p><strong>No expiry.</strong> Some tools give you a free code that works for 30 days, or 90 days, or a year — and then stops, usually just after you have printed it on five hundred flyers. The expiry is not a technical necessity; it is a renewal mechanism. FreeQrly codes do not expire. A static code cannot expire, because no server is involved in scanning it. A dynamic code does not expire either, free or paid. If you never pay, or if you cancel Pro, your codes keep working — see the FAQ below for what changes and what does not.</p>
<p><strong>No scan limits.</strong> Some tools cap the number of times a free code can be scanned, then either stop working or demand payment to keep going. A scan limit means a printed code can stop working after a set number of scans. FreeQrly has no scan limits. A dynamic code on the free tier can be scanned an unlimited number of times. The limit is on how many dynamic codes you can create, not on how much they can be used.</p>
<p><strong>No selling user data.</strong> Some free tools are free because the user is the product: usage data and scan behavior are packaged and sold, or used to serve targeted advertising. FreeQrly does not sell user data. There is no advertising on the site to target in the first place, and static codes produce no user data at all, because they never leave your browser.</p>
<table>
<tr><th>The usual trap</th><th>Some free tools do this</th><th>FreeQrly</th></tr>
<tr><td>Watermark on free codes</td><td>Yes — pay to remove it</td><td>No</td></tr>
<tr><td>Forced account for static codes</td><td>Yes — email required before generating</td><td>No — no sign-up for static codes</td></tr>
<tr><td>Codes expire to force renewal</td><td>Yes — free codes stop after a set period</td><td>No — codes do not expire</td></tr>
<tr><td>Scan limits on free codes</td><td>Yes — scans capped, then blocked or paywalled</td><td>No — unlimited scans</td></tr>
<tr><td>Selling user data</td><td>Yes — data sold or used for ads</td><td>No — no data sales, no ads on the site</td></tr>
<tr><td>Charging for static codes</td><td>Sometimes — core features behind a paywall</td><td>No — static codes are free</td></tr>
</table>
<p>A note on fairness: this table speaks in general terms on purpose. Pricing and policies differ between competitors, change over time, and vary by plan, and this article makes no specific claims about any named competitor. The pattern, though, is real and recognizable — if you have ever had a free code expire or hit a scan cap, you have seen this pattern. The table is a checklist you can apply to any free QR code tool, including this one.</p>
<h2>Who Pays and Who Doesn't</h2>
<p>Most people who use FreeQrly never pay anything. That is not a failure of the business model; it is the business model. The free tier is designed to be complete for the most common uses — a static code for a website, a menu, a business card, a classroom handout — and most users' needs stop there.</p>
<p>The people who pay are the small share who need many dynamic codes: those managing campaigns across many locations, updating destinations regularly, and tracking scans across dozens of codes. They pay because the cap of 20 dynamic codes is a real constraint for them, not because a feature they need is locked away. The decision to pay is practical — \"I need more than 20 dynamic codes\" — not a reaction to a countdown timer or a watermark.</p>
<p>No percentage is given here, because there is no verified figure to give. Any article that tells you \"only 3% of users pay\" without showing how it reached that number is asking you to trust a number it has not earned. The honest statement is qualitative: most users never pay, a small share do, and the service is built so that the small share's payments cover the costs of serving everyone.</p>
<p>That structure also explains why the free tier will not be quietly hollowed out. If it stopped being useful, most users would leave — and Pro subscribers are drawn from those same users, people who started free and grew past 20 dynamic codes. Making the free tier worse would shrink the pool of future Pro subscribers. Keep the free tier genuinely good, and the paid tier will find the people who genuinely need it.</p>
<h2>Why Dynamic Codes Need an Account at All</h2>
<p>\"Free sign-in\" can sound like a contradiction. If static codes need no account, why do dynamic codes need one?</p>
<p>The answer is technical, not commercial. A static code contains its destination. A dynamic code contains a pointer to a redirect that FreeQrly hosts, and that redirect has to live somewhere, belong to someone, and be editable only by its owner. Without an account, FreeQrly could not tell who may change a code's destination, show you only your own codes and scan statistics, or stop one stranger from editing another stranger's printed poster.</p>
<p>The account exists to make the dynamic feature work: to hold your list of codes, protect your ability to edit them, and count their scans. It is not there to collect an email address for marketing, or as a stepping stone to a forced upgrade. The 20-code limit is the only commercial element, stated up front.</p>
<p>If you do not need editing or statistics, you do not need an account at all. Use a static code. That is the honest recommendation, and one a sales-driven tool would never make.</p>
<h2>The Catch, Revisited</h2>
<p>So, what's the catch?</p>
<p>There is not one in the sense most people mean — no hidden charge, no expiring code, no data sale, no ad. There is a trade-off, and it is worth naming honestly, because every free service has one.</p>
<p>The trade-off is that FreeQrly is a small, focused tool with one paid tier, not a large platform with a large team. Development moves at the pace Pro subscriptions can fund. If you need an enterprise contract, a dedicated account manager, or a service-level agreement with guaranteed uptime penalties, this is not that product, and it does not pretend to be.</p>
<p>What you get in exchange is a straightforward deal, stated in one paragraph: static codes are free forever, with no sign-up and no expiry; dynamic codes are free up to 20, with editing and statistics included; Pro is $9 a month or $90 a year and removes only the 20-code cap; nothing is advertised to you and nothing about you is sold.</p>
<p>That is a modest promise. It is also a checkable one. Generate a static code without signing up. Print it. Scan it in a year. Create a free account, make a dynamic code, edit its destination, and watch the scan count. Cancel Pro if you ever try it — your codes keep working. The model either holds up under that kind of checking, or it does not.</p>
<p><em>FreeQrly is a free QR code generator: static codes are free with no sign-up, no watermark, and no expiry, generated entirely in your browser. Dynamic codes are free up to 20 with a free sign-in, editable after printing, with scan statistics and unlimited scans. Pro is $9/month or $90/year, and its only difference is unlimited dynamic codes. Try the generator at <a href=\"https://freeqrly.com/\">freeqrly.com</a>.</em></p>""",
  faq=[
  ("Will static codes stay free?", "Yes. Static codes are free with no sign-up, no watermark, and no expiry — not a promotional period and not a trial. There is no plan to charge for them. The promise is structural: static codes are generated in your browser and cost almost nothing to serve. Pro pays for the dynamic-code system, not for static codes. Static codes remain free regardless of whether you ever pay."),
  ("Will my codes expire if I never pay?", "No. Codes do not expire — static or dynamic, free or paid. A static code cannot expire, because no server is involved when someone scans it; the destination is encoded in the pattern itself. A dynamic code does not expire either. If you never pay, your codes keep working for as long as their destinations exist. There is no renewal date, no grace period, and no \"your code will stop working in 7 days\" email."),
  ("Do you sell my data?", "No. FreeQrly does not sell user data, and there is no advertising on the site. Static codes generate no user data at all, because they are created entirely in your browser — nothing you type is uploaded, and nothing about the code is tracked. For dynamic codes, the data attached to your account is the minimum needed to run the feature: your login, your codes, their destinations, and their scan counts. That data exists so you can edit your codes and see their statistics. It is not sold or shared with advertisers."),
  ("Why do you need an account for dynamic codes at all?", "Because a dynamic code is not a self-contained image — it is a pointer to a redirect hosted by FreeQrly, and that redirect needs an owner. The account ties a code to you: it lets you see your codes, change their destinations after printing, and view scan statistics, and it stops anyone else from editing them. Without an account, there would be no way to prove a code is yours. Static codes need no account because they need no server — the destination is baked into the code itself."),
  ("What happens if I cancel Pro?", "Your codes keep working. Cancelling Pro does not delete your codes, expire them, or stop them scanning. What changes is the cap: your account returns to the free tier's limit of 20 dynamic codes. You keep the codes you already created and they continue to work — they can still be scanned an unlimited number of times, edited, and tracked — but you cannot create new dynamic codes until the number you hold is back within the free allowance. There is no penalty for cancelling, no reactivation fee, and no countdown during which printed codes stop working. If you need unlimited dynamic codes again later, you can resubscribe; if you do not, the free tier is still there."),
  ],
 ),
  dict(
  slug="qr-codes-for-event-organizers-checklist",
  title="QR Codes for Event Organizers: The Complete Checklist (Before, During, and After) | FreeQrly",
  desc="This checklist covers everything an event organizer needs to plan, print, test, run, and reuse QR codes — before the doors open, on the day, and after the last guest leaves.",
  h1="QR Codes for Event Organizers: The Complete Checklist (Before, During, and After)",
  lede="A QR code only works if someone can scan it, in the right place, at the right moment. This checklist covers everything an event organizer needs to plan, print, test, run, and reuse QR codes — before the doors open, on the day, and after the last guest leaves.",
  date="November 19, 2026",
  datePublished="2026-11-19",
  mascot="success",
  body="""<p>Most event QR codes fail for simple reasons: the code links to a moved page, the print is too small to scan from two meters, Wi-Fi drops at check-in, or nobody tested the code on a phone.</p>
<h2>Before the Event: Plan, Create, Print, Test</h2>
<p>Everything in this phase happens while you still have time to fix mistakes: a QR code printed on 500 badges cannot be reprinted the morning of the event, but its destination can still be changed — if you chose the right kind of code.</p>
<h3>1. Decide which codes are static and which must be dynamic</h3>
<ul>
<li><strong>Static codes</strong> encode their destination permanently. Once printed, the destination cannot change. They are genuinely free, need no sign-up, carry no watermark, never expire, and are generated entirely in the browser — nothing is uploaded and nothing is tracked.</li>
<li><strong>Dynamic codes</strong> point to a short link you control. The printed code never changes, but you can edit where it leads at any time — even after it is printed, posted, and handed out. Dynamic codes also record scan statistics, and scans are unlimited. Creating them requires a free sign-in. The free tier allows 20 dynamic codes; Pro ($9/month or $90/year) differs only in allowing unlimited dynamic codes. During the current limited-time offer, free dynamic codes are unlimited; after the offer ends, the free plan includes 20 dynamic codes.</li>
</ul>
<table>
<tr><th>Use case</th><th>Static or dynamic?</th><th>Why</th></tr>
<tr><td>Ticket purchase page</td><td>Dynamic</td><td>Ticketing links change between early-bird, regular, and last-minute phases</td></tr>
<tr><td>Check-in / registration confirmation</td><td>Dynamic</td><td>The check-in system or page may move</td></tr>
<tr><td>Venue directions and parking map</td><td>Static</td><td>The venue address does not change</td></tr>
<tr><td>Event schedule / program</td><td>Dynamic</td><td>Sessions, times, and rooms change</td></tr>
<tr><td>Speaker bios and slides</td><td>Dynamic</td><td>Speakers update bios and upload slides late</td></tr>
<tr><td>Sponsor links</td><td>Dynamic</td><td>Sponsor landing pages change per campaign</td></tr>
<tr><td>Wi-Fi login</td><td>Static</td><td>The network name and password are fixed for the day</td></tr>
<tr><td>Photo album (shared after the event)</td><td>Dynamic</td><td>The album does not exist yet when you print</td></tr>
<tr><td>Feedback form</td><td>Dynamic</td><td>You may switch survey tools or fix a broken form</td></tr>
<tr><td>Thank-you page</td><td>Dynamic</td><td>The message and links change after the event</td></tr>
</table>
<p>If in doubt, choose dynamic. The cost of an unneeded dynamic code is zero; the cost of a static code whose destination moved is a reprint.</p>
<h3>2. Create the ticketing and registration codes</h3>
<p>Your ticketing QR code is usually the first code an attendee scans, and it appears on posters, social posts, emails, and partner websites.</p>
<ul>
<li>Link it to the live ticket page, not a homepage. Every extra tap risks losing a buyer.</li>
<li>Use a dynamic code so you can switch the destination between ticket phases (early bird → regular → final release) without reprinting or reposting anything.</li>
<li>Put the same code on every channel — poster, email signature, social bio link, partner page — and its scan statistics show the total across all of them. To compare channels, give each channel its own code instead.</li>
<li>Add a short printed URL underneath the code. If the code ever fails to scan, the URL is the backup.</li>
<li>If you run several ticket types (general, VIP, student, speaker), create one code per type. Batch generation can create up to 50 static codes at once, which is useful for per-type or per-channel variants, but batch is static-only — dynamic codes are created one at a time.</li>
</ul>
<h3>3. Create the check-in codes</h3>
<p>Check-in is where a bad QR code causes a visible queue. Plan it as a process, not as a poster.</p>
<ul>
<li>Decide what the guest scans: a code on their ticket confirmation email, a code on a printed badge, or a code posted at the entrance that opens the check-in page.</li>
<li>Decide what staff see: a check-in dashboard, a searchable attendee list, or a simple \"confirmed\" page. Test this on the exact device staff will hold — a phone, a tablet, or a laptop.</li>
<li>If each attendee gets a unique code (one per ticket), generate them in a batch: up to 50 static codes per batch, so a 200-person event needs four batches.</li>
<li>Print a few spare generic check-in codes for walk-ins, press, and last-minute additions.</li>
</ul>
<h3>4. Create the venue, schedule, speaker, and sponsor codes</h3>
<p>These are the codes guests scan once they are inside. Each one answers a question a guest would otherwise ask a volunteer.</p>
<ul>
<li><strong>Venue directions and parking:</strong> a code linking to a map pin or directions page. Print it on the invitation, the confirmation email, and a sign at the car park entrance. Static is fine — the venue does not move.</li>
<li><strong>Schedule and program:</strong> a code linking to the live schedule. Use dynamic: sessions get cancelled, rooms change, and start times slip. Put this code on the back of every badge, on the lobby wall, and at every room door.</li>
<li><strong>Speaker links:</strong> one code per speaker, or one code linking to a speakers page with everyone's bio, slides, and social links. Dynamic, because slides arrive late.</li>
<li><strong>Sponsor links:</strong> one code per sponsor, printed on their booth sign and in the program. Dynamic, so the sponsor can change the landing page after the event without asking you to reprint. Tell sponsors the code is dynamic and editable — it is a selling point for the booth package.</li>
<li><strong>Wi-Fi:</strong> a Wi-Fi QR code that joins the network in one scan. Print it large at the entrance and in every session room. Static is fine, and guests will thank you for it.</li>
</ul>
<h3>5. Make a printing and placement plan</h3>
<p>A QR code in the wrong place is the same as no QR code. Before you print anything, write down where each code goes.</p>
<table>
<tr><th>Location</th><th>Code(s) placed there</th><th>Minimum print size*</th></tr>
<tr><td>Invitation and confirmation email</td><td>Ticketing, directions</td><td>Digital — test on phone screens</td></tr>
<tr><td>Entrance / registration desk</td><td>Check-in, Wi-Fi, schedule</td><td>Large poster (guests scan from 1–2 m)</td></tr>
<tr><td>Badge (front or back)</td><td>Schedule, feedback</td><td>Small, but test at arm's length</td></tr>
<tr><td>Lobby wall / welcome board</td><td>Schedule, Wi-Fi, photo sharing</td><td>Large poster</td></tr>
<tr><td>Each session room door</td><td>That room's schedule</td><td>A4 or larger</td></tr>
<tr><td>Stage backdrop / main screen</td><td>Photo sharing, social links</td><td>Very large — scanned from seats</td></tr>
<tr><td>Sponsor booths</td><td>Sponsor link</td><td>A5 or larger on the booth sign</td></tr>
<tr><td>Tables / seats</td><td>Feedback, photo sharing</td><td>Tent card size</td></tr>
<tr><td>Exit / thank-you wall</td><td>Feedback, photo album</td><td>Large poster</td></tr>
</table>
<p>* <em>Print size is a planning guide, not a specification: always test-scan every printed code from the distance a guest will actually stand at (see step 6).</em></p>
<p>Placement rules that prevent the most common failures:</p>
<ul>
<li><strong>Never place a code where glare hits it.</strong> Glossy paper under a spotlight, a code behind glass, or a screen facing a window will not scan. Matte paper and shaded placement prevent most of these failures.</li>
<li><strong>Keep a quiet zone around every code.</strong> The blank margin around a QR code is part of the code. Do not let text, logos, or borders crowd it. A logo in the center is fine — the center is designed for that — but keep the edges clear.</li>
<li><strong>One code per sign, one job per code.</strong> A poster with five codes is a poster nobody scans. If a sign needs several destinations, link to one landing page and list them there.</li>
<li><strong>Print the short URL under every important code.</strong> It is the fallback when a camera cannot read the code.</li>
</ul>
<h3>6. Test-scan everything</h3>
<p>This is the step most organizers skip, and the one that saves the event.</p>
<ul>
<li>Scan every printed code with at least two different phones — one iPhone and one Android if possible — from the distance a guest will stand at.</li>
<li>Scan in the actual venue lighting if you can, or at least under bright light and in dim light.</li>
<li>Scan the codes on screen as well as on paper: a code that looks fine in a design file can be too small once it is on a badge.</li>
<li>Click through to the final destination every time. A code that scans but lands on a 404 page is worse than a code that does not scan, because nobody reports it — they just leave.</li>
<li>Test the check-in flow end to end with a real ticket: scan, confirm, enter. If it takes more than a few seconds per guest, the queue will grow.</li>
<li>Re-test after any change to a destination. Dynamic codes make changes easy — and untested changes easy too. Change, then scan, then trust.</li>
</ul>
<p>A ten-minute test log — code, phone tested on, distance, pass or fail — catches the one code that would have failed in front of a hundred people.</p>
<h2>On the Day: Run the Flow, Handle the Failures</h2>
<p>On the day, your job is not to create codes. Watch the flow, fix what breaks, and update what changes — without reprinting anything.</p>
<h3>7. Run the check-in flow</h3>
<p><strong>What the guest sees:</strong></p>
<ol>
<li>They open their ticket email or hold up their badge.</li>
<li>They scan the check-in code (or staff scan their ticket code).</li>
<li>A confirmation page appears — their name, ticket type, and a clear \"You're checked in\" message.</li>
<li>They walk in. No app to download, no account to create.</li>
</ol>
<ul>
<li><strong>What staff see:</strong></li>
</ul>
<ol>
<li>The check-in page or attendee list, with the guest's name marked as arrived.</li>
<li>A count of checked-in vs. expected guests, so you know at a glance whether the room is filling as planned.</li>
<li>A search box for names, for the guest whose phone died or whose email never arrived.</li>
</ol>
<p>Brief staff five minutes before doors open: show every staff member the check-in page on their own phone; agree that a failed scan never turns a guest away — search the name manually instead; keep one charged spare phone or tablet at the desk, and keep the paper attendee list within reach.</p>
<h3>8. Change a link after printing — why dynamic codes matter</h3>
<p>This is when dynamic codes prove their value. A session moves rooms. A speaker cancels. The ticketing page moves to a new platform. With static codes, each of these means reprinting. With dynamic codes, each one means opening the dashboard, editing the destination, and scanning the printed code once to confirm the new destination loads. Tell staff what changed, so nobody gives guests the old information from memory.</p>
<p>The pattern is clear: anything that can change on the day should have been dynamic from the start. Wi-Fi is the exception: set the password before printing and do not change it mid-event.</p>
<h3>9. Have a failure plan</h3>
<p>Something will go wrong. The plan decides whether it is a two-minute fix or a visible problem.</p>
<p><strong>If a code won't scan:</strong> check the light first — move the sign out of direct glare or tilt it slightly. Wipe the guest's camera lens; it sounds minor, but it fixes many failures. Try another phone: if it scans on a second phone, the problem is the guest's device, not your code. Read the short printed URL aloud or type it in — that is why it is printed under the code. If the code itself is damaged (torn, wet, faded), replace the sign with a spare print. Always bring spares of the entrance and check-in signs.</p>
<p><strong>If the Wi-Fi drops:</strong> check-in must not depend on Wi-Fi. Keep the paper attendee list at the desk and a downloaded copy of the list on a staff phone. Have staff tell guests the network name and password verbally until the network returns, and know the venue's backup network or mobile hotspot credentials before doors open.</p>
<p><strong>If the ticketing page moves:</strong> if the ticketing code is dynamic, edit the destination and re-scan to confirm — this takes minutes. If it is static, you cannot fix the printed code: post the new link on your event's social accounts, email registered attendees, and put a staff member at the entrance with the new link ready to share. This is the failure that persuades organizers to use dynamic codes from then on.</p>
<p><strong>If the schedule changes mid-event:</strong> edit the dynamic schedule destination once. Every printed schedule code in the building now shows the new schedule — badges, lobby wall, room doors — with no reprinting. Announce the change on the main screen and by voice as well, since not every guest will re-scan the code, and put a staff member at the old room door for the first ten minutes directing guests to the new room.</p>
<h3>10. Use live updates and photo sharing</h3>
<p>QR codes are not only for entry. During the event they are the fastest way to send updated information to a whole room.</p>
<ul>
<li><strong>Live schedule changes:</strong> one dynamic schedule code, updated once, reaches every guest who scans it. Announce \"scan the code on your badge for the updated schedule\" from the stage.</li>
<li><strong>Room changes:</strong> update the destination, then put a staff member at the old room door for the first ten minutes directing guests to the new room.</li>
<li><strong>Photo sharing:</strong> put a photo-sharing code on the stage backdrop, the lobby wall, and the tables. Guests scan it to upload photos to a shared album or to find the event hashtag. Use a dynamic code: the album link usually does not exist until the event is running.</li>
<li><strong>Social links:</strong> one code linking to a page with all your social profiles and the event hashtag. Put it where people take photos — the backdrop, the photo wall, the sponsor area — because that is when they want to post.</li>
</ul>
<h2>After the Event: Follow Up and Reuse</h2>
<p>The event ends, but the codes keep working — and the same printed materials can serve the next event.</p>
<h3>11. Share the photo album</h3>
<ul>
<li>Update the dynamic photo-sharing code's destination to the finished album once photos are collected and curated. Every poster, badge, and table card that carried the photo code now points to the album — guests who scan a badge they kept at home land on the photos.</li>
<li>Email attendees with the album link as well. Not everyone keeps the badge, and email reaches people the code cannot.</li>
</ul>
<h3>12. Collect feedback while the memory is fresh</h3>
<ul>
<li>Update the dynamic feedback code's destination to the final survey, then email it and post it on social channels within 24 hours. Response rates fall sharply after the first day.</li>
<li>Keep the survey short: three to five questions, plus one open text box. A long survey attached to a QR code gets opened and abandoned.</li>
<li>Put the feedback code on the exit wall and the tables, not only in the email. Guests leaving the venue are the ones with the freshest opinions.</li>
<li>Read the feedback code's scan statistics: if many people opened the survey but few completed it, the survey is too long.</li>
</ul>
<h3>13. Send thank-you messages and sponsor follow-up</h3>
<ul>
<li>Update the thank-you code (or the main event code) to a thank-you page with the photo album, the feedback link, and the date of the next event.</li>
<li>Send sponsors their scan statistics: how many times their booth code was scanned, and when. Sponsors renew booths when they can see the numbers. Scan statistics are available on dynamic codes; static codes record nothing, which is another reason sponsor codes should be dynamic.</li>
<li>Share the headline results with speakers too — scans on their session code, feedback mentions — because speakers who feel valued come back.</li>
</ul>
<h3>14. Reuse the printed materials for the next event</h3>
<p>This is the lasting benefit of choosing dynamic codes. The banners, badges, table cards, and signs you printed for this event do not need reprinting for the next one:</p>
<ol>
<li>Keep the printed materials that carry dynamic codes.</li>
<li>Before the next event, edit each code's destination to the new event's pages: new ticketing link, new schedule, new photo album, new feedback form.</li>
<li>Scan every reused code and confirm it lands on the new event's pages. A code pointing at last year's schedule is worse than no code.</li>
<li>Reprint only the materials whose codes are static and whose destinations changed — usually just the date and venue details.</li>
</ol>
<p>For a recurring event — a monthly meetup, an annual conference, a seasonal fair — this turns printing from a per-event cost into a one-time cost. The checklist for the next event starts at step 6 (test-scan everything) instead of step 1.</p>
<h2>Print This: The Complete Event QR Code Checklist</h2>
<table>
<tr><th>Phase</th><th>§</th><th>Item</th><th>Done</th></tr>
<tr><td>Before</td><td>1</td><td>Decide static vs. dynamic for every code</td><td>☐</td></tr>
<tr><td>Before</td><td>2</td><td>Ticketing / registration codes created (dynamic)</td><td>☐</td></tr>
<tr><td>Before</td><td>3</td><td>Check-in codes created; staff flow tested end to end</td><td>☐</td></tr>
<tr><td>Before</td><td>4</td><td>Venue, schedule, speaker, sponsor, Wi-Fi codes created</td><td>☐</td></tr>
<tr><td>Before</td><td>5</td><td>Printing and placement plan written; one code per sign</td><td>☐</td></tr>
<tr><td>Before</td><td>5</td><td>Short URL printed under every important code</td><td>☐</td></tr>
<tr><td>Before</td><td>6</td><td>Every code test-scanned on two phones, at real distance</td><td>☐</td></tr>
<tr><td>On the day</td><td>7</td><td>Staff briefed: check-in page, manual name search, spare phone</td><td>☐</td></tr>
<tr><td>On the day</td><td>8</td><td>Dynamic destinations checked after any same-day edit</td><td>☐</td></tr>
<tr><td>On the day</td><td>9</td><td>Failure plan ready: glare, dead phone, Wi-Fi down, page moved</td><td>☐</td></tr>
<tr><td>On the day</td><td>9</td><td>Spare prints of entrance and check-in signs packed</td><td>☐</td></tr>
<tr><td>On the day</td><td>9</td><td>Paper attendee list printed as check-in backup</td><td>☐</td></tr>
<tr><td>On the day</td><td>10</td><td>Live schedule / room changes announced on stage and at doors</td><td>☐</td></tr>
<tr><td>On the day</td><td>10</td><td>Photo-sharing and social codes visible where photos are taken</td><td>☐</td></tr>
<tr><td>After</td><td>11</td><td>Photo code destination updated to the finished album</td><td>☐</td></tr>
<tr><td>After</td><td>12</td><td>Feedback survey sent within 24 hours</td><td>☐</td></tr>
<tr><td>After</td><td>13</td><td>Thank-you page live; sponsors sent their scan statistics</td><td>☐</td></tr>
<tr><td>After</td><td>14</td><td>Reusable printed materials stored; destinations updated for next event</td><td>☐</td></tr>
</table>""",
  faq=[
  ("Should event QR codes be static or dynamic?", "Dynamic for anything that might change after printing: ticketing, schedule, speakers, sponsors, photo albums, feedback, and thank-you pages. Static for things that will never change: the venue address, the Wi-Fi login, and the event's permanent homepage. If you are unsure, choose dynamic — the free tier allows 20 dynamic codes, which covers most single events."),
  ("Can I change a QR code's destination after printing it?", "Yes, if it is a dynamic code. Edit the destination in the code's settings and the printed code immediately leads to the new page. Static codes cannot be changed after printing; the destination is encoded in the code itself."),
  ("What size should a printed QR code be?", "There is no universal size, because the right size depends on scanning distance: a badge code scanned at arm's length can be small, while a stage-backdrop code scanned from eight meters away must be very large. The reliable method is to print, then test-scan from the distance a guest will actually stand at, on two different phones."),
  ("Can I reuse the same printed QR codes for my next event?", "Yes, for dynamic codes. Edit each code's destination to the new event's pages and re-test every code by scanning the actual printed material. Static codes can only be reused if their destination is still correct for the next event."),
  ("Is there a limit on how many times an event QR code can be scanned?", "No. Scans are unlimited on both static and dynamic codes, so a popular code at a large event will not stop working partway through the day."),
  ("How much does it cost to make QR codes for an event?", "Static codes are free with no sign-up, no watermark, and no expiry. Dynamic codes are free with a free sign-in, up to 20 codes, with scan statistics included. Pro ($9/month or $90/year) adds only unlimited dynamic codes."),
  ],
 ),
]

def faq_json(faq):
    return ",\n    ".join(
        '{\n      "@type": "Question",\n      "name": "%s",\n      "acceptedAnswer": {\n        "@type": "Answer",\n        "text": "%s"\n      }\n    }' % (q.replace('"', '\\"'), a.replace('"', '\\"'))
        for q, a in faq)

def build(p, all_posts=None):
    url = f"https://freeqrly.com/blog/{p['slug']}/"
    rel_html = ""
    if all_posts:
        others = [q for q in all_posts if q["slug"] != p["slug"]]
        # pick 3: rotate by index for variety
        idx = all_posts.index(p)
        picks = [others[(idx + i) % len(others)] for i in (1, 3, 5)]
        rel_html = "\n".join(
            '        <a class="rel-card" href="/blog/%s/"><b>%s</b></a>' % (q["slug"], q["title"].split("|")[0].strip())
            for q in picks)
    howto_json = ""
    if p.get("howto"):
        steps_json = ",\n    ".join(
            '{\n      "@type": "HowToStep",\n      "name": "%s",\n      "text": "%s"\n    }' % (s[0].replace('"', '\\"'), s[1].replace('"', '\\"'))
            for s in p["howto"])
        howto_json = '<script type="application/ld+json">\n{"@context":"https://schema.org","@type":"HowTo","name":"' + p["title"].replace('"','\\"') + '","description":"' + p["desc"].replace('"','\\"') + '","step":[\n    ' + steps_json + '\n  ]}\n</script>\n'

    sources_html = ""
    if p.get("sources"):
        items = "\n".join(
            '      <li><a href="%s">%s</a> - %s</li>' % (u, label, note)
            for u, label, note in p["sources"])
        sources_html = ('\n    <section class="sources">\n      <h2>Sources</h2>\n      <ul>\n'
                        + items + '\n      </ul>\n    </section>\n')
    # Updated mechanism: shown only when a post actually carries an
    # 'updated' (long display) + 'dateModified' (ISO) pair. Never rendered
    # otherwise — no fabricated updated dates.
    # Read time: computed from the post's own words (body + FAQ) at 200 wpm,
    # rounded up, minimum 1 — never a hardcoded figure.
    # Asset posts carry scoped <style> blocks in the body; exclude them from
    # the read-time count (no existing post has body <style>, so no-op else).
    _read_body = re.sub(r'<style[\s\S]*?</style>', ' ', p["body"])
    _read_text = re.sub(r'<[^>]+>', ' ', _read_body)
    _read_text += ' ' + ' '.join(q + ' ' + a for q, a in p["faq"])
    _read_min = max(1, math.ceil(len(_read_text.split()) / 200))
    meta_line = f'{p["date"]} · {_read_min} min read'
    if p.get("updated"):
        meta_line = f'{p["date"]} · Last updated: {p["updated"]} · {_read_min} min read'
    datemod_b = f',"dateModified":"{p["dateModified"]}"' if p.get("dateModified") else ""
    faq_html = "\n".join(
        '    <details><summary><span>%s</span></summary><p>%s</p></details>' % (q, a)
        for q, a in p["faq"])
    cta = p.get('cta') or {'title': 'Try it yourself — free', 'text': 'Everything in this article works in the FreeQrly studio right now. Static codes, all 17 content types, PNG and SVG export.', 'href': '/#studio', 'btn': 'Open the studio'}
    # Tables: wrap in a horizontal-scroll container so wide tables stay
    # readable on narrow screens instead of squeezing.
    _body_html = re.sub(r'<table[\s\S]*?</table>', r'<div class="table-scroll">\g<0></div>', p["body"])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{p["title"]}</title>
<meta name="description" content="{p["desc"]}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="zh" href="https://freeqrly.com/zh/blog/{p['slug']}/">
<link rel="alternate" hreflang="es" href="https://freeqrly.com/es/blog/{p['slug']}/">
<link rel="alternate" hreflang="hi" href="https://freeqrly.com/hi/blog/{p['slug']}/">
<link rel="alternate" hreflang="ar" href="https://freeqrly.com/ar/blog/{p['slug']}/">
<link rel="alternate" hreflang="pt" href="https://freeqrly.com/pt/blog/{p['slug']}/">
<link rel="alternate" hreflang="fr" href="https://freeqrly.com/fr/blog/{p['slug']}/">
<link rel="alternate" hreflang="ru" href="https://freeqrly.com/ru/blog/{p['slug']}/">
<link rel="alternate" hreflang="de" href="https://freeqrly.com/de/blog/{p['slug']}/">
<link rel="alternate" hreflang="ja" href="https://freeqrly.com/ja/blog/{p['slug']}/">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="theme-color" content="#FAF5EA">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://freeqrly.com/og.png">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="zh_CN">
<meta property="og:locale:alternate" content="es_ES">
<meta property="og:locale:alternate" content="hi_IN">
<meta property="og:locale:alternate" content="ar_AR">
<meta property="og:locale:alternate" content="pt_BR">
<meta property="og:locale:alternate" content="fr_FR">
<meta property="og:locale:alternate" content="ru_RU">
<meta property="og:locale:alternate" content="de_DE">
<meta property="og:locale:alternate" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="../../assets/img/favicon-scanner.png">
<link rel="apple-touch-icon" href="../../assets/img/favicon-scanner.png">
<link rel="stylesheet" href="../../assets/css/main.css?v=b3y-20261104">
<link rel="stylesheet" href="/assets/css/site-header.css?v=b3y-20261102">
<link rel="stylesheet" href="/assets/css/acct-menu.css?v=b3y-20261102">
{REL_CSS}{SOURCES_CSS if p.get("sources") else ""}
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Article","headline":"{p["title"]}","description":"{p["desc"]}","speakable":{{"@type":"SpeakableSpecification","cssSelector":["h1",".lede"]}},"datePublished":"{p.get('datePublished','2026-10-13')}"{datemod_b},"author":{{"@type":"Organization","name":"FreeQrly"}},"publisher":{{"@type":"Organization","name":"FreeQrly"}}}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {faq_json(p["faq"])}
  ]
}}
</script>
{howto_json}<!-- pvuv site analytics -->
<script defer src="https://www.pvuv.ai/f.js" data-site="ZjFeCENc" data-api="https://in.pvuv.ai"></script>
</head>
<body>
<div class="wrap">
{HEADER}
  <article class="article">
    <div class="mascot m-blog" aria-hidden="true"><img decoding="async" width="512" height="512" src="/assets/img/mascots/{p["mascot"]}.webp" alt="Qly the FreeQrly elephant mascot"></div>
    <div class="kicker" style="text-align:center">Field notes</div>
    <h1 style="text-align:center;max-width:640px;margin:0 auto">{p["h1"]}</h1>
    <p class="lede" style="text-align:center;margin-left:auto;margin-right:auto">{p["lede"]}</p>
    <p class="meta" style="text-align:center">{meta_line}</p>
    <div class="prose" style="margin-top:40px">
{_body_html}
    </div>
{sources_html}    <div class="cta-card">
      <div class="mascot" aria-hidden="true"><img loading="lazy" decoding="async" width="512" height="512" src="/assets/img/mascots/studio-qr.webp" alt="Qly presenting a QR code"></div>
      <div>
        <h3>{cta['title']}</h3>
        <p>{cta['text']}</p>
        <a class="btn" href="{cta['href']}">{cta['btn']}</a>
      </div>
    </div>
    <div class="related">
      <div class="fl" style="margin-top:34px">Keep reading</div>
      <div class="rel-grid">
{rel_html}
      </div>
    </div>
    <section class="faq" id="faq" style="margin-top:50px">
      <h2>Good to know</h2>
{faq_html}
    </section>
  </article>
  <footer>
    <div class="fcta">
      <img loading="lazy" decoding="async" width="160" height="160" src="/assets/img/mascots/scanner.webp" alt="">
      <div class="fctaText">
        <h3>Unlimited dynamic codes — limited-time offer.</h3>
        <p>Sign in free and create as many as you need. Every code stays editable after printing and never expires.</p>
      </div>
      <a class="fctaBtn" href="/login/">Start free</a>
    </div>
    <div class="fmain">
      <div class="fbrand">
        <a class="fbrandName" href="/" style="text-decoration:none">Free<em>Qrly</em></a>
        <p class="ftag">Beautiful QR codes, made in your browser. Static codes never expire.</p>
        <div class="fmade">Made quietly — static codes in your browser.</div>
      </div>
      <div class="fcol"><h4>Product</h4><a href="/">QR Generator</a><a href="/batch-qr-code/">Batch QR Codes</a><a href="/qr-code-with-logo/">QR Code with Logo</a><a href="/scan/">QR Scanner</a><a href="/barcode-generator/">Barcode Generator</a><a href="/pricing/">Pricing</a></div>
      <div class="fcol"><h4>Resources</h4><a href="/blog/">Blog</a><a href="/developers/">Developers · API &amp; MCP</a><a href="/blog/qr-code-print-size-guide/">Print Size Guide</a><a href="/#faq">FAQ</a></div>
      <div class="fcol"><h4>Company</h4><a href="/about/">About</a><a href="mailto:hello@freeqrly.com">Contact</a></div>
      <div class="fcol"><h4>Legal</h4><a href="/privacy/">Privacy Policy</a><a href="/terms/">Terms of Service</a></div>
    </div>
    <div class="fbottom"><span>© 2026 FreeQrly</span><a href="mailto:hello@freeqrly.com">hello@freeqrly.com</a></div>
  </footer>
</div>
{THEME_JS}
</body>
</html>
'''

for p in POSTS:
    d = os.path.join(SITE, "blog", p["slug"])
    os.makedirs(d, exist_ok=True)
    html = build(p, POSTS)
    open(os.path.join(d, "index.html"), "w").write(html)
    print("wrote blog/" + p["slug"], len(html), "bytes")
