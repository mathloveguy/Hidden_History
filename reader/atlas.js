"use strict";

const $ = id => document.getElementById(id);
const {studies} = JSON.parse($("corpus").textContent);
const geo = JSON.parse($("geography").textContent);
const countries = [...new Set(studies.flatMap(s => s.meta.countries_modern))].sort();
const earliest = studies[0].year, latest = studies.at(-1).year;
const query = $("query"), country = $("country"), sort = $("sort");
const from = $("from"), to = $("to"), map = $("map");
const language = $("language");
const names = new Intl.DisplayNames(["en"],{type:"language"});
const editions = new Set(studies.flatMap(s => s.meta.languages.manuscripts));
for (const code of [...editions].sort((a,b) => names.of(a).localeCompare(names.of(b),"en"))) {
  language.add(new Option(names.of(code), code));
}
const index = new Map(studies.map(s => [s, passages(s)]));
const hits = new Map();
let terms = [];

function node(tag, text, className) {
  const element = document.createElement(tag);
  if (text != null) element.textContent = text;
  if (className) element.className = className;
  return element;
}

function link(text, path, css) {
  const a = node("a", text, css);
  a.href = path;
  if (/^https?:\/\/|\.pdf$/i.test(path)) {
    a.target = "_blank";
    a.rel = "noreferrer";
  }
  return a;
}

function button(label, onClick, css) {
  const b = node("button", label, css);
  b.type = "button";
  b.onclick = onClick;
  return b;
}

const degrees = (n, suffix) => Math.abs(n) + "°" + (n && Math.abs(n) < 180 ? suffix : "");
const dots = new Map();
const view = {x:0, y:0, scale:1};
const caption = () => country.value ? country.value + " · Present-day geography" : "Present-day geography";
function highlight(names) {
  for (const [name, dot] of dots) dot.classList.toggle("active", names.includes(name) || country.value === name);
  $("caption").textContent = names.length === 1 ? names[0] : caption();
}

function makeMap() {
  $("land").setAttribute("d", geo.land);
  let lines = "";
  for (let x = 30; x < 360; x += 30) lines += "M" + x + " 0v180";
  for (let y = 30; y < 180; y += 30) lines += "M0 " + y + "h360";
  $("grid").setAttribute("d", lines);
  for (const name of countries) {
    country.add(new Option(name, name));
    const dot = button("", () => {
      country.value = country.value === name ? "" : name;
      filter();
    }, "dot");
    dot.onmouseenter = dot.onfocus = () => highlight([name]);
    dot.onmouseleave = dot.onblur = () => highlight([]);
    dots.set(name, dot);
    $("markers").append(dot);
  }
  $("plus").onclick = () => zoom(2);
  $("minus").onclick = () => zoom(.5);
  let drag;
  map.onpointerdown = e => {
    if (view.scale === 1 || e.target.closest("button")) return;
    map.setPointerCapture(e.pointerId);
    drag = {x:e.clientX, y:e.clientY, left:view.x, top:view.y};
  };
  map.onpointermove = e => {
    if (!drag) return;
    const ratio = 360 / (map.clientWidth * view.scale);
    view.x = drag.left + (drag.x - e.clientX) * ratio;
    view.y = drag.top + (drag.y - e.clientY) * ratio;
    position();
  };
  map.onlostpointercapture = () => { drag = null; };
  position();
}

function zoom(factor) {
  const [lon,lat] = geo.countries[country.value] || [0,0];
  const cx = country.value ? 180 + lon : view.x + 180 / view.scale;
  const cy = country.value ? 90 - lat : view.y + 90 / view.scale;
  view.scale *= factor;
  view.x = cx - 180 / view.scale;
  view.y = cy - 90 / view.scale;
  position();
}

function position() {
  const {scale} = view;
  const w = 360 / scale, h = 180 / scale;
  const x = view.x = Math.min(360-w, Math.max(0, view.x));
  const y = view.y = Math.min(180-h, Math.max(0, view.y));
  $("chart").setAttribute("viewBox", [x,y,w,h].join(" "));
  $("plus").disabled = scale >= 8;
  $("minus").disabled = scale <= 1;
  map.classList.toggle("pannable", scale > 1);
  for (const [name, dot] of dots) {
    const [lon,lat] = geo.countries[name];
    const left = (180+lon-x)/w, top = (90-lat-y)/h;
    dot.hidden = left < 0 || left > 1 || top < 0 || top > 1;
    dot.style.left = (left * 100) + "%";
    dot.style.top = (top * 100) + "%";
  }
  const axes = $("axes");
  axes.replaceChildren();
  for (let n = 90; n >= -90; n -= 30) {
    const pos = (90-n-y)/h;
    if (pos < 0 || pos > 1) continue;
    const label = node("span", degrees(n,n>0?" N":" S"), "lat");
    label.style.top = (pos * 100) + "%";
    axes.append(label);
  }
  for (let n = -180; n <= 180; n += 30) {
    const pos = (180+n-x)/w;
    if (pos < 0 || pos > 1) continue;
    const label = node("span", degrees(n,n>0?" E":" W"), "lon");
    label.style.left = (pos * 100) + "%";
    axes.append(label);
  }
}

function makeTimeline() {
  for (const slider of [from, to]) {
    slider.min = earliest;
    slider.max = latest;
    slider.value = slider === from ? earliest : latest;
    slider.oninput = filter;
  }
  const step = Math.max(10, Math.ceil((latest-earliest)/100)*10);
  for (let year = earliest; year <= latest; year += step) {
    const tick = node("span", year);
    tick.style.left = percent(year);
    $("ticks").append(tick);
  }
}
function percent(year) {
  return 100 * (year-earliest) / Math.max(1,latest-earliest) + "%";
}
function clearFilters() {
  query.value = country.value = language.value = "";
  from.value = earliest;
  to.value = latest;
  Object.assign(view, {x:0, y:0, scale:1});
  position();
  filter();
}

function filter() {
  // Either thumb can cross the other, even after a single-year selection.
  const [lower, upper] = +from.value <= +to.value ? [from, to] : [to, from];
  lower.setAttribute("aria-label","Earliest study year");
  upper.setAttribute("aria-label","Latest study year");
  const nextTerms = searchTerms(query.value);
  if (terms.join(" ") !== nextTerms.join(" ")) {
    terms = nextTerms;
    hits.clear();
    if (terms.length) {
      for (const s of studies) hits.set(s, searchEntries(index.get(s), terms));
    }
  }
  const matches = studies.filter(s => s.year >= +lower.value && s.year <= +upper.value &&
    (!language.value || s.meta.languages.manuscripts.includes(language.value)) &&
    (!terms.length || hits.get(s).length));
  const selected = matches.filter(s => !country.value || s.meta.countries_modern.includes(country.value));
  if (sort.selectedIndex === 1) selected.reverse();
  if (sort.selectedIndex === 2) selected.sort((a,b) => a.meta.title.localeCompare(b.meta.title,"en"));
  $("count").textContent = selected.length === 1 ? "1 study" : selected.length + " studies";
  $("reset").hidden = !(country.value || language.value || query.value || +lower.value !== earliest || +upper.value !== latest);
  $("period").value = lower.value + " – " + upper.value;
  const bar = $("selection").style;
  bar.setProperty("--start", percent(lower.value));
  bar.setProperty("--end", percent(latest + earliest - Number(upper.value)));
  for (const [name, dot] of dots) {
    const n = matches.filter(s => s.meta.countries_modern.includes(name)).length;
    dot.title = name + " · " + n + (n === 1 ? " study" : " studies");
    dot.setAttribute("aria-label",dot.title);
    dot.setAttribute("aria-pressed", country.value === name);
    dot.classList.toggle("muted", !n);
    dot.disabled = !n && name !== country.value;
  }
  highlight([]);
  const list = $("results");
  list.replaceChildren();
  list.scrollTop = 0;
  for (const study of selected) {
    const {meta, year} = study;
    const found = hits.get(study);
    const row = link("", found ? resultPath(study, 0) : "#" + meta.slug, "record");
    const place = node("span", null, "place");
    const places = meta.countries_modern;
    const extra = places.length > 1 ? " +" + (places.length - 1) : "";
    place.title = places.join(", ");
    place.append(node("b", year), node("span", (country.value || places[0]) + extra));
    row.append(place, node("span", meta.title, "name"));
    if (found) {
      const excerpt = node("span",null,"preview");
      excerpt.append(node("b",found[0].label), markedText(found[0].text,terms,true));
      row.append(excerpt);
    }
    row.onmouseenter = row.onfocus = () => highlight(meta.countries_modern);
    row.onmouseleave = row.onblur = () => highlight([]);
    list.append(row);
  }
  if (!selected.length) {
    const empty = node("div", null, "empty");
    empty.append(node("p","No studies match these filters."), button("Clear filters", clearFilters));
    list.append(empty);
  }
}

function showSource(source, citation) {
  const ref = $("reference");
  const title = node("h2",source.id);
  title.id = "source-title";
  const dl = node("dl");
  for (const [name,value] of [
    ["Date",source.date],["Author",source.author_or_issuer],["Archive",source.repository],
    ["Cited at",citation?.locator],["Location",source.call_number_or_locator],["Inspection",source.inspection_level],
    ["Identifier",source.persistent_id],["Accessed",source.accessed_date],["Rights",source.license_status],
  ]) {
    if (!value) continue;
    const pair = node("div");
    pair.append(node("dt",name),node("dd",value));
    dl.append(pair);
  }
  ref.replaceChildren(title,node("h3",source.title),dl);
  if (citation?.note) ref.append(node("p",citation.note));
  for (const [name,path] of [["Open original",source.canonical_url],["Snapshot",source.snapshot_url],["PDF",source.pdf_url]]) {
    if (typeof path === "string" && /^https?:\/\//i.test(path)) ref.append(link(name + " ↗",path,"visit"));
  }
  if (source.notes) ref.append(node("p",source.notes));
  const copy = source.additional_copy;
  if (copy) {
    ref.append(node("h3","Additional copy"),node("p",copy.repository),node("p",copy.locator));
    ref.append(node("p",[copy.persistent_id,copy.accessed_date].filter(Boolean).join(" · ")));
    if (copy.notes) ref.append(node("p",copy.notes));
    if (/^https?:\/\//i.test(copy.canonical_url)) ref.append(link("Open copy ↗",copy.canonical_url,"visit"));
  }
  const anchor = document.activeElement;
  const top = anchor.getBoundingClientRect().top;
  $("drawer").showModal();
  // Keep the citation visible if the reading column narrows for the drawer.
  if (window.scrollY > 0) window.scrollBy(0,anchor.getBoundingClientRect().top - top);
  $("drawer").scrollTop = 0;
}

function comparison(study) {
  const table = node("section");
  const byID = new Map(study.sources.map(s => [s.id, s]));
  for (const claim of study.claims) {
    const row = node("section",null,"claim");
    row.dataset.claim = claim.id;
    const left = node("div"), right = node("div");
    left.append(node("h2","Reference account"),node("p",claim.mainstream_contrast));
    right.append(node("h2","Study’s assessment"),node("p",claim.statement));
    const tag = [claim.id, claim.core ? "Core" : "Non-core", claim.confidence_tier].join(" · ");
    right.append(node("small",tag));
    const bases = new Map((claim.baseline_sources || []).map(c => [c.source_id,c]));
    for (const id of claim.mainstream_contrast.match(/\bM\d{2,}\b/g) || []) {
      if (byID.has(id) && !bases.has(id)) bases.set(id, {source_id:id});
    }
    const cite = (side, refs, prefix="") => {
      if (!refs?.length) return;
      const controls = node("div",null,"references");
      if (prefix) controls.append(node("small",prefix));
      for (const ref of refs) {
        const s = byID.get(ref.source_id);
        const b = button(s.id, () => showSource(s,ref));
        b.title = s.title;
        controls.append(b);
      }
      side.append(controls);
    };
    cite(left,[...bases.values()]);
    cite(right,claim.supporting_sources);
    cite(right,claim.counter_or_nuance_sources,"Limits & context");
    row.append(left,right);
    table.append(row);
  }
  return table;
}

function bibliography(study) {
  const list = node("div",null,"citations");
  list.append(link("Read the annotated bibliography →","#"+study.meta.slug+"/notes","visit"));
  for (const s of study.sources) {
    const b = button("", () => showSource(s));
    b.dataset.source = s.id;
    const desc = node("span",s.title);
    desc.append(node("small",[s.repository,s.date].filter(Boolean).join(" · ")));
    b.append(node("b",s.id),desc,node("span","→"));
    list.append(b);
  }
  return list;
}

function documentView(id, sources = []) {
  const article = node("article", null, "article");
  article.append($(id).content.cloneNode(true));
  if (!sources.length) return article;
  const byID = new Map(sources.map(s => [s.id,s]));
  const walker = document.createTreeWalker(article, NodeFilter.SHOW_TEXT);
  const texts = [];
  while (walker.nextNode()) {
    const text = walker.currentNode;
    if (text.parentElement.closest("a,pre")) continue;
    if (text.parentElement.closest("code") && !/^\[?[MPS]\d{2,}(?:[ ,;–-].*)?\]?$/.test(text.data)) continue;
    texts.push(text);
  }
  for (const text of texts) {
    const parts = text.data.split(/(\b[MPS]\d{2,}\b)/g);
    if (parts.length === 1) continue;
    text.replaceWith(...parts.map(part => {
      const source = byID.get(part);
      if (!source) return part;
      const b = button(part, () => showSource(source), "inline-ref");
      b.title = source.title;
      return b;
    }));
  }
  return article;
}

function renderStudy(study, page) {
  const {meta, files, excerpts} = study;
  const base = "#" + meta.slug;
  const pdf = code => files[meta.slug + "-" + code + ".pdf"];
  const toolbar = node("div",null,"toolbar");
  const links = node("div",null,"links");
  const code = meta.languages.manuscripts.includes(language.value) ? language.value : "en";
  const paper = language.value ? names.of(code) + " PDF ↗" : "Paper (PDF) ↗";
  links.append(link(paper,pdf(code)),link("Review →",base+"/review"));
  toolbar.append(link(terms.length ? "← Results" : "← All studies","#atlas"),links);
  const line = node("div",null,"byline");
  line.append(node("span",meta.verification_status,"status"),node("span",meta.confidence_tier,"tier"));
  line.append(node("span",meta.countries_modern.join(" · "), "countries"));
  const tabs = node("nav",null,"tabs");
  tabs.setAttribute("aria-label","Study");
  const tab = page.startsWith("excerpt-") || page === "translations" ? "text" : page === "notes" ? "sources" : page;
  for (const [key,label] of [["claims","Claims"],["sources","Sources"],["text","Text & translations"]]) {
    const a = link(label, base+"/"+key);
    if (tab === key) a.setAttribute("aria-current","page");
    tabs.append(a);
  }
  const root = $("reader");
  root.append(toolbar,node("h1",meta.title),line,tabs);
  if (page === "claims") root.append(comparison(study));
  else if (page === "sources") root.append(bibliography(study));
  else if (page === "notes") root.append(documentView(meta.slug+"-notes",study.sources));
  else if (page === "review") root.append(documentView(meta.slug+"-review"));
  else {
    const box = node("div", null,"downloads");
    for (const lang of meta.languages.manuscripts) box.append(link(names.of(lang)+" PDF ↗",pdf(lang)));
    for (const [key,label] of [["text","Manuscript"],...excerpts.map(e => [e.id,e.file.replace(/\.md$/,"")])]) {
      const a = link(label,base+"/"+key);
      if (key === page) a.setAttribute("aria-current","page");
      box.append(a);
    }
    for (const [name,path] of Object.entries(files)) {
      if (!name.endsWith(".pdf")) box.append(link(name,path));
    }
    if (page === "translations") {
      root.append(box);
      return;
    }
    const article = documentView(meta.slug+"-"+page,study.sources);
    if (page === "text") article.querySelector("h1")?.remove();
    root.append(box,article);
  }
}

// Only the document and result position go into the fragment. Opening this
// link without a search still opens the right document.
function resultPath(study, n) {
  return "#" + study.meta.slug + "/" + hits.get(study)[n].page + "/hit-" + (n+1);
}

function focusResult(study, page, marker) {
  const results = hits.get(study);
  const n = Number(/^hit-(\d+)$/.exec(marker)?.[1]) - 1;
  const hit = results?.[n];
  if (!hit || hit.page !== page) return;
  const root = $("reader");
  const target = root.querySelector(hit.target);
  if (!target) return;
  const bar = node("nav",null,"findbar");
  bar.setAttribute("aria-label","Search within this study");
  const previous = (n+results.length-1) % results.length;
  const next = (n+1) % results.length;
  bar.append(node("span",study.year + " · " + hit.label + " · " + (n+1) + " of " + results.length));
  if (results.length > 1) {
    const controls = node("div",null,"links");
    controls.append(link("Previous",resultPath(study,previous)),link("Next",resultPath(study,next)));
    bar.append(controls);
  }
  const toolbar = root.querySelector(".toolbar");
  toolbar.classList.add("with-results");
  toolbar.append(bar);
  target.classList.add("match");
  const walker = document.createTreeWalker(target,NodeFilter.SHOW_TEXT);
  const textNodes = [];
  while (walker.nextNode()) {
    const text = walker.currentNode;
    const key = fold(text.data);
    if (terms.some(t => key.includes(t))) textNodes.push(text);
  }
  for (const text of textNodes) text.replaceWith(markedText(text.data,terms));
  // Summaries, shelf marks and other metadata may be outside the visible label.
  if (!textNodes.length) {
    const context = node("span",null,"preview");
    context.append(markedText(hit.text,terms,true));
    if (target.matches("h1")) target.after(context);
    else target.append(context);
  }
  if (!target.matches("button,a")) target.tabIndex = -1;
  target.focus({preventScroll:true});
  (target.querySelector("mark") || target).scrollIntoView({block:"center",inline:"nearest"});
}

function navigate() {
  const [id, page = "claims", marker] = location.hash.slice(1).split("/");
  const study = studies.find(s => s.meta.slug === id);
  const main = $("reader");
  if ($("drawer").open) $("drawer").close();
  main.replaceChildren();
  main.hidden = !study && id !== "method";
  $("atlas").hidden = !main.hidden;
  document.title = (study ? study.meta.title + " · " : id === "method" ? "Method · " : "") + "Hidden History";
  if (study) {
    const valid = ["claims","sources","notes","text","translations","review",...study.excerpts.map(e => e.id)];
    renderStudy(study,valid.includes(page) ? page : "claims");
  } else if (id === "method") {
    const toolbar = node("div",null,"toolbar");
    toolbar.append(link("← All studies","#atlas"),link("License","LICENSE.txt"));
    const intro = node("article",null,"article");
    intro.append(node("h2","Reading the atlas"),
      node("p","The timeline uses each study’s index year. The paper may cover a longer period. Select a marker or choose a present-day country to filter all studies associated with it. A study can be listed under several countries."),
      node("p","Search covers the study details, claims, source titles and locators, manuscripts, parallel texts and bibliographies. Terms can appear in different passages. Results open at a match. The PDF language filter selects studies with that edition and changes the paper link. PDF contents, review reports and attachments are outside the search."),
      node("p","The map uses Natural Earth label points for browsing. Zoom and drag to separate nearby markers. Data downloads the complete study index, claims and source records in JSON format."),
      node("p","Research and independent review were conducted by AI. No human has verified these findings. Consult the linked records and the review for the limits of each claim."));
    main.append(toolbar,intro,documentView("method"));
  }
  if (location.hash) (main.hidden ? $("count") : main).focus({preventScroll:true});
  window.scrollTo(0,0);
  if (study && marker) focusResult(study,page,marker);
}

makeMap();
makeTimeline();
query.oninput = country.onchange = language.onchange = sort.onchange = filter;
$("reset").onclick = clearFilters;
$("drawer").onclick = event => {
  const box = event.currentTarget.getBoundingClientRect();
  if (event.clientX < box.left || event.clientX > box.right ||
      event.clientY < box.top || event.clientY > box.bottom) event.currentTarget.close();
};
window.addEventListener("hashchange",navigate);
filter();
navigate();
