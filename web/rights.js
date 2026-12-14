// ========================================
// Equally - Know Your Rights
// ========================================

(function () {

  // ======================================
  // SECTION STYLING
  // ======================================

  const styles = document.createElement("style");

  styles.textContent = `
    .rights-section {
      padding-top: 75px;
      padding-bottom: 75px;
    }

    .rights-layout {
      display: grid;
      grid-template-columns: minmax(0, 1fr) 300px;
      gap: 25px;
      align-items: start;
    }

    .rights-list {
      display: grid;
      gap: 14px;
    }

    .rights-card {
      background: #fffefa;
      border: 1px solid #d8d7cf;
      border-radius: 4px;
      overflow: hidden;
    }

    .rights-card.proposal {
      background: #e9dfd5;
    }

    .rights-card summary {
      display: flex;
      align-items: center;
      gap: 18px;
      padding: 24px;
      cursor: pointer;
      list-style: none;
    }

    .rights-card summary::-webkit-details-marker {
      display: none;
    }

    .rights-card summary:hover {
      background: #61766d0d;
    }

    .rights-number {
      color: #61766d;
      font-size: 12px;
      letter-spacing: 1px;
    }

    .rights-card-heading {
      flex: 1;
    }

    .rights-card-heading h3 {
      font-family: Georgia, serif;
      font-size: 23px;
      font-weight: 400;
      line-height: 1.3;
      margin-bottom: 6px;
    }

    .rights-status {
      color: #43594f;
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.6px;
    }

    .rights-chevron {
      color: #61766d;
      font-size: 24px;
      transition: transform 0.2s;
    }

    .rights-card[open] .rights-chevron {
      transform: rotate(45deg);
    }

    .rights-body {
      margin: 0 24px;
      padding: 22px 0 25px;
      border-top: 1px solid #d8d7cf;
    }

    .rights-body p {
      font-size: 14px;
      line-height: 1.9;
      color: #303532;
      margin-bottom: 16px;
    }

    .rights-source {
      font-size: 12px;
      color: #666963;
      overflow-wrap: anywhere;
    }

    .rights-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-top: 20px;
    }

    .rights-link,
    .rights-ask {
      padding: 11px 16px;
      border: 1px solid #43594f;
      border-radius: 3px;
      font-size: 12px;
      font-weight: 600;
      text-decoration: none;
    }

    .rights-link {
      color: #43594f;
      background: transparent;
    }

    .rights-ask {
      color: white;
      background: #43594f;
      cursor: pointer;
    }

    .rights-link:hover {
      background: #e5e9e1;
    }

    .rights-ask:hover {
      background: #303532;
    }

    .rights-sidebar {
      background: #e5e9e1;
      padding: 28px;
      border: 1px solid #d8d7cf;
      border-radius: 4px;
    }

    .rights-sidebar h3 {
      font-family: Georgia, serif;
      font-weight: 400;
      font-size: 26px;
      margin: 12px 0 18px;
    }

    .rights-sidebar p {
      font-size: 13px;
      line-height: 1.8;
      margin-bottom: 18px;
    }

    .rights-sidebar hr {
      border: none;
      border-top: 1px solid #cbd2c6;
      margin: 22px 0;
    }

    .rights-sidebar a {
      display: block;
      margin-top: 14px;
      font-size: 13px;
      color: #43594f;
      text-decoration: underline;
      text-underline-offset: 4px;
    }

    .rights-notice {
      margin-top: 25px;
      font-size: 12px;
      color: #666963;
    }

    @media (max-width: 900px) {
      .rights-layout {
        grid-template-columns: 1fr;
      }
    }

    @media (max-width: 700px) {
      .rights-section {
        padding-top: 45px;
        padding-bottom: 45px;
      }

      .rights-card summary {
        padding: 18px;
        gap: 12px;
      }

      .rights-card-heading h3 {
        font-size: 20px;
      }
    }

    @media (prefers-reduced-motion: reduce) {
      .rights-chevron {
        transition: none;
      }
    }
  `;

  document.head.appendChild(styles);

  // ======================================
  // CREATE THE RIGHTS SECTION
  // ======================================

  const section = document.createElement("section");

  section.id = "rights";
  section.className = "rights-section container";

  section.innerHTML = `
    <div class="section-heading">
      <div>
        <p class="eyebrow">
          UNDERSTAND / RECOGNIZE / EMPOWER
        </p>

        <h2>Know your rights.</h2>
      </div>

      <p>
        Understanding your rights begins with
        knowing the laws that protect them.
      </p>
    </div>

    <div class="rights-layout">

      <div class="rights-list"
           id="rights-list"
           aria-live="polite">

        <p>Loading legal resources...</p>

      </div>

      <aside class="rights-sidebar">

        <p class="eyebrow">LEGAL AWARENESS</p>

        <h3>Knowledge is empowerment.</h3>

        <p>
          Understanding laws and legal protections
          can help people recognize discrimination
          and make informed decisions.
        </p>

        <hr>

        <h3>Law or proposal?</h3>

        <p>
          An enacted law has completed the
          applicable lawmaking process.
          A legislative proposal does not
          automatically create enforceable rights.
        </p>

        <p>
          Always verify the current status of
          proposed legislation through official
          government records.
        </p>

        <hr>

        <p class="eyebrow">OFFICIAL RESOURCES</p>

        <a href="https://pcw.gov.ph/"
           target="_blank"
           rel="noopener noreferrer">
          Philippine Commission on Women
        </a>

        <a href="https://senate.gov.ph/"
           target="_blank"
           rel="noopener noreferrer">
          Senate of the Philippines
        </a>

        <a href="https://sc.judiciary.gov.ph/"
           target="_blank"
           rel="noopener noreferrer">
          Supreme Court of the Philippines
        </a>

        <a href="https://sdgs.un.org/goals/goal5"
           target="_blank"
           rel="noopener noreferrer">
          United Nations — SDG 5
        </a>

      </aside>

    </div>

    <p class="rights-notice">
      These educational summaries are drawn from
      Equally's curated knowledge base. They are
      not live legislative updates or personalized
      legal advice. Consult current official sources
      for amendments and applicable protections.
    </p>
  `;

  const about = document.querySelector("#about");

  if (about) {
    about.before(section);
  } else {
    document.querySelector("main").appendChild(section);
  }

  const list = document.querySelector("#rights-list");

  // ======================================
  // CONNECT TO EQUALLY CHAT
  // ======================================

  function askEqually(entry) {

    const input = document.querySelector("#message");
    const status = document.querySelector("#status");
    const conversation =
      document.querySelector("#conversation");

    conversation.scrollIntoView({
      behavior: "smooth",
      block: "start"
    });

    if (input.readOnly) {
      status.textContent =
        "Chat is currently unavailable or busy.";

      return;
    }

    if (input.value.trim()) {
      status.textContent =
        "Finish or clear your current message first.";

      input.focus();
      return;
    }

    input.value =
      "Using your knowledge base, explain " +
      entry.title +
      ", its purpose, scope, limitations, and legal status. " +
      "Provide the actual source and reference URL.";

    status.textContent =
      "Your legal awareness question is ready.";

    input.focus({ preventScroll: true });
  }

  // ======================================
  // CREATE EXPANDABLE LEGAL CARDS
  // ======================================

  function createLawCard(entry, index) {

    const isProposal =
      entry.legal_status === "legislative_proposal";

    const details = document.createElement("details");

    details.className = isProposal
      ? "rights-card proposal"
      : "rights-card";

    const summary = document.createElement("summary");

    const number = document.createElement("span");
    number.className = "rights-number";

    number.textContent =
      String(index + 1).padStart(2, "0");

    const heading = document.createElement("div");
    heading.className = "rights-card-heading";

    const title = document.createElement("h3");
    title.textContent = entry.title;

    const label = document.createElement("p");
    label.className = "rights-status";

    label.textContent = isProposal
      ? "LEGISLATIVE PROPOSAL RECORD"
      : entry.legal_status === "enacted_law"
        ? "ENACTED NATIONAL LAW"
        : "VERIFY LEGAL STATUS";

    heading.append(title, label);

    const chevron = document.createElement("span");

    chevron.className = "rights-chevron";
    chevron.textContent = "+";

    chevron.setAttribute("aria-hidden", "true");

    summary.append(number, heading, chevron);

    const body = document.createElement("div");
    body.className = "rights-body";

    const description = document.createElement("p");
    description.textContent = entry.content;

    const source = document.createElement("div");
    source.className = "rights-source";

    source.textContent = "Source: " + entry.source;

    const actions = document.createElement("div");
    actions.className = "rights-actions";

    // Add a safe external source link.

    if (entry.url) {

      try {

        const url = new URL(entry.url);

        if (url.protocol === "https:") {

          const link = document.createElement("a");

          link.className = "rights-link";
          link.href = url.href;
          link.target = "_blank";
          link.rel = "noopener noreferrer";

          link.textContent = isProposal
            ? "View legislative record"
            : "Read full law";

          actions.appendChild(link);
        }

      } catch {
        // Do not create a link for an invalid URL.
      }

    }

    const ask = document.createElement("button");

    ask.type = "button";
    ask.className = "rights-ask";

    ask.textContent = "Ask Equally";

    ask.addEventListener("click", () => {
      askEqually(entry);
    });

    actions.appendChild(ask);

    body.append(description, source, actions);

    details.append(summary, body);

    // Keep the interface organized by opening
    // one legal card at a time.

    details.addEventListener("toggle", () => {

      if (!details.open) return;

      list.querySelectorAll("details")
        .forEach(card => {

          if (card !== details) {
            card.open = false;
          }

        });

    });

    return details;
  }

  // ======================================
  // LOAD THE EXPORTED LEGAL KNOWLEDGE
  // ======================================

  async function loadRights() {

    try {

      const response = await fetch(
        "/web/rights.json",
        { cache: "no-store" }
      );

      if (!response.ok) {

        throw new Error(
          "Legal resources could not be loaded."
        );

      }

      const entries = await response.json();

      if (!Array.isArray(entries) || !entries.length) {

        throw new Error(
          "No legal resources are available."
        );

      }

      list.replaceChildren();

      entries.forEach((entry, index) => {

        list.appendChild(
          createLawCard(entry, index)
        );

      });

    } catch (error) {

      list.textContent =
        error.message +
        " Please refresh the page to try again.";

    }

  }

  // ======================================
  // CONNECT THE EXISTING TOPIC CARD
  // ======================================

  document
    .querySelectorAll("[data-rights-link]")
    .forEach(button => {

      button.addEventListener("click", () => {

        section.scrollIntoView({
          behavior: "smooth",
          block: "start"
        });

      });

    });

  loadRights();

})();