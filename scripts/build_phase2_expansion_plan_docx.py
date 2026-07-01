from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = Path("docs/AIOICEngine_Phase_2_Project_Expansion_Implementation_Plan.docx")

BLUE = RGBColor(46, 116, 181)
DARK_BLUE = RGBColor(31, 77, 120)
INK = RGBColor(11, 37, 69)
MUTED = RGBColor(85, 85, 85)
LIGHT_GRAY = "F2F4F7"
BLUE_GRAY = "E8EEF5"
CALLOUT = "F4F6F9"
WHITE = "FFFFFF"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_table_width(table, widths):
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = False
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.insert(0, tbl_w)
    tbl_w.set(qn("w:type"), "dxa")
    tbl_w.set(qn("w:w"), str(sum(widths)))
    tbl_ind = OxmlElement("w:tblInd")
    tbl_ind.set(qn("w:w"), "120")
    tbl_ind.set(qn("w:type"), "dxa")
    tbl_pr.append(tbl_ind)
    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for w in widths:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w))
        grid.append(gc)
    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            cell.width = Pt(widths[idx] / 20)
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.tcW
            tc_w.type = "dxa"
            tc_w.w = widths[idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell)


def set_run(run, size=None, color=None, bold=None, italic=None):
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    if size:
        run.font.size = Pt(size)
    if color:
        run.font.color.rgb = color
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def style_doc(doc):
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.10

    for name, size, color, before, after in [
        ("Heading 1", 16, BLUE, 16, 8),
        ("Heading 2", 13, BLUE, 12, 6),
        ("Heading 3", 12, DARK_BLUE, 8, 4),
    ]:
        s = styles[name]
        s.font.name = "Calibri"
        s._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
        s._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
        s.font.size = Pt(size)
        s.font.color.rgb = color
        s.font.bold = True
        s.paragraph_format.space_before = Pt(before)
        s.paragraph_format.space_after = Pt(after)
        s.paragraph_format.keep_with_next = True


def add_footer(section):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run("AIOICEngine Phase 2 Expansion | Page ")
    set_run(r, size=9, color=MUTED)
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    p._p.append(fld)


def add_title_block(doc):
    section = doc.sections[0]
    header = section.header.paragraphs[0]
    header.text = "Oracle Enterprise Architecture Brief"
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_run(header.runs[0], size=9, color=MUTED)
    add_footer(section)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("AIOICEngine Phase 2 Project Expansion Implementation Plan")
    set_run(r, size=23, color=INK, bold=True)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("AI Supervisor, Multi-Agent Workflows, Production Monitoring, Security, Compliance, and Oracle EBS/Fusion Parallel-Run Synchronization")
    set_run(r, size=13, color=MUTED)

    metadata = [
        ("Prepared for", "AIOICEngine Oracle Enterprise Architecture Program"),
        ("Prepared by", "Oracle Enterprise Architect AI Agent"),
        ("Date", date.today().strftime("%B %d, %Y")),
        ("Status", "Phase 2 implementation blueprint"),
    ]
    for label, value in metadata:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        lr = p.add_run(f"{label}: ")
        set_run(lr, bold=True, color=INK)
        vr = p.add_run(value)
        set_run(vr, color=INK)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(12)
    p_pr = p._p.get_or_add_pPr()
    border = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "8")
    bottom.set(qn("w:space"), "8")
    bottom.set(qn("w:color"), "2E74B5")
    border.append(bottom)
    p_pr.append(border)


def para(doc, text="", bold=False, color=None, style=None):
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    set_run(r, bold=bold, color=color)
    return p


def bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(item)
        set_run(r)


def numbered(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(item)
        set_run(r)


def manual_numbered(doc, items):
    for idx, item in enumerate(items, 1):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.28)
        p.paragraph_format.first_line_indent = Inches(-0.28)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(f"{idx}.  {item}")
        set_run(r)


def add_callout(doc, label, text):
    t = doc.add_table(rows=1, cols=1)
    set_table_width(t, [9360])
    cell = t.cell(0, 0)
    set_cell_shading(cell, CALLOUT)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(label + ": ")
    set_run(r, bold=True, color=DARK_BLUE)
    r = p.add_run(text)
    set_run(r, color=INK)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_table(doc, headers, rows, widths):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    set_table_width(table, widths)
    tr_pr = table.rows[0]._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        set_cell_shading(cell, LIGHT_GRAY)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        set_run(r, bold=True, color=INK)
    for row in rows:
        cells = table.add_row().cells
        for i, val in enumerate(row):
            set_cell_margins(cells[i])
            p = cells[i].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            set_run(r, size=10.2, color=INK)
    set_table_width(table, widths)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return table


def build_doc():
    doc = Document()
    style_doc(doc)
    add_title_block(doc)

    doc.add_heading("1. Executive Direction", level=1)
    para(doc, "Phase 2 expands AIOICEngine from a strong HCM and Fusion module automation foundation into a supervised enterprise AI delivery and operations platform. The program introduces an AI Supervisor Agent that coordinates specialist agents for architecture, implementation, testing, security, compliance, synchronization, observability, optimization, and production support across Oracle Fusion Applications, Oracle EBS, OIC, frontend modules, knowledge graph, RAG, and integration services.")
    add_callout(doc, "Target outcome", "AIOICEngine should be able to plan, build, validate, monitor, reconcile, remediate, and govern large Oracle implementation workstreams with controlled autonomy, auditable decisions, and human approval for high-risk actions.")

    doc.add_heading("2. Phase 2 Scope", level=1)
    bullets(doc, [
        "Establish an AI Supervisor Agent layer to schedule, assign, review, and govern work performed by domain AI Agents.",
        "Create utility agents for code quality, defect repair, testing, release readiness, performance tuning, security, compliance, monitoring, and documentation.",
        "Implement production live monitoring for OIC integrations, Fusion modules, EBS interfaces, frontend health, agent quality, SLA adherence, and incident response.",
        "Design EBS and Fusion Applications synchronization for parallel runs, including master-data alignment, transaction replication, reconciliation, exception handling, and cutover evidence.",
        "Expand AI workflows for multi-agent implementation projects, issue remediation, migration, regression testing, policy enforcement, and executive reporting.",
    ])

    doc.add_heading("3. AI Agent Operating Model", level=1)
    add_table(doc, ["Agent", "Primary responsibility", "Governance boundary"], [
        ("AI Supervisor Agent", "Schedules work, decomposes epics, assigns agents, validates outputs, enforces approval gates, and escalates unresolved risks.", "Cannot execute production write actions without approved policy and traceable evidence."),
        ("Enterprise Architecture Agent", "Maintains target-state architecture, module patterns, cross-application process models, and integration standards.", "Requires architect approval for changes to reference architecture or canonical data model."),
        ("Implementation Factory Agent", "Generates module scaffolds, prompt packs, manifests, APIs, workflow definitions, and configuration tasks.", "Creates drafts by default; promotion requires test and governance approval."),
        ("Defect Repair Agent", "Finds build, runtime, integration, mapping, schema, and frontend errors; proposes and applies fixes in controlled branches.", "Auto-fix limited to low-risk project code; production config changes require approval."),
        ("Security and Compliance Agent", "Performs RBAC, SoD, PII masking, audit, policy, secrets, and regulatory checks.", "Can block releases when critical control failures are detected."),
        ("Monitoring and Reliability Agent", "Tracks live health, SLA breaches, OIC failures, queue backlog, retry state, incident signals, and remediation status.", "May auto-remediate only pre-approved known failure patterns."),
        ("EBS/Fusion Sync Agent", "Coordinates extract, transform, load, reconciliation, exception repair, and parallel-run validation between EBS and Fusion.", "Requires dual approval for payroll, payments, bank, security, and high-volume write-back actions."),
        ("Testing and Evaluation Agent", "Runs unit, integration, regression, Postman, API, UI, data quality, and agent-evaluation test suites.", "Release gate owner for test evidence and defect severity classification."),
    ], [2100, 4560, 2700])

    doc.add_heading("4. Supervisor Scheduling and Control Flow", level=1)
    numbered(doc, [
        "Intake: capture initiative, business process, systems, risk class, target environment, required approvals, and acceptance criteria.",
        "Plan: decompose work into agent tasks with dependencies, due dates, environments, inputs, outputs, and validation rules.",
        "Assign: dispatch tasks to specialist agents and attach the correct RAG context, repository paths, policies, and tool permissions.",
        "Review: validate every agent output against schemas, tests, security policies, runbooks, and architecture standards.",
        "Promote: move approved changes through dev, test, UAT, pre-production, and production using release evidence and rollback plans.",
        "Operate: monitor live workloads, classify exceptions, route incidents, execute pre-approved fixes, and produce executive summaries.",
    ])

    doc.add_heading("5. Phased Implementation Plan", level=1)
    add_table(doc, ["Phase", "Implementation focus", "Exit criteria"], [
        ("2.1 Foundation", "Create AI Supervisor registry, agent catalog, work-queue schema, policy matrix, environment model, and approval workflow.", "Supervisor can create, assign, track, and close agent tasks with auditable evidence."),
        ("2.2 Quality and Error Repair", "Add project-wide scans for build errors, integration faults, missing manifests, API drift, UI regressions, dependency issues, and broken tests.", "Critical project errors are triaged, fixed, retested, and linked to defect evidence."),
        ("2.3 Security and Compliance", "Implement policy-as-code gates for RBAC, SoD, secrets, masking, audit logs, data retention, approvals, and regulated transactions.", "Release pipeline blocks high-risk changes without approval and evidence."),
        ("2.4 Production Monitoring", "Instrument OIC, Fusion, EBS, API, frontend, agent, data-sync, and workflow telemetry with incident routing and dashboards.", "Live health dashboard, SLA alerts, exception categorization, and remediation workflow are operational."),
        ("2.5 EBS/Fusion Parallel Run", "Build synchronization, reconciliation, variance reporting, and exception repair for master data and priority transactions.", "Parallel-run cycles produce variance reports, signed reconciliations, and cutover readiness metrics."),
        ("2.6 Optimization and Scale", "Tune performance, costs, agent prompts, RAG retrieval, workflow latency, retry policies, and regression coverage.", "Optimization scorecards show measurable reliability, speed, cost, and quality improvements."),
    ], [1800, 4200, 3360])

    doc.add_heading("6. Production Live Monitoring Architecture", level=1)
    para(doc, "Production monitoring must operate as an enterprise control plane, not a passive log viewer. Every OIC run, Fusion API call, EBS interface, frontend action, agent decision, workflow step, approval, retry, and reconciliation result should carry a correlation id from intake through closure.")
    bullets(doc, [
        "Monitor OIC integrations: activation state, schedules, adapter connectivity, failed instances, retry history, payload size, throughput, and SLA breach.",
        "Monitor Fusion Applications: REST/SOAP availability, ESS jobs, BIP reports, HDL/FBDI imports, business validation failures, and security role drift.",
        "Monitor EBS interfaces: concurrent programs, interface tables, staging status, rejected records, lock/contention indicators, and reconciliation extracts.",
        "Monitor AI behavior: tool calls, confidence, policy citations, hallucination-risk flags, unsafe action attempts, approval compliance, and outcome quality.",
        "Monitor user experience: frontend availability, route health, menu coverage, API latency, failed actions, and module-level adoption.",
    ])

    doc.add_heading("7. EBS and Fusion Synchronization for Parallel Runs", level=1)
    add_table(doc, ["Sync domain", "Parallel-run approach", "Controls"], [
        ("Master data", "Synchronize workers, suppliers, customers, items, chart of accounts, projects, locations, and reference data through staged extracts and canonical mappings.", "Duplicate detection, effective-date validation, ownership rules, masking, and lineage."),
        ("Transactions", "Replicate selected payroll, invoice, purchase order, project, inventory, order, and journal transactions according to wave scope.", "Batch id, source id, idempotency keys, approval status, and write-back restrictions."),
        ("Reconciliation", "Compare source, target, derived totals, counts, balances, statuses, and exception categories after every parallel-run cycle.", "Tolerance rules, variance aging, sign-off workflow, and evidence archive."),
        ("Exception repair", "Classify mapping, missing reference, validation, authorization, timing, and duplicate exceptions and route to the owning agent.", "Pre-approved fixes for known low-risk issues; approval for data correction and write actions."),
        ("Cutover readiness", "Track cycle completion, open defects, unresolved variances, retry outcomes, business sign-off, and rollback readiness.", "Go/no-go scorecard and cutover evidence package."),
    ], [1650, 5040, 2670])

    doc.add_page_break()
    doc.add_heading("8. AI Workflows", level=1)
    add_table(doc, ["Workflow", "Agent collaboration", "Primary output"], [
        ("Project Error Optimization", "Supervisor, Defect Repair, Testing, Release, Documentation", "Fixed defects, passed tests, release notes, and residual-risk list."),
        ("Security and Compliance Review", "Supervisor, Security and Compliance, Architecture, Audit, Testing", "Control matrix, policy violations, remediation tasks, and approval evidence."),
        ("EBS/Fusion Parallel Run Cycle", "Supervisor, EBS/Fusion Sync, Data Quality, Reconciliation, Monitoring, Executive Copilot", "Run summary, variance report, exception backlog, and sign-off package."),
        ("Production Incident Remediation", "Monitoring, Exception, Knowledge Graph, Defect Repair, Release, Audit", "Root cause, fix recommendation, remediation execution, and incident report."),
        ("New Feature Implementation", "Architecture, Implementation Factory, Testing, Security, Documentation, Release", "Feature design, implementation tasks, tested change package, and deployment checklist."),
        ("Optimization Sprint", "Supervisor, Performance, Cost, RAG, Prompt, Workflow, Observability", "Tuning backlog, applied optimizations, measured improvement, and next sprint plan."),
    ], [2040, 4440, 2880])

    doc.add_heading("9. Security and Compliance Requirements", level=1)
    bullets(doc, [
        "Default execution mode for new workflows is analyze-only or draft until policy, test, and approval gates permit execution.",
        "Write-risk actions such as payroll updates, payment files, security migration, credential change, role provisioning, and production retries require approval.",
        "Critical actions require dual approval, immutable audit trail, rollback plan, and explicit business owner sign-off.",
        "Sensitive payloads must be masked in logs, monitoring dashboards, RAG stores, agent traces, and defect reports.",
        "Agent decisions must record input evidence, retrieved policies, selected tools, confidence, output schema validation, and human approvals.",
        "Segregation-of-duties checks must run before role changes, approval routing, financial posting, payroll actions, and production data correction.",
    ])

    doc.add_heading("10. Data, Knowledge Graph, and RAG Expansion", level=1)
    para(doc, "The knowledge layer must become the shared memory for implementation and operations. Phase 2 should extend the graph schema to include project epics, agent tasks, Fusion modules, EBS objects, OIC integrations, API contracts, mappings, data controls, test evidence, incidents, approvals, releases, and parallel-run cycles.")
    bullets(doc, [
        "Ingest existing AIOICEngine docs, module catalogs, prompt templates, RAG query packs, OIC manifests, OpenAPI files, Postman tests, and runbooks.",
        "Add EBS metadata: concurrent programs, interface tables, value sets, flexfields, responsibilities, custom objects, and integration dependencies.",
        "Add operational history: OIC faults, remediation notes, incidents, defects, approvals, test failures, release decisions, and reconciliation outcomes.",
        "Maintain graph paths for Procure-to-Pay, Order-to-Cash, Hire-to-Payroll, Project-to-Cash, Forecast-to-Plan, Record-to-Report, and Service-to-Resolution.",
    ])

    doc.add_heading("11. Release Governance and Environments", level=1)
    add_table(doc, ["Environment", "Purpose", "Required gate"], [
        ("Development", "Agent scaffolding, code changes, prompt updates, mock integrations, and unit tests.", "Build and local test pass."),
        ("System Test", "API, Postman, OIC mock, integration, RAG, knowledge-graph, and workflow validation.", "Automated regression pass and critical defect closure."),
        ("UAT", "Business-process validation, parallel-run trial cycles, exception workflow review, and sign-off.", "Business sign-off and variance acceptance."),
        ("Pre-Production", "Security, performance, cutover rehearsal, release packaging, rollback validation, and monitoring readiness.", "Go/no-go checklist approved."),
        ("Production", "Controlled deployment, live monitoring, incident routing, release audit, and hypercare.", "Post-deployment validation and hypercare acceptance."),
    ], [1680, 4920, 2760])

    doc.add_heading("12. Success Metrics", level=1)
    add_table(doc, ["Metric", "Target direction", "Why it matters"], [
        ("Critical defect closure", "All P0/P1 defects closed or approved with workaround before production promotion.", "Protects implementation stability."),
        ("Integration reliability", "Reduced failed OIC/EBS/Fusion runs and faster recovery time.", "Improves production confidence."),
        ("Parallel-run variance aging", "Open variances decline by cycle with no unresolved critical balances.", "Supports cutover readiness."),
        ("Security gate compliance", "No critical policy bypasses; all write-risk actions trace to approval.", "Protects audit posture."),
        ("Agent quality", "Higher pass rate on tool selection, schema validity, evidence citation, and task completion.", "Makes AI automation measurable."),
        ("Optimization impact", "Lower latency, lower cost per workflow, better RAG precision, and shorter defect repair cycle.", "Keeps scale economically sustainable."),
    ], [2400, 2700, 4260])

    doc.add_heading("13. Immediate Next Actions", level=1)
    manual_numbered(doc, [
        "Create the AI Supervisor backlog, including work types, task states, approval states, and evidence requirements.",
        "Run a project-wide quality scan and classify current errors into build, API, frontend, integration, data, documentation, and test categories.",
        "Stand up the initial Monitoring and Reliability Agent with OIC/Fusion/EBS health probes and correlation-id conventions.",
        "Define the EBS/Fusion canonical synchronization model and select the first parallel-run process area for pilot execution.",
        "Implement the Security and Compliance Agent gates for write-risk actions, secrets handling, masking, SoD, and audit evidence.",
        "Run the first two-week optimization sprint and produce a measurable quality, reliability, and compliance scorecard.",
    ])

    doc.add_page_break()
    doc.add_heading("Appendix A. Agent Backlog Seed", level=1)
    add_table(doc, ["Backlog item", "Owner agent", "Priority"], [
        ("Supervisor task registry and execution dashboard", "AI Supervisor Agent", "P0"),
        ("Project error discovery and repair loop", "Defect Repair Agent", "P0"),
        ("Production monitor with incident routing", "Monitoring and Reliability Agent", "P0"),
        ("Security policy and approval gate engine", "Security and Compliance Agent", "P0"),
        ("EBS/Fusion master-data sync pilot", "EBS/Fusion Sync Agent", "P1"),
        ("Parallel-run reconciliation scorecard", "Reconciliation Agent", "P1"),
        ("Agent evaluation test sets and regression harness", "Testing and Evaluation Agent", "P1"),
        ("Executive implementation dashboard", "Executive Copilot Agent", "P2"),
    ], [4200, 3360, 1800])

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)


if __name__ == "__main__":
    build_doc()
    print(OUT)
