const copy = {
  en: { overview: "Mission Overview", demo: "Demo Run", run: "Run synthetic demo", contracts: "API Contracts", safety: "Safety Boundary", locale: "العربية" },
  ar: { overview: "نظرة عامة", demo: "تشغيل تجريبي", run: "تشغيل بيانات اصطناعية", contracts: "واجهات البرمجة", safety: "حدود السلامة", locale: "English" }
};

let locale = "en";

function applyLocale() {
  document.documentElement.lang = locale;
  document.documentElement.dir = locale === "ar" ? "rtl" : "ltr";
  document.querySelectorAll("[data-i18n]").forEach((node) => {
    node.textContent = copy[locale][node.dataset.i18n];
  });
  document.querySelector("#locale-toggle").textContent = copy[locale].locale;
}

async function fetchJson(path, options) {
  const response = await fetch(path, options);
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return response.json();
}

function renderSummary(summary) {
  document.querySelector("#banner").textContent = summary.banner;
  document.querySelector("#tagline").textContent = summary.tagline;
  const counts = document.querySelector("#counts");
  counts.innerHTML = Object.entries(summary.counts)
    .map(([key, value]) => `<dt>${key}</dt><dd>${value}</dd>`)
    .join("");
  document.querySelector("#endpoint-list").innerHTML = summary.endpoints
    .map((endpoint) => `<li>${endpoint}</li>`)
    .join("");
}

async function boot() {
  try {
    renderSummary(await fetchJson("/api/v1/summary"));
  } catch (error) {
    renderSummary({
      banner: "EXERCISE / تمرين - DRILL MODE ONLY",
      tagline: "Sandbox-first geospatial hazard alerting and emergency drill coordination.",
      counts: { offlineStaticPreview: 1 },
      endpoints: ["POST /v1/observations/mock", "GET /v1/hazards/current", "POST /v1/alerts", "POST /v1/alerts/{id}/evaluate", "POST /v1/alerts/{id}/approve-drill", "POST /v1/alerts/{id}/simulate-publish", "POST /v1/drills", "GET /v1/drills/{id}/timeline"]
    });
  }
}

document.querySelector("#locale-toggle").addEventListener("click", () => {
  locale = locale === "en" ? "ar" : "en";
  applyLocale();
});

document.querySelector("#run-demo").addEventListener("click", async () => {
  const output = document.querySelector("#demo-output");
  output.textContent = "Running...";
  try {
    const result = await fetchJson("/api/v1/demo/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ synthetic: true })
    });
    output.textContent = JSON.stringify(result, null, 2);
  } catch (error) {
    output.textContent = `Start the API with: python services/api/app.py\n\n${error.message}`;
  }
});

applyLocale();
boot();
