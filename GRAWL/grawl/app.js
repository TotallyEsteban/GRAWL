/* GRAWL shared shell: nav, footer, Netlify forms, share, storage */
{
const PAGES=[["index.html","Home"],["leagues.html","Leagues"],["rules.html","Rules"],["academy.html","Academy"],["rankings.html","Rankings"],["tools.html","Tools"],["events.html","Events"],["community.html","Community"],["join.html","Join"]];
const here=(location.pathname.split("/").pop()||"index.html");
const logo=`<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><rect x="1" y="1" width="32" height="32" rx="3" fill="#e2231a"/><path d="M8 24 L15 11 M26 24 L19 11" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="17" cy="10" r="4.5" fill="#fff"/></svg>`;
const top=document.createElement("header");top.className="top";
top.innerHTML=`<div class="wrap"><a class="logo" href="index.html">${logo}GRAWL</a><button class="burger" aria-expanded="false" aria-controls="nav">Menu</button><nav class="nav" id="nav">${PAGES.map(([h,t])=>`<a href="${h}"${h===here?' aria-current="page"':''}>${t}</a>`).join("")}</nav></div>`;
document.body.prepend(top);
const b=top.querySelector(".burger"),n=top.querySelector(".nav");
b.addEventListener("click",()=>{const o=n.classList.toggle("open");b.setAttribute("aria-expanded",o)});
const foot=document.createElement("footer");foot.className="foot band";
foot.innerHTML=`<div class="wrap grid"><div><a class="logo" href="index.html">${logo}GRAWL</a><p style="margin-top:10px">Grip &amp; Rig Arm Wrestling League. Founded by stagehands and friends in Orlando, Central Florida. Open to everyone who wants to pull.</p></div>
<div><h3>League</h3><a href="leagues.html">Tiers &amp; divisions</a><br><a href="rules.html">Rulebook</a><br><a href="rankings.html">Rankings</a><br><a href="waiver.html">Sign the waiver</a><br><a href="captain.html">Captain console</a><br><a href="leagues.html#chapter">Start a chapter</a></div>
<div><h3>Train</h3><a href="academy.html">Academy</a><br><a href="academy.html#programs">Programs</a><br><a href="refs.html">Referee Academy</a><br><a href="tools.html">Tools</a><br><a href="join.html">Free downloads</a></div>
<div><h3>Crew</h3><a href="events.html">Meetups</a><br><a href="community.html">Community</a><br><a href="community.html#sponsor">Sponsor GRAWL</a><br><a href="community.html#contact">Contact</a></div></div>
<div class="wrap small" style="margin-top:28px;border-top:1px solid #2a2c2f;padding-top:16px">© ${new Date().getFullYear()} GRAWL · Arm wrestling carries real injury risk. Train smart, warm up, and pull under a referee.</div>`;
document.body.append(foot);
const t=document.createElement("div");t.className="toast";t.setAttribute("role","status");document.body.append(t);
window.toast=m=>{t.textContent=m;t.classList.add("on");clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove("on"),2600)};
window.store={get(k,d){try{const v=localStorage.getItem("grawl_"+k);return v?JSON.parse(v):d}catch(e){return d}},set(k,v){try{localStorage.setItem("grawl_"+k,JSON.stringify(v))}catch(e){}}};
window.esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
window.copyText=async(txt)=>{try{await navigator.clipboard.writeText(txt);toast("Copied — paste it in the group chat")}catch(e){toast("Copy blocked — long-press to copy")}};
window.shareIt=async(title,text,url)=>{url=url||location.href;if(navigator.share){try{await navigator.share({title,text,url});return}catch(e){if(e.name==="AbortError")return}}copyText(`${text} ${url}`)};
document.addEventListener("click",e=>{const s=e.target.closest("[data-share]");if(s){e.preventDefault();shareIt(document.title,s.dataset.share||"Check out GRAWL —")}});
/* Netlify forms via AJAX, with graceful fallback */
document.querySelectorAll("form[data-netlify]").forEach(f=>{f.addEventListener("submit",async e=>{e.preventDefault();
 const btn=f.querySelector("[type=submit]");if(btn){btn.disabled=true;btn.textContent="Sending…"}
 const fd=new FormData(f),multi=f.enctype==="multipart/form-data";let ok=false;
 try{const r=await fetch("/",multi?{method:"POST",body:fd}:{method:"POST",headers:{"Content-Type":"application/x-www-form-urlencoded"},body:new URLSearchParams(fd).toString()});ok=r.ok}catch(err){}
 if(f.dataset.member){store.set("member",{name:f.querySelector("[name=name]")?.value||"",at:Date.now()})}
 const next=f.getAttribute("action");
 if(next&&next!=="/"){location.href=next;return}
 f.innerHTML=`<div class="card"><h3>${ok?"Got it.":"Saved."}</h3><p>${ok?"Your submission is in. Someone from the crew will follow up.":"We couldn't reach the server from this preview — on the live site this goes straight to the league inbox."}</p></div>`;
 toast("Submitted")})});
/* label stacked table cells */
document.querySelectorAll(".stack").forEach(tb=>{const h=[...tb.rows[0].cells].map(c=>c.textContent);[...tb.rows].slice(1).forEach(r=>[...r.cells].forEach((c,i)=>c.dataset.l=h[i]||""))});
}
