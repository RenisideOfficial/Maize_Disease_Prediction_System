// Handle image upload and prediction
if (window.location.pathname.includes("dashboard.html")) {
  const uploadArea = document.getElementById("uploadArea");
  const fileInput = document.getElementById("fileInput");
  const previewContainer = document.getElementById("previewContainer");
  const predictBtn = document.getElementById("predictBtn");
  const resultCard = document.getElementById("resultCard");
  const resultContent = document.getElementById("resultContent");
  const loading = document.getElementById("loading");

  // Click to upload
  uploadArea.addEventListener("click", () => {
    fileInput.click();
  });

  // Drag and drop
  uploadArea.addEventListener("dragover", (e) => {
    e.preventDefault();
    uploadArea.classList.add("drag-over");
  });

  uploadArea.addEventListener("dragleave", () => {
    uploadArea.classList.remove("drag-over");
  });

  uploadArea.addEventListener("drop", (e) => {
    e.preventDefault();
    uploadArea.classList.remove("drag-over");
    const file = e.dataTransfer.files[0];
    if (file) {
      handleFile(file);
    }
  });

  // File input change
  fileInput.addEventListener("change", (e) => {
    if (e.target.files[0]) {
      handleFile(e.target.files[0]);
    }
  });

  // Predict button click
  predictBtn.addEventListener("click", async () => {
    const file = fileInput.files[0];
    if (!file) return;

    // Hide result card, show loading
    resultCard.classList.remove("show");
    loading.style.display = "block";

    try {
      const result = await api.predict(file);
      displayResult(result);
      await loadHistory(); // Refresh history
    } catch (error) {
      alert("Prediction failed: " + error.message);
    } finally {
      loading.style.display = "none";
    }
  });

  function handleFile(file) {
    // Validate file type
    const allowedTypes = ["image/jpeg", "image/png", "image/jpg", "image/webp"];
    if (!allowedTypes.includes(file.type)) {
      alert("Please upload a valid image file (JPG, PNG, WEBP)");
      return;
    }

    // Validate file size (16MB)
    if (file.size > 16 * 1024 * 1024) {
      alert("File too large. Maximum size is 16MB");
      return;
    }

    // Show preview
    const reader = new FileReader();
    reader.onload = (e) => {
      previewContainer.innerHTML = `
                <img src="${e.target.result}" class="preview-image" alt="Preview">
            `;
      predictBtn.style.display = "block";
      resultCard.classList.remove("show");
    };
    reader.readAsDataURL(file);
  }

  function displayResult(result) {
    const isHealthy = result.disease_name === "Healthy";

    resultContent.innerHTML = `
            <div class="disease-name ${isHealthy ? "healthy" : "diseased"}">
                ${result.disease_name === "Northern Leaf Blight" ? "🌽" : "🍂"} ${result.disease_name}
            </div>
            <div class="confidence">
                <strong>Confidence Score:</strong> ${(result.confidence_score * 100).toFixed(1)}%
                <div class="confidence-bar">
                    <div class="confidence-fill" style="width: ${result.confidence_score * 100}%"></div>
                </div>
            </div>
            <div class="treatment">
                <strong>💊 Treatment Recommendation:</strong><br>
                ${result.treatment_recommendation.replace(/\n/g, "<br>")}
            </div>
        `;

    resultCard.classList.add("show");

    // Scroll to results
    resultCard.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }
}
