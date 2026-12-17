// E-B1-03 viewer: browse the sampled pages, record label issues, export them as CSV.
// Data come from data/<dataset>.js (window.EB103[key]); issues are kept in localStorage.
(function () {
  "use strict";
  const DATA = window.EB103 || {};
  const KEYS = ["publaynet", "docbank", "doclaynet", "m6doc", "d4la"].filter(k => DATA[k]);
  const TYPES = ["wrong_class", "loose_box", "cut_box", "missing_box", "spurious_box", "should_split", "should_merge", "duplicate", "other"];
  const STORE = "eb103-v1";
  const $ = id => document.getElementById(id);
  let st = JSON.parse(localStorage.getItem(STORE) || "{}");
  st.issues = st.issues || [];       // {ds, rank, page_id, box_no, ann_id, cls, type, correct, note}
  st.reviewed = st.reviewed || {};   // "ds:rank" -> true
  st.pos = st.pos || {};             // ds -> rank
  let ds = st.ds && DATA[st.ds] ? st.ds : KEYS[0];
  let sel = null, hidden = new Set();
  const save = () => localStorage.setItem(STORE, JSON.stringify(st));

  if (!KEYS.length) { document.body.innerHTML = "<p style='padding:20px'>No data/*.js found next to index.html.</p>"; return; }
  KEYS.forEach(k => $("ds").add(new Option(`${DATA[k].dataset} (${DATA[k].split}, ${DATA[k].pages.length} pages)`, k)));
  TYPES.forEach((t, i) => $("itype").add(new Option(`${i + 1} ${t}`, t)));

  const D = () => DATA[ds];
  const page = () => D().pages[st.pos[ds] || 0];
  const pkey = () => `${ds}:${page().rank}`;

  function render() {
    const d = D(), p = page();
    $("ds").value = ds;
    $("pos").textContent = `${p.rank + 1} / ${d.pages.length}`;
    $("reviewed").checked = !!st.reviewed[pkey()];
    $("meta").textContent = `page_id ${p.page_id} · ${p.file} · ${p.boxes.length} boxes · ${p.w}×${p.h}`;
    $("note-synth").hidden = !d.synthetic_image;
    const cc = $("cclass"); cc.length = 1; d.classes.forEach(c => cc.add(new Option(c, c)));
    const img = $("page");
    img.onload = () => draw();
    img.src = p.img;
    if (img.complete) draw();
    legend(); listIssues(); progress();
  }

  function draw() {
    const d = D(), p = page(), img = $("page"), svg = $("ov");
    const W = img.naturalWidth, H = img.naturalHeight;
    const sx = W / p.w, sy = H / p.h;   // annotation coordinates are in the json's page size
    svg.setAttribute("width", W); svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    const fill = $("fill").value / 100, labels = $("labels").checked;
    const flagged = new Set(st.issues.filter(i => i.ds === ds && i.rank === p.rank && i.box_no !== "").map(i => +i.box_no));
    let html = "";
    p.boxes.forEach((b, k) => {
      const [x, y, w, h, c] = b;
      if (hidden.has(c)) return;
      const col = d.colors[c];
      const cls = (sel === k ? "sel " : "") + (flagged.has(k) ? "flag" : "");
      html += `<rect data-k="${k}" class="${cls}" x="${x * sx}" y="${y * sy}" width="${Math.max(w * sx, 1)}" height="${Math.max(h * sy, 1)}" stroke="${col}" fill="${col}" fill-opacity="${fill}"><title>${k} ${d.classes[c]}</title></rect>`;
      if (labels) html += `<text x="${x * sx + 2}" y="${Math.max(y * sy - 3, 11)}" fill="${col}">${k} ${esc(d.classes[c])}</text>`;
    });
    svg.innerHTML = html;
    svg.querySelectorAll("rect").forEach(r => r.addEventListener("click", e => { select(+r.dataset.k); e.stopPropagation(); }));
  }

  function select(k) {
    sel = k;
    const d = D(), b = page().boxes[k];
    $("sel").innerHTML = k === null ? "Click a box." :
      `box_no <b>${k}</b> · ann_id ${b[5]} · <b>${esc(d.classes[b[4]])}</b><br>x ${b[0]}, y ${b[1]}, w ${b[2]}, h ${b[3]}`;
    draw();
  }

  function addIssue(noBox) {
    const p = page(), d = D();
    if (!noBox && sel === null) { alert("Select a box first, or use 'Missing box'."); return; }
    const type = noBox ? "missing_box" : $("itype").value;
    const b = noBox ? null : p.boxes[sel];
    st.issues.push({ ds, rank: p.rank, page_id: p.page_id, box_no: noBox ? "" : sel, ann_id: noBox ? "" : b[5],
                     cls: noBox ? "" : d.classes[b[4]], type, correct: type === "wrong_class" ? $("cclass").value : "",
                     note: $("inote").value });
    $("inote").value = "";
    st.reviewed[pkey()] = true;
    save(); listIssues(); progress(); draw(); $("reviewed").checked = true;
  }

  function listIssues() {
    const p = page(), ol = $("issues");
    ol.innerHTML = "";
    st.issues.forEach((i, n) => {
      if (i.ds !== ds || i.rank !== p.rank) return;
      const li = document.createElement("li");
      li.textContent = `${i.box_no === "" ? "(no box)" : "box " + i.box_no + " " + i.cls}: ${i.type}${i.correct ? " → " + i.correct : ""}${i.note ? " — " + i.note : ""}`;
      const del = document.createElement("button"); del.textContent = "×"; del.title = "Remove";
      del.onclick = () => { st.issues.splice(n, 1); save(); listIssues(); progress(); draw(); };
      li.appendChild(del); ol.appendChild(li);
    });
  }

  function legend() {
    const d = D(), used = new Set(page().boxes.map(b => b[4]));
    $("legend").innerHTML = d.classes.map((c, i) => used.has(i) ?
      `<span data-i="${i}" class="${hidden.has(i) ? "off" : ""}" style="background:${d.colors[i]}">${esc(c)}</span>` : "").join("");
    $("legend").querySelectorAll("span").forEach(s => s.onclick = () => {
      const i = +s.dataset.i; hidden.has(i) ? hidden.delete(i) : hidden.add(i); legend(); draw(); });
  }

  function progress() {
    const n = Object.keys(st.reviewed).filter(k => k.startsWith(ds + ":") && st.reviewed[k]).length;
    const ni = st.issues.filter(i => i.ds === ds).length;
    $("progress").textContent = `${n} / ${D().pages.length} reviewed · ${ni} issues`;
  }

  function go(delta) {
    const n = D().pages.length;
    st.pos[ds] = Math.min(n - 1, Math.max(0, (st.pos[ds] || 0) + delta));
    sel = null; select(null); save(); render();
  }

  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const csvq = v => { v = String(v ?? ""); return /[",\n]/.test(v) ? `"${v.replace(/"/g, '""')}"` : v; };
  function download(name, text) {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([text], { type: "text/csv" })); a.download = name; a.click();
  }
  function exportCsv() {
    const rows = [["dataset", "rank", "page_id", "box_no", "ann_id", "class", "issue_type", "correct_class", "note"]];
    st.issues.forEach(i => rows.push([i.ds, i.rank, i.page_id, i.box_no, i.ann_id, i.cls, i.type, i.correct, i.note]));
    download("issues.csv", rows.map(r => r.map(csvq).join(",")).join("\n") + "\n");
    const pr = [["dataset", "rank", "page_id", "file", "n_boxes", "reviewed", "n_issues", "note"]];
    KEYS.forEach(k => DATA[k].pages.forEach(p => {
      const ni = st.issues.filter(i => i.ds === k && i.rank === p.rank).length;
      pr.push([k, p.rank, p.page_id, p.file, p.boxes.length, st.reviewed[`${k}:${p.rank}`] ? "y" : "", ni, ""]);
    }));
    setTimeout(() => download("pages.csv", pr.map(r => r.map(csvq).join(",")).join("\n") + "\n"), 400);
  }
  function parseCsv(text) {
    const out = []; let row = [], f = "", q = false;
    for (let i = 0; i < text.length; i++) {
      const c = text[i];
      if (q) { if (c === '"' && text[i + 1] === '"') { f += '"'; i++; } else if (c === '"') q = false; else f += c; }
      else if (c === '"') q = true; else if (c === ",") { row.push(f); f = ""; }
      else if (c === "\n") { row.push(f); out.push(row); row = []; f = ""; } else if (c !== "\r") f += c;
    }
    if (f || row.length) { row.push(f); out.push(row); }
    return out;
  }
  function importCsv(file) {
    file.text().then(t => {
      const rows = parseCsv(t), h = rows.shift();
      if (!h || h[0] !== "dataset" || h[6] !== "issue_type") { alert("Not an issues.csv export."); return; }
      if (!confirm(`Replace the ${st.issues.length} stored issues with ${rows.length} from the file?`)) return;
      st.issues = rows.filter(r => r.length >= 9).map(r => ({ ds: r[0], rank: +r[1], page_id: r[2], box_no: r[3] === "" ? "" : +r[3],
        ann_id: r[4], cls: r[5], type: r[6], correct: r[7], note: r[8] }));
      st.issues.forEach(i => st.reviewed[`${i.ds}:${i.rank}`] = true);
      save(); render();
    });
  }

  $("ds").onchange = e => { ds = e.target.value; st.ds = ds; hidden.clear(); sel = null; save(); select(null); render(); };
  $("prev").onclick = () => go(-1);
  $("next").onclick = () => go(1);
  $("reviewed").onchange = e => { st.reviewed[pkey()] = e.target.checked; save(); progress(); };
  $("labels").onchange = draw; $("fill").oninput = draw;
  $("add").onclick = () => addIssue(false);
  $("missing").onclick = () => addIssue(true);
  $("export").onclick = exportCsv;
  $("import").onchange = e => e.target.files[0] && importCsv(e.target.files[0]);
  $("stage").addEventListener("click", () => select(null));
  document.addEventListener("keydown", e => {
    if (e.target.tagName === "INPUT" && e.target.type === "text") return;
    if (e.key === "ArrowRight") go(1);
    else if (e.key === "ArrowLeft") go(-1);
    else if (/^[1-9]$/.test(e.key)) {
      const t = TYPES[+e.key - 1];
      $("itype").value = t;
      if (t === "wrong_class") $("cclass").focus();          // pick the class, then "Add issue"
      else if (t === "missing_box") addIssue(true);
      else if (sel !== null) addIssue(false);
    }
  });
  select(null); render();
})();
