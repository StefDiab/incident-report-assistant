/* Author: Mostafa Aldiab */
/* ================= i18n ================= */
const T = {
  sv:{appName:"Incident Report Assistant",appSub:"Human-AI-prototyp · MAI602",step1:"1 · Anteckningar",step2:"2 · Granska AI-förslaget",step3:"3 · Färdig rapport",
    notesTitle:"Skriv eller tala in",notesHelp:"Korta stödord räcker. AI:n skriver ett rapportförslag – du granskar och godkänner varje fält.",
    notesPh:"T.ex. larm lastkajen 23.40, inga personer, krossad ruta port 4, ringde larmcentralen…",
    readyTitle:"Klart – allt som behövs finns med!",readyText:"Lägg gärna till frivilliga uppgifter, tryck sedan på Skapa rapportförslag.",
    examples:"Exempel",speak:"Tala in",stop:"Stoppa",generate:"Skapa rapportförslag →",thinking:"AI:n analyserar…",yourNotes:"Dina anteckningar",hoverHint:"Tryck på (eller peka på) ett fält för att se var i anteckningarna det kommer ifrån.",legendTitle:"Vad betyder färgerna?",
    st_stated:"Från anteckningar",st_inferred:"AI-gissning",st_missing:"Saknas",st_user:"Din text",lg_stated:"står i det du skrev",lg_inferred:"AI:n har tolkat – kontrollera",lg_missing:"behöver din input",lg_user:"skrivet/ändrat av dig",
    back:"← Ändra anteckningar",acceptAll:"✓ Godkänn alla från anteckningar",submitHelp:"Alla obligatoriska fält (*) måste vara godkända eller ifyllda av dig.",submit:"Skapa färdig rapport →",
    copy:"Kopiera text",print:"Skriv ut / PDF",downloadLog:"Ladda ner testlogg (JSON)",editAgain:"← Tillbaka till granskning",newReport:"Ny rapport",
    settings:"Inställningar",aiMode:"AI-läge",modeDemo:"Offline-demo (regelbaserad)",modeApi:"Riktig AI via servern",serverOn:"Servern är igång.",serverAi:"Riktig AI tillgänglig, modell:",serverNoAi:"Ingen API-nyckel på servern – demo används.",serverOff:"Servern svarar inte – allt körs i webbläsaren (demo).",downloadCsv:"Sammanställning (CSV)",serverSaved:"Sparad på servern:",serverSaveFail:"Kunde inte spara på servern – finns kvar i webbläsaren.",offline:"Servern svarar inte – använder offline-demo.",modeOfflinePill:"Ingen server",fallbackBanner:"Riktig AI användes INTE för detta förslag – offline-demo.",voiceLang:"Språk för röstinmatning",participant:"Testdeltagare-ID (för utvärdering)",savedSessions:"Sparade testsessioner",downloadAll:"Ladda ner alla",clearAll:"Rensa",save:"Spara",
    accept:"✓ Godkänn",edit:"✎ Ändra",reject:"✕ Fel",undo:"Ångra",saveEdit:"Spara",cancel:"Avbryt",answer:"Svara",skip:"Hoppa över",
    notInNotes:"Finns inte i dina anteckningar",why:"Varför:",quote:"Från din text:",
    d_accepted:"✓ Godkänt",d_edited:"✎ Ändrat av dig",d_rejected:"✕ Avvisat – fyll i rätt värde med Ändra",d_answered:"✓ Ditt svar",
    qTitle:"AI:n behöver lite mer information",progress:(a,b)=>`${a} av ${b} obligatoriska fält klara`,
    reportTitle:"Händelserapport",writtenAt:"Rapporten skrevs",origNotes:"Ursprungliga anteckningar",footer:"Rapportförslaget skapades med AI-stöd. Varje fält har granskats och godkänts av väktaren. Studentprototyp (MAI602) – inte en officiell rapport.",
    s_time:"Tid till klar rapport",s_acc:"Godkända",s_edit:"Ändrade",s_rej:"Avvisade",s_ans:"Besvarade frågor",
    modeDemoPill:"Offline-demo",modeApiPill:"Riktig AI",emptyNotes:"Skriv några anteckningar först.",copied:"Kopierat!",cleared:"Testsessioner rensade.",saved:"Sparat.",voiceHint:"Tips: använd mikrofonen på mobilens tangentbord för att tala in.",voiceField:"Tala in rätt värde för det här fältet",voiceNeedsLocal:"Appens mikrofon fungerar bara på http://localhost:8000 (eller https). Använd mikrofonen på tangentbordet i rutan.",guideTitle:"Kom ihåg att nämna",guideTap:"Tryck på ett stödord för att lägga till det i texten. * = obligatoriskt",guideDone:(a,b)=>`${a} av ${b} klara`,aiWriting:"AI:n skriver beskrivningen… granska de andra fälten så länge.",aiUpdated:"AI:n har fyllt i beskrivningen – granska den."},
  en:{appName:"Incident Report Assistant",appSub:"Human-AI prototype · MAI602",step1:"1 · Notes",step2:"2 · Review AI draft",step3:"3 · Final report",
    notesTitle:"Type or dictate",notesHelp:"Short keywords are enough. The AI writes a report draft – you check and approve every field.",
    notesPh:"E.g. alarm loading dock 23:40, nobody there, broken window gate 4, called alarm centre…",
    readyTitle:"Done – everything needed is included!",readyText:"Add optional details if you want, then tap Create report draft.",
    examples:"Examples",speak:"Dictate",stop:"Stop",generate:"Create report draft →",thinking:"AI is analysing…",yourNotes:"Your notes",hoverHint:"Tap (or hover) a field to see where in your notes it came from.",legendTitle:"What do the colours mean?",
    st_stated:"From notes",st_inferred:"AI guess",st_missing:"Missing",st_user:"Your text",lg_stated:"in what you wrote",lg_inferred:"AI interpreted – please check",lg_missing:"needs your input",lg_user:"written/changed by you",
    back:"← Edit notes",acceptAll:"✓ Accept all from notes",submitHelp:"All required fields (*) must be accepted or filled in by you.",submit:"Create final report →",
    copy:"Copy text",print:"Print / PDF",downloadLog:"Download test log (JSON)",editAgain:"← Back to review",newReport:"New report",
    settings:"Settings",aiMode:"AI mode",modeDemo:"Offline demo (rule-based)",modeApi:"Real AI via server",serverOn:"Server is running.",serverAi:"Real AI available, model:",serverNoAi:"No API key on the server – demo is used.",serverOff:"Server not reachable – everything runs in the browser (demo).",downloadCsv:"Summary (CSV)",serverSaved:"Saved on server:",serverSaveFail:"Could not save on the server – kept in the browser.",offline:"Server not reachable – using offline demo.",modeOfflinePill:"No server",fallbackBanner:"The real AI was NOT used for this draft – offline demo.",voiceLang:"Voice input language",participant:"Test participant ID (for evaluation)",savedSessions:"Saved test sessions",downloadAll:"Download all",clearAll:"Clear",save:"Save",
    accept:"✓ Accept",edit:"✎ Edit",reject:"✕ Wrong",undo:"Undo",saveEdit:"Save",cancel:"Cancel",answer:"Answer",skip:"Skip",
    notInNotes:"Not in your notes",why:"Why:",quote:"From your text:",
    d_accepted:"✓ Accepted",d_edited:"✎ Edited by you",d_rejected:"✕ Rejected – add the right value with Edit",d_answered:"✓ Your answer",
    qTitle:"The AI needs a bit more information",progress:(a,b)=>`${a} of ${b} required fields done`,
    reportTitle:"Incident report",writtenAt:"Report written",origNotes:"Original notes",footer:"This report was drafted with AI assistance. Every field was reviewed and approved by the guard. Student prototype (MAI602) – not an official report.",
    s_time:"Time to final report",s_acc:"Accepted",s_edit:"Edited",s_rej:"Rejected",s_ans:"Questions answered",
    modeDemoPill:"Offline demo",modeApiPill:"Real AI",emptyNotes:"Write some notes first.",copied:"Copied!",cleared:"Test sessions cleared.",saved:"Saved.",voiceHint:"Tip: use the microphone on your phone keyboard to dictate.",voiceField:"Dictate the right value for this field",voiceNeedsLocal:"The app microphone only works on http://localhost:8000 (or https). Use the keyboard microphone in the box.",guideTitle:"Remember to mention",guideTap:"Tap a keyword to add it to your text. * = required",guideDone:(a,b)=>`${a} of ${b} done`,aiWriting:"The AI is writing the description… review the other fields meanwhile.",aiUpdated:"The AI has filled in the description – please review it."}
};
const FIELD_LABELS = {
  sv:{incident_type:"Typ av händelse",date:"Datum",time:"Tid",location:"Plats",description:"Vad hände",persons:"Inblandade personer",actions:"Åtgärder",notified:"Kontaktade (polis, larmcentral, kund)",follow_up:"Uppföljning"},
  en:{incident_type:"Incident type",date:"Date",time:"Time",location:"Location",description:"What happened",persons:"Persons involved",actions:"Actions taken",notified:"Notified (police, alarm centre, client)",follow_up:"Follow-up needed"}
};
const FIELDS = [
  {key:"incident_type",req:true},{key:"date",req:true},{key:"time",req:true},{key:"location",req:true},
  {key:"description",req:true,multi:true},{key:"persons",req:true},{key:"actions",req:true,multi:true},
  {key:"notified",req:false},{key:"follow_up",req:false}
];
const EXAMPLES = [
  "door B3 open 02:14, nobody inside, closed it and locked. checked rest of floor 2 all ok",
  "larm lastkajen 23.40, rond gjord, inga personer. krossad ruta i port 4. ringde larmcentralen och kunden. behöver repareras",
  "berusad man i receptionen runt 1, skrek och störde. bad honom gå, han gick mot stationen",
  "larmet gick, kollade runt, hittade inget"
];
// Checklist shown before writing: what a report needs, so the guard says everything at once.
// [field, required, label, hint, prefix inserted on tap] per language. Date is left out: it defaults to today.
const GUIDE = {
  sv:[["incident_type",1,"Larmtyp / händelse","inbrott, brand, öppen dörr, bråk","Larmtyp"],
      ["time",1,"Tid","t.ex. 23.40","Tid"],
      ["location",1,"Plats","byggnad, plan, dörr/port","Plats"],
      ["persons",1,"Personer","vilka – eller ”inga personer”","Personer"],
      ["actions",1,"Åtgärder","kollade, låste, avvisade","Åtgärder"],
      ["notified",0,"Kontaktade","polis, larmcentral, kund","Kontaktade"],
      ["follow_up",0,"Uppföljning","t.ex. behöver repareras","Uppföljning"]],
  en:[["incident_type",1,"Alarm type / incident","break-in, fire, open door, fight","Alarm type"],
      ["time",1,"Time","e.g. 23:40","Time"],
      ["location",1,"Location","building, floor, door/gate","Location"],
      ["persons",1,"Persons","who – or “nobody”","Persons"],
      ["actions",1,"Actions","checked, locked, asked to leave","Actions"],
      ["notified",0,"Notified","police, alarm centre, client","Notified"],
      ["follow_up",0,"Follow-up","e.g. needs repair","Follow-up"]]
};
const GUIDE_ICON = {incident_type:"🚨", time:"🕒", location:"📍", persons:"👤", actions:"✋", notified:"📞", follow_up:"🔧"};
function guideCovered(n){
  // quick offline check (same rules as the demo) + any "Label: text" the guard added via the chips
  const f = n.trim() ? extractDemo(n).fields : {};
  const prefixes = k => [...GUIDE.sv, ...GUIDE.en].filter(g => g[0] === k).map(g => g[4]);
  return Object.fromEntries(GUIDE.en.map(([k]) => [k, !!f[k] ||
    prefixes(k).some(p => n.split("\n").some(line => {
      const [head, ...rest] = line.split(":");
      return rest.length && head.trim().toLowerCase() === p.toLowerCase() && rest.join(":").trim() !== "";
    }))]));
}
function renderGuide(){
  const n = $("#notesInput").value, ok = guideCovered(n), list = GUIDE[settings.lang] || GUIDE.en;
  $("#guideChips").innerHTML = list.map(([k, req, label, hint]) =>
    `<button type="button" class="chip${ok[k] ? " ok" : ""}${req ? " chip-req" : ""}" data-g="${k}" aria-pressed="${ok[k]}">
       <span class="chip-icon" aria-hidden="true">${GUIDE_ICON[k]}</span>
       <span class="chip-text"><b>${esc(label)}${req ? " *" : ""}</b><small>${esc(hint)}</small></span>
       <span class="chip-mark" aria-hidden="true">${ok[k] ? "✓" : ""}</span></button>`).join("");
  const reqs = list.filter(g => g[1]), done = reqs.filter(g => ok[g[0]]).length, ready = done === reqs.length;
  $("#guideCount").textContent = t("guideDone")(done, reqs.length);
  $("#guideBar").style.width = `${Math.round(100 * done / reqs.length)}%`;
  $("#guideReady").classList.toggle("hidden", !ready);
  $("#generateBtn").classList.toggle("ready", ready);
  if (ready && !renderGuide.wasReady) {                    // tell the guard once when everything is there
    logEvent("guide_complete", {notes:n});
    navigator.vibrate?.(80);
  }
  renderGuide.wasReady = ready;
}
function insertGuide(k){
  const g = (GUIDE[settings.lang] || GUIDE.en).find(x => x[0] === k), ta = $("#notesInput");
  const v = ta.value.replace(/\s+$/, "");
  ta.value = (v ? v + "\n" : "") + g[4] + ": ";
  ta.focus(); ta.setSelectionRange(ta.value.length, ta.value.length);
  logEvent("guide_insert", {field:k}); renderGuide();
}

/* ================= helpers ================= */
const $ = s => document.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const store = {
  get(k, d){ try{ const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; }catch(e){ return d; } },
  set(k, v){ try{ localStorage.setItem(k, JSON.stringify(v)); }catch(e){} }
};
let settings = Object.assign({mode:"api",voice:"sv-SE",participant:"",lang:"en"}, store.get("ira_settings",{}));
delete settings.apiKey; delete settings.model; // older versions stored the key in the browser - not any more
const t = k => (T[settings.lang] && T[settings.lang][k]) ?? T.en[k] ?? k;
const L = k => FIELD_LABELS[settings.lang][k];
function toast(msg){ const el=$("#toast"); el.textContent=msg; el.classList.add("show"); clearTimeout(toast._t); toast._t=setTimeout(()=>el.classList.remove("show"),3200); }
const pad = n => String(n).padStart(2,"0");
function todayISO(){ const d=new Date(); return `${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}`; }
function cap(s){ s=s.trim(); return s ? s[0].toUpperCase()+s.slice(1) : s; }

/* ================= state ================= */
let S;
function resetState(){
  S = {notes:"", fields:{}, questions:[], log:[], started:null, submittedAt:null, editing:null, id:"IR-"+Date.now().toString(36).toUpperCase(), lang:"sv", modeUsed:null, model:null};
}
resetState();
function logEvent(type, data={}){ S.log.push({t:new Date().toISOString(), ms: S.started ? Date.now()-S.started : 0, type, ...data}); }

/* ================= offline demo extractor (rule-based "Wizard") ================= */
function isSwedish(n){ return /[åäö]|\b(och|inga|ingen|vid|ringde|larm\w*|gjord|gick|runt)\b/i.test(n); }
function segments(n){ return n.split(/(?:[,;\n]|\.(?!\d)|\s(?:och|and|men|but)\s)+/i).map(s=>s.trim()).filter(Boolean); }
function sentences(n){ return n.split(/(?:[;\n]|\.(?!\d))+/).map(s=>s.trim()).filter(Boolean); }
// Dictated notes often have no commas: then one "segment" is the whole text and would land in every field.
// For long segments keep only the words around the keyword (3 before, 6 after).
function clipAround(seg, re){
  const words = seg.split(/\s+/);
  if (words.length <= 12) return seg;
  const pos = seg.search(re); if (pos < 0) return seg;
  const wi = seg.slice(0, pos).split(/\s+/).length - 1;
  return words.slice(Math.max(0, wi - 3), wi + 7).join(" ");
}
function segsMatching(n, re){ return [...new Set(segments(n).filter(s => re.test(s)).map(s => clipAround(s, re)))]; }

function extractDemo(n){
  const sv = isSwedish(n), F = {};
  // time
  let m = n.match(/\b([01]?\d|2[0-3])[:.]([0-5]\d)\b/);
  if (m) F.time = {value:`${pad(m[1])}:${m[2]}`, status:"stated", evidence:[m[0]]};
  else if ((m = n.match(/\b(?:around|about|approx\.?|runt|omkring|cirka|ca\.?)\s*(?:kl\.?\s*)?(\d{1,2})(?:\s?(am|pm))?\b/i)) || (m = n.match(/\b(\d{1,2})\s?(am|pm)\b/i))){
    let h = +m[1]; if (m[2]) { h = h % 12; if (m[2].toLowerCase()==="pm") h += 12; }
    F.time = {value:`${pad(h)}:00`, status:"inferred", evidence:[m[0].trim()], reason: sv?"Ungefärlig tid – ange exakt tid om du vet den":"Approximate time – add the exact time if you know it"};
  }
  // date
  if ((m = n.match(/\b(\d{4}-\d{2}-\d{2})\b/))) F.date = {value:m[1], status:"stated", evidence:[m[0]]};
  else F.date = {value:todayISO(), status:"inferred", reason: sv?"Står inte i anteckningarna – antar dagens datum (passets datum)":"Not in the notes – assumed today's date (shift date)"};
  // location
  const locRe = /\b(door|dörr(?:en)?|gate|grind(?:en)?|port(?:en)?|entrance|entrén?|ingång(?:en)?|room|rum(?:met)?|floor|våning|plan|garage(?:t)?|parking|parkering(?:en)?|loading dock|lastkaj(?:en)?|reception(?:en)?|lobby|stairwell|trapphus(?:et)?|office|kontor(?:et)?)(\s+[A-ZÅÄÖ]?\d+[A-Za-z]?(?![.:]\d))?(?![A-Za-z0-9åäöÅÄÖé])/gi;
  const locs = [...new Set([...n.matchAll(locRe)].map(x=>x[0].trim()))];
  if (locs.length) F.location = {value: cap(locs[0]) + (locs.length>1 ? ` (${locs.slice(1).join(", ")})` : ""), status:"stated", evidence:locs};
  // incident type
  const types = [
    [/\b(break[- ]?in|forced|inbrott|uppbrut\w*|intrång)/i,"Break-in / intrusion","Inbrott / intrång"],
    [/\b(fire|smoke|brand|rök)\b/i,"Fire / smoke","Brand / rök"],
    [/\b(injur\w*|ambulance|medical|skadad|ambulans|sjuk\w*)/i,"Medical / injury","Sjukdom / skada"],
    [/\b(threat\w*|fight\w*|drunk|shout\w*|disturb\w*|hotade|hotfull|bråk\w*|berusad|skrek|störde|stör)\b/i,"Disturbance","Ordningsstörning"],
    [/\b(theft|stole\w*|shoplift\w*|stöld|snatt\w*)/i,"Theft","Stöld"],
    [/\b(vandal\w*|graffiti|klott\w*|krossad\w*|broken window|smashed)/i,"Vandalism / damage","Skadegörelse"],
    [/\b(alarm|larm\w*)/i,"Alarm activation","Larm"],
    [/\b(door|dörr\w*|gate|port\w*)\b[^.,;]*?\b(open|unlocked|öppen|öppet|olåst|uppställd)/i,"Unsecured door","Öppen/olåst dörr"]
  ];
  const hits = types.map(([re,en,svl]) => { const x=n.match(re); return x ? {label: sv?svl:en, ev:x[0]} : null; }).filter(Boolean);
  if (hits.length){
    const h = hits.slice(0,2);
    F.incident_type = {value:h.map(x=>x.label).join(" + "), status:"inferred", evidence:h.map(x=>x.ev),
      reason: (sv?"Tolkat från orden ":"Interpreted from the words ") + h.map(x=>`"${x.ev}"`).join(", ")};
  }
  // description
  F.description = {value: sentences(n).map(cap).join(". ") + ".", status:"inferred",
    reason: sv?"Omskrivet från dina anteckningar – kontrollera att inget lagts till eller fallit bort":"Rewritten from your notes – check that nothing was added or lost"};
  // persons
  if ((m = n.match(/\b(nobody|no one|no-one|ingen|inga personer|inga obehöriga)\b/i))) F.persons = {value: sv?"Inga personer påträffades":"No persons found on site", status:"stated", evidence:[m[0]]};
  else { const p = segsMatching(n, /\b(\d+\s+)?(man|men|woman|women|person|persons|people|guy|kille|kvinna|kvinnor|personer|ungdomar|youths?|customer|kund)\b/i);
    if (p.length) F.persons = {value:p.map(cap).join("; "), status:"stated", evidence:p}; }
  // actions
  const act = segsMatching(n, /\b(closed|close|shut|locked|lock|checked|check|called|phoned|contacted|reset|asked|escorted|removed|patrolled|secured|stängde|stängt|låste|låst|kontrollerade|kollade|ringde|kontaktade|återställde|avvisade|bad|rond|säkrade)\b/i);
  if (act.length) F.actions = {value:act.map(cap).join("; "), status:"stated", evidence:act};
  // notified
  const nt = segsMatching(n, /\b(police|polis\w*|112|alarm cent\w*|larmcentral\w*|client|customer|kund\w*|manager|chef\w*|SOS)\b/i);
  if (nt.length) F.notified = {value:nt.map(cap).join("; "), status:"stated", evidence:nt};
  // follow-up
  const fu = segsMatching(n, /\b(follow[- ]?up|repair\w*|needs?|fix\w*|uppfölj\w*|repar\w*|behöver|åtgärd\w*)\b/i);
  if (fu.length) F.follow_up = {value:fu.map(cap).join("; "), status:"stated", evidence:fu};
  return {fields:F, questions:[], lang: sv?"sv":"en"};
}

/* ================= server calls ================= */
let SERVER = {online:false, ai_available:false, model:null};
async function loadServerConfig(){
  try { const r = await fetch("/api/config"); if (r.ok) SERVER = {online:true, ...(await r.json())}; } catch(e){}
  applyLang();
}
async function extractViaServer(notes, mode){
  const r = await fetch("/api/extract", {method:"POST", headers:{"content-type":"application/json"}, body:JSON.stringify({notes, mode})});
  if (!r.ok) throw new Error(`HTTP ${r.status}`);
  return r.json();
}
async function saveSessionToServer(data){
  try {
    const r = await fetch("/api/sessions", {method:"POST", headers:{"content-type":"application/json"}, body:JSON.stringify(data)});
    if (!r.ok) throw new Error(`HTTP ${r.status}`);
    toast(`${t("serverSaved")} ${(await r.json()).file}`);
  } catch(e){ toast(t("serverSaveFail")); }
}

/* ================= apply AI result ================= */
const DEFAULT_Q = {
  sv:{incident_type:"Vilken typ av händelse var det?",date:"Vilket datum hände det?",time:"Vilken tid hände det?",location:"Var exakt hände det (byggnad, plan, dörr)?",description:"Beskriv kort vad som hände.",persons:"Var några personer inblandade eller på plats?",actions:"Vad gjorde du på plats?"},
  en:{incident_type:"What kind of incident was it?",date:"What date did it happen?",time:"What time did it happen?",location:"Where exactly did it happen (building, floor, door)?",description:"Briefly describe what happened.",persons:"Were any people involved or present?",actions:"What did you do on site?"}
};
function fieldState(x){
  x = x || {};
  const value = String(x.value ?? "").trim();
  let status = value ? (x.status === "stated" ? "stated" : "inferred") : "missing";
  const evidence = (Array.isArray(x.evidence) ? x.evidence : (x.evidence ? [x.evidence] : [])).filter(e => e && S.notes.toLowerCase().includes(String(e).toLowerCase()));
  if (status === "stated" && !evidence.length) status = "inferred"; // claimed "stated" but no verifiable quote → treat as guess
  return {value, aiValue:value, status, aiStatus:status, evidence, reason:x.reason||"", decision:"pending"};
}
// Questions for required fields that are still missing (and not answered/decided yet).
function addQuestions(list){
  const qs = (list||[]).filter(q => q && S.fields[q.field] && q.question);
  for (const f of FIELDS) if (f.req && S.fields[f.key].status === "missing" && !qs.some(q=>q.field===f.key))
    qs.push({field:f.key, question:DEFAULT_Q[S.lang][f.key]});
  for (const q of qs)
    if (S.fields[q.field].status === "missing" && !S.questions.some(x => x.field === q.field)) S.questions.push({...q, done:false});
}
function applyResult(r){
  S.lang = r.lang === "en" ? "en" : (r.lang === "sv" ? "sv" : (isSwedish(S.notes) ? "sv" : "en"));
  S.fields = {}; S.questions = [];
  for (const f of FIELDS) S.fields[f.key] = fieldState((r.fields||{})[f.key]);
  addQuestions(r.questions);
}

/* ================= rendering ================= */
function renderNotes(){
  const n = S.notes, low = n.toLowerCase(), ranges = [];
  for (const f of FIELDS){
    const st = S.fields[f.key]; if (!st || st.decision === "rejected") continue;
    for (const ev of st.evidence){
      const i = low.indexOf(String(ev).toLowerCase());
      if (i >= 0) ranges.push({s:i, e:i+ev.length, k:f.key});
    }
  }
  ranges.sort((a,b)=>a.s-b.s || b.e-a.e);
  let out = "", pos = 0;
  for (const r of ranges){
    if (r.s < pos) continue;
    out += esc(n.slice(pos, r.s)) + `<mark data-k="${r.k}" title="${esc(L(r.k))}">${esc(n.slice(r.s, r.e))}</mark>`;
    pos = r.e;
  }
  $("#notesView").innerHTML = out + esc(n.slice(pos));
}

function badge(status){
  const ic = {stated:"●", inferred:"◐", missing:"○", user:"✎"}[status];
  return `<span class="badge b-${status}">${ic} ${esc(t("st_"+status))}</span>`;
}

function renderFields(){
  const html = FIELDS.map(f => {
    const st = S.fields[f.key], decided = st.decision !== "pending";
    let body;
    if (S.editing === f.key){
      body = `<textarea data-edit="${f.key}" rows="${f.multi?4:2}">${esc(st.value)}</textarea>
        <div class="actions" style="margin-top:.4rem"><button class="primary" data-act="save" data-k="${f.key}">${t("saveEdit")}</button>${micSmall(`data-k="${f.key}"`)}<button data-act="cancel" data-k="${f.key}">${t("cancel")}</button></div>`;
    } else {
      const why = [];
      if (st.evidence.length && st.status !== "user") why.push(`${t("quote")} ${st.evidence.map(e=>`"${esc(e)}"`).join(", ")}`);
      if (st.reason && st.status !== "user") why.push(`${t("why")} ${esc(st.reason)}`);
      if (st.loading) return `<article class="field s-${st.status} loading" data-k="${f.key}">
        <header><h3>${esc(L(f.key))} ${f.req?'<span class="req">*</span>':""}</h3>${badge(st.status)}</header>
        <div class="value muted">${esc(st.value)}</div>
        <p class="ai-wait"><span class="spinner"></span> ${t("aiWriting")}</p></article>`;
      body = `<div class="value">${st.value ? esc(st.value) : `<em>${t("notInNotes")}</em>`}</div>
        ${why.length ? `<p class="why">${why.join("<br>")}</p>` : ""}
        <div class="actions">${decided
          ? `<span class="decision ${st.decision}">${t("d_"+st.decision)}</span><button class="ghost" data-act="undo" data-k="${f.key}">${t("undo")}</button>${st.decision==="rejected"?`<button data-act="edit" data-k="${f.key}">${t("edit")}</button><button class="mic" data-act="voice" data-k="${f.key}">🎤 ${t("speak")}</button>`:""}`
          : `<button class="btn-accept" data-act="accept" data-k="${f.key}" ${st.value?"":"disabled"}>${t("accept")}</button>
             <button data-act="edit" data-k="${f.key}">${t("edit")}</button>
             <button class="mic" data-act="voice" data-k="${f.key}" title="${esc(t("voiceField"))}">🎤 ${t("speak")}</button>
             <button class="btn-reject" data-act="reject" data-k="${f.key}" ${st.value?"":"disabled"}>${t("reject")}</button>`}</div>`;
    }
    const fresh = st.updated; st.updated = false;           // flash once when the AI has just filled it in
    return `<article class="field s-${st.status} ${decided && st.decision!=="rejected"?"decided":""} ${fresh?"ai-updated":""}" data-k="${f.key}">
      <header><h3>${esc(L(f.key))} ${f.req?'<span class="req">*</span>':""}</h3>${badge(st.status)}</header>${body}</article>`;
  }).join("");
  $("#fields").innerHTML = html;
  const ta = document.querySelector("[data-edit]"); if (ta){ ta.focus(); ta.setSelectionRange(ta.value.length, ta.value.length); }
}

function renderQuestions(){
  const open = S.questions.filter(q => !q.done && S.fields[q.field].decision === "pending");
  const box = $("#questions");
  box.classList.toggle("hidden", !open.length);
  box.innerHTML = `<h2>💬 ${t("qTitle")}</h2>` + open.map(q => {
    const i = S.questions.indexOf(q);
    return `<div class="q"><label for="qa${i}"><strong>${esc(q.question)}</strong> <span class="muted">(${esc(L(q.field))})</span></label>
      <div class="row"><input id="qa${i}" data-q="${i}" style="flex:1;min-width:180px">${micSmall(`data-q="${i}"`)}<button class="primary" data-act="answer" data-q="${i}">${t("answer")}</button><button class="ghost" data-act="skip" data-q="${i}">${t("skip")}</button></div></div>`;
  }).join("");
}

function isDone(k){ const st=S.fields[k]; return ["accepted","edited","answered"].includes(st.decision) && st.value.trim(); }
function renderProgress(){
  const req = FIELDS.filter(f=>f.req), done = req.filter(f=>isDone(f.key)).length;
  $("#progressText").textContent = t("progress")(done, req.length);
  $("#progressBar").style.width = (100*done/req.length)+"%";
  $("#submitBtn").disabled = done < req.length;
  $("#acceptAllBtn").disabled = !FIELDS.some(f => S.fields[f.key].status==="stated" && S.fields[f.key].decision==="pending");
}
function renderReview(){ renderNotes(); renderQuestions(); renderFields(); renderProgress(); }

function showStep(n){
  [1,2,3].forEach(i => $("#step"+i).classList.toggle("hidden", i!==n));
  document.querySelectorAll(".stepper span").forEach(s => s.classList.toggle("active", +s.dataset.step===n));
  window.scrollTo({top:0});
}

/* ================= actions ================= */
async function generate(){
  await stopDictation();
  const notes = $("#notesInput").value.trim();
  if (!notes){ toast(t("emptyNotes")); return; }
  if (!S.started) { S.started = Date.now(); logEvent("session_start", {participant:settings.participant}); }
  S.notes = notes; S.editing = null;
  const btn = $("#generateBtn"); btn.disabled = true; btn.innerHTML = `<span class="spinner"></span> ${t("thinking")}`;
  // Real AI available: show the rule check's draft at once and let the AI fill in while the guard reviews
  // (added 2026-12-14: the local AI takes ~8 s, the rule check < 1 s).
  const progressive = settings.mode === "api" && SERVER.online && SERVER.ai_available;
  const run = ++aiRun;                                    // newer drafts make older AI answers obsolete
  let result, mode = settings.mode;
  const t0 = Date.now();
  try {
    result = await extractViaServer(notes, progressive ? "demo" : settings.mode);
    mode = result.mode; S.model = result.model || null; S.notice = result.notice || null;
    if (result.notice) toast(result.notice);
    if (mode === "demo" && !progressive) await new Promise(r=>setTimeout(r, 600)); // keep the feel similar to real AI
  } catch(e){ toast(t("offline")); mode = "demo"; S.model = null; S.notice = t("offline"); result = extractDemo(notes); } // no server: run in browser
  const waitForAi = progressive && S.notice !== t("offline");
  S.modeUsed = waitForAi ? "api" : mode;
  applyResult(result);
  if (waitForAi) S.fields.description.loading = true;
  logEvent(waitForAi ? "rule_draft" : "ai_draft", {mode, model:S.model, notice:S.notice, latencyMs: Date.now()-t0, notes, guideCovered: guideCovered(notes),
    fields: Object.fromEntries(FIELDS.map(f=>[f.key,{value:S.fields[f.key].value,status:S.fields[f.key].status}]))});
  btn.disabled = false; btn.textContent = t("generate");
  showModeInfo(waitForAi ? "api" : mode);
  renderReview(); showStep(2);
  if (waitForAi) extractViaServer(notes, "api")
    .then(r => { if (run === aiRun) mergeAi(r, t0); })
    .catch(() => { if (run === aiRun) mergeAi({mode:"demo", notice:t("offline")}, t0); });
}
let aiRun = 0;

function showModeInfo(mode){
  const fb = $("#fallbackBanner");                       // make it obvious when the real AI was NOT used
  fb.classList.toggle("hidden", !(settings.mode === "api" && mode === "demo"));
  fb.textContent = `⚠ ${t("fallbackBanner")} ${S.notice || ""}`;
  $("#modePill").textContent = mode === "api" ? t("modeApiPill") : t("modeDemoPill");
  $("#modePill").classList.toggle("on", mode === "api");
}

// The AI's answer arrives while the guard is already reviewing. Only fields the guard has not touched are updated.
function mergeAi(r, t0){
  S.fields.description.loading = false;
  S.model = r.model || null; S.notice = r.notice || null;
  const changed = [];
  if (r.mode === "api"){
    for (const f of FIELDS){
      const cur = S.fields[f.key], next = fieldState((r.fields||{})[f.key]);
      if (cur.decision !== "pending" || S.editing === f.key || !next.value || next.value === cur.value) continue;
      S.fields[f.key] = {...next, updated:true}; changed.push(f.key);
    }
    S.questions = S.questions.filter(q => S.fields[q.field].status === "missing" || q.done);
    addQuestions(r.questions);
  } else { S.modeUsed = "demo"; if (r.notice) toast(r.notice); }
  if (r.mode === "api") S.modeUsed = "api";
  logEvent("ai_draft", {mode:r.mode, model:S.model, notice:S.notice, latencyMs: Date.now()-t0, changed,
    fields: Object.fromEntries(FIELDS.map(f=>[f.key,{value:S.fields[f.key].value,status:S.fields[f.key].status}]))});
  showModeInfo(S.modeUsed);
  if ($("#step2").classList.contains("hidden")) return;
  // keep whatever the guard is typing right now (edit box, answers) across the re-render
  const typed = [...document.querySelectorAll("[data-edit], input[data-q]")].map(el => [el.dataset.edit ? `[data-edit="${el.dataset.edit}"]` : `input[data-q="${el.dataset.q}"]`, el.value]);
  const focused = document.activeElement;
  const focusSel = focused && (focused.dataset?.edit ? `[data-edit="${focused.dataset.edit}"]` : (focused.dataset?.q ? `input[data-q="${focused.dataset.q}"]` : null));
  renderReview();
  typed.forEach(([sel, v]) => { const el = document.querySelector(sel); if (el) el.value = v; });
  if (focusSel) document.querySelector(focusSel)?.focus();
  if (changed.length) toast(t("aiUpdated"));
}

// Any button press first ends a running dictation and waits for its last words, so "Save" keeps them.
async function act(a, k, qi){ if (rec) await stopDictation(); actNow(a, k, qi); }
function actNow(a, k, qi){
  const st = k ? S.fields[k] : null;
  switch(a){
    case "accept": st.decision = "accepted"; logEvent("accept",{field:k, value:st.value, status:st.status}); break;
    case "reject": logEvent("reject",{field:k, value:st.value, status:st.status}); st.value=""; st.decision="rejected"; break;
    case "edit": S.editing = k; logEvent("edit_open",{field:k}); break;
    case "cancel": S.editing = null; break;
    case "save": {
      const v = document.querySelector(`[data-edit="${k}"]`).value.trim();
      logEvent("edit_save",{field:k, before:st.value, after:v, aiValue:st.aiValue});
      st.value = v; S.editing = null;
      if (v){ st.status = "user"; st.decision = "edited"; } else { st.status = "missing"; st.decision = "pending"; }
      break; }
    case "undo": logEvent("undo",{field:k, decision:st.decision});
      st.value = st.aiValue; st.status = st.aiStatus; st.decision = "pending"; break;
    case "answer": {
      const q = S.questions[qi], v = document.querySelector(`input[data-q="${qi}"]`).value.trim();
      if (!v) return;
      const f = S.fields[q.field];
      f.value = v; f.status = "user"; f.decision = "answered"; q.done = true;
      logEvent("answer",{field:q.field, question:q.question, answer:v}); break; }
    case "skip": S.questions[qi].done = true; logEvent("skip_question",{field:S.questions[qi].field}); break;
  }
  renderReview();
}

function acceptAllStated(){
  const keys = FIELDS.filter(f => S.fields[f.key].status==="stated" && S.fields[f.key].decision==="pending").map(f=>f.key);
  keys.forEach(k => S.fields[k].decision = "accepted");
  logEvent("accept_all_stated",{fields:keys});
  renderReview();
}

function writtenAt(){
  const d = new Date(S.submittedAt || Date.now());
  return `${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
}

function reportText(){
  const lines = [`${t("reportTitle").toUpperCase()}  ${S.id}`, ""];
  for (const f of FIELDS){ const v = S.fields[f.key].value; if (v) lines.push(`${L(f.key)}: ${v}`); }
  lines.push("", `${t("origNotes")}: ${S.notes}`, "", `${t("writtenAt")}: ${writtenAt()}`, t("footer"));
  return lines.join("\n");
}

function counts(){
  const c = {accept:0, edit_save:0, reject:0, answer:0};
  S.log.forEach(e => { if (e.type in c) c[e.type]++; if (e.type==="accept_all_stated") c.accept += e.fields.length; });
  return c;
}

function submit(){
  S.submittedAt = Date.now();
  logEvent("submit");
  const rows = FIELDS.filter(f=>S.fields[f.key].value).map(f => `<tr><td>${esc(L(f.key))}</td><td>${esc(S.fields[f.key].value).replace(/\n/g,"<br>")}</td></tr>`).join("");
  $("#reportBox").innerHTML = `<div class="report"><div class="report-brand"><img class="report-logo" src="icons/logo.svg" alt="" width="40" height="40"><span>Incident Report Assistant</span></div><h2>${t("reportTitle")}</h2><div style="color:#555">${S.id}</div>
    <table>${rows}<tr><td>${t("origNotes")}</td><td style="color:#555">${esc(S.notes)}</td></tr></table>
    <p class="stamp">🕒 ${t("writtenAt")}: <b>${writtenAt()}</b></p>
    <p class="foot">${t("footer")}</p></div>`;
  const c = counts(), secs = Math.round((S.submittedAt - S.started)/1000);
  $("#stats").innerHTML = [[t("s_time"), `${Math.floor(secs/60)}:${pad(secs%60)}`],[t("s_acc"),c.accept],[t("s_edit"),c.edit_save],[t("s_rej"),c.reject],[t("s_ans"),c.answer]]
    .map(([a,b])=>`<div class="stat"><span class="muted">${a}</span><b>${b}</b></div>`).join("");
  const data = sessionData();
  const sessions = store.get("ira_sessions", []); sessions.push(data); store.set("ira_sessions", sessions); // browser backup
  saveSessionToServer(data);                                                                            // main copy: data/sessions/
  showStep(3);
}

function sessionData(){
  return {id:S.id, participant:settings.participant||null, mode:S.modeUsed, model:S.model||null,
    uiLang:settings.lang, durationMs: S.submittedAt ? S.submittedAt - S.started : null, counts:counts(), notes:S.notes,
    finalFields: Object.fromEntries(FIELDS.map(f=>{const x=S.fields[f.key]; return [f.key,{value:x.value, aiValue:x.aiValue, aiStatus:x.aiStatus, finalStatus:x.status, decision:x.decision}];})),
    events:S.log};
}
function download(name, obj){
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify(obj,null,2)],{type:"application/json"}));
  a.download = name; a.click(); setTimeout(()=>URL.revokeObjectURL(a.href), 1000);
}

/* ================= voice ================= */
const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
// Built-in voice input needs HTTPS (or localhost). Otherwise point to the keyboard microphone.
const VOICE_OK = !!(SR && window.isSecureContext);
let rec = null, recBtn = null, recDone = null;
// Stop listening and wait until the last words have arrived (Chrome delivers them shortly AFTER stop).
function stopDictation(){
  if (!rec) return Promise.resolve();
  const done = recDone;
  try { rec.stop(); } catch(e){}
  return Promise.race([done, new Promise(r => setTimeout(r, 2500))]);   // never hang if 'end' does not come
}
const VOICE_ERR = {
  sv:{"not-allowed":"Mikrofonen är blockerad. Klicka på låset/mikrofonikonen i adressfältet och välj Tillåt.",
      "service-not-allowed":"Mikrofonen är blockerad. Klicka på låset/mikrofonikonen i adressfältet och välj Tillåt.",
      "audio-capture":"Ingen mikrofon hittades. Kontrollera att en mikrofon är ansluten och vald i Windows.",
      "network":"Taligenkänningen behöver internet (Chrome skickar ljudet till Google). Kontrollera nätverket.",
      "no-speech":"Hörde inget tal. Tryck på 🎤 och prata direkt efteråt.",
      "no-audio":"Mikrofonen startade inte. Stäng andra program som använder mikrofonen (Teams, Zoom) och försök igen.",
      "silent-mic":"Mikrofonen är tyst. Kontrollera att rätt mikrofon är vald och inte avstängd: klicka på 🔒 i adressfältet → Mikrofon, och i Windows: Inställningar → System → Ljud → Indata.",
      "no-result":"Mikrofonen hör dig, men ingen text kommer tillbaka från taligenkänningen. Använd Chrome eller Edge (inte Brave/Opera/Firefox) och kontrollera internet.",
      "listening":"Lyssnar…","hearing":"Hör dig…"},
  en:{"not-allowed":"The microphone is blocked. Click the lock/microphone icon in the address bar and choose Allow.",
      "service-not-allowed":"The microphone is blocked. Click the lock/microphone icon in the address bar and choose Allow.",
      "audio-capture":"No microphone found. Check that one is connected and selected in Windows.",
      "network":"Speech recognition needs internet (Chrome sends the audio to Google). Check the network.",
      "no-speech":"No speech heard. Tap 🎤 and start talking right away.",
      "no-audio":"The microphone did not start. Close other apps that use it (Teams, Zoom) and try again.",
      "silent-mic":"The microphone is silent. Check that the right microphone is selected and not muted: click 🔒 in the address bar → Microphone, and in Windows: Settings → System → Sound → Input.",
      "no-result":"The microphone hears you, but no text comes back from speech recognition. Use Chrome or Edge (not Brave/Opera/Firefox) and check the internet connection.",
      "listening":"Listening…","hearing":"Hearing you…"}
};
// Dictate into any text box. Used for the notes, the edit boxes and the answers to the AI's questions.
// Words show up live while you talk (grey "interim" text is replaced by the final text).
async function dictate(target, btn, where, onText){
  if (!VOICE_OK){ toast(t("voiceNeedsLocal")); return; }
  if (rec){ const same = recBtn === btn; await stopDictation(); if (same) return; }  // second tap on the same button = stop
  const r = new SR(); r.lang = settings.voice; r.continuous = true; r.interimResults = true;
  const idle = btn.innerHTML;
  let base = target.value;                                   // text before + final words so far
  const join = (a, b) => (a && b && !/\s$/.test(a) ? a + " " : a) + b;
  // Show how far it gets (mic open -> sound -> text), so a silent failure can be explained (added 2026-12-14).
  const V = VOICE_ERR[settings.lang] || VOICE_ERR.en;
  let stage = "start";
  const label = txt => { if (rec === r) btn.innerHTML = `⏹ <span>${txt}</span>`; };
  r.onaudiostart = () => { stage = "audio"; label(V.listening); };
  r.onsoundstart = () => { stage = "sound"; label(V.hearing); };
  r.onspeechstart = () => { if (stage !== "text") stage = "speech"; };
  const watch = setTimeout(() => {
    if (rec !== r || stage === "text") return;
    const why = stage === "start" ? "no-audio" : stage === "audio" ? "silent-mic" : "no-result";
    logEvent("voice_problem", {where, stage, why}); toast(V[why]);
  }, 7000);
  r.onresult = e => {
    stage = "text";
    let interim = "";
    for (let i=e.resultIndex;i<e.results.length;i++){
      const txt = e.results[i][0].transcript.trim();
      if (e.results[i].isFinal) base = join(base, txt); else interim = join(interim, txt);
    }
    target.value = join(base, interim);
    onText?.();
  };
  recDone = new Promise(resolve => {
    r.onend = () => {
      target.value = base;                                    // drop any unfinished interim words
      clearTimeout(watch);
      if (rec === r){ rec = null; recBtn = null; }
      btn.classList.remove("rec"); btn.innerHTML = idle;
      logEvent("voice_stop", {where, stage}); onText?.(); resolve();
    };
  });
  r.onerror = e => {
    logEvent("voice_error", {where, error:e.error});
    if (e.error !== "aborted") toast((VOICE_ERR[settings.lang] || VOICE_ERR.en)[e.error] || ("Voice: " + e.error));
  };
  rec = r; recBtn = btn;
  try { r.start(); } catch(e){ rec = null; recBtn = null; toast("Voice: " + e.message); return; }
  logEvent("voice_start", {where});
  btn.classList.add("rec"); btn.innerHTML = `⏹ <span>${t("stop")}</span>`;
  target.focus();
}
if (VOICE_OK){ $("#micBtn").classList.remove("hidden"); } else { $("#voiceHint").classList.remove("hidden"); }
$("#micBtn").onclick = () => dictate($("#notesInput"), $("#micBtn"), "notes", renderGuide);
const micSmall = attrs => VOICE_OK ? `<button type="button" class="mic mic-sm" data-act="dictate" ${attrs}>🎤 <span>${t("speak")}</span></button>` : "";

/* ================= wiring ================= */
function applyLang(){
  document.documentElement.lang = settings.lang;
  document.querySelectorAll("[data-i18n]").forEach(el => { const v = t(el.dataset.i18n); if (typeof v === "string") el.textContent = v; });
  document.querySelectorAll("[data-i18n-ph]").forEach(el => { el.placeholder = t(el.dataset.i18nPh); });
  $("#uiLang").value = settings.lang;
  renderGuide();
  const realAi = SERVER.online && SERVER.ai_available && settings.mode==="api";
  $("#modePill").textContent = !SERVER.online ? t("modeOfflinePill") : (realAi ? t("modeApiPill") : t("modeDemoPill"));
  $("#modePill").classList.toggle("on", realAi);
  $("#serverStatus").textContent = !SERVER.online ? t("serverOff") : `${t("serverOn")} ${SERVER.ai_available ? t("serverAi")+" "+SERVER.provider+" / "+SERVER.model : t("serverNoAi")}`;
  if (!$("#step2").classList.contains("hidden")) renderReview();
}
$("#uiLang").onchange = e => { settings.lang = e.target.value; store.set("ira_settings", settings); applyLang(); };
document.querySelectorAll("[data-example]").forEach(b => b.onclick = () => { $("#notesInput").value = EXAMPLES[+b.dataset.example]; logEvent("load_example",{i:+b.dataset.example}); renderGuide(); });
$("#notesInput").addEventListener("input", renderGuide);
$("#guideChips").addEventListener("click", e => { const b = e.target.closest("[data-g]"); if (b) insertGuide(b.dataset.g); });
$("#generateBtn").onclick = generate;
$("#notesInput").addEventListener("keydown", e => { if (e.key==="Enter" && (e.ctrlKey||e.metaKey)) generate(); });
$("#backBtn").onclick = () => { logEvent("back_to_notes"); showStep(1); };
$("#acceptAllBtn").onclick = acceptAllStated;
$("#submitBtn").onclick = submit;
$("#editAgainBtn").onclick = () => { logEvent("back_to_review"); S.submittedAt = null; showStep(2); renderReview(); };
$("#newBtn").onclick = () => { aiRun++; resetState(); $("#notesInput").value = ""; renderGuide(); showStep(1); };
$("#copyBtn").onclick = async () => { try{ await navigator.clipboard.writeText(reportText()); toast(t("copied")); }catch(e){ toast(e.message); } };
$("#printBtn").onclick = () => window.print();
$("#logBtn").onclick = () => download(`${S.id}${settings.participant?"_"+settings.participant:""}.json`, sessionData());

$("#fields").addEventListener("click", async e => {
  const b = e.target.closest("[data-act]");
  if (b && b.dataset.act === "dictate") { dictate(document.querySelector(`[data-edit="${b.dataset.k}"]`), b, "edit:"+b.dataset.k); return; }
  if (b && b.dataset.act === "voice") {             // 🎤 on a field: open the edit box and start listening at once
    const k = b.dataset.k; await act("edit", k);
    const mic = document.querySelector(`#fields [data-act="dictate"][data-k="${k}"]`);
    if (mic) dictate(document.querySelector(`[data-edit="${k}"]`), mic, "field:"+k); else toast(t("voiceNeedsLocal"));
    return;
  }
  if (b) { act(b.dataset.act, b.dataset.k); return; }
  const card = e.target.closest(".field"); if (!card || e.target.closest("textarea")) return;   // tap = show source (no hover on phones)
  document.querySelectorAll(".field.focus").forEach(c => c !== card && c.classList.remove("focus"));
  card.classList.toggle("focus");
  const k = card.classList.contains("focus") ? card.dataset.k : null;
  document.querySelectorAll("#notesView mark").forEach(m => m.classList.toggle("active", m.dataset.k === k));
  if (k && window.innerWidth < 900) document.querySelector(`#notesView mark[data-k="${k}"]`)?.scrollIntoView({behavior:"smooth", block:"center"});
});
$("#fields").addEventListener("keydown", e => { if (e.target.dataset.edit && e.key==="Enter" && (e.ctrlKey||e.metaKey)) act("save", e.target.dataset.edit); if (e.key==="Escape") act("cancel"); });
$("#questions").addEventListener("click", e => {
  const b = e.target.closest("[data-act]"); if (!b) return;
  if (b.dataset.act === "dictate") { dictate(document.querySelector(`input[data-q="${b.dataset.q}"]`), b, "answer:"+S.questions[+b.dataset.q].field); return; }
  act(b.dataset.act, null, +b.dataset.q);
});
$("#questions").addEventListener("keydown", e => { if (e.key==="Enter" && e.target.dataset.q) act("answer", null, +e.target.dataset.q); });
$("#fields").addEventListener("mouseover", e => {
  const card = e.target.closest(".field"); const k = card && card.dataset.k;
  document.querySelectorAll("#notesView mark").forEach(m => m.classList.toggle("active", m.dataset.k === k));
});
$("#fields").addEventListener("mouseleave", () => document.querySelectorAll("#notesView mark").forEach(m => m.classList.remove("active")));

// settings dialog
const dlg = $("#settings");
$("#openSettings").onclick = () => {
  $("#setMode").value = settings.mode;
  $("#setVoice").value = settings.voice; $("#setParticipant").value = settings.participant;
  $("#sessionCount").textContent = store.get("ira_sessions", []).length;
  dlg.showModal();
};
$("#saveSettings").onclick = () => {
  Object.assign(settings, {mode:$("#setMode").value,
    voice:$("#setVoice").value, participant:$("#setParticipant").value.trim()});
  store.set("ira_settings", settings); dlg.close(); applyLang(); toast(t("saved"));
};
$("#dlAllBtn").onclick = () => download(`all_sessions_${todayISO()}.json`, store.get("ira_sessions", []));
$("#clearBtn").onclick = () => { store.set("ira_sessions", []); $("#sessionCount").textContent = "0"; toast(t("cleared")); };

if (window.innerWidth < 600) $("#legendBox").removeAttribute("open"); // keep the review screen short on phones
applyLang(); showStep(1); loadServerConfig();

/* ================= installable app (PWA) ================= */
if ("serviceWorker" in navigator && window.isSecureContext) navigator.serviceWorker.register("/sw.js").catch(() => {});
