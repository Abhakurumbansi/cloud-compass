/* ===============================
   Dynamic Cost Calculator
================================ */
function getBaseNumericCost(cloud, budget, projectType, experience) {
  let baseCost = {
    AWS: 1200,
    Azure: 3000,
    GCP: 2000
  };

  let cost = baseCost[cloud];

  // Budget impact
  if (budget === "low") cost *= 0.6;
  if (budget === "medium") cost *= 1.0;
  if (budget === "high") cost *= 1.5;

  // Project type impact
  if (projectType === "student") cost *= 0.7;
  if (projectType === "ai" || projectType === "data") cost *= 1.6;
  if (projectType === "enterprise") cost *= 1.8;

  // Experience impact
  if (experience === "beginner") cost *= 0.8;
  if (experience === "expert") cost *= 1.3;

  return Math.round(cost);
}

function getDynamicCost(cloud, budget, projectType, experience) {
  return `₹${getBaseNumericCost(cloud, budget, projectType, experience)} / month`;
}

/* ===============================
   Risk Badge
================================ */
function riskBadge(level) {
  const map = {
    Low: "risk-low",
    Medium: "risk-medium",
    High: "risk-high",
    Critical: "risk-critical"
  };
  return `<span class="risk-badge ${map[level] || "risk-medium"}">${level}</span>`;
}

/* ===============================
   Form Submit
================================ */
document.getElementById("cloudForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const resultDiv = document.getElementById("result");
  resultDiv.innerHTML = "<p>⏳ Evaluating cloud options...</p>";

  const payload = {
    budget: document.getElementById("budget").value,
    project_type: document.getElementById("project").value,
    experience: document.getElementById("experience").value,
    region: document.getElementById("region").value
  };

  try {
    const res = await fetch("/evaluate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    if (!res.ok) throw new Error("Backend evaluation failed");

    const data = await res.json();

    /* -----------------------------
       Tables
    ----------------------------- */
    let tableRows = "";
    let breakdownRows = "";

    for (const cloud in data.comparison) {
      const info = data.comparison[cloud];
      const b = info.score_breakdown;

      tableRows += `
        <tr>
          <td>${cloud}</td>
          <td>${info.score}</td>
          <td>${data.trade_offs[cloud].pros[0]}</td>
          <td>${data.trade_offs[cloud].cons[0]}</td>
        </tr>
      `;

      breakdownRows += `
        <tr>
          <td>${cloud}</td>
          <td>${b.budget ?? 0}</td>
          <td>${b.experience ?? 0}</td>
          <td>${b.project_type ?? 0}</td>
          <td>${b.region ?? 0}</td>
          <td><strong>${info.score}</strong></td>
        </tr>
      `;
    }

    /* -----------------------------
       COST BAR CHART (REAL GRAPH)
    ----------------------------- */
    const numericCosts = ["AWS", "Azure", "GCP"].map(cloud =>
      getBaseNumericCost(
        cloud,
        payload.budget,
        payload.project_type,
        payload.experience
      )
    );

    const maxCost = Math.max(...numericCosts);

    const costChart = ["AWS", "Azure", "GCP"].map((cloud, idx) => {
      const cost = numericCosts[idx];
      const width = Math.max(10, Math.round((cost / maxCost) * 100));

      return `
        <div class="cost-row">
          <span class="cloud-label">${cloud}</span>
          <div class="cost-bar">
            <div class="cost-fill" style="width:${width}%"></div>
          </div>
          <span class="cost-value">₹${cost}</span>
        </div>
      `;
    }).join("");

    /* -----------------------------
       Confidence
    ----------------------------- */
    const confidencePercent = Math.round(data.confidence_score * 100);

    /* -----------------------------
       Render Result
    ----------------------------- */
    resultDiv.innerHTML = `
      <div class="result-card">
        <h3>✅ Recommended Cloud: ${data.recommended_cloud}</h3>

        <p><strong>Persona:</strong> ${data.user_persona}</p>
        <p>${data.persona_explanation}</p>

        <p><strong>Confidence:</strong> ${confidencePercent}%</p>
        <div class="confidence-bar">
          <div class="confidence-fill" style="--confidence:${confidencePercent}%"></div>
        </div>

        <h4>📊 Cloud Comparison</h4>
        <table>
          <tr>
            <th>Cloud</th>
            <th>Total Score</th>
            <th>Strength</th>
            <th>Weakness</th>
          </tr>
          ${tableRows}
        </table>

        <h4>📐 Score Breakdown</h4>
        <table>
          <tr>
            <th>Cloud</th>
            <th>Budget</th>
            <th>Experience</th>
            <th>Project</th>
            <th>Region</th>
            <th>Total</th>
          </tr>
          ${breakdownRows}
        </table>

        <h4>💸 Cost Comparison (Visual)</h4>
        <div class="cost-chart">${costChart}</div>

        <h4>⚠️ Risk Assessment</h4>
        <ul>
          ${Object.entries(data.comparison).map(([cloud, info]) => `
            <li>
              <strong>${cloud}:</strong>
              ${Object.entries(info.risks)
                .map(([r, lvl]) => `${r.replace("_", " ")} ${riskBadge(lvl)}`)
                .join(", ")}
            </li>
          `).join("")}
        </ul>

        <h4>🧠 Why this decision?</h4>
        <ul>
          ${data.decision_trace.map(step => `<li>${step}</li>`).join("")}
        </ul>
      </div>
    `;

  } catch (error) {
    console.error(error);
    resultDiv.innerHTML = `
      <div class="result-card">
        <h3>❌ Error</h3>
        <p>Could not fetch recommendation. Please try again.</p>
      </div>
    `;
  }
});
