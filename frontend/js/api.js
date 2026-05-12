// API Configuration
const API_BASE_URL = "http://localhost:5000/api";

// Store auth token
let authToken = localStorage.getItem("maize_token");

// API Service
const api = {
  async request(endpoint, method = "GET", data = null, isFormData = false) {
    const headers = {};

    if (authToken) {
      headers["Authorization"] = `Bearer ${authToken}`;
    }

    if (!isFormData && data) {
      headers["Content-Type"] = "application/json";
    }

    const config = {
      method,
      headers,
      body: isFormData ? data : data ? JSON.stringify(data) : null,
    };

    try {
      const response = await fetch(`${API_BASE_URL}${endpoint}`, config);
      const result = await response.json();

      if (!response.ok) {
        throw new Error(result.error || result.message || "Request failed");
      }

      return result;
    } catch (error) {
      console.error("API Error:", error);
      throw error;
    }
  },

  setToken(token) {
    authToken = token;
    if (token) {
      localStorage.setItem("maize_token", token);
    } else {
      localStorage.removeItem("maize_token");
    }
  },

  getToken() {
    return authToken;
  },

  isAuthenticated() {
    return !!authToken;
  },

  // Auth endpoints
  register(userData) {
    return this.request("/auth/register", "POST", userData);
  },

  login(credentials) {
    return this.request("/auth/login", "POST", credentials);
  },

  // Prediction endpoints
  predict(imageFile) {
    const formData = new FormData();
    formData.append("image", imageFile);
    return this.request("/predict", "POST", formData, true);
  },

  getHistory() {
    return this.request("/history", "GET");
  },
};
