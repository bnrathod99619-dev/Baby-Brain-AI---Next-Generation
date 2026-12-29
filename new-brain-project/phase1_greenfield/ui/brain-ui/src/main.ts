import { mountApp } from "./app";

const root = document.getElementById("app");
if (!root) {
  throw new Error("Missing UI root element #app.");
}

mountApp(root).catch((error: unknown) => {
  const message = document.createElement("p");
  message.className = "error-message";
  message.textContent =
    "UI શરૂ થઈ શક્યું નથી. વિગતો browser developer consoleમાં ઉપલબ્ધ છે.";
  root.replaceChildren(message);
  console.error("UI initialization failed.", error);
});
