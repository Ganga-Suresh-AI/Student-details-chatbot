const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const messages = document.getElementById("chat-messages");
const sendButton = document.getElementById("send-button");

function scrollToBottom() {
    messages.scrollTop = messages.scrollHeight;
}

function addUserMessage(text) {
    const row = document.createElement("div");
    row.className = "message-row user-row";

    const bubble = document.createElement("div");
    bubble.className = "message-bubble user-bubble";
    bubble.textContent = text;

    row.appendChild(bubble);
    messages.appendChild(row);
    scrollToBottom();
}

function addBotMessage(text) {
    const row = document.createElement("div");
    row.className = "message-row bot-row";

    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = "SA";

    const bubble = document.createElement("div");
    bubble.className = "message-bubble bot-bubble";
    bubble.textContent = text;

    row.append(avatar, bubble);
    messages.appendChild(row);
    scrollToBottom();
}

function addLoadingIndicator() {
    const row = document.createElement("div");
    row.className = "message-row bot-row";
    row.id = "typing-indicator";

    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = "SA";

    const bubble = document.createElement("div");
    bubble.className = "message-bubble bot-bubble typing-bubble";
    bubble.innerHTML = "<span></span><span></span><span></span>";

    row.append(avatar, bubble);
    messages.appendChild(row);
    scrollToBottom();
    return row;
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const question = input.value.trim();
    if (!question) return;

    addUserMessage(question);
    input.value = "";
    input.disabled = true;
    sendButton.disabled = true;

    const indicator = addLoadingIndicator();

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: question })
        });

        const data = await response.json();
        indicator.remove();

        if (!response.ok) {
            addBotMessage(data.error || "Sorry, something went wrong.");
            return;
        }

        addBotMessage(data.answer);
    } catch (error) {
        indicator.remove();
        addBotMessage("Sorry, I could not reach the assistant. Please try again.");
    } finally {
        input.disabled = false;
        sendButton.disabled = false;
        input.focus();
    }
});

input.focus();
