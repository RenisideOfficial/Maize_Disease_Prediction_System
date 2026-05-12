// Handle Registration
if (document.getElementById("registerForm")) {
  const registerForm = document.getElementById("registerForm");
  const alertDiv = document.getElementById("alert");

  registerForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const formData = {
      username: document.getElementById("username").value,
      email: document.getElementById("email").value,
      password: document.getElementById("password").value,
      full_name: document.getElementById("full_name").value,
      role: document.getElementById("role").value,
    };

    try {
      const result = await api.register(formData);
      showAlert("Registration successful! Please login.", "success");
      setTimeout(() => {
        window.location.href = "login.html";
      }, 2000);
    } catch (error) {
      showAlert(error.message, "error");
    }
  });
}

// Handle Login
if (document.getElementById("loginForm")) {
  const loginForm = document.getElementById("loginForm");
  const alertDiv = document.getElementById("alert");

  loginForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const credentials = {
      username: document.getElementById("username").value,
      password: document.getElementById("password").value,
    };

    try {
      const result = await api.login(credentials);
      api.setToken(result.token);
      showAlert("Login successful! Redirecting...", "success");
      setTimeout(() => {
        window.location.href = "dashboard.html";
      }, 1500);
    } catch (error) {
      showAlert(error.message, "error");
    }
  });
}

// Handle Logout
if (document.getElementById("logoutBtn")) {
  document.getElementById("logoutBtn").addEventListener("click", () => {
    api.setToken(null);
    window.location.href = "../index.html";
  });
}

// Helper function to show alerts
function showAlert(message, type) {
  const alertDiv = document.getElementById("alert");
  if (alertDiv) {
    alertDiv.textContent = message;
    alertDiv.className = `alert alert-${type}`;
    alertDiv.style.display = "block";

    setTimeout(() => {
      alertDiv.style.display = "none";
    }, 5000);
  }
}
