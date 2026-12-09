const $ = id => document.getElementById(id);
let MATS = [], LAST = null, PRESETS = [];
const DEFAULT = [["calcite", 35], ["dolomite", 25], ["quartz", 40]];

async function init() {
  MATS = (await (await fetch("/v1/materials")).json()).materials;
  DEFAULT.forEach(([m, p]) => addLayer(m, p));
  ["bed", "por", "flow"].forEach(i => $(i).addEventListener("input", hyd));
  hyd(); sum();
  const pr = (await (await fetch("/v1/presets")).json()).presets; PRESETS = pr;
  pr.forEach((p, i) => $("preset").add(new Option(p._meta.title, i)));
  $("preset").onchange = () => loadPreset(PRESETS[$("preset").value]);
  $("run").onclick = run; $("dlj").onclick = () => dl("geowater.json", JSON.stringify(LAST, null, 2), "application/json");
  $("dlc").onclick = () => dl("geowater.csv", toCsv(LAST.result), "text/csv");
}
function addLayer(mat, pct) {
  const d = document.createElement("div"); d.className = "layer";
  const s = document.createElement("select");
  MATS.forEach(m => { const o = new Option(`${m.name} (${m.formula})`, m.id); if (m.id === mat) o.selected = true; s.add(o); });
  const n = document.createElement("input"); n.type = "number"; n.value = pct; n.min = 0; n.max = 100; n.step = "any";
  const x = document.createElement("button"); x.textContent = "×"; x.className = "sec"; x.onclick = () => { d.remove(); sum(); };
  n.oninput = sum; d.append(s, n, x); $("layers").append(d);
  if ($("layers").children.length === 1 || !$("addbtn")) {
    if (!$("addbtn")) { const b = document.createElement("button"); b.id = "addbtn"; b.className = "sec"; b.textContent = "+ camada"; b.onclick = () => { addLayer(MATS[0].id, 0); sum(); }; $("layers").after(b); }
  }
}
function loadPreset(p) {
  if (!p) { $("presetnote").textContent = ""; return; }
  const q = p.request; $("layers").innerHTML = ""; q.bed.layers.forEach(l => addLayer(l.material, +(l.fraction * 100).toFixed(2)));
  $("bed").value = q.bed.volume_l; $("por").value = q.bed.porosity; $("flow").value = +q.flow_l_h.toFixed(4); $("hours").value = +q.hours.toFixed(2);
  $("temp").value = q.water.temperature_c; $("cells").value = q.cells; $("ph").value = q.water.pH;
  $("ca").value = (q.water.elements_mg_l || {}).Ca || 0; $("mg").value = (q.water.elements_mg_l || {}).Mg || 0; $("ipco2").value = q.water.initial_log_pco2;
  $("co2").value = q.co2.mode; if (q.co2.log_pco2 != null) $("pco2").value = q.co2.log_pco2;
  $("kin").value = q.kinetics.enabled ? "kin" : "eq";
  if (q.kinetics.enabled) { $("grain").value = q.kinetics.grain_diameter_mm; $("rough").value = q.kinetics.roughness; $("cmodel").value = q.kinetics.calcite_model || "pwp"; $("dform").value = q.kinetics.dolomite_form || "sedimentary"; }
  $("presetnote").textContent = p._meta.note; sum(); hyd();
}
function layers() { return [...document.querySelectorAll(".layer")].map(d => ({ material: d.children[0].value, fraction: +d.children[1].value / 100 })); }
function sum() { const t = layers().reduce((a, l) => a + l.fraction, 0) * 100; $("sum").textContent = `Soma: ${t.toFixed(1)}% (deve ser 100%)`; $("sum").className = "sum" + (Math.abs(t - 100) > 1e-6 ? " bad" : ""); }
async function hyd() {
  const r = await fetch("/v1/hydraulics", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ bed_volume_l: +$("bed").value, porosity: +$("por").value, flow_l_h: +$("flow").value }) });
  if (!r.ok) { $("hyd").textContent = ""; return; }
  const h = await r.json();
  $("hyd").textContent = `Tempo de residência ideal: ${h.residence_time_h.toFixed(2)} h · produção nominal: ${h.nominal_production_l_day.toFixed(1)} L/dia (contínua, saturado)`;
}
function request() {
  const el = {}; if (+$("ca").value > 0) el.Ca = +$("ca").value; if (+$("mg").value > 0) el.Mg = +$("mg").value;
  const open = $("co2").value === "open";
  return {
    mode: "column",
    water: { pH: +$("ph").value, temperature_c: +$("temp").value, elements_mg_l: el, initial_log_pco2: +$("ipco2").value, origin: "informado no Studio (nao medido)" },
    bed: { volume_l: +$("bed").value, porosity: +$("por").value, layers: layers() },
    flow_l_h: +$("flow").value, hours: +$("hours").value, cells: +$("cells").value,
    co2: open ? { mode: "open", log_pco2: +$("pco2").value } : { mode: "closed" },
    kinetics: $("kin").value === "kin" ? { enabled: true, grain_diameter_mm: +$("grain").value, roughness: +$("rough").value, calcite_model: $("cmodel").value, dolomite_form: $("dform").value } : { enabled: false },
    database_id: "phreeqc.dat"
  };
}
async function run() {
  $("msg").className = "msg"; $("msg").textContent = "Executando no motor PHREEQC..."; $("run").disabled = true;
  try {
    const r = await fetch("/v1/simulations", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(request()) });
    const rec = await r.json(); LAST = rec; const res = rec.result;
    if (!res.status.startsWith("completed")) {
      $("msg").className = "msg bad"; $("msg").textContent = `${res.status}: ${JSON.stringify(res.error.detail)}`; $("out").hidden = true; return;
    }
    $("msg").textContent = `Simulação ${rec.id} concluída.`; render(res);
  } catch (e) { $("msg").className = "msg bad"; $("msg").textContent = String(e); }
  finally { $("run").disabled = false; }
}
const f = (v, d = 2) => v == null ? "n/d" : (+v).toFixed(d);
function render(res) {
  $("out").hidden = false; const s = res.series, last = s[s.length - 1];
  $("kpis").innerHTML = [["pH saída", f(last.outlet.pH)], ["Ca (mg/L)", f(last.totals_mg_l.Ca)], ["Mg (mg/L)", f(last.totals_mg_l.Mg)],
    ["Alcalinidade (mg/L CaCO₃)", f(last.outlet.alkalinity_mg_l_as_caco3)], ["SI calcita", f(last.saturation_indices.Calcite)],
    ["Residência (h)", f(res.hydraulics.residence_time_h)], ["Desbalanço carga (%)", f(last.outlet.charge_balance_pct, 1)]]
    .map(([k, v]) => `<div class="kpi"><b>${v}</b><span>${k}</span></div>`).join("");
  $("charts").innerHTML = "";
  chart("pH na saída", s.map(p => [p.time_h, p.outlet.pH]), "h");
  chart("Ca (mg/L)", s.map(p => [p.time_h, p.totals_mg_l.Ca]), "h");
  chart("Mg (mg/L)", s.map(p => [p.time_h, p.totals_mg_l.Mg]), "h");
  chart("Alcalinidade (mg/L CaCO₃)", s.map(p => [p.time_h, p.outlet.alkalinity_mg_l_as_caco3]), "h");
  chart("SI calcita", s.map(p => [p.time_h, p.saturation_indices.Calcite]), "h");
  const rem = Object.keys(last.remaining_moles_per_kgw_cell_sum)[0];
  if (rem) chart(`Massa restante de ${rem} (mol/kg água, soma das células)`, s.map(p => [p.time_h, p.remaining_moles_per_kgw_cell_sum[rem]]), "h");
  $("warn").innerHTML = res.warnings.map(w => `<li>${w}</li>`).join("");
  $("prov").textContent = JSON.stringify(res.provenance, (k, v) => k === "unit_conversions" ? undefined : v, 2);
}
function chart(title, pts, xl) {
  pts = pts.filter(p => p[1] != null && isFinite(p[1])); if (!pts.length) return;
  const W = 420, H = 230, m = { l: 52, r: 12, t: 28, b: 34 };
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  let x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  if (y0 === y1) { y0 -= Math.abs(y0) * .05 || .5; y1 += Math.abs(y1) * .05 || .5; }
  const X = v => m.l + (v - x0) / ((x1 - x0) || 1) * (W - m.l - m.r), Y = v => H - m.b - (v - y0) / (y1 - y0) * (H - m.t - m.b);
  const d = pts.map((p, i) => `${i ? "L" : "M"}${X(p[0]).toFixed(1)},${Y(p[1]).toFixed(1)}`).join("");
  let g = "";
  for (let i = 0; i <= 4; i++) { const v = y0 + (y1 - y0) * i / 4; g += `<line x1="${m.l}" x2="${W - m.r}" y1="${Y(v)}" y2="${Y(v)}" stroke="#26364a"/><text x="${m.l - 6}" y="${Y(v) + 4}" fill="#8da2b5" font-size="10" text-anchor="end">${(+v.toPrecision(3))}</text>`; }
  for (let i = 0; i <= 4; i++) { const v = x0 + (x1 - x0) * i / 4; g += `<text x="${X(v)}" y="${H - 12}" fill="#8da2b5" font-size="10" text-anchor="middle">${(+v.toPrecision(3))}</text>`; }
  const svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${title}"><text x="${m.l}" y="16" fill="#e6edf3" font-size="12">${title}</text>${g}<path d="${d}" fill="none" stroke="#3fb6a8" stroke-width="2"/><text x="${W - m.r}" y="${H - 2}" fill="#8da2b5" font-size="10" text-anchor="end">tempo (${xl}) · simulado</text></svg>`;
  $("charts").insertAdjacentHTML("beforeend", svg);
}
function toCsv(res) {
  const rows = [["time_h", "pore_volumes", "pH", "alk_mg_l_caco3", "Ca_mg_l", "Mg_mg_l", "SI_calcite", "SI_dolomite", "charge_balance_pct", "origin"]];
  res.series.forEach(p => rows.push([p.time_h, p.pore_volumes, p.outlet.pH, p.outlet.alkalinity_mg_l_as_caco3, p.totals_mg_l.Ca, p.totals_mg_l.Mg, p.saturation_indices.Calcite, p.saturation_indices.Dolomite, p.outlet.charge_balance_pct, "simulated"]));
  return rows.map(r => r.map(v => v == null ? "" : v).join(",")).join("\n");
}
function dl(name, text, type) { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type })); a.download = name; a.click(); }
init();
