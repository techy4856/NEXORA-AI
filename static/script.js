// ======================================
// NEXORA AI - FRONTEND JAVASCRIPT
// ======================================

const chatForm = document.getElementById("chat-form");
const decisionForm = document.getElementById("decision-form");

const chatBox = document.getElementById("chat-box");
const analysisBox = document.getElementById("analysis");


// ======================================
// DISPLAY CHAT MESSAGES
// ======================================

function addMessage(role, text) {
    const element = document.createElement("div");

    element.className = "message " + role;
    element.textContent = text;

    chatBox.appendChild(element);
    chatBox.scrollTop = chatBox.scrollHeight;
}


// ======================================
// COMMUNICATE WITH PYTHON BACKEND
// ======================================

async function postJSON(url, payload) {
    const response = await fetch(url, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(
            data.error || "Something went wrong."
        );
    }

    return data;
}


// ======================================
// AI CHAT SYSTEM
// ======================================

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const input = document.getElementById("message");
    const button = chatForm.querySelector("button");

    const message = input.value.trim();

    if (!message) return;

    addMessage("user", message);

    input.value = "";
    button.disabled = true;

    try {
        const data = await postJSON("/api/chat", {
            message: message
        });

        addMessage("assistant", data.response);

    } catch (error) {
        addMessage(
            "assistant",
            "Error: " + error.message
        );

    } finally {
        button.disabled = false;
    }
});


// ======================================
// DECISION DNA ENGINE
// ======================================

decisionForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const button = decisionForm.querySelector("button");

    const goal = document.getElementById("goal").value.trim();

    const decision = document.getElementById("decision").value.trim();

    const reasoning = document.getElementById("reasoning").value.trim();

    if (!goal || !decision || !reasoning) {
        analysisBox.textContent = "Complete all fields.";
        return;
    }

    button.disabled = true;

    analysisBox.textContent = "🧠 NEXORA is analyzing your decision...";

    try {
        const data = await postJSON("/api/decision", {
            goal: goal,
            decision: decision,
            reasoning: reasoning
        });

        analysisBox.textContent = data.analysis;

    } catch (error) {
        analysisBox.textContent =
            "Error: " + error.message;

    } finally {
        button.disabled = false;
    }
});
// ======================================
// NEXORA DECISION DNA MEMORY SCANNER
// ======================================

const scanButton = document.getElementById("scan-button");

scanButton.addEventListener("click", async () => {
    const goal = document.getElementById("goal").value.trim();
    const decision = document.getElementById("decision").value.trim();
    const reasoning = document.getElementById("reasoning").value.trim();

    if (!goal || !decision || !reasoning) {
        analysisBox.textContent = "Complete all three fields first.";
        return;
    }

    scanButton.disabled = true;
    analysisBox.textContent = "Scanning Decision DNA memory...";

    try {
        const data = await postJSON("/api/scan", {
            goal: goal,
            decision: decision,
            reasoning: reasoning
        });

        analysisBox.textContent = data.analysis;

    } catch (error) {
        analysisBox.textContent = "Error: " + error.message;

    } finally {
        scanButton.disabled = false;
    }
});