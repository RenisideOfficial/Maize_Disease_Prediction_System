// Check authentication
if (
  !api.isAuthenticated() &&
  window.location.pathname.includes("dashboard.html")
) {
  window.location.href = "login.html";
}

// Load user info and history on dashboard load
if (window.location.pathname.includes("dashboard.html")) {
  document.addEventListener("DOMContentLoaded", async () => {
    await loadHistory();
  });
}

async function loadHistory() {
  const historyList = document.getElementById("historyList");

  try {
    const result = await api.getHistory();

    if (result.history && result.history.length > 0) {
      historyList.innerHTML = "";
      result.history.forEach((pred) => {
        const historyItem = document.createElement("div");
        historyItem.className = "history-item";
        historyItem.innerHTML = `
                    <div>
                        <strong>${pred.disease_name}</strong>
                        <br>
                        <small>Confidence: ${(pred.confidence_score * 100).toFixed(1)}%</small>
                    </div>
                    <div>
                        <small>${new Date(pred.prediction_date).toLocaleDateString()}</small>
                    </div>
                `;
        historyList.appendChild(historyItem);
      });
    } else {
      historyList.innerHTML =
        "<p>No predictions yet. Upload an image to get started!</p>";
    }
  } catch (error) {
    historyList.innerHTML = "<p>Error loading history. Please refresh.</p>";
  }
}
