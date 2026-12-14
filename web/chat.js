// ========================================
// Equally - Chat and User Interactions
// ========================================

const form = document.querySelector("#chat");
const input = document.querySelector("#message");
const messages = document.querySelector("#messages");
const status = document.querySelector("#status");
const reset = document.querySelector("#reset");
const send = document.querySelector("#send");

let busy = true;
let configured = false;
let typingRow = null;
let typingTimer = null;

// ========================================
// REQUEST MANAGEMENT
// ========================================

async function request(path, body) {
  const options = body === undefined
    ? {}
    : {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(body)
      };

  const response = await fetch(path, options);

  let result;

  try {
    result = await response.json();
  } catch {
    throw new Error(
      "The server returned an unexpected response."
    );
  }

  if (!response.ok) {
    throw new Error(
      typeof result.detail === "string"
        ? result.detail
        : "Unable to complete the request."
    );
  }

  return result;
}

function setBusy(value) {
  busy = value;

  reset.disabled = value;
  send.disabled = value || !configured;
  input.readOnly = value || !configured;

  form.setAttribute(
    "aria-busy",
    String(value)
  );

  document
    .querySelectorAll("[data-prompt]")
    .forEach(button => {
      button.disabled = value || !configured;
    });
}

function scrollToBottom() {
  messages.scrollTop = messages.scrollHeight;
}

// ========================================
// SAFE RESPONSE RENDERING
// ========================================

function renderText(element, text) {
  const parts = String(text).split(
    /(https?:\/\/[^\s<>"']+)/g
  );

  parts.forEach(part => {
    if (!/^https?:\/\//i.test(part)) {
      element.appendChild(
        document.createTextNode(part)
      );
      return;
    }

    const clean = part.replace(/[.,;!?]+$/, "");
    const trailing = part.slice(clean.length);

    try {
      const url = new URL(clean);

      if (!["http:", "https:"].includes(url.protocol)) {
        throw new Error("Invalid URL");
      }

      const link = document.createElement("a");

      link.href = url.href;
      link.textContent = clean;
      link.target = "_blank";
      link.rel = "noopener noreferrer";

      element.appendChild(link);

      if (trailing) {
        element.appendChild(
          document.createTextNode(trailing)
        );
      }

    } catch {
      element.appendChild(
        document.createTextNode(part)
      );
    }
  });
}

function addMessage(role, message) {
  const isUser = role === "user";

  const row = document.createElement("article");

  row.className = isUser
    ? "user"
    : "assistant";

  const heading = document.createElement("div");
  heading.className = "message-heading";

  const avatar = document.createElement("span");
  avatar.className = "message-avatar";
  avatar.textContent = isUser ? "U" : "=";

  avatar.setAttribute("aria-hidden", "true");

  const name = document.createElement("span");
  name.textContent = isUser ? "You" : "Equally";

  heading.append(avatar, name);

  const content = document.createElement("div");
  content.className = "message-body";

  if (isUser) {
    content.textContent = message;
  } else {
    renderText(content, message);
  }

  row.append(heading, content);
  messages.appendChild(row);

  scrollToBottom();

  return row;
}

// ========================================
// THINKING INDICATOR
// ========================================

function showTyping() {
  hideTyping();

  typingRow = addMessage(
    "assistant",
    "Preparing a response"
  );

  const content = typingRow.lastElementChild;

  content.classList.add("typing");

  let dots = 0;

  typingTimer = setInterval(() => {
    dots = (dots + 1) % 4;

    content.textContent =
      "Preparing a response" + ".".repeat(dots);

    scrollToBottom();
  }, 450);
}

function hideTyping() {
  if (typingTimer !== null) {
    clearInterval(typingTimer);
    typingTimer = null;
  }

  if (typingRow) {
    typingRow.remove();
    typingRow = null;
  }
}

// ========================================
// CHAT SUBMISSION
// ========================================

form.addEventListener("submit", async event => {
  event.preventDefault();

  const message = input.value.trim();

  if (!message || busy || !configured) return;

  setBusy(true);

  status.textContent =
    "Equally is preparing a response...";

  const userRow = addMessage(
    "user",
    message
  );

  input.value = "";

  showTyping();

  try {
    const result = await request(
      "/api/chat",
      { message }
    );

    hideTyping();

    addMessage(
      "assistant",
      result.answer
    );

    const tools = Array.isArray(result.tools)
      ? result.tools
      : [];

    status.textContent = tools.length
      ? "Tools requested: " + tools.join(", ")
      : "Response received.";

  } catch (error) {
    hideTyping();

    userRow.remove();

    input.value = message;

    status.textContent =
      "Unable to reply: " + error.message;

  } finally {
    setBusy(false);
    input.focus();
    scrollToBottom();
  }
});

// ========================================
// KEYBOARD CONTROLS
// ========================================

input.addEventListener("keydown", event => {
  if (
    event.key === "Enter" &&
    !event.shiftKey &&
    !event.isComposing
  ) {
    event.preventDefault();

    if (
      !busy &&
      configured &&
      input.value.trim()
    ) {
      form.requestSubmit();
    }
  }
});

// ========================================
// TOPIC CARDS AND CONVERSATION STARTERS
// ========================================

document
  .querySelectorAll("[data-prompt]")
  .forEach(button => {

    button.addEventListener("click", () => {
      if (busy || !configured) return;

      const prompt = button.dataset.prompt;

      document
        .querySelector("#conversation")
        .scrollIntoView({
          behavior: "smooth",
          block: "start"
        });

      // Preserve any unfinished message.

      if (input.value.trim()) {
        status.textContent =
          "Finish or clear your current message first.";

        input.focus();
        return;
      }

      input.value = prompt;
      input.focus({ preventScroll: true });

      status.textContent =
        "Your question is ready. Send when you are.";
    });

  });

// ========================================
// RESET CONVERSATION
// ========================================

reset.addEventListener("click", async () => {
  if (busy) return;

  setBusy(true);

  status.textContent =
    "Starting a new conversation...";

  try {
    await request("/api/reset", {});

    hideTyping();
    messages.replaceChildren();
    input.value = "";

    status.textContent = configured
      ? "New conversation started."
      : "Configure the API key and project prompt.";

  } catch (error) {
    status.textContent = error.message;

  } finally {
    setBusy(false);
    input.focus();
  }
});

// ========================================
// APPLICATION INITIALIZATION
// ========================================

async function initialize() {
  setBusy(true);

  try {
    const session = await request(
      "/api/session"
    );

    configured = Boolean(
      session.configured
    );

    messages.replaceChildren();

    const history = Array.isArray(
      session.messages
    ) ? session.messages : [];

    history.forEach(message => {
      addMessage(
        message.role,
        message.content
      );
    });

    status.textContent = configured
      ? "Ready to talk."
      : "Add your project prompt and API key to begin.";

    setBusy(false);

    scrollToBottom();

  } catch (error) {
    status.textContent =
      error.message + " Refresh to reconnect.";
  }
}

initialize();