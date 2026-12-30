# Baseline: a plain chatbot, asked in one sentence

Recorded unedited. Made on 23 December 2026 by a fresh AI session (Claude, through a subagent) that had seen none of the build. It had no instructions beyond the message. Everything below the line is its reply, including its page.

**The message:**

> Make me a cinematic explainer, one HTML page I can share, that takes new staff at my café through the life of a coffee bean, from the cherry on the tree to the cup they serve. Include real numbers (times, temperatures, distances) so they learn something.

**What it lacks** (counted by a script on its visible text): about 48 sentences carry figures, and none names a source; the footer says figures are "typical ranges from widely published industry sources, such as the Specialty Coffee Association and the International Coffee Organization". It scrolls; there are no step controls and no link to a single stop.

---

Here is a complete explainer in one file. Save the code below as `seed-to-cup.html` and open it in any browser. It needs no libraries, web fonts or images, so it works offline, on phones, and as an email attachment.

It plays like a short film as you scroll. The background colour changes with each chapter, the text fades in, a roast curve draws itself, an espresso glass fills while a timer runs, and a small display at the bottom tracks **when**, **how far** and **how hot** the bean is at each stage. It ends with a short quiz so new staff can check what they learned.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Seed to Cup · The life of a coffee bean</title>
<meta name="description" content="A scrolling explainer for new café staff: how a coffee bean travels from the cherry on the tree to the cup you serve.">
<style>
:root{
  --bg:#140d0a; --ink:#f4ebdf; --muted:#c9b7a4; --line:rgba(244,235,223,.15);
  --accent:#e3aa5e; --cherry:#c8323c; --leaf:#8aa650;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,"Book Antiqua",Georgia,serif;
  --sans:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:18px;line-height:1.65;overflow-x:hidden;transition:background-color 1.4s ease}
/* film grain */
body::after{content:"";position:fixed;inset:-50%;z-index:50;pointer-events:none;opacity:.06;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>");
  animation:grain 1.2s steps(5) infinite}
@keyframes grain{0%{transform:translate(0,0)}20%{transform:translate(-3%,2%)}40%{transform:translate(2%,-3%)}60%{transform:translate(-2%,-1%)}80%{transform:translate(3%,2%)}100%{transform:translate(0,0)}}

/* progress + HUD */
.progress{position:fixed;top:0;left:0;width:100%;height:3px;z-index:60;transform-origin:0 50%;transform:scaleX(0);background:linear-gradient(90deg,var(--leaf),var(--cherry),var(--accent))}
.hud{position:fixed;left:50%;bottom:18px;transform:translate(-50%,20px);z-index:40;display:flex;background:rgba(10,6,4,.72);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border:1px solid var(--line);border-radius:999px;padding:8px 10px;font-size:13px;opacity:0;pointer-events:none;transition:opacity .6s,transform .6s}
.hud.on{opacity:1;transform:translate(-50%,0)}
.hud div{padding:2px 16px;border-right:1px solid var(--line);white-space:nowrap}
.hud div:last-child{border-right:0}
.hud b{display:block;font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);font-weight:600}
.hud span{font-variant-numeric:tabular-nums}
@media (max-width:680px){.hud{bottom:10px;width:calc(100% - 20px);justify-content:space-between;border-radius:14px;font-size:12px}.hud div{padding:2px 8px}.hud .hud-stage{display:none}}

/* layout */
.scene{position:relative;min-height:100vh;display:grid;place-items:center;padding:16vh 6vw;overflow:hidden}
.wrap{width:min(1120px,100%);display:grid;grid-template-columns:1fr 1fr;gap:6vw;align-items:center;position:relative;z-index:1}
.wrap.flip .art{order:-1}
.wrap.single{grid-template-columns:1fr}
@media (max-width:880px){.wrap{grid-template-columns:1fr}.wrap.flip .art{order:0}}
.ghost{position:absolute;top:4vh;right:2vw;font-family:var(--serif);font-size:32vw;line-height:1;color:rgba(255,255,255,.035);pointer-events:none;user-select:none}
.kicker{font-size:13px;letter-spacing:.22em;text-transform:uppercase;color:var(--accent);font-weight:600;margin:0}
h1,h2,h3{font-family:var(--serif);font-weight:500;line-height:1.05;letter-spacing:-.01em}
h2{font-size:clamp(38px,5.4vw,70px);margin:.25em 0 .5em}
h3{font-size:26px;margin:0 0 .4em}
p{margin:0 0 1em;color:var(--muted);max-width:36em}
strong{color:var(--ink);font-weight:600}
.facts{list-style:none;padding:0;margin:1.6em 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:16px}
.facts li{border-top:1px solid var(--line);padding-top:10px}
.facts .n{display:block;font-family:var(--serif);font-size:34px;line-height:1.1;color:var(--ink)}
.facts .l{font-size:14px;color:var(--muted);line-height:1.4;display:block;margin-top:4px}
.tip{margin-top:1.6em;padding:14px 18px;border-left:3px solid var(--accent);background:rgba(227,170,94,.08);border-radius:0 10px 10px 0;font-size:16px;color:var(--ink);max-width:36em}
.tip b{display:block;color:var(--accent);font-size:11px;letter-spacing:.18em;text-transform:uppercase;margin-bottom:2px}
.art svg{width:100%;height:auto;display:block;overflow:visible}
.caption{font-size:13px;color:var(--muted);margin-top:10px;text-align:center;max-width:none}
svg text{font-family:var(--sans);fill:var(--muted)}

/* reveal */
.js .reveal{opacity:0;transform:translateY(40px);filter:blur(6px);transition:opacity 1.1s ease,transform 1.1s cubic-bezier(.2,.7,.2,1),filter 1.1s ease}
.js .reveal.in{opacity:1;transform:none;filter:none}
.js .d1{transition-delay:.15s}.js .d2{transition-delay:.3s}.js .d3{transition-delay:.45s}

/* hero */
.hero{text-align:center}
.hero::before{content:"";position:absolute;inset:-10%;background:radial-gradient(ellipse at 50% 62%,rgba(200,50,60,.22),transparent 58%),radial-gradient(ellipse at 50% 105%,rgba(227,170,94,.2),transparent 55%);animation:breathe 14s ease-in-out infinite alternate}
@keyframes breathe{from{transform:scale(1)}to{transform:scale(1.15)}}
.letterbox{position:absolute;left:0;right:0;height:12vh;background:#000;z-index:2;animation:open 1.8s 1s cubic-bezier(.7,0,.2,1) forwards}
.letterbox.top{top:0}.letterbox.bottom{bottom:0}
@keyframes open{to{height:0}}
.hero-inner{position:relative;z-index:1;max-width:900px}
.hero h1{font-size:clamp(56px,11vw,150px);margin:.1em 0 .25em}
.hero .sub{margin:0 auto 2em;font-size:clamp(18px,2.1vw,23px);color:var(--ink);opacity:.85}
.steam-cup{width:150px;margin:0 auto 1.4em;display:block;overflow:visible}
.steam{fill:none;stroke:rgba(244,235,223,.5);stroke-width:3;stroke-linecap:round;stroke-dasharray:60 200;animation:steam 4s ease-in-out infinite}
.steam.s2{animation-delay:1.3s}.steam.s3{animation-delay:2.6s}
@keyframes steam{0%{stroke-dashoffset:120;opacity:0}30%{opacity:1}100%{stroke-dashoffset:-140;opacity:0}}
.hero-stats{list-style:none;padding:0;margin:0 auto;display:flex;flex-wrap:wrap;justify-content:center;gap:10px 34px;font-size:14px;color:var(--muted)}
.hero-stats span{display:block;font-family:var(--serif);font-size:28px;color:var(--ink)}
.cue{position:absolute;bottom:5vh;left:50%;transform:translateX(-50%);z-index:3;color:var(--muted);text-decoration:none;font-size:12px;letter-spacing:.2em;text-transform:uppercase;display:flex;flex-direction:column;align-items:center;gap:10px}
.cue i{width:1px;height:46px;background:linear-gradient(var(--accent),transparent);animation:cue 2s ease-in-out infinite}
@keyframes cue{0%{transform:scaleY(0);transform-origin:top}50%{transform:scaleY(1);transform-origin:top}51%{transform-origin:bottom}100%{transform:scaleY(0);transform-origin:bottom}}

/* map */
.belt-dot{fill:var(--cherry)}
.pulse{fill:none;stroke:var(--cherry);stroke-width:1.5;transform-box:fill-box;transform-origin:center;animation:pulse 2.6s ease-out infinite}
@keyframes pulse{from{transform:scale(1);opacity:.9}to{transform:scale(4);opacity:0}}

/* cherry */
.cherry-layer{transform-box:fill-box;transform-origin:center;transform:scale(.6);opacity:0;transition:transform 1.2s cubic-bezier(.2,.8,.2,1),opacity 1s}
.in .cherry-layer{transform:scale(1);opacity:1}
.in .l2{transition-delay:.2s}.in .l3{transition-delay:.4s}.in .l4{transition-delay:.6s}.in .l5{transition-delay:.8s}.in .l6{transition-delay:1s}
.label-line{stroke:rgba(244,235,223,.4);stroke-width:1;opacity:0;transition:opacity .8s 1.4s}
.in .label-line,.in .label-text{opacity:1}
.label-text{font-size:14px;opacity:0;transition:opacity .8s 1.5s}
.label-text tspan.t{fill:var(--ink);font-weight:600}

/* processing cards */
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:2em}
@media (max-width:880px){.cards{grid-template-columns:1fr}}
.card{border:1px solid var(--line);border-top:3px solid var(--c);border-radius:12px;padding:22px;background:rgba(255,255,255,.02)}
.card p{font-size:16px}
.card .taste{color:var(--c);font-size:14px;margin:0;font-weight:600}

/* moisture meter */
.meter{margin:1.8em 0 2.4em;max-width:560px}
.meter-top{display:flex;justify-content:space-between;align-items:baseline;font-size:14px;color:var(--muted)}
.meter-top .big{font-family:var(--serif);font-size:44px;color:var(--ink)}
.track{position:relative;height:14px;border-radius:99px;background:rgba(255,255,255,.08);margin-top:8px}
.fill{position:absolute;inset:0 auto 0 0;width:85.7%;border-radius:99px;background:linear-gradient(90deg,#d9a441,#5f86a3);transition:width 3s cubic-bezier(.4,0,.2,1) .3s}
.in .fill{width:15.7%}
.mark{position:absolute;top:22px;transform:translateX(-50%);font-size:12px;color:var(--muted);white-space:nowrap}
.mark::before{content:"";position:absolute;left:50%;top:-10px;width:1px;height:8px;background:var(--muted)}

/* shipping */
.bag{transform-box:fill-box;transform-origin:center;opacity:0;transform:translateY(-40px);transition:opacity .5s,transform .6s cubic-bezier(.3,1.4,.5,1);transition-delay:calc(var(--i) * 45ms)}
.in .bag{opacity:1;transform:none}
.ship{transform:translateX(0);transition:transform 7s cubic-bezier(.45,0,.55,1) .5s}
.in .ship{transform:translateX(470px)}
.wave{fill:none;stroke:rgba(110,160,200,.5);stroke-width:2;stroke-dasharray:8 10;animation:wave 3s linear infinite}
@keyframes wave{to{stroke-dashoffset:-36}}

/* roast curve */
.zone-label{font-size:12px;letter-spacing:.12em;text-transform:uppercase}
.curve{fill:none;stroke:url(#heat);stroke-width:4;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 4s cubic-bezier(.4,0,.3,1) .3s}
.in .curve{stroke-dashoffset:0}
.mk{opacity:0;transition:opacity .6s}
.in .mk{opacity:1}
.in .mk1{transition-delay:.9s}.in .mk2{transition-delay:2s}.in .mk3{transition-delay:3.4s}.in .mk4{transition-delay:4.2s}
.mk circle{fill:var(--bg);stroke:var(--ink);stroke-width:2}
.mk text{fill:var(--ink);font-size:13px}
.stages{list-style:none;padding:0;margin:0 0 1em}
.stages li{padding:10px 0 10px 18px;border-left:2px solid var(--line);color:var(--muted);font-size:16px;max-width:36em}
.stages li b{color:var(--ink)}

/* grind */
.grind{list-style:none;padding:0;margin:1.2em 0 0;max-width:520px}
.grind li{display:grid;grid-template-columns:90px 1fr;gap:14px;align-items:center;padding:12px 0;border-top:1px solid var(--line);font-size:15px;color:var(--muted)}
.grind li b{color:var(--ink);display:block}
.grains{display:flex;gap:4px;align-items:center;flex-wrap:wrap}
.grains i{display:block;border-radius:40%;background:#8a5a34}

/* espresso */
.recipe{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin:1.4em 0 1.6em;max-width:620px}
@media (max-width:560px){.recipe{grid-template-columns:repeat(3,1fr)}}
.recipe div{border:1px solid var(--line);border-radius:12px;padding:12px 10px;text-align:center}
.recipe span{display:block;font-family:var(--serif);font-size:26px;color:var(--ink);line-height:1.1}
.recipe small{font-size:12px;color:var(--muted);letter-spacing:.06em;text-transform:uppercase}
.liquid{transform:translateY(0);transition:transform 4s linear .4s}
.in .liquid{transform:translateY(-96px)}
.stream{stroke:#5a2e17;stroke-width:4;stroke-linecap:round;opacity:0}
.in .stream{animation:pour 4.4s linear forwards}
@keyframes pour{0%{opacity:0}8%{opacity:1}90%{opacity:1}100%{opacity:0}}
.timer{text-align:center;font-family:var(--serif);font-size:44px;color:var(--ink);font-variant-numeric:tabular-nums;margin-top:6px}

/* finale */
.numbers{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:18px;margin-top:2em}
.numbers div{border-top:1px solid var(--line);padding-top:12px}
.numbers .n{display:block;font-family:var(--serif);font-size:40px;color:var(--ink);line-height:1.1}
.numbers .l{font-size:14px;color:var(--muted)}
.quiz{margin-top:2em;display:grid;gap:18px;max-width:760px}
.q{border:1px solid var(--line);border-radius:14px;padding:20px 22px;background:rgba(255,255,255,.02)}
.q p.qq{color:var(--ink);font-weight:600;margin-bottom:.7em}
.q button{font:inherit;font-size:15px;color:var(--ink);background:transparent;border:1px solid var(--line);border-radius:99px;padding:8px 16px;margin:0 8px 8px 0;cursor:pointer;transition:background .2s,border-color .2s}
.q button:hover{border-color:var(--accent)}
.q button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.q.done button{cursor:default}
.q button.right{background:rgba(138,166,80,.25);border-color:var(--leaf)}
.q button.wrong{background:rgba(200,50,60,.22);border-color:var(--cherry)}
.q .why{font-size:15px;margin:.4em 0 0}
.score{font-family:var(--serif);font-size:28px;color:var(--accent);min-height:1.2em;margin-top:.6em}
.ours{margin-top:3em;border:1px dashed rgba(227,170,94,.5);border-radius:14px;padding:24px;max-width:760px}
.ours li{color:var(--muted);margin:.4em 0}
.ours .gap{color:var(--accent)}
footer{padding:8vh 6vw 14vh;text-align:center;font-size:13px;color:var(--muted)}
footer p{margin:0 auto .6em}

@media (prefers-reduced-motion: reduce){
  *,*::before,*::after{animation:none!important;transition:none!important}
  html{scroll-behavior:auto}
  .letterbox{display:none}
}
</style>
</head>
<body>
<div class="progress" aria-hidden="true"></div>
<div class="hud" aria-hidden="true">
  <div class="hud-stage"><b>Stage</b><span id="h-stage"></span></div>
  <div><b>When</b><span id="h-when"></span></div>
  <div><b>Distance</b><span id="h-dist"></span></div>
  <div><b>Heat</b><span id="h-heat"></span></div>
</div>

<!-- HERO -->
<header class="hero scene" data-bg="#140d0a">
  <div class="letterbox top"></div><div class="letterbox bottom"></div>
  <div class="hero-inner">
    <svg class="steam-cup" viewBox="0 -40 200 200" aria-hidden="true">
      <path class="steam s1" d="M80 70 C70 55 90 45 80 30 C70 15 90 5 82 -10 C76 -20 86 -30 82 -38"/>
      <path class="steam s2" d="M100 70 C90 52 112 42 100 24 C90 8 110 -2 102 -18 C96 -28 106 -34 102 -40"/>
      <path class="steam s3" d="M120 70 C110 55 130 45 120 30 C110 15 130 5 122 -10 C116 -20 126 -30 122 -38"/>
      <path d="M45 80 H155 L148 140 Q145 158 127 158 H73 Q55 158 52 140 Z" fill="#efe5d8"/>
      <path d="M154 92 Q182 92 180 113 Q178 134 149 132" fill="none" stroke="#efe5d8" stroke-width="9"/>
      <ellipse cx="100" cy="80" rx="55" ry="8" fill="#3a1d10"/>
      <ellipse cx="100" cy="80" rx="44" ry="5" fill="#a8693a" opacity=".75"/>
    </svg>
    <p class="kicker reveal">A field guide for new team members</p>
    <h1 class="reveal d1">Seed to Cup</h1>
    <p class="sub reveal d2">Every cup you hand over took more than a year to make. It crossed an ocean and spent about ten minutes at over 200°C. This is that journey, with the numbers worth knowing.</p>
    <ul class="hero-stats reveal d3">
      <li><span>12–18 months</span>flower to cup</li>
      <li><span>~10,000 km</span>farm to roaster</li>
      <li><span>~200°C</span>in the roaster</li>
      <li><span>25–30 s</span>to pull a shot</li>
    </ul>
  </div>
  <a class="cue" href="#tree">Scroll to begin<i></i></a>
</header>

<!-- 1 TREE -->
<section id="tree" class="scene" data-bg="#0e1a11" data-stage="1 · The tree" data-when="Years 0–4" data-dist="0 km" data-heat="18–21°C air">
  <span class="ghost" aria-hidden="true">01</span>
  <div class="wrap">
    <div class="copy">
      <p class="kicker reveal">Chapter 1 · The tree</p>
      <h2 class="reveal d1">It starts on a mountain near the equator.</h2>
      <p class="reveal d2">Coffee grows in the <strong>Bean Belt</strong>, the band around the world between the Tropic of Cancer and the Tropic of Capricorn, about <strong>23.5° north and south</strong> of the equator.</p>
      <p class="reveal d2">Most specialty coffee is <strong>Arabica</strong>. It likes mild weather, roughly <strong>18–21°C</strong> all year, and grows best at about <strong>1,000–2,000 m</strong> above sea level. Its hardier cousin, <strong>Robusta</strong>, grows lower and hotter and has about <strong>twice the caffeine</strong>.</p>
      <ul class="facts reveal d3">
        <li><span class="n">3–4 yrs</span><span class="l">from planting to the first real crop</span></li>
        <li><span class="n">~60%</span><span class="l">of the world's coffee is Arabica; most of the rest is Robusta</span></li>
        <li><span class="n">~1.3% / ~2.5%</span><span class="l">caffeine by weight: Arabica vs Robusta</span></li>
      </ul>
      <p class="tip reveal d3"><b>Say it at the bar</b>Altitude matters because cooler nights slow ripening. The bean has longer to build sugars and acids, which is why high-grown coffees often taste brighter.</p>
    </div>
    <div class="art reveal d2">
      <svg viewBox="0 0 720 260" role="img" aria-label="Map strip showing the Bean Belt between 23.5 degrees north and south, with growing regions in Central and South America, East Africa and Southeast Asia">
        <rect x="0" y="0" width="720" height="240" fill="rgba(255,255,255,.02)" rx="8"/>
        <g stroke="rgba(255,255,255,.06)">
          <line x1="60" y1="0" x2="60" y2="240"/><line x1="120" y1="0" x2="120" y2="240"/><line x1="180" y1="0" x2="180" y2="240"/><line x1="240" y1="0" x2="240" y2="240"/><line x1="300" y1="0" x2="300" y2="240"/><line x1="360" y1="0" x2="360" y2="240"/><line x1="420" y1="0" x2="420" y2="240"/><line x1="480" y1="0" x2="480" y2="240"/><line x1="540" y1="0" x2="540" y2="240"/><line x1="600" y1="0" x2="600" y2="240"/><line x1="660" y1="0" x2="660" y2="240"/>
        </g>
        <rect x="0" y="49.5" width="720" height="141" fill="rgba(138,166,80,.16)"/>
        <line x1="0" y1="49.5" x2="720" y2="49.5" stroke="rgba(138,166,80,.8)" stroke-dasharray="6 6"/>
        <line x1="0" y1="190.5" x2="720" y2="190.5" stroke="rgba(138,166,80,.8)" stroke-dasharray="6 6"/>
        <line x1="0" y1="120" x2="720" y2="120" stroke="rgba(255,255,255,.18)"/>
        <text x="8" y="43" font-size="12">Tropic of Cancer · 23.5° N</text>
        <text x="8" y="114" font-size="12">Equator</text>
        <text x="8" y="207" font-size="12">Tropic of Capricorn · 23.5° S</text>
        <g>
          <circle class="pulse" cx="178" cy="75" r="5"/><circle class="belt-dot" cx="178" cy="75" r="5"/><text x="128" y="70" font-size="13">Guatemala</text>
          <circle class="pulse" cx="210" cy="105" r="5" style="animation-delay:.4s"/><circle class="belt-dot" cx="210" cy="105" r="5"/><text x="220" y="100" font-size="13">Colombia</text>
          <circle class="pulse" cx="270" cy="177" r="8" style="animation-delay:.8s"/><circle class="belt-dot" cx="270" cy="177" r="8"/><text x="284" y="174" font-size="13">Brazil (over a third of all coffee)</text>
          <circle class="pulse" cx="436" cy="99" r="5" style="animation-delay:1.2s"/><circle class="belt-dot" cx="436" cy="99" r="5"/><text x="446" y="94" font-size="13">Ethiopia</text>
          <circle class="pulse" cx="434" cy="122" r="5" style="animation-delay:1.6s"/><circle class="belt-dot" cx="434" cy="122" r="5"/><text x="444" y="138" font-size="13">Kenya</text>
          <circle class="pulse" cx="576" cy="82" r="6" style="animation-delay:2s"/><circle class="belt-dot" cx="576" cy="82" r="6"/><text x="588" y="78" font-size="13">Vietnam</text>
          <circle class="pulse" cx="560" cy="120" r="5" style="animation-delay:2.4s"/><circle class="belt-dot" cx="560" cy="120" r="5"/><text x="570" y="136" font-size="13">Sumatra</text>
        </g>
      </svg>
      <p class="caption">Selected growing regions, plotted by latitude and longitude</p>
    </div>
  </div>
</section>

<!-- 2 CHERRY -->
<section class="scene" data-bg="#1e0d10" data-stage="2 · The cherry" data-when="Months 0–9" data-dist="0 km" data-heat="~20°C">
  <span class="ghost" aria-hidden="true">02</span>
  <div class="wrap flip">
    <div class="copy">
      <p class="kicker reveal">Chapter 2 · The cherry</p>
      <h2 class="reveal d1">A white flower becomes a red fruit.</h2>
      <p class="reveal d2">After the rains, the tree covers itself in white flowers that smell like jasmine and last only <strong>2–3 days</strong>. Each pollinated flower grows into a fruit called a <strong>coffee cherry</strong>. For Arabica it takes about <strong>7–9 months</strong> to ripen from hard and green to deep red. Some varieties ripen yellow or orange.</p>
      <p class="reveal d2">The "bean" is the seed. Most cherries hold <strong>two seeds</strong>, flat sides facing each other. In about <strong>5–10%</strong> of cherries only one seed grows, small and round. That's a <strong>peaberry</strong>.</p>
      <p class="tip reveal d3"><b>Say it at the bar</b>Coffee is a fruit. That's why a good coffee can taste of berries, stone fruit or citrus with nothing added.</p>
    </div>
    <div class="art reveal d1">
      <svg viewBox="0 0 420 320" role="img" aria-label="Cross-section of a coffee cherry showing skin, pulp, mucilage, parchment, silver skin and two seeds">
        <ellipse class="cherry-layer l1" cx="150" cy="160" rx="120" ry="130" fill="#b8222e"/>
        <ellipse class="cherry-layer l2" cx="150" cy="160" rx="104" ry="114" fill="#efb39a"/>
        <ellipse class="cherry-layer l3" cx="150" cy="160" rx="92" ry="102" fill="#f6dcae"/>
        <g class="cherry-layer l4">
          <ellipse cx="116" cy="160" rx="34" ry="78" fill="#efe3c8"/>
          <ellipse cx="184" cy="160" rx="34" ry="78" fill="#efe3c8"/>
        </g>
        <g class="cherry-layer l5">
          <ellipse cx="116" cy="160" rx="29" ry="72" fill="#cfc8b4"/>
          <ellipse cx="184" cy="160" rx="29" ry="72" fill="#cfc8b4"/>
        </g>
        <g class="cherry-layer l6">
          <ellipse cx="116" cy="160" rx="26" ry="68" fill="#9fae7a"/>
          <ellipse cx="184" cy="160" rx="26" ry="68" fill="#9fae7a"/>
          <path d="M118 102 C110 130 124 160 116 188 C112 202 118 212 116 220" stroke="#6f7d4f" stroke-width="2.5" fill="none"/>
          <path d="M182 102 C190 130 176 160 184 188 C188 202 182 212 184 220" stroke="#6f7d4f" stroke-width="2.5" fill="none"/>
        </g>
        <line class="label-line" x1="229" y1="74" x2="300" y2="40"/>
        <line class="label-line" x1="235" y1="106" x2="300" y2="88"/>
        <line class="label-line" x1="228" y1="140" x2="300" y2="136"/>
        <line class="label-line" x1="214" y1="180" x2="300" y2="184"/>
        <line class="label-line" x1="206" y1="200" x2="300" y2="232"/>
        <line class="label-line" x1="184" y1="222" x2="300" y2="280"/>
        <text class="label-text" x="306" y="44"><tspan class="t">Skin</tspan></text>
        <text class="label-text" x="306" y="92"><tspan class="t">Pulp</tspan> (the fruit)</text>
        <text class="label-text" x="306" y="140"><tspan class="t">Mucilage</tspan> (sticky, sweet)</text>
        <text class="label-text" x="306" y="188"><tspan class="t">Parchment</tspan></text>
        <text class="label-text" x="306" y="236"><tspan class="t">Silver skin</tspan></text>
        <text class="label-text" x="306" y="284"><tspan class="t">Seed</tspan> = the bean</text>
      </svg>
      <p class="caption">Inside a coffee cherry, about 1.5 cm across</p>
    </div>
  </div>
</section>

<!-- 3 HARVEST -->
<section class="scene" data-bg="#1b130b" data-stage="3 · The harvest" data-when="Month 8–9" data-dist="0 km" data-heat="~20°C">
  <span class="ghost" aria-hidden="true">03</span>
  <div class="wrap single">
    <div class="copy">
      <p class="kicker reveal">Chapter 3 · The harvest</p>
      <h2 class="reveal d1">Picked by hand, one ripe cherry at a time.</h2>
      <p class="reveal d2">Cherries on the same branch ripen at different speeds. The best farms send pickers through the same trees <strong>several times</strong> during a harvest that lasts months, taking only the ripe fruit. A skilled picker gathers about <strong>45–90 kg</strong> of cherries a day. On the flat, open farms of Brazil, machines that shake the branches do much of the work.</p>
      <ul class="facts reveal d3">
        <li><span class="n">~<span class="count" data-to="2000">2,000</span></span><span class="l">cherries to make 450 g (1 lb) of roasted coffee</span></li>
        <li><span class="n">5–6 kg</span><span class="l">of fresh cherry to make 1 kg of green coffee</span></li>
        <li><span class="n">25–50</span><span class="l">double espressos: roughly one tree's yearly crop</span></li>
        <li><span class="n">~12.5 m</span><span class="l">coffee farms worldwide, most of them small family plots</span></li>
      </ul>
      <p class="tip reveal d3"><b>Why it matters</b>One unripe or overripe cherry can add a sour or fermented taste. Quality control starts here, in the picker's hand.</p>
    </div>
  </div>
</section>

<!-- 4 PROCESSING -->
<section class="scene" data-bg="#0f1619" data-stage="4 · Processing" data-when="Same day" data-dist="A few km to the mill" data-heat="~20°C">
  <span class="ghost" aria-hidden="true">04</span>
  <div class="wrap single">
    <div class="copy">
      <p class="kicker reveal">Chapter 4 · Processing</p>
      <h2 class="reveal d1">Within hours, the fruit has to come off.</h2>
      <p class="reveal d2">A fresh cherry is about <strong>60% water</strong> and starts to ferment soon after it's picked, so processing starts the same day. How the fruit is removed shapes the flavour as much as anything else on the journey. Look for the process on every bag.</p>
      <div class="cards">
        <article class="card reveal d1" style="--c:#7fb2cc">
          <h3>Washed</h3>
          <p>A machine strips off the skin and pulp. The beans then sit in tanks for about <strong>12–48 hours</strong> while fermentation loosens the sticky mucilage, which is washed away.</p>
          <p class="taste">Tastes clean, bright and crisp</p>
        </article>
        <article class="card reveal d2" style="--c:#d9604f">
          <h3>Natural</h3>
          <p>The whole cherry dries in the sun, fruit and all, for about <strong>2–4 weeks</strong> or longer. Workers turn it several times a day so it dries evenly and doesn't rot.</p>
          <p class="taste">Tastes fruity, heavy and sometimes winey</p>
        </article>
        <article class="card reveal d3" style="--c:#e3aa5e">
          <h3>Honey</h3>
          <p>The skin comes off, but some of the sticky mucilage stays on while the bean dries. There are no bees involved: the mucilage is just sticky like honey.</p>
          <p class="taste">Tastes sweet and rounded, between the two</p>
        </article>
      </div>
      <p class="tip reveal d3"><b>Say it at the bar</b>When a customer asks why two coffees from the same country taste so different, the process is often the answer.</p>
    </div>
  </div>
</section>

<!-- 5 DRYING + MILLING -->
<section class="scene" data-bg="#211709" data-stage="5 · Dry and sort" data-when="+1–3 months" data-dist="10s–100s of km to port" data-heat="Sun, ~30°C">
  <span class="ghost" aria-hidden="true">05</span>
  <div class="wrap single">
    <div class="copy">
      <p class="kicker reveal">Chapter 5 · Drying and sorting</p>
      <h2 class="reveal d1">Dried, rested, hulled and graded.</h2>
      <p class="reveal d2">Beans dry on patios or raised beds until their moisture falls from about <strong>60%</strong> to <strong>10–12%</strong>. Too wet and they go mouldy. Too dry and they taste papery and flat. Washed coffee, still in its parchment, takes about <strong>1–2 weeks</strong> in the sun.</p>
      <div class="meter reveal d2" role="img" aria-label="Moisture falls from about 60 percent in fresh cherry to 10 to 12 percent when dry">
        <div class="meter-top"><span>Moisture in the bean</span><span class="big"><span class="count" data-from="60" data-to="11" data-dur="3200" data-suf="%">11%</span></span></div>
        <div class="track"><div class="fill"></div><span class="mark" style="left:85.7%">60% fresh</span><span class="mark" style="left:15.7%">10–12% target</span></div>
      </div>
      <p class="reveal d2">The dry beans usually rest in their parchment for about <strong>1–2 months</strong>. Then a dry mill hulls off the parchment and sorts the beans by size, weight and colour. Size is measured on screens in 64ths of an inch, so a <strong>screen 18</strong> bean is about <strong>7 mm</strong> across.</p>
      <p class="reveal d3">Last comes tasting, called <strong>cupping</strong>. Coffee that scores <strong>80 or more out of 100</strong> on the Specialty Coffee Association scale, with no major defects in a <strong>350 g</strong> sample, can be sold as specialty coffee.</p>
      <p class="tip reveal d3"><b>If you ever see one</b>A green bean is pale grey-green, smells of grass or hay, and is hard enough to chip a tooth. All the flavour you know comes later, in the roaster.</p>
    </div>
  </div>
</section>

<!-- 6 SHIPPING -->
<section class="scene" data-bg="#0a1422" data-stage="6 · The crossing" data-when="+2–4 weeks at sea" data-dist="~10,000 km" data-heat="Kept cool and dry">
  <span class="ghost" aria-hidden="true">06</span>
  <div class="wrap">
    <div class="copy">
      <p class="kicker reveal">Chapter 6 · The crossing</p>
      <h2 class="reveal d1">Then it crosses an ocean.</h2>
      <p class="reveal d2">Green coffee is packed in jute sacks of <strong>60 kg</strong>, often with a plastic liner to keep out moisture. Colombia uses 70 kg sacks and much of Central America uses 69 kg. A 20-foot shipping container holds about <strong>320 bags</strong>, close to <strong>19 tonnes</strong>.</p>
      <p class="reveal d2">From Santos in Brazil to Hamburg is roughly <strong>10,000 km</strong>, about <strong>2–4 weeks</strong> at sea. Add trucks, warehouses and customs, and a bean usually reaches the roaster <strong>3–6 months</strong> after it was picked. Stored cool and dry, green coffee keeps well for about a year.</p>
      <ul class="facts reveal d3">
        <li><span class="n">~<span class="count" data-to="170">170</span> m</span><span class="l">60 kg bags grown worldwide each year</span></li>
        <li><span class="n"><span class="count" data-to="19200">19,200</span> kg</span><span class="l">in one container: 320 bags × 60 kg</span></li>
      </ul>
      <p class="tip reveal d3"><b>Say it at the bar</b>Coffee is a crop with a season, like wine grapes. "New crop" is a real thing, and fresher green coffee usually tastes more vivid.</p>
    </div>
    <div class="art reveal d1">
      <svg viewBox="0 0 400 200" role="img" aria-label="A shipping container filling with 32 squares, each standing for 10 bags of coffee">
        <rect x="20" y="40" width="360" height="130" rx="4" fill="rgba(200,80,50,.18)" stroke="rgba(244,235,223,.35)"/>
        <g stroke="rgba(244,235,223,.08)"><line x1="20" y1="60" x2="380" y2="60"/><line x1="20" y1="150" x2="380" y2="150"/></g>
        <g fill="#b99566" stroke="#7d6040" stroke-width="1">
          <rect class="bag" style="--i:0" x="30" y="52" width="38" height="25" rx="5"/><rect class="bag" style="--i:1" x="73" y="52" width="38" height="25" rx="5"/><rect class="bag" style="--i:2" x="116" y="52" width="38" height="25" rx="5"/><rect class="bag" style="--i:3" x="159" y="52" width="38" height="25" rx="5"/><rect class="bag" style="--i:4" x="202" y="52" width="38" height="25" rx="5"/><rect class="bag" style="--i:5" x="245" y="52" width="38" height="25" rx="5"/><rect class="bag" style="--i:6" x="288" y="52" width="38" height="25" rx="5"/><rect class="bag" style="--i:7" x="331" y="52" width="38" height="25" rx="5"/>
          <rect class="bag" style="--i:8" x="30" y="81" width="38" height="25" rx="5"/><rect class="bag" style="--i:9" x="73" y="81" width="38" height="25" rx="5"/><rect class="bag" style="--i:10" x="116" y="81" width="38" height="25" rx="5"/><rect class="bag" style="--i:11" x="159" y="81" width="38" height="25" rx="5"/><rect class="bag" style="--i:12" x="202" y="81" width="38" height="25" rx="5"/><rect class="bag" style="--i:13" x="245" y="81" width="38" height="25" rx="5"/><rect class="bag" style="--i:14" x="288" y="81" width="38" height="25" rx="5"/><rect class="bag" style="--i:15" x="331" y="81" width="38" height="25" rx="5"/>
          <rect class="bag" style="--i:16" x="30" y="110" width="38" height="25" rx="5"/><rect class="bag" style="--i:17" x="73" y="110" width="38" height="25" rx="5"/><rect class="bag" style="--i:18" x="116" y="110" width="38" height="25" rx="5"/><rect class="bag" style="--i:19" x="159" y="110" width="38" height="25" rx="5"/><rect class="bag" style="--i:20" x="202" y="110" width="38" height="25" rx="5"/><rect class="bag" style="--i:21" x="245" y="110" width="38" height="25" rx="5"/><rect class="bag" style="--i:22" x="288" y="110" width="38" height="25" rx="5"/><rect class="bag" style="--i:23" x="331" y="110" width="38" height="25" rx="5"/>
          <rect class="bag" style="--i:24" x="30" y="139" width="38" height="25" rx="5"/><rect class="bag" style="--i:25" x="73" y="139" width="38" height="25" rx="5"/><rect class="bag" style="--i:26" x="116" y="139" width="38" height="25" rx="5"/><rect class="bag" style="--i:27" x="159" y="139" width="38" height="25" rx="5"/><rect class="bag" style="--i:28" x="202" y="139" width="38" height="25" rx="5"/><rect class="bag" style="--i:29" x="245" y="139" width="38" height="25" rx="5"/><rect class="bag" style="--i:30" x="288" y="139" width="38" height="25" rx="5"/><rect class="bag" style="--i:31" x="331" y="139" width="38" height="25" rx="5"/>
        </g>
        <text x="200" y="192" text-anchor="middle" font-size="12">Each square = 10 bags of 60 kg</text>
      </svg>
      <svg viewBox="0 0 560 120" style="margin-top:28px" role="img" aria-label="A ship sailing from Santos, Brazil, to Hamburg, Germany">
        <path class="wave" d="M0 80 Q20 70 40 80 T80 80 T120 80 T160 80 T200 80 T240 80 T280 80 T320 80 T360 80 T400 80 T440 80 T480 80 T520 80 T560 80"/>
        <g class="ship">
          <path d="M10 66 H70 L62 80 H18 Z" fill="#e8dccb"/>
          <rect x="22" y="54" width="12" height="12" fill="#c8323c"/><rect x="36" y="54" width="12" height="12" fill="#5f86a3"/><rect x="50" y="56" width="10" height="10" fill="#e3aa5e"/>
        </g>
        <text x="10" y="108" font-size="13">Santos, Brazil</text>
        <text x="550" y="108" font-size="13" text-anchor="end">Hamburg, Germany</text>
        <text x="280" y="30" font-size="13" text-anchor="middle" style="fill:var(--ink)">~10,000 km · 2–4 weeks</text>
      </svg>
    </div>
  </div>
</section>

<!-- 7 ROAST -->
<section class="scene" data-bg="#1f0b05" data-stage="7 · The roast" data-when="9–14 minutes" data-dist="At the roastery" data-heat="Up to ~225°C">
  <span class="ghost" aria-hidden="true">07</span>
  <div class="wrap">
    <div class="copy">
      <p class="kicker reveal">Chapter 7 · The roast</p>
      <h2 class="reveal d1">Ten minutes of fire.</h2>
      <p class="reveal d2">Roasting unlocks the flavour. Green beans drop into a drum heated to about <strong>200°C</strong>, and over <strong>9–14 minutes</strong> they go through three stages:</p>
      <ul class="stages reveal d2">
        <li><b>Drying.</b> For the first 4–5 minutes, water is driven off. The beans turn from green to yellow at about <strong>150°C</strong> and smell like baking bread.</li>
        <li><b>Browning.</b> Sugars and proteins react (the Maillard reaction) and sugars caramelise. This builds sweetness, body and hundreds of aroma compounds.</li>
        <li><b>Development.</b> At about <strong>196–205°C</strong> the beans pop out loud. This is <strong>first crack</strong>, as steam and CO₂ burst out. Light roasts finish soon after. Dark roasts carry on to <strong>second crack</strong> at about 225°C, when oils rise to the surface.</li>
      </ul>
      <p class="reveal d3">By the end the beans have lost <strong>12–20%</strong> of their weight, mostly water, and grown by roughly <strong>50–100%</strong> in size.</p>
      <p class="tip reveal d3"><b>Say it at the bar</b>"Strong" describes how much coffee is in the cup, not the roast. Caffeine barely changes in roasting. A dark roast tastes roastier, not more caffeinated.</p>
    </div>
    <div class="art reveal d1">
      <svg viewBox="0 0 700 340" role="img" aria-label="Roast curve: bean temperature drops to a turning point near 90 degrees at 1 minute, yellows at about 150 degrees around minute 5, reaches first crack at about 196 degrees around minute 9, and is dropped between 205 and 225 degrees around minutes 10 to 12">
        <defs>
          <linearGradient id="heat" x1="0" x2="1" y1="0" y2="0">
            <stop offset="0" stop-color="#8aa650"/><stop offset=".45" stop-color="#e3c25e"/><stop offset=".75" stop-color="#c46a2e"/><stop offset="1" stop-color="#5a2a14"/>
          </linearGradient>
        </defs>
        <rect x="60" y="36" width="250" height="264" fill="rgba(138,166,80,.07)"/>
        <rect x="310" y="36" width="200" height="264" fill="rgba(227,170,94,.07)"/>
        <rect x="510" y="36" width="150" height="264" fill="rgba(200,50,60,.09)"/>
        <text class="zone-label" x="185" y="292" text-anchor="middle">Drying</text>
        <text class="zone-label" x="410" y="292" text-anchor="middle">Browning</text>
        <text class="zone-label" x="585" y="292" text-anchor="middle">Development</text>
        <g stroke="rgba(255,255,255,.08)"><line x1="60" y1="245" x2="660" y2="245"/><line x1="60" y1="190" x2="660" y2="190"/><line x1="60" y1="135" x2="660" y2="135"/><line x1="60" y1="80" x2="660" y2="80"/></g>
        <line x1="60" y1="300" x2="660" y2="300" stroke="rgba(255,255,255,.3)"/>
        <g font-size="12" text-anchor="end"><text x="52" y="249">50°C</text><text x="52" y="194">100°C</text><text x="52" y="139">150°C</text><text x="52" y="84">200°C</text></g>
        <g font-size="12" text-anchor="middle"><text x="60" y="320">0</text><text x="160" y="320">2</text><text x="260" y="320">4</text><text x="360" y="320">6</text><text x="460" y="320">8</text><text x="560" y="320">10</text><text x="660" y="320">12 min</text></g>
        <path class="curve" pathLength="1" d="M60 80 C80 150 95 195 110 195 S170 170 210 157 S270 138 310 129.5 S380 108 410 102 S480 88 510 84 S570 74 610 69"/>
        <g class="mk mk1"><circle cx="110" cy="195" r="6"/><text x="120" y="222">Turning point ~90°C</text></g>
        <g class="mk mk2"><circle cx="310" cy="129.5" r="6"/><text x="318" y="158">Yellowing ~150°C</text></g>
        <g class="mk mk3"><circle cx="510" cy="84" r="6"/><text x="500" y="112" text-anchor="end">First crack ~196°C</text></g>
        <g class="mk mk4"><circle cx="610" cy="69" r="7" style="stroke:var(--accent)"/><text x="612" y="54" text-anchor="end">Drop: ~205–225°C</text></g>
      </svg>
      <p class="caption">A typical bean-temperature curve. Every roaster and machine reads a little differently.</p>
    </div>
  </div>
</section>

<!-- 8 REST + GRIND -->
<section class="scene" data-bg="#130d0b" data-stage="8 · Rest and grind" data-when="3–14 days after roast" data-dist="Roastery to café" data-heat="Room temperature">
  <span class="ghost" aria-hidden="true">08</span>
  <div class="wrap">
    <div class="copy">
      <p class="kicker reveal">Chapter 8 · Rest and grind</p>
      <h2 class="reveal d1">Let it rest. Grind it at the last second.</h2>
      <p class="reveal d2">Freshly roasted beans are full of CO₂, which keeps escaping for days. This is called <strong>degassing</strong>. Brew too soon and espresso gushes and tastes sharp. Most cafés rest beans about <strong>7–14 days</strong> for espresso and <strong>3–7 days</strong> for filter, then use them within about <strong>4–6 weeks</strong> of the roast date.</p>
      <p class="reveal d2">Grinding creates a huge amount of new surface, and aroma starts escaping straight away. Ground coffee tastes noticeably flatter within about <strong>15–30 minutes</strong>. That's why we grind to order and never ahead.</p>
      <p class="tip reveal d3"><b>Storage rule</b>Keep beans airtight, away from light, heat and moisture. Not in the fridge: beans take on damp and the smell of everything else in there.</p>
    </div>
    <div class="art reveal d1">
      <ul class="grind" aria-label="Grind sizes by brew method">
        <li><div class="grains"><i style="width:3px;height:3px"></i><i style="width:3px;height:3px"></i><i style="width:3px;height:3px"></i><i style="width:3px;height:3px"></i><i style="width:3px;height:3px"></i><i style="width:3px;height:3px"></i></div><span><b>Espresso: fine</b>Like fine salt or a little finer, roughly 0.2–0.3 mm</span></li>
        <li><div class="grains"><i style="width:6px;height:6px"></i><i style="width:6px;height:6px"></i><i style="width:6px;height:6px"></i><i style="width:6px;height:6px"></i><i style="width:6px;height:6px"></i></div><span><b>Pour-over: medium</b>Like sand, roughly 0.6–0.9 mm</span></li>
        <li><div class="grains"><i style="width:10px;height:10px"></i><i style="width:10px;height:10px"></i><i style="width:10px;height:10px"></i></div><span><b>French press: coarse</b>Like coarse sea salt, roughly 1 mm or more</span></li>
      </ul>
      <p class="caption" style="text-align:left">Finer grind = more surface = faster extraction. That's why espresso needs the finest grind and the shortest time.</p>
    </div>
  </div>
</section>

<!-- 9 THE CUP -->
<section class="scene" data-bg="#0d0806" data-stage="9 · The cup" data-when="25–30 seconds" data-dist="The last metre" data-heat="92–94°C water">
  <span class="ghost" aria-hidden="true">09</span>
  <div class="wrap flip">
    <div class="copy">
      <p class="kicker reveal">Chapter 9 · The cup</p>
      <h2 class="reveal d1">Then it all comes down to about 25 seconds.</h2>
      <p class="reveal d2">All those months of work end in your hands. A classic starting recipe for a double espresso:</p>
      <div class="recipe reveal d2">
        <div><span>18 g</span><small>Dose</small></div>
        <div><span>36 g</span><small>In the cup</small></div>
        <div><span>25–30 s</span><small>Time</small></div>
        <div><span>93°C</span><small>Water</small></div>
        <div><span>9 bar</span><small>Pressure</small></div>
      </div>
      <p class="reveal d2">Shot ran <strong>fast and sour</strong>? Grind finer. <strong>Slow and bitter</strong>? Grind coarser. Change one thing at a time.</p>
      <p class="reveal d3">Steam milk to <strong>55–65°C</strong>, where it tastes sweetest. Above about <strong>70°C</strong> the sweetness drops, it tastes cooked, and it can scald a customer. For filter, start at about <strong>60 g of coffee per litre</strong> of water, with water at <strong>92–96°C</strong> and a total brew time of <strong>3–4 minutes</strong>.</p>
      <p class="tip reveal d3"><b>House rule</b>Every number here is a starting point. Our head barista's recipe for our beans beats any rule of thumb.</p>
    </div>
    <div class="art reveal d1">
      <svg viewBox="0 0 300 260" role="img" aria-label="An espresso glass filling as a shot pours">
        <defs>
          <clipPath id="cupclip"><path d="M70 95 L230 95 L216 198 Q212 218 192 218 L108 218 Q88 218 84 198 Z"/></clipPath>
        </defs>
        <rect x="110" y="0" width="80" height="16" rx="4" fill="#3b3330"/>
        <rect x="138" y="16" width="24" height="12" fill="#2a2321"/>
        <line class="stream" x1="150" y1="28" x2="150" y2="214"/>
        <g clip-path="url(#cupclip)">
          <g class="liquid">
            <rect x="60" y="220" width="180" height="14" fill="#c58a4a"/>
            <rect x="60" y="232" width="180" height="140" fill="#3a1b0d"/>
          </g>
        </g>
        <path d="M60 90 L240 90 L225 200 Q220 225 195 225 L105 225 Q80 225 75 200 Z" fill="rgba(255,255,255,.05)" stroke="rgba(244,235,223,.6)" stroke-width="3"/>
        <ellipse cx="150" cy="240" rx="120" ry="12" fill="none" stroke="rgba(244,235,223,.3)" stroke-width="2"/>
      </svg>
      <div class="timer"><span class="count" data-to="27" data-dur="4400" data-ease="linear" data-suf=" s">27 s</span></div>
    </div>
  </div>
</section>

<!-- FINALE -->
<section class="scene" data-bg="#140d0a">
  <div class="wrap single">
    <div class="copy">
      <p class="kicker reveal">The whole journey</p>
      <h2 class="reveal d1">What's in every cup you serve</h2>
      <div class="numbers reveal d2">
        <div><span class="n">3–4 yrs</span><span class="l">for a new tree to bear a real crop</span></div>
        <div><span class="n">7–9 mo</span><span class="l">from flower to ripe cherry</span></div>
        <div><span class="n">~2,000</span><span class="l">cherries per 450 g of roasted coffee</span></div>
        <div><span class="n">60% → 11%</span><span class="l">moisture before the beans can ship</span></div>
        <div><span class="n">~10,000 km</span><span class="l">from Brazil to Northern Europe by sea</span></div>
        <div><span class="n">~196°C</span><span class="l">first crack in the roaster</span></div>
        <div><span class="n">7–14 days</span><span class="l">to rest beans for espresso</span></div>
        <div><span class="n">18 g → 36 g</span><span class="l">in 25–30 seconds</span></div>
        <div><span class="n">55–65°C</span><span class="l">for sweet, safe milk</span></div>
      </div>

      <h3 class="reveal" style="margin-top:2.4em">Test yourself</h3>
      <div class="quiz">
        <div class="q reveal">
          <p class="qq">1. How long does a coffee cherry take to ripen after the tree flowers?</p>
          <button>2–3 weeks</button><button data-right>7–9 months</button><button>3 years</button>
          <p class="why" hidden>About 7–9 months for Arabica. Three years is how long a new tree takes to bear fruit.</p>
        </div>
        <div class="q reveal">
          <p class="qq">2. What is a peaberry?</p>
          <button>A type of dark roast</button><button data-right>A cherry with one small, round seed</button><button>A berry-flavoured syrup</button>
          <p class="why" hidden>Most cherries hold two seeds. In about 5–10% only one grows.</p>
        </div>
        <div class="q reveal">
          <p class="qq">3. How much moisture should green coffee have when it's ready to ship?</p>
          <button>60%</button><button>30%</button><button data-right>10–12%</button>
          <p class="why" hidden>Fresh cherry is about 60% water. Beans are dried to 10–12% so they don't go mouldy.</p>
        </div>
        <div class="q reveal">
          <p class="qq">4. What happens at "first crack" in the roaster?</p>
          <button data-right>The beans pop as steam and gas burst out</button><button>The drum gets cleaned</button><button>The beans turn green</button>
          <p class="why" hidden>At about 196–205°C. Light roasts finish soon after.</p>
        </div>
        <div class="q reveal">
          <p class="qq">5. Your shot ran in 15 seconds and tastes sour. What do you change first?</p>
          <button data-right>Grind finer</button><button>Grind coarser</button><button>Steam the milk hotter</button>
          <p class="why" hidden>A finer grind slows the water down, so the shot extracts more and tastes sweeter.</p>
        </div>
        <div class="q reveal">
          <p class="qq">6. What temperature should steamed milk reach?</p>
          <button>40–45°C</button><button data-right>55–65°C</button><button>80°C or more</button>
          <p class="why" hidden>Milk tastes sweetest at 55–65°C. Above about 70°C it tastes cooked and can scald.</p>
        </div>
        <p class="score" aria-live="polite"></p>
      </div>

      <div class="ours reveal">
        <p class="kicker">Our café</p>
        <ul>
          <li>Our espresso beans come from: <span class="gap">[add the farm or region]</span></li>
          <li>Process and roast: <span class="gap">[for example, washed, medium roast]</span></li>
          <li>Roasted by: <span class="gap">[add your roaster]</span>. Check the roast date on every bag.</li>
          <li>Our house recipe: <span class="gap">[dose] g in, [yield] g out, [time] s</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<footer>
  <p>Figures are typical ranges from widely published industry sources, such as the Specialty Coffee Association and the International Coffee Organization. Exact numbers vary by farm, harvest, roaster and machine.</p>
  <p>Seed to Cup · a training explainer for new team members</p>
</footer>

<script>
(function(){
  var root=document.documentElement; root.classList.add('js');
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // progress bar
  var bar=document.querySelector('.progress');
  function onScroll(){var h=root.scrollHeight-window.innerHeight;bar.style.transform='scaleX('+(h>0?window.scrollY/h:0)+')';}
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();

  // scene colour + HUD
  var hud=document.querySelector('.hud');
  var f={stage:document.getElementById('h-stage'),when:document.getElementById('h-when'),dist:document.getElementById('h-dist'),heat:document.getElementById('h-heat')};
  var sceneIO=new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if(!e.isIntersecting)return;
      var d=e.target.dataset;
      if(d.bg)document.body.style.backgroundColor=d.bg;
      if(d.stage){f.stage.textContent=d.stage;f.when.textContent=d.when;f.dist.textContent=d.dist;f.heat.textContent=d.heat;hud.classList.add('on');}
      else hud.classList.remove('on');
    });
  },{rootMargin:'-45% 0px -45% 0px'});
  document.querySelectorAll('.scene').forEach(function(s){sceneIO.observe(s);});

  // number counters
  function count(el){
    var from=parseFloat(el.dataset.from||0),to=parseFloat(el.dataset.to),dur=parseFloat(el.dataset.dur||1600);
    var suf=el.dataset.suf||'',linear=el.dataset.ease==='linear';
    function fmt(v){return Math.round(v).toLocaleString('en-US')+suf;}
    if(reduce){el.textContent=fmt(to);return;}
    el.textContent=fmt(from);
    var t0=null;
    function step(t){
      if(!t0)t0=t;
      var p=Math.min((t-t0)/dur,1),e=linear?p:1-Math.pow(1-p,3);
      el.textContent=fmt(from+(to-from)*e);
      if(p<1)requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  // reveal on scroll
  var revealIO=new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if(!e.isIntersecting)return;
      e.target.classList.add('in');
      e.target.querySelectorAll('.count').forEach(count);
      revealIO.unobserve(e.target);
    });
  },{threshold:.25});
  document.querySelectorAll('.reveal').forEach(function(el){revealIO.observe(el);});

  // quiz
  var qs=document.querySelectorAll('.q'),answered=0,score=0,out=document.querySelector('.score');
  qs.forEach(function(q){
    q.querySelectorAll('button').forEach(function(b){
      b.addEventListener('click',function(){
        if(q.classList.contains('done'))return;
        q.classList.add('done');
        var right=b.hasAttribute('data-right');
        if(!right)b.classList.add('wrong');
        q.querySelector('[data-right]').classList.add('right');
        q.querySelector('.why').hidden=false;
        answered++;if(right)score++;
        if(answered===qs.length){
          out.textContent=score+' out of '+qs.length+(score===qs.length?'. Ready for the bar.':'. Scroll up and try again tomorrow.');
        }
      });
    });
  });
})();
</script>
</body>
</html>
```

## Make it yours

- **The "Our café" box** near the end has gaps in square brackets. Fill them in with your own origin, roaster and house recipe. That turns a general explainer into your training page.
- **Colours** are set at the top of the `<style>` block (`--accent`, `--cherry`, `--leaf`). Change them to match your brand.
- **Your recipe:** if your house espresso isn't 18 g in, 36 g out, change the numbers in Chapter 9 and the quiz so staff don't learn two recipes.

## How to share it

- **As a file:** send `seed-to-cup.html` by email, Slack or WhatsApp. It opens in any browser, phones included.
- **As a link:** drag the file onto [Netlify Drop](https://app.netlify.com/drop) for a free public link in seconds, or put it on GitHub Pages. You could print the link as a QR code for the staff room.

## About the numbers

They're typical ranges, not fixed rules. They vary by farm, variety, harvest, roaster and machine. A few points to keep in mind:

- **Roast temperatures** come from a probe in the bean pile, and every roaster reads a bit differently. Your roaster may quote slightly different figures for first crack and drop.
- **Rest times and the espresso recipe** depend on your beans and your grinder. Ask your roaster for their recommended rest, and let your head barista's dial-in be the final word.
- **Big-picture figures** (world production, number of farms, the Arabica share) are rounded estimates that change a little each year.

If you tell me your origin, roaster and house recipe, I can fill in the café section for you. I can also add a chapter on your menu, such as how a flat white differs from a latte.
