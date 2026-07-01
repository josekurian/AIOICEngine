let NAV = [];
let APIS = [];
let state = {
  activePage: "dashboard",
  activeApiId: null,
  apiBaseUrl: localStorage.getItem("aioic.apiBaseUrl") || "http://localhost:8099"
};

const $ = (id) => document.getElementById(id);
const pretty = (obj) => JSON.stringify(obj, null, 2);

async function boot() {
  const [nav, apis] = await Promise.all([
    fetch("assets/data/navigation.json").then(r => r.json()),
    fetch("assets/data/api-catalog.json").then(r => r.json())
  ]);
  NAV = nav; APIS = apis;
  $("apiBaseUrl").value = state.apiBaseUrl;
  $("saveBaseUrl").onclick = () => {
    state.apiBaseUrl = $("apiBaseUrl").value.trim().replace(/\/$/, "");
    localStorage.setItem("aioic.apiBaseUrl", state.apiBaseUrl);
    toast("Base URL saved");
  };
  $("navSearch").oninput = renderNav;
  renderNav();
  route("dashboard");
}

function toast(msg) {
  const el = document.createElement("div");
  el.textContent = msg;
  el.style.position = "fixed";
  el.style.right = "22px";
  el.style.bottom = "22px";
  el.style.background = "#111827";
  el.style.color = "white";
  el.style.padding = "12px 16px";
  el.style.borderRadius = "12px";
  el.style.zIndex = 99;
  document.body.appendChild(el);
  setTimeout(() => el.remove(), 1800);
}

function renderNav() {
  const q = ($("navSearch").value || "").toLowerCase();
  const nav = $("sideNav");
  nav.innerHTML = "";
  NAV.forEach(section => {
    const items = section.items.filter(item => !q || item.label.toLowerCase().includes(q) || (item.submenus||[]).some(s => s.toLowerCase().includes(q)));
    if (!items.length) return;
    const wrap = document.createElement("div");
    wrap.className = "nav-section";
    wrap.innerHTML = `<div class="nav-title">${section.section}</div>`;
    items.forEach(item => {
      const btn = document.createElement("button");
      btn.className = "nav-btn" + (state.activePage === item.id ? " active" : "");
      const count = item.apis ? item.apis.length : (item.submenus ? item.submenus.length : "");
      btn.innerHTML = `<span class="left"><span>${item.icon || "•"}</span><span class="label">${item.label}</span></span>${count ? `<span class="pill">${count}</span>` : ""}`;
      btn.onclick = () => route(item.id);
      wrap.appendChild(btn);
      if (state.activePage === item.id && item.submenus) {
        const sub = document.createElement("div");
        sub.className = "submenu";
        sub.innerHTML = item.submenus.map(x => `• ${x}`).join("<br>");
        wrap.appendChild(sub);
      }
    });
    nav.appendChild(wrap);
  });
}

function setTitle(title, subtitle) {
  $("pageTitle").textContent = title;
  $("pageSubtitle").textContent = subtitle || "";
  renderNav();
}

function route(id) {
  state.activePage = id;
  const item = findNavItem(id);
  if (id === "dashboard") return renderDashboard();
  if (id === "test-console") return renderTestConsole();
  if (id === "api-docs") return renderApiDocs();
  if (id === "settings") return renderSettings();
  if (item?.type === "module") return renderModulePage(item);
  if (item?.type === "workspace") return renderWorkspacePage(item);
  if (item?.type === "engine") return renderEnginePage(item);
  if (id === "observability" || id === "approvals") return renderWorkspacePage(item);
  renderDashboard();
}

function findNavItem(id) {
  for (const section of NAV) for (const item of section.items) if (item.id === id) return item;
}

function apisByIds(ids=[]) { return ids.map(id => APIS.find(a => a.id === id)).filter(Boolean); }

function renderDashboard() {
  setTitle("AIOICEngine Dashboard", "Central frontend to test HCM, Payroll, Benefits, OIC recipe, workspace, RAG, memory, and agent APIs.");
  const content = $("content");
  const moduleCount = NAV.flatMap(s => s.items).filter(i => i.type === "module").length;
  const apiCount = APIS.length;
  const groups = [...new Set(APIS.map(a => a.group))].length;
  content.innerHTML = `
    <div class="grid">
      <div class="card stat"><span class="badge">HCM Modules</span><div class="num">${moduleCount}</div><p>Core HR, Payroll, Benefits, Talent, Recruiting, Learning, Time, Security and Reporting.</p></div>
      <div class="card stat"><span class="badge success">APIs</span><div class="num">${apiCount}</div><p>Mock-testable endpoint definitions with request and response samples.</p></div>
      <div class="card stat"><span class="badge warn">Groups</span><div class="num">${groups}</div><p>AI engines, workspace agents, OIC tools, inbound/outbound templates.</p></div>
      <div class="card stat"><span class="badge danger">Guardrails</span><div class="num">ON</div><p>Human approval and rules engine patterns for write-risk actions.</p></div>
      <div class="card wide"><h3>End-to-end automation flow</h3><div class="timeline">
        ${["Choose module or recipe", "Review API documentation", "Edit sample payload", "Run against mock or real endpoint", "Inspect result, exceptions, approvals, and audit trail"].map((x,i)=>`<div class="step"><div class="step-num">${i+1}</div><div><strong>${x}</strong><p>${stepDesc(i)}</p></div></div>`).join("")}
      </div></div>
      <div class="card side"><h3>Quick actions</h3><p>Start with the API Test Console, or open Payroll Workspace pages to test HCM Extract, Fast Formula, BIP, inbound, and outbound flows.</p><div class="btn-row"><button class="btn" onclick="route('test-console')">Open Test Console</button><button class="btn ghost" onclick="route('api-docs')">View API Docs</button></div><div class="notice">For real OIC testing, set the API Base URL to your wrapper endpoint host or gateway. The included Python server supports mock mode.</div></div>
      <div class="card full"><h3>API groups</h3><div class="chips">${[...new Set(APIS.map(a => a.group))].map(g => `<span class="chip">${g}</span>`).join("")}</div></div>
    </div>`;
}
function stepDesc(i) { return ["Left navigation organizes AI engines, HCM modules, workspace tools, and operations.","Docs are generated from api-catalog.json and include test samples.","Payloads are editable JSON so architects can test real scenarios quickly.","Use the included mock server or route calls to OIC/API Gateway.","Responses are captured for troubleshooting, governance, and replay."][i]; }

function renderModulePage(item) {
  setTitle(item.label, `HCM module workspace with sub-menus, APIs, recipes, test patterns, and configuration notes.`);
  const likely = mapModuleApis(item.id);
  $("content").innerHTML = `
    <div class="grid">
      <div class="card full module-header"><div class="module-icon">${item.icon}</div><div><h3>${item.label}</h3><p>${moduleDescription(item.id)}</p><div class="chips">${(item.submenus||[]).map(s=>`<span class="chip">${s}</span>`).join("")}</div></div></div>
      <div class="card wide"><h3>Recommended automation tabs</h3>${tabs(["Overview","APIs","Recipes","Testing","Governance"], [moduleOverview(item), apiListHtml(likely), recipeNotes(item), testingNotes(item), governanceNotes(item)])}</div>
      <div class="card side"><h3>Configuration checklist</h3>${configChecklist(item.id)}</div>
    </div>`;
}

function renderWorkspacePage(item) {
  setTitle(item.label, `Workspace page for testing ${item.label} APIs, docs, payloads, and AI automation actions.`);
  const selectedApis = apisByIds(item.apis || []);
  $("content").innerHTML = `
    <div class="grid">
      <div class="card full module-header"><div class="module-icon">${item.icon}</div><div><h3>${item.label}</h3><p>${workspaceDescription(item.id)}</p></div></div>
      <div class="card wide"><h3>Workspace tabs</h3>${tabs(["Overview","API Tester","Request Samples","Implementation Notes"], [workspaceOverview(item), apiListHtml(selectedApis), requestSampleHtml(selectedApis), implementationNotes(item)])}</div>
      <div class="card side"><h3>Runbook</h3>${runbookFor(item.id)}</div>
    </div>`;
}

function renderEnginePage(item) {
  setTitle(item.label, `AI engine page for ${item.label} API testing, rule execution, agent orchestration, and memory/RAG operations.`);
  const selectedApis = apisByIds(item.apis || []);
  $("content").innerHTML = `
    <div class="grid">
      <div class="card full module-header"><div class="module-icon">${item.icon}</div><div><h3>${item.label}</h3><p>${engineDescription(item.id)}</p></div></div>
      <div class="card wide"><h3>Engine tabs</h3>${tabs(["Overview","APIs","Samples"], [engineOverview(item), apiListHtml(selectedApis), requestSampleHtml(selectedApis)])}</div>
      <div class="card side"><h3>Recommended use</h3><p>${engineUse(item.id)}</p></div>
    </div>`;
}

function tabs(labels, contents) {
  const id = `tabs_${Math.random().toString(36).slice(2)}`;
  setTimeout(() => initTabs(id), 0);
  return `<div id="${id}"><div class="tabs">${labels.map((l,i)=>`<button class="tab ${i===0?'active':''}" data-tab="${i}">${l}</button>`).join("")}</div><div class="tab-content">${contents.map((c,i)=>`<div class="tab-panel" data-panel="${i}" style="display:${i===0?'block':'none'}">${c}</div>`).join("")}</div></div>`;
}
function initTabs(id) {
  const root = document.getElementById(id); if (!root) return;
  root.querySelectorAll(".tab").forEach(btn => btn.onclick = () => {
    root.querySelectorAll(".tab").forEach(b => b.classList.remove("active"));
    root.querySelectorAll(".tab-panel").forEach(p => p.style.display = "none");
    btn.classList.add("active");
    root.querySelector(`[data-panel="${btn.dataset.tab}"]`).style.display = "block";
  });
}

function apiListHtml(list) {
  if (!list.length) list = APIS.slice(0, 6);
  return `<div class="api-list">${list.map(api => `<div class="api-row" onclick="openApiInConsole('${api.id}')"><span class="method ${api.method}">${api.method}</span><div style="flex:1"><div class="api-title">${api.title}</div><div class="path">${api.path}</div><div class="api-desc">${api.description}</div></div></div>`).join("")}</div>`;
}
window.openApiInConsole = function(id) { state.activeApiId = id; route("test-console"); };

function requestSampleHtml(list) {
  if (!list.length) list = APIS.slice(0, 3);
  return list.map(api => `<div class="doc-section"><h3>${api.title}</h3><div class="kv"><div>Method</div><div>${api.method}</div><div>Path</div><div><code>${api.path}</code></div></div><h4>Request</h4><pre class="code">${escapeHtml(pretty(api.request))}</pre><h4>Response</h4><pre class="code">${escapeHtml(pretty(api.response))}</pre></div>`).join("");
}
function escapeHtml(s) { return s.replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c])); }

function renderTestConsole() {
  setTitle("API Test Console", "Select any AIOICEngine API, edit the request JSON, and run against mock or real endpoint.");
  const defaultApi = APIS.find(a => a.id === state.activeApiId) || APIS[0];
  $("content").innerHTML = `
    <div class="grid"><div class="card full"><div class="form-grid"><div>
      <div class="form-row"><label>API</label><select id="apiSelect">${APIS.map(a=>`<option value="${a.id}" ${a.id===defaultApi.id?'selected':''}>${a.group} · ${a.method} ${a.path}</option>`).join("")}</select></div>
      <div class="form-row"><label>Request JSON</label><textarea id="requestBody" class="code">${escapeHtml(pretty(defaultApi.request))}</textarea></div>
      <div class="btn-row"><button id="runApi" class="btn">Run API</button><button id="copyCurl" class="btn ghost">Copy curl</button><button id="resetPayload" class="btn secondary">Reset sample</button></div>
      </div><div>
      <div class="form-row"><label>Selected Endpoint</label><input id="endpointPreview" readonly value="${defaultApi.method} ${defaultApi.path}" /></div>
      <div class="form-row"><label>Response</label><pre id="responseBox" class="code">Ready.</pre></div>
      <div id="apiHelp" class="notice">${defaultApi.description}</div>
    </div></div></div></div>`;
  const select = $("apiSelect");
  select.onchange = () => loadApiIntoConsole(select.value);
  $("runApi").onclick = runSelectedApi;
  $("copyCurl").onclick = copyCurl;
  $("resetPayload").onclick = () => loadApiIntoConsole(select.value);
}
function loadApiIntoConsole(id) {
  const api = APIS.find(a => a.id === id);
  state.activeApiId = id;
  $("requestBody").value = pretty(api.request);
  $("endpointPreview").value = `${api.method} ${api.path}`;
  $("apiHelp").textContent = api.description;
}
async function runSelectedApi() {
  const api = APIS.find(a => a.id === $("apiSelect").value);
  let body;
  try { body = JSON.parse($("requestBody").value || "{}"); } catch(e) { $("responseBox").textContent = `Invalid JSON: ${e.message}`; return; }
  const url = state.apiBaseUrl + api.path.replace("{flowInstanceId}", body.flowInstanceId || "300100987654321");
  $("responseBox").textContent = `Calling ${api.method} ${url} ...`;
  try {
    const opts = { method: api.method, headers: {"Content-Type":"application/json", "X-AIOICEngine-Frontend":"true"} };
    if (api.method !== "GET") opts.body = JSON.stringify(body);
    const res = await fetch(url, opts);
    const text = await res.text();
    let out; try { out = JSON.parse(text); } catch { out = text; }
    $("responseBox").textContent = pretty({ httpStatus: res.status, body: out });
  } catch(e) {
    $("responseBox").textContent = `Request failed: ${e.message}\n\nTip: Start the mock server with ./run_frontend.sh, or set API Base URL to your real gateway/OIC wrapper.`;
  }
}
function copyCurl() {
  const api = APIS.find(a => a.id === $("apiSelect").value);
  const url = state.apiBaseUrl + api.path;
  const body = $("requestBody").value;
  const curl = api.method === "GET" ? `curl -X GET '${url}'` : `curl -X ${api.method} '${url}' \\\n  -H 'Content-Type: application/json' \\\n  -d '${body.replace(/'/g,"'\\''")}'`;
  navigator.clipboard.writeText(curl); toast("curl copied");
}

function renderApiDocs() {
  setTitle("API Documentation", "Detailed endpoint reference with request/response samples generated from the local API catalog.");
  const groups = [...new Set(APIS.map(a => a.group))];
  $("content").innerHTML = `<div class="grid"><div class="card full"><h3>Endpoint Reference</h3>${groups.map(g => `<div class="doc-section"><h3>${g}</h3>${requestSampleHtml(APIS.filter(a => a.group === g))}</div>`).join("")}</div></div>`;
}
function renderSettings() {
  setTitle("Settings", "Configure mock mode, real API base URL, security headers, and test defaults.");
  $("content").innerHTML = `<div class="grid"><div class="card wide"><h3>Runtime settings</h3><p>API Base URL is stored in browser local storage. Use mock mode for local validation, then point to your API Gateway or OIC REST wrapper for integration tests.</p><pre class="code">Mock server: http://localhost:8099\nReal gateway: https://your-gateway.example.com\nOIC wrapper: https://your-oic-host/ic/api/integration/v1/flows/rest/...</pre></div><div class="card side"><h3>Headers to add later</h3><div class="chips"><span class="chip">Authorization: Bearer</span><span class="chip">x-request-id</span><span class="chip">x-correlation-id</span><span class="chip">x-tenant-id</span></div></div></div>`;
}

function mapModuleApis(id) {
  if (id.includes("payroll")) return apisByIds(["payroll-run","workspace-run","build-extract-submit","formula-validate","outbound-reconcile"]);
  if (id.includes("benefits")) return apisByIds(["benefits-run","outbound-transform","inbound-ack-process","approval-create"]);
  if (id.includes("security")) return apisByIds(["rules-evaluate","approval-create","observability-root-cause"]);
  if (id.includes("reporting")) return apisByIds(["bip-run-report","bip-deliver-report","rag-query"]);
  if (id.includes("absence") || id.includes("time")) return apisByIds(["hcm-run","payroll-run","outbound-transform"]);
  return apisByIds(["hcm-run","rag-query","kg-search","testing-run-suite"]);
}
function moduleDescription(id) {
  const descriptions = {
    "hcm-core-hr":"Master worker and assignment data automation patterns for worker delta sync, employee 360, and downstream HCM integrations.",
    "hcm-payroll":"Payroll recipes, HCM Extracts, Fast Formulas, BIP reports, HDL loads, reconciliation, and flow monitoring.",
    "hcm-benefits":"Open enrollment readiness, carrier extracts, acknowledgements, life-event audit, and payroll deduction reconciliation.",
    "hcm-security":"Role, data security, privilege, masking, and approval governance for sensitive HCM automation.",
    "hcm-reporting":"OTBI, BI Publisher, HCM Extracts, analytics delivery, and executive summary generation."
  };
  return descriptions[id] || "Module-focused page for HCM automation APIs, OIC integration templates, AI agents, testing, RAG, and governance.";
}
function configChecklist(id) { return `<ul><li>Confirm Fusion HCM roles and data security.</li><li>Configure OIC connections and credentials.</li><li>Load module-specific lookup mappings.</li><li>Enable RAG source documents and runbooks.</li><li>Run smoke tests in mock mode before real OIC calls.</li><li>Enable human approval for write-risk actions.</li></ul>`; }
function moduleOverview(item) { return `<p>${moduleDescription(item.id)}</p><p>Use this module page to review sub-menus, run representative APIs, and validate payloads before converting a blueprint into a deployable OIC integration.</p>`; }
function recipeNotes(item) { return `<p>Recommended recipes are derived from the HCM Recipe Library. Payroll and Benefits recipes include manifests, prompt templates, RAG queries, request payloads, and governance policies.</p>`; }
function testingNotes(item) { return `<p>Testing should include mock tests, schema contract tests, RAG quality checks, tool-selection checks, approval guardrails, and regression tests against masked data.</p>`; }
function governanceNotes(item) { return `<p>Apply PII masking, least-privilege OIC connections, approvals for write-risk actions, prompt versioning, and full audit logging.</p>`; }
function workspaceDescription(id) { return "Workspace for OIC HCM build automation including HCM Extract processing, Fast Formula support, BIP reports, inbound/outbound templates, packages, recipes, and monitoring."; }
function workspaceOverview(item) { return `<p>${workspaceDescription(item.id)}</p><p>Use the API Tester tab to execute one or more workspace APIs. Replace mock endpoints with your real OIC wrapper URLs during integration testing.</p>`; }
function implementationNotes(item) { return `<p>Recommended implementation: start with mock mode, validate payloads, point to OIC API Gateway or REST wrapper, test with a non-production Fusion HCM pod, then add approvals, observability, and retry policies.</p>`; }
function runbookFor(id) { return `<ol><li>Review endpoint documentation.</li><li>Edit sample request payload.</li><li>Run mock test.</li><li>Switch API Base URL to real endpoint.</li><li>Capture response and audit evidence.</li><li>Reconcile results and route exceptions.</li></ol>`; }
function engineDescription(id) { return "AI engine layer that supports rules, agents, memory, knowledge retrieval, RAG, tool selection, evaluation, and governance."; }
function engineOverview(item) { return `<p>${engineDescription(item.id)}</p><p>${item.label} is designed as a reusable service that can be called by HCM module pages, workspace agents, scripts, and external agent frameworks.</p>`; }
function engineUse(id) {
  if (id.includes("rules")) return "Use for approval decisions, policy checks, masking, retry policy, and high-risk action blocking.";
  if (id.includes("factory")) return "Use to create or run agent definitions, sub-agent routing patterns, and tool manifests.";
  if (id.includes("memory")) return "Use to store prior decisions, error fixes, mappings, and lessons learned.";
  return "Use for semantic retrieval, knowledge graph search, and grounding AI automation decisions.";
}

boot();
