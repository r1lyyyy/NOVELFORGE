/* NOVELFORGE 2.0 — Interactive Product Stage, Studio Roles, CLI & 115-Skill Explorer */

(function () {
  "use strict";

  const REPO_URL = "https://github.com/r1lyyyy/NOVELFORGE/blob/main/";

  // 1. Copy-to-clipboard with toast confirmation
  const toast = document.getElementById("toast");
  let toastTimer = null;

  function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toast.hidden = true;
    }, 2100);
  }

  document.addEventListener("click", (event) => {
    const btn = event.target.closest("[data-copy]");
    if (!btn) return;
    const text = btn.getAttribute("data-copy");
    if (!text) return;
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(
        () => showToast("Copied to clipboard"),
        () => showToast("Copy ready: " + text)
      );
    } else {
      showToast("Copy ready: " + text);
    }
  });

  // 2. Hero Interactive Master Router & Studio Stage
  const SCENARIOS = {
    editorial: {
      operation: "Audit & Multi-Pass Revision",
      primary: ["workflow-editorial-board", "developmental-structural-edit"],
      supporting: ["line-and-prose-edit", "copyedit-and-proofread", "reader-experience-diagnostics"],
      authority: "Parallel read-only reviewers (Story Architect, Character Specialist, Literary Editor, Continuity Editor, blind Critical Reader). Chief Creative Director arbitrates and commits.",
      command: "python3 scripts/verify-workflow.py ./my-novel --stage publish --strict",
    },
    series: {
      operation: "Creation & Series Architecture",
      primary: ["workflow-manage-series", "series-architecture", "genre-cyberpunk-biopunk"],
      supporting: ["fictional-systems-rules", "world-politics-economy"],
      authority: "Two-tier canon: master series invariants in SERIES-CANON.md govern cross-book survival, aging, and rules while each volume keeps local indexes.",
      command: "python3 scripts/init-series.py ./neon-trilogy --title \"Neon Tide\" --planned-books 3 --scaffold-books 2",
    },
    death: {
      operation: "Removal & Character Lifecycle",
      primary: ["workflow-character-lifecycle", "character-death-legacy"],
      supporting: ["narrative-events-consequences", "knowledge-state-tracking", "continuity-auditing"],
      authority: "Explicit user authorization required before killing an established character. Moves profile to characters/deceased/ without deleting historical canon.",
      command: "python3 scripts/verify-workflow.py ./my-novel --stage draft --strict",
    },
    planning: {
      operation: "Non-Destructive Planning & Simulation",
      primary: ["workflow-planning-studio", "climaxes-and-resolutions"],
      supporting: ["plot-architecture", "irony-ambiguity-restraint"],
      authority: "Strictly read-only over manuscript/ and indexes/. Exploratory endings stay in outlines/sandbox/ tagged proposed until you approve promotion.",
      command: "python3 scripts/outline-sync.py ./my-novel --json",
    },
    publish: {
      operation: "Formatting & Multi-Format Production",
      primary: ["manuscript-formatting-prep", "publishing-paths-strategy"],
      supporting: ["copyedit-and-proofread"],
      authority: "Assembles front-matter/, sequence-ordered chapters/, and back-matter/. Strict preflight blocks any unresolved [VERIFY] or [TODO] marker.",
      command: "python3 scripts/export-manuscript.py ./my-novel --format interactive-html --strict-preflight",
    },
  };

  const stageOutput = document.getElementById("stage-output");
  function renderScenario(key) {
    const s = SCENARIOS[key];
    if (!s || !stageOutput) return;
    const primaryHtml = s.primary.map((sk) => `<span class="skill-tag">${sk}</span>`).join("");
    const supportHtml = s.supporting.map((sk) => `<span class="skill-tag skill-tag-secondary">${sk}</span>`).join("");
    stageOutput.innerHTML = `
      <div class="glass-inset stage-card">
        <h3>Dispatched Skills · ${s.operation}</h3>
        <div class="skill-tags">${primaryHtml}${supportHtml}</div>
        <p class="stage-note">${s.authority}</p>
      </div>
      <div class="glass-inset stage-card">
        <h3>Deterministic Verification Gate</h3>
        <p class="stage-note">Executed automatically before handoff using Python 3.10+ standard library only.</p>
        <code class="stage-cmd">${s.command}</code>
      </div>
    `;
  }

  document.querySelectorAll(".prompt-pill").forEach((pill) => {
    pill.addEventListener("click", () => {
      document.querySelectorAll(".prompt-pill").forEach((p) => {
        p.classList.remove("is-active");
        p.setAttribute("aria-selected", "false");
      });
      pill.classList.add("is-active");
      pill.setAttribute("aria-selected", "true");
      renderScenario(pill.getAttribute("data-scenario"));
    });
  });
  renderScenario("editorial");

  // 3. Multi-Agent Studio 9-Role Switcher
  const ROLES = [
    {
      name: "Chief Creative Director",
      access: "Sole writer (manuscript/ & indexes/)",
      isWriter: true,
      mandate: "Owns artistic direction, delegates non-overlapping reviewer mandates, arbitrates conflicts, and commits verified edits.",
      veto: "Defers only to locked user canon and Continuity Editor factual vetoes.",
    },
    {
      name: "Lead Novelist",
      access: "Drafts proposals",
      isWriter: false,
      mandate: "Drafts and rewrites authorized scenes with full Style DNA, voice differentiation, and sensory specificity.",
      veto: "Flags unmotivated plot beats back to the Director before drafting.",
    },
    {
      name: "Story Architect",
      access: "Read-only report",
      isWriter: false,
      mandate: "Audits act structure, chapter sequencing, pacing curves, midpoint pressure, and promise fulfillment.",
      veto: "Escalates structural fractures before line editing begins.",
    },
    {
      name: "Character Specialist",
      access: "Read-only report",
      isWriter: false,
      mandate: "Checks psychological consistency, emotional carryover across chapters, relationship drift, and character voice history.",
      veto: "Flags out-of-character shortcuts or unearned emotional resets.",
    },
    {
      name: "Literary Editor",
      access: "Read-only report",
      isWriter: false,
      mandate: "Evaluates sentence rhythm, Style DNA baseline adherence, repetition, anti-slop discipline, and dialogue forensics.",
      veto: "Never silently erases intentional authorial voice quirks.",
    },
    {
      name: "Continuity Editor",
      access: "Read-only audit · Hard veto",
      isWriter: false,
      mandate: "Verifies canon, timelines, travel feasibility, active injuries, knowledge boundaries, and world rules.",
      veto: "Holds hard veto over any factual or timeline contradiction.",
    },
    {
      name: "Critical Reader",
      access: "Blind read-only review",
      isWriter: false,
      mandate: "Reads manuscript prose without STORY-BIBLE.md or outlines to test actual comprehension, suspense, and emotional landing.",
      veto: "Flags confusion that authors miss because they know the backstory.",
    },
    {
      name: "Researcher",
      access: "Read-only dossiers",
      isWriter: false,
      mandate: "Conducts 5-tier source-verified domain and historical checks and runs Research-to-Story Translation.",
      veto: "Marks any unverified factual claim [VERIFY] rather than guessing.",
    },
    {
      name: "Genre Specialist",
      access: "Read-only report",
      isWriter: false,
      mandate: "Referees subgenre contracts across 25 genre skills (from noir and gothic to cyberpunk, cozy, and New Weird).",
      veto: "Separates intentional subversion from accidental tonal whiplash.",
    },
  ];

  const roleGrid = document.getElementById("role-grid");
  const roleDetail = document.getElementById("role-detail");

  function renderRole(idx) {
    const r = ROLES[idx];
    if (!r || !roleDetail) return;
    roleDetail.innerHTML = `
      <div class="role-detail-head">
        <h3>${r.name}</h3>
        <span class="authority-chip ${r.isWriter ? "is-writer" : ""}">${r.access}</span>
      </div>
      <p><strong>Mandate:</strong> ${r.mandate}</p>
      <p><strong>Authority &amp; guardrail:</strong> ${r.veto}</p>
    `;
  }

  if (roleGrid) {
    ROLES.forEach((r, i) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "role-btn" + (i === 0 ? " is-active" : "");
      btn.textContent = r.name;
      btn.addEventListener("click", () => {
        roleGrid.querySelectorAll(".role-btn").forEach((b) => b.classList.remove("is-active"));
        btn.classList.add("is-active");
        renderRole(i);
      });
      roleGrid.appendChild(btn);
    });
    renderRole(0);
  }

  // 4. Deterministic Python CLI Switcher
  const CLI_TOOLS = [
    {
      label: "verify-workflow.py",
      title: "Stage-Aware Verification Gate",
      desc: "Runs the exact bundle of structural, continuity, prose, research, and outline checks for plan, draft, revise, publish, or series milestones.",
      cmd: "python3 scripts/verify-workflow.py ./my-novel --stage draft --strict",
    },
    {
      label: "workflow-state.py",
      title: "Persistent Session Checkpointing",
      desc: "Tracks completed, in-progress, pending, and blocked steps in outlines/workflow-state.json so interrupted multi-chapter runs resume cleanly.",
      cmd: "python3 scripts/workflow-state.py ./my-novel checkpoint --complete \"Pass 1\" --note \"Dev edit locked\"",
    },
    {
      label: "series-audit.py",
      title: "Cross-Book Continuity Auditor",
      desc: "Detects dead characters reappearing alive in sequels, birth-year/trait drift, world-rule conflicts, and unpaid series-scoped setups.",
      cmd: "python3 scripts/series-audit.py ./my-trilogy --strict",
    },
    {
      label: "research-audit.py",
      title: "Citation & Epistemic Tier Auditor",
      desc: "Verifies research/res-*.md metadata, source links, and blocks unresolved [VERIFY] markers in locked canon chapters.",
      cmd: "python3 scripts/research-audit.py ./my-novel --strict",
    },
    {
      label: "outline-sync.py",
      title: "Outline-to-Draft Sync Reporter",
      desc: "Compares outlines/chapters.json against manuscript/chapters/*.md to report word-count progress, POV balance, and missing or unplanned chapters.",
      cmd: "python3 scripts/outline-sync.py ./my-novel --json",
    },
  ];

  const cliTabs = document.getElementById("cli-tabs");
  const cliDetail = document.getElementById("cli-detail");

  function renderCli(idx) {
    const t = CLI_TOOLS[idx];
    if (!t || !cliDetail) return;
    cliDetail.innerHTML = `
      <h3>${t.title}</h3>
      <p>${t.desc}</p>
      <div class="cli-cmd-row">
        <code>${t.cmd}</code>
        <button class="copy-icon-btn" type="button" data-copy="${t.cmd.replace(/"/g, "&quot;")}">Copy</button>
      </div>
    `;
  }

  if (cliTabs) {
    CLI_TOOLS.forEach((t, i) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "cli-tab" + (i === 0 ? " is-active" : "");
      btn.textContent = t.label;
      btn.addEventListener("click", () => {
        cliTabs.querySelectorAll(".cli-tab").forEach((b) => b.classList.remove("is-active"));
        btn.classList.add("is-active");
        renderCli(i);
      });
      cliTabs.appendChild(btn);
    });
    renderCli(0);
  }

  // 5. Interactive 115-Skill Explorer (real data from skills-data.js)
  const ALL_SKILLS = Array.isArray(window.NOVELFORGE_SKILLS) ? window.NOVELFORGE_SKILLS : [];
  const catPills = document.getElementById("category-pills");
  const skillsList = document.getElementById("skills-list");
  const skillSearch = document.getElementById("skill-search");
  const skillCount = document.getElementById("skill-count");

  let activeCat = "all";
  let searchQuery = "";

  const categories = ["all", ...Array.from(new Set(ALL_SKILLS.map((s) => s.category)))];

  function renderSkills() {
    if (!skillsList) return;
    const q = searchQuery.trim().toLowerCase();
    const filtered = ALL_SKILLS.filter((s) => {
      const catOk = activeCat === "all" || s.category === activeCat;
      if (!catOk) return false;
      if (!q) return true;
      return (
        s.name.toLowerCase().includes(q) ||
        s.category.toLowerCase().includes(q) ||
        s.summary.toLowerCase().includes(q)
      );
    });

    if (skillCount) {
      skillCount.textContent = `${filtered.length} of ${ALL_SKILLS.length} skills`;
    }

    if (!filtered.length) {
      skillsList.innerHTML = `<p class="stage-note">No skills match "${searchQuery}". Try a broader term like "series", "dialogue", "cyberpunk", or "audit".</p>`;
      return;
    }

    skillsList.innerHTML = filtered
      .map(
        (s) => `
        <a class="skill-row" href="${REPO_URL}${s.path}" target="_blank" rel="noopener">
          <div class="skill-row-top">
            <span class="skill-row-name">${s.name}</span>
            <span class="skill-row-cat">${s.category.replace(/-/g, " ")}</span>
          </div>
          <p class="skill-row-desc">${s.summary}</p>
        </a>
      `
      )
      .join("");
  }

  if (catPills) {
    categories.forEach((cat) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "cat-pill" + (cat === "all" ? " is-active" : "");
      btn.textContent = cat === "all" ? `All (${ALL_SKILLS.length})` : cat.replace(/-/g, " ");
      btn.addEventListener("click", () => {
        activeCat = cat;
        catPills.querySelectorAll(".cat-pill").forEach((b) => b.classList.remove("is-active"));
        btn.classList.add("is-active");
        renderSkills();
      });
      catPills.appendChild(btn);
    });
  }

  if (skillSearch) {
    skillSearch.addEventListener("input", (e) => {
      searchQuery = e.target.value || "";
      renderSkills();
    });
  }
  renderSkills();

  // 6. Publishing Format Switcher
  const PUB_FORMATS = [
    {
      label: "EPUB 3",
      title: "Store-Ready EPUB 3 Ebook",
      desc: "Valid ZIP container with uncompressed mimetype first, OEBPS/content.opf, semantic nav.xhtml TOC, and clean XHTML chapters.",
      specs: [
        "Auto-includes manuscript/front-matter/ and back-matter/",
        "Strips all YAML frontmatter and normalizes scene breaks",
        "Compatible with KDP, Apple Books, Kobo, and Draft2Digital",
      ],
      cmd: "python3 scripts/export-manuscript.py ./my-novel --format epub --strict-preflight",
    },
    {
      label: "Submission DOCX",
      title: "Standard Manuscript Format (.docx)",
      desc: "Formatted for literary agents and editors out of the box, or switch to --profile trade for clean reading manuscripts.",
      specs: [
        "12pt Courier New, double-spaced, 1-inch margins",
        "Centered # scene breaks and page-break chapter openers",
        "Valid WordprocessingML OOXML with zero external libraries",
      ],
      cmd: "python3 scripts/export-manuscript.py ./my-novel --format docx --profile submission --strict-preflight",
    },
    {
      label: "Print 6×9 HTML",
      title: "Print-Ready CSS Paged Media",
      desc: "Typeset HTML using @page trim presets (5×8, 5.5×8.5, 6×9, letter) ready for Chromium or WeasyPrint PDF export.",
      specs: [
        "Running page numbers suppressed on title page",
        "Widow and orphan control (min 2 lines) with first-line indents",
        "Clean title page derived from PROJECT.md metadata",
      ],
      cmd: "python3 scripts/export-manuscript.py ./my-novel --format html --trim-size 6x9 --strict-preflight",
    },
    {
      label: "Interactive Reader",
      title: "Self-Contained Web Reading Edition",
      desc: "Single-file responsive HTML reader for beta readers, serialized releases, or experimental web fiction.",
      specs: [
        "Sticky chapter navigation and live scroll progress bar",
        "Built-in Light, Sepia, and Dark reading themes",
        "Adjustable reader font size with zero external dependencies",
      ],
      cmd: "python3 scripts/export-manuscript.py ./my-novel --format interactive-html",
    },
    {
      label: "Clean Markdown",
      title: "Assembled Single-File Markdown",
      desc: "Sequence-ordered manuscript with YAML frontmatter stripped for Pandoc, Scrivener, or archive handoffs.",
      specs: [
        "Preserves exact sequence_index ordering",
        "Cleanly separates front matter, chapters, and back matter",
        "Supports --strict-preflight draft-marker blocking",
      ],
      cmd: "python3 scripts/export-manuscript.py ./my-novel --format markdown --strict-preflight",
    },
  ];

  const pubTabs = document.getElementById("pub-tabs");
  const pubPreview = document.getElementById("pub-preview");

  function renderPub(idx) {
    const p = PUB_FORMATS[idx];
    if (!p || !pubPreview) return;
    pubPreview.innerHTML = `
      <div>
        <h3 style="margin:0 0 0.45rem;font-size:1.12rem;font-weight:650;">${p.title}</h3>
        <p style="margin:0;font-size:0.94rem;color:var(--slate-secondary);">${p.desc}</p>
        <ul class="pub-specs">${p.specs.map((s) => `<li>${s}</li>`).join("")}</ul>
      </div>
      <div>
        <div class="cli-cmd-row">
          <code>${p.cmd}</code>
          <button class="copy-icon-btn" type="button" data-copy="${p.cmd.replace(/"/g, "&quot;")}">Copy</button>
        </div>
      </div>
    `;
  }

  if (pubTabs) {
    PUB_FORMATS.forEach((p, i) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "pub-tab" + (i === 0 ? " is-active" : "");
      btn.textContent = p.label;
      btn.addEventListener("click", () => {
        pubTabs.querySelectorAll(".pub-tab").forEach((b) => b.classList.remove("is-active"));
        btn.classList.add("is-active");
        renderPub(i);
      });
      pubTabs.appendChild(btn);
    });
    renderPub(0);
  }
})();
