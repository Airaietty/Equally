// ========================================
// Equally - Interactive Learning Activities
// ========================================

(function () {

  const styles = document.createElement("style");

  styles.textContent = `
    .activities-section {
      padding-top: 75px;
      padding-bottom: 75px;
    }

    .activity-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 24px;
      align-items: start;
    }

    .activity-panel {
      background: #fffefa;
      border: 1px solid #d8d7cf;
      border-radius: 4px;
      padding: 30px;
      scroll-margin-top: 110px;
    }

    .activity-panel.bias-panel {
      grid-column: 1 / -1;
      background: #e5e9e1;
    }

    .activity-panel h3 {
      font-family: Georgia, serif;
      font-size: 30px;
      font-weight: 400;
      line-height: 1.3;
      margin: 12px 0;
      color: #303532;
    }

    .activity-description {
      font-size: 14px;
      color: #666963;
      line-height: 1.8;
      margin-bottom: 24px;
    }

    .activity-input {
      display: block;
      width: 100%;
      min-height: 110px;
      padding: 16px;
      margin-bottom: 14px;
      border: 1px solid #c4cbc1;
      border-radius: 3px;
      background: #fffefa;
      color: #303532;
      resize: vertical;
    }

    .activity-button {
      display: inline-block;
      padding: 12px 20px;
      background: #43594f;
      color: white;
      border: 1px solid #43594f;
      border-radius: 3px;
      font-size: 13px;
      cursor: pointer;
    }

    .activity-button:hover:not(:disabled) {
      background: #303532;
    }

    .activity-button:disabled {
      opacity: 0.5;
      cursor: not-allowed;
    }

    .activity-question {
      margin: 22px 0;
      padding: 22px;
      background: #e9dfd5;
      border-left: 3px solid #a67d69;
      font-size: 15px;
      line-height: 1.8;
    }

    .activity-options {
      display: grid;
      gap: 10px;
      margin-top: 15px;
    }

    .activity-option {
      width: 100%;
      background: #f5f3ee;
      color: #303532;
      border: 1px solid #d8d7cf;
      border-radius: 3px;
      padding: 15px;
      text-align: left;
      line-height: 1.6;
      font-size: 14px;
    }

    .activity-option:hover:not(:disabled) {
      background: #e5e9e1;
      border-color: #61766d;
    }

    .myth-options {
      grid-template-columns: 1fr 1fr;
    }

    .myth-options .activity-option {
      text-align: center;
      font-weight: 600;
      padding: 18px;
    }

    .activity-result {
      margin-top: 22px;
      color: #303532;
      font-size: 14px;
      line-height: 1.8;
    }

    .activity-result:empty {
      display: none;
    }

    .activity-feedback {
      background: #e5e9e1;
      border: 1px solid #cbd2c6;
      border-radius: 3px;
      padding: 20px;
      margin-top: 14px;
    }

    .activity-feedback h4 {
      font-family: Georgia, serif;
      font-size: 21px;
      font-weight: 400;
      margin-bottom: 12px;
    }

    .activity-feedback p {
      margin-bottom: 12px;
      overflow-wrap: anywhere;
    }

    .activity-feedback a {
      display: block;
      margin-top: 14px;
      font-size: 12px;
      color: #43594f;
      text-decoration: underline;
      text-underline-offset: 4px;
      overflow-wrap: anywhere;
    }

    .activity-note {
      margin-top: 18px;
      font-size: 12px;
      line-height: 1.8;
      color: #666963;
    }

    .activity-error {
      background: #e9dfd5;
      padding: 14px;
      border-left: 3px solid #a67d69;
    }

    @media (max-width: 800px) {

      .activity-grid {
        grid-template-columns: 1fr;
      }

      .activity-panel {
        padding: 22px;
      }

      .activities-section {
        padding-top: 45px;
        padding-bottom: 45px;
      }

    }
  `;

  document.head.appendChild(styles);


  // ======================================
  // CREATE ACTIVITY INTERFACES
  // ======================================

  const section = document.createElement("section");

  section.id = "activities";
  section.className = "activities-section container";

  section.innerHTML = `
    <div class="section-heading">
      <div>
        <p class="eyebrow">
          QUESTION / REFLECT / UNLEARN
        </p>

        <h2>Put understanding into practice.</h2>
      </div>

      <p>
        Explore everyday assumptions and
        meaningful perspectives through
        interactive learning.
      </p>
    </div>

    <div class="activity-grid">

      <article class="activity-panel bias-panel"
               id="bias-activity">

        <p class="eyebrow">01 / RECOGNIZE</p>

        <h3>Challenge the Bias</h3>

        <p class="activity-description">
          Examine a statement for possible
          gender-based stereotypes and prejudice.
        </p>

        <form id="bias-form">

          <label for="bias-input">
            Statement to examine
          </label>

          <textarea
            id="bias-input"
            class="activity-input"
            maxlength="1500"
            required
            placeholder="Example: Men should never cry."
          ></textarea>

          <button class="activity-button"
                  id="bias-submit"
                  type="submit">
            Analyze statement
          </button>

        </form>

        <div id="bias-result"
             class="activity-result"
             aria-live="polite"></div>

        <p class="activity-note">
          This educational screening uses
          predefined language patterns.
          Context and wording matter.
          It does not determine someone's
          character or intentions.
          Avoid entering private information.
        </p>

      </article>

      <article class="activity-panel"
               id="scenario-activity">

        <p class="eyebrow">02 / REFLECT</p>

        <h3>Different Perspectives</h3>

        <p class="activity-description">
          Explore realistic situations and consider
          how your decisions can promote fairness
          and inclusion.
        </p>

        <button type="button"
                class="activity-button"
                id="scenario-start">
          Start a scenario
        </button>

        <div id="scenario-question"></div>

        <div id="scenario-options"
             class="activity-options"></div>

        <div id="scenario-result"
             class="activity-result"
             aria-live="polite"></div>

      </article>

      <article class="activity-panel"
               id="myth-activity">

        <p class="eyebrow">03 / UNLEARN</p>

        <h3>Myth vs. Fact</h3>

        <p class="activity-description">
          Challenge common misconceptions about
          gender, identity, and equality.
        </p>

        <button type="button"
                class="activity-button"
                id="myth-start">
          Start the activity
        </button>

        <div id="myth-question"></div>

        <div id="myth-options"
             class="activity-options myth-options"></div>

        <div id="myth-result"
             class="activity-result"
             aria-live="polite"></div>

      </article>

    </div>
  `;

  const anchor =
    document.querySelector("#rights") ||
    document.querySelector("#about") ||
    document.querySelector("#conversation");

  if (anchor) {
    anchor.before(section);
  } else {
    document.querySelector("main").appendChild(section);
  }


  // ======================================
  // HELPER FUNCTIONS
  // ======================================

  function element(id) {
    return document.getElementById(id);
  }

  async function request(endpoint, body) {

    const response = await fetch(
      "/api/activities/" + endpoint,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(body)
      }
    );

    if (!response.ok) {
      throw new Error(
        "Unable to complete the activity."
      );
    }

    return response.json();
  }

  function paragraph(parent, text) {

    const p = document.createElement("p");

    p.textContent = text;

    parent.appendChild(p);
  }

  function showError(target, message) {

    target.replaceChildren();

    const error = document.createElement("div");

    error.className = "activity-error";
    error.textContent = message;

    target.appendChild(error);
  }

  function createFeedback(target, title) {

    const card = document.createElement("div");

    card.className = "activity-feedback";

    const heading = document.createElement("h4");

    heading.textContent = title;

    card.appendChild(heading);

    target.appendChild(card);

    return card;
  }

  function addReference(parent, reference) {

    if (!reference) return;

    paragraph(
      parent,
      "Source: " + reference.source
    );

    if (!reference.url) return;

    try {

      const url = new URL(reference.url);

      if (url.protocol !== "https:") return;

      const link = document.createElement("a");

      link.href = url.href;
      link.textContent = "Read supporting reference";
      link.target = "_blank";
      link.rel = "noopener noreferrer";

      parent.appendChild(link);

    } catch {
      // Ignore malformed URLs.
    }
  }

  function optionButton(text, action) {

    const button = document.createElement("button");

    button.type = "button";
    button.className = "activity-option";
    button.textContent = text;

    button.addEventListener("click", action);

    return button;
  }

  function disableOptions(container, disabled) {

    container.querySelectorAll("button")
      .forEach(button => {
        button.disabled = disabled;
      });
  }

  function showQuestion(target, title, text) {

    target.replaceChildren();

    const card = document.createElement("div");

    card.className = "activity-question";

    if (title) {
      const heading = document.createElement("strong");
      heading.textContent = title;
      card.appendChild(heading);
    }

    paragraph(card, text);

    target.appendChild(card);
  }


  // ======================================
  // CHALLENGE THE BIAS
  // ======================================

  element("bias-form").addEventListener(
    "submit",
    async event => {

      event.preventDefault();

      const statement =
        element("bias-input").value.trim();

      if (!statement) return;

      const button = element("bias-submit");
      const target = element("bias-result");

      button.disabled = true;

      target.textContent =
        "Examining the statement...";

      try {

        const result = await request(
          "bias",
          { statement }
        );

        target.replaceChildren();

        if (
          result.status === "no_pattern_detected"
        ) {

          const card = createFeedback(
            target,
            "No predefined pattern detected"
          );

          paragraph(card, result.message);
          paragraph(card, result.limitation);

        } else if (
          result.status === "potential_bias_detected"
        ) {

          result.findings.forEach(finding => {

            const card = createFeedback(
              target,
              finding.category
            );

            paragraph(
              card,
              "Matched phrase: " +
              finding.matched_phrase
            );

            paragraph(
              card,
              "Explanation: " +
              finding.explanation
            );

            paragraph(
              card,
              "Inclusive alternative: " +
              finding.inclusive_alternative
            );

            addReference(
              card,
              finding.reference
            );

          });

          paragraph(
            target,
            result.context_warning
          );

          paragraph(
            target,
            result.limitation
          );

        } else {

          showError(
            target,
            result.message ||
            "Assessment unavailable."
          );

        }

      } catch (error) {

        showError(target, error.message);

      } finally {

        button.disabled = false;

      }

    }
  );


  // ======================================
  // DIFFERENT PERSPECTIVES
  // ======================================

  let activeScenario = "";

  const scenarioStart = element("scenario-start");
  const scenarioOptions = element("scenario-options");
  const scenarioResult = element("scenario-result");

  scenarioStart.addEventListener(
    "click",
    async () => {

      scenarioStart.disabled = true;

      scenarioOptions.replaceChildren();

      element("scenario-question").replaceChildren();

      scenarioResult.textContent =
        "Preparing a scenario...";

      try {

        const result = await request(
          "scenario",
          {
            category: "any",
            previous_id: activeScenario
          }
        );

        if (result.status !== "scenario_ready") {
          throw new Error("Scenario unavailable.");
        }

        activeScenario = result.scenario_id;

        scenarioResult.replaceChildren();

        showQuestion(
          element("scenario-question"),
          result.title,
          result.situation
        );

        Object.entries(result.options)
          .forEach(([letter, text]) => {

            scenarioOptions.appendChild(
              optionButton(
                letter + ". " + text,
                () => evaluateScenario(letter)
              )
            );

          });

        scenarioStart.textContent =
          "Skip to another scenario";

      } catch (error) {

        showError(
          scenarioResult,
          error.message
        );

      } finally {

        scenarioStart.disabled = false;

      }

    }
  );

  async function evaluateScenario(answer) {

    disableOptions(scenarioOptions, true);

    scenarioStart.disabled = true;

    scenarioResult.textContent =
      "Evaluating your response...";

    try {

      const result = await request(
        "scenario/answer",
        {
          scenario_id: activeScenario,
          answer
        }
      );

      if (result.status !== "evaluated") {
        throw new Error(
          result.message || "Evaluation unavailable."
        );
      }

      scenarioResult.replaceChildren();

      const card = createFeedback(
        scenarioResult,
        result.feedback
      );

      paragraph(
        card,
        "Your answer: " + result.selected_option
      );

      paragraph(
        card,
        "Recommended response: " +
        result.recommended_option
      );

      paragraph(card, result.explanation);

      paragraph(
        card,
        "Reflection: " + result.reflection
      );

      addReference(card, result.reference);

      scenarioStart.textContent =
        "Next scenario";

    } catch (error) {

      showError(
        scenarioResult,
        error.message
      );

      disableOptions(scenarioOptions, false);

    } finally {

      scenarioStart.disabled = false;

    }

  }


  // ======================================
  // MYTH VS. FACT
  // ======================================

  let activeMyth = "";

  const mythStart = element("myth-start");
  const mythOptions = element("myth-options");
  const mythResult = element("myth-result");

  mythStart.addEventListener(
    "click",
    async () => {

      mythStart.disabled = true;

      mythOptions.replaceChildren();

      element("myth-question").replaceChildren();

      mythResult.textContent =
        "Preparing a statement...";

      try {

        const result = await request(
          "myth-fact",
          {
            category: "any",
            previous_id: activeMyth
          }
        );

        if (result.status !== "statement_ready") {
          throw new Error("Statement unavailable.");
        }

        activeMyth = result.item_id;

        mythResult.replaceChildren();

        showQuestion(
          element("myth-question"),
          "Myth or Fact?",
          result.statement
        );

        ["Myth", "Fact"].forEach(answer => {

          mythOptions.appendChild(
            optionButton(
              answer,
              () => evaluateMyth(answer)
            )
          );

        });

        mythStart.textContent =
          "Skip to another statement";

      } catch (error) {

        showError(
          mythResult,
          error.message
        );

      } finally {

        mythStart.disabled = false;

      }

    }
  );

  async function evaluateMyth(answer) {

    disableOptions(mythOptions, true);

    mythStart.disabled = true;

    mythResult.textContent =
      "Evaluating your response...";

    try {

      const result = await request(
        "myth-fact",
        {
          item_id: activeMyth,
          answer: answer.toLowerCase()
        }
      );

      if (result.status !== "evaluated") {
        throw new Error(
          result.message || "Evaluation unavailable."
        );
      }

      mythResult.replaceChildren();

      const card = createFeedback(
        mythResult,
        result.feedback
      );

      paragraph(
        card,
        "Your answer: " + answer
      );

      paragraph(
        card,
        "Correct answer: " +
        result.correct_answer.toUpperCase()
      );

      paragraph(
        card,
        result.explanation
      );

      addReference(
        card,
        result.reference
      );

      mythStart.textContent =
        "Next statement";

    } catch (error) {

      showError(mythResult, error.message);

      disableOptions(mythOptions, false);

    } finally {

      mythStart.disabled = false;

    }

  }


  // ======================================
  // CONNECT EXPLORE CARDS
  // ======================================

  document.querySelectorAll("[data-activity]")
    .forEach(button => {

      button.addEventListener("click", () => {

        const destination = element(
          button.dataset.activity
        );

        if (destination) {

          destination.scrollIntoView({
            behavior: "smooth",
            block: "start"
          });

        }

      });

    });

})();