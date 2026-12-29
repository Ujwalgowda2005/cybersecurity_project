const passwordInput = document.getElementById("password");
const toggleButton = document.getElementById("togglePassword");
const analyzeButton = document.getElementById("analyzeButton");
const clearButton = document.getElementById("clearButton");
const generateButton = document.getElementById("generateButton");
const commonPasswords = new Set(["123456", "password", "123456789", "qwerty", "admin", "password123", "welcome", "letmein", "iloveyou", "abc123"]);

function analyze(value) {
  const length = [...value].length;
  const uppercase = /[A-Z]/.test(value);
  const lowercase = /[a-z]/.test(value);
  const numbers = /\d/.test(value);
  const special = /[^\p{L}\p{N}\s]/u.test(value);
  const common = commonPasswords.has(value.toLowerCase());
  const sequential = /(12345|23456|34567|45678|56789|abcdef|bcdefg|cdefgh|qwerty|asdfgh)/i.test(value);
  const repeated = /(.)\1{3,}/u.test(value);
  let score = Math.min(length * 3, 45) + (uppercase ? 10 : 0) + (lowercase ? 10 : 0) + (numbers ? 10 : 0) + (special ? 10 : 0);
  if (common) score -= 45;
  if (sequential) score -= 20;
  if (repeated) score -= 15;
  score = Math.max(0, Math.min(100, score));
  let strength = (!value || length < 8 || common || sequential || score < 45) ? "Weak" : (length >= 15 && score >= 75 && !repeated ? "Strong" : "Medium");
  const tips = [];
  if (length < 15) tips.push("Try a longer passphrase; length is often more useful than complexity alone.");
  if (common) tips.push("Avoid passwords that appear on common-password lists.");
  if (sequential) tips.push("Avoid predictable sequences such as consecutive letters or numbers.");
  if (repeated) tips.push("Avoid long runs of the same character.");
  if (!uppercase || !lowercase) tips.push("Consider mixing uppercase and lowercase letters where it is natural.");
  if (!numbers && !special) tips.push("Add variety if it helps you create a less predictable password.");
  if (!tips.length) tips.push("Good progress. Keep this password unique and do not reuse it on other sites.");
  return {length, uppercase, lowercase, numbers, special, common, sequential, repeated, score, strength, tips};
}

function showAnalysis(result) {
  document.getElementById("emptyState").classList.add("hidden");
  document.getElementById("results").classList.remove("hidden");
  document.getElementById("strengthLabel").textContent = result.strength;
  document.getElementById("strengthLabel").className = result.strength.toLowerCase();
  document.getElementById("scoreValue").innerHTML = `${result.score}<span>/100</span>`;
  document.getElementById("meterFill").style.width = `${result.score}%`;
  const set = (id, ok, text = null) => document.getElementById(id).textContent = text || (ok ? "Passed" : "Review");
  set("lengthCheck", result.length >= 12, `${result.length} characters`);
  set("upperCheck", result.uppercase);
  set("lowerCheck", result.lowercase);
  set("numberCheck", result.numbers);
  set("specialCheck", result.special);
  set("commonCheck", !result.common, result.common ? "Found" : "Not found");
  set("patternCheck", !result.sequential && !result.repeated, result.sequential || result.repeated ? "Review" : "No obvious pattern");
  const list = document.getElementById("suggestions");
  list.replaceChildren(...result.tips.map(tip => { const li = document.createElement("li"); li.textContent = tip; return li; }));
  document.getElementById("saveMessage").textContent = "";
}

analyzeButton?.addEventListener("click", () => {
  const value = passwordInput.value;
  if (!value) { passwordInput.focus(); document.getElementById("saveMessage").textContent = "Enter a password first."; return; }
  const result = analyze(value);
  showAnalysis(result);
  window.lastKeyGuardResult = {strength: result.strength, score: result.score};
});
toggleButton?.addEventListener("click", () => {
  const visible = passwordInput.type === "text";
  passwordInput.type = visible ? "password" : "text";
  toggleButton.textContent = visible ? "Show" : "Hide";
});
clearButton?.addEventListener("click", () => {
  passwordInput.value = "";
  document.getElementById("results")?.classList.add("hidden");
  document.getElementById("emptyState")?.classList.remove("hidden");
  document.getElementById("saveMessage").textContent = "";
  window.lastKeyGuardResult = null;
  passwordInput.focus();
});
generateButton?.addEventListener("click", () => {
  const alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789!@#$%&*+-_";
  const bytes = new Uint32Array(20);
  crypto.getRandomValues(bytes);
  const generated = Array.from(bytes, n => alphabet[n % alphabet.length]).join("");
  passwordInput.value = generated;
  showAnalysis(analyze(generated));
  window.lastKeyGuardResult = analyze(generated);
});
document.getElementById("saveResult")?.addEventListener("click", async () => {
  const result = window.lastKeyGuardResult;
  if (!result) return;
  const message = document.getElementById("saveMessage");
  try {
    const response = await fetch("/history", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(result)});
    if (!response.ok) throw new Error("Could not save");
    message.textContent = "Anonymous result saved. No password was sent.";
  } catch (_error) {
    message.textContent = "Could not save this result. Please try again.";
  }
});
