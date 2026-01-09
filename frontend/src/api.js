import axios from "axios";

// API base URL - change this to your backend URL
const API_BASE_URL = "http://localhost:5000";

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

export const uploadImage = async (file) => {
  const formData = new FormData();
  formData.append("image", file);

  try {
    const response = await axios.post(`${API_BASE_URL}/upload`, formData, {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    });
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const analyzeImage = async (imageId) => {
  try {
    const response = await api.post("/analyze", { image_id: imageId });
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const generateKolam = async (
  gridSize,
  symmetry,
  dotMatrix,
  format = "svg"
) => {
  try {
    const response = await api.post(
      "/generate",
      {
        grid_size: gridSize,
        symmetry: symmetry,
        dot_matrix: dotMatrix,
        output_format: format,
      },
      {
        responseType: format === "svg" ? "text" : "blob",
      }
    );
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const regenerateFromAnalysis = async (
  imageId,
  symmetry,
  format = "svg"
) => {
  try {
    const response = await api.post(
      "/regenerate",
      {
        image_id: imageId,
        symmetry: symmetry,
        output_format: format,
      },
      {
        responseType: format === "svg" ? "text" : "blob",
      }
    );
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const generateFromDotCount = async (dotCount, symmetry) => {
  try {
    const response = await api.post(
      "/generate-from-dots",
      {
        dot_count: dotCount,
        symmetry: symmetry,
      },
      {
        responseType: "text",
      }
    );
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const getImagePreview = (imageId) => {
  return `${API_BASE_URL}/preview/${imageId}`;
};

export default api;
