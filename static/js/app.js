/* ── State ──────────────────────────────────────────────────────────────── */
let selectedFile = null;
let selectedFormat = null;
let downloadBlob = null;
let downloadName = "";

/* ── DOM refs ───────────────────────────────────────────────────────────── */
const dropZone = document.getElementById("dropZone");
const fileInput = document.getElementById("fileInput");
const stepUpload = document.getElementById("step-upload");
const stepFormat = document.getElementById("step-format");
const stepDone = document.getElementById("step-done");
const fileName = document.getElementById("fileName");
const inputBadge = document.getElementById("inputBadge");
const formatGrid = document.getElementById("formatGrid");
const convertBtn = document.getElementById("convertBtn");
const btnLabel = document.getElementById("btnLabel");
const spinner = document.getElementById("spinner");
const resetBtn = document.getElementById("resetBtn");
const downloadBtn = document.getElementById("downloadBtn");
const convertAgain = document.getElementById("convertAgainBtn");
const doneSub = document.getElementById("doneSub");
const toast = document.getElementById("toast");

/* ── Drag-and-drop ──────────────────────────────────────────────────────── */
["dragenter", "dragover"].forEach((ev) =>
  dropZone.addEventListener(ev, (e) => {
    e.preventDefault();
    dropZone.classList.add("drag-over");
  }),
);
["dragleave", "drop"].forEach((ev) =>
  dropZone.addEventListener(ev, (e) => {
    e.preventDefault();
    dropZone.classList.remove("drag-over");
  }),
);
dropZone.addEventListener("drop", (e) => handleFile(e.dataTransfer.files[0]));
dropZone.addEventListener("click", () => fileInput.click());
fileInput.addEventListener("change", () => handleFile(fileInput.files[0]));

/* ── File handling ──────────────────────────────────────────────────────── */
async function handleFile(file) {
  if (!file) return;
  selectedFile = file;
  selectedFormat = null;
  downloadBlob = null;

  // Show file info
  fileName.textContent = file.name;
  const ext = file.name.split(".").pop().toLowerCase();
  inputBadge.textContent = ext;

  // Fetch supported output formats
  const form = new FormData();
  form.append("file", file);
  try {
    const res = await fetch("/api/formats", { method: "POST", body: form });
    const data = await res.json();
    if (!data.formats || data.formats.length === 0) {
      showToast(`".${ext}" files are not supported.`);
      return;
    }
    renderFormats(data.formats);
    show(stepFormat);
    hide(stepUpload);
  } catch {
    showToast("Could not read file. Please try again.");
  }
}

function renderFormats(formats) {
  formatGrid.innerHTML = "";
  selectedFormat = null;
  convertBtn.disabled = true;

  formats.forEach((fmt) => {
    const chip = document.createElement("button");
    chip.className = "fmt-chip";
    chip.textContent = fmt;
    chip.addEventListener("click", () => {
      document
        .querySelectorAll(".fmt-chip")
        .forEach((c) => c.classList.remove("selected"));
      chip.classList.add("selected");
      selectedFormat = fmt;
      convertBtn.disabled = false;
    });
    formatGrid.appendChild(chip);
  });
}

/* ── Conversion ─────────────────────────────────────────────────────────── */
convertBtn.addEventListener("click", async () => {
  if (!selectedFile || !selectedFormat) return;

  setLoading(true);

  const form = new FormData();
  form.append("file", selectedFile);
  form.append("target_format", selectedFormat);

  try {
    const res = await fetch("/api/convert", { method: "POST", body: form });

    if (!res.ok) {
      const data = await res.json().catch(() => ({ error: "Unknown error" }));
      throw new Error(data.error || `Server error ${res.status}`);
    }

    // Pull filename from Content-Disposition header
    const cd = res.headers.get("Content-Disposition") || "";
    const match = cd.match(/filename[^;=\n]*=((['"]).*?\2|[^;\n]*)/);
    downloadName = match
      ? match[1].replace(/['"]/g, "")
      : `${selectedFile.name.replace(/\.[^.]+$/, "")}.${selectedFormat}`;

    downloadBlob = await res.blob();
    doneSub.textContent = `Ready as "${downloadName}"`;

    hide(stepFormat);
    show(stepDone);
  } catch (err) {
    showToast(err.message);
  } finally {
    setLoading(false);
  }
});

/* ── Download ───────────────────────────────────────────────────────────── */
downloadBtn.addEventListener("click", () => {
  if (!downloadBlob) return;
  const url = URL.createObjectURL(downloadBlob);
  const a = Object.assign(document.createElement("a"), {
    href: url,
    download: downloadName,
  });
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
});

/* ── Reset ──────────────────────────────────────────────────────────────── */
resetBtn.addEventListener("click", reset);
convertAgain.addEventListener("click", reset);

function reset() {
  selectedFile = null;
  selectedFormat = null;
  downloadBlob = null;
  fileInput.value = "";
  hide(stepFormat);
  hide(stepDone);
  show(stepUpload);
}

/* ── Helpers ────────────────────────────────────────────────────────────── */
function show(el) {
  el.classList.remove("hidden");
}
function hide(el) {
  el.classList.add("hidden");
}

function setLoading(on) {
  convertBtn.disabled = on;
  btnLabel.textContent = on ? "Converting…" : "Convert";
  on ? show(spinner) : hide(spinner);
}

let toastTimer = null;
function showToast(msg) {
  toast.textContent = msg;
  show(toast);
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => hide(toast), 4500);
}
