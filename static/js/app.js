const fileInputs = [
  document.getElementById("file1"),
  document.getElementById("file2"),
  document.getElementById("file3"),
  document.getElementById("file4"),
];

const previews = [
  document.getElementById("preview1"),
  document.getElementById("preview2"),
  document.getElementById("preview3"),
  document.getElementById("preview4"),
];

const analyzeBtn = document.getElementById("analyzeBtn");
const statusEl = document.getElementById("status");
const resultsBody = document.getElementById("resultsBody");

const files = [null, null, null, null];

function setStatus(text) {
  statusEl.textContent = text;
}

function renderPreview(index, file) {
  const preview = previews[index];
  preview.innerHTML = "";

  if (!file) {
    const span = document.createElement("span");
    span.className = "placeholder";
    span.textContent = "No image";
    preview.appendChild(span);
    return;
  }

  const img = document.createElement("img");
  const reader = new FileReader();
  reader.onload = (e) => {
    img.src = e.target.result;
  };
  reader.readAsDataURL(file);
  preview.appendChild(img);
}

fileInputs.forEach((input, index) => {
  input.addEventListener("change", (event) => {
    const file = event.target.files[0] || null;
    files[index] = file;
    renderPreview(index, file);
    setStatus("Ready to analyze");
  });
});

analyzeBtn.addEventListener("click", async () => {
  if (files.some((f) => !f)) {
    setStatus("Upload all four fingerprints");
    resultsBody.innerHTML = "<p class=\"muted\">Please upload four images.</p>";
    return;
  }

  setStatus("Analyzing...");
  resultsBody.innerHTML = "<p class=\"muted\">Processing fingerprints.</p>";

  const formData = new FormData();
  files.forEach((file) => formData.append("files", file));

  try {
    const response = await fetch("/analyze", {
      method: "POST",
      body: formData,
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || "Analysis failed.");
    }

    resultsBody.innerHTML = "";
    data.results.forEach((result) => {
      const row = document.createElement("div");
      row.className = "result-row";
      const pair = `#${result.pair[0]} vs #${result.pair[1]}`;
      const verdict = result.match ? "Match" : "No match";
      row.innerHTML = `
        <span>${pair}</span>
        <strong>${verdict}</strong>
        <span class="muted">Distance: ${result.distance.toFixed(4)}</span>
      `;
      resultsBody.appendChild(row);
    });

    setStatus("Completed");
  } catch (error) {
    setStatus("Error");
    resultsBody.innerHTML = `<p class="muted">${error.message}</p>`;
  }
});

files.forEach((_, index) => renderPreview(index, null));
