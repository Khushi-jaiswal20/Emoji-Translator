document.addEventListener("DOMContentLoaded", function () {
  const copyBtn = document.getElementById("copyBtn");
  const downloadBtn = document.getElementById("downloadBtn");
  const output = document.getElementById("output");
  const clearBtn = document.getElementById("clearBtn");
  const ajaxBtn = document.getElementById("translateAjax");
  const textEl = document.getElementById("text");

  copyBtn.addEventListener("click", async () => {
    const text = output.innerText.trim();
    if (!text) return alert("Nothing to copy!");
    try {
      await navigator.clipboard.writeText(text);
      alert("Copied to clipboard ✅");
    } catch (e) {
      alert("Copy failed — try selecting and copying manually.");
    }
  });

  downloadBtn.addEventListener("click", () => {
    const text = output.innerText.trim();
    if (!text) return alert("Nothing to download!");
    const blob = new Blob([text], { type: "text/plain" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "emoji-translation.txt";
    a.click();
    URL.revokeObjectURL(url);
  });

  clearBtn.addEventListener("click", () => {
    textEl.value = "";
    output.innerText = "";
  });

  ajaxBtn.addEventListener("click", async () => {
    const text = textEl.value.trim();
    if (!text) { alert("Type something to translate!"); return; }
    try {
      const res = await fetch("/api/translate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text })
      });
      const data = await res.json();
      output.innerText = data.translated || "";
    } catch (e) {
      alert("AJAX failed — try regular Translate button.");
    }
  });
});
