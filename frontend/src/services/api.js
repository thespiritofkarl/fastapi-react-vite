import axios from 'axios';

// The base URL comes from an environment variable (managed by Vite or Docker)
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8080';

const api = axios.create({
  baseURL: `${API_URL}/api/v1`,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const UserAPI = {
  getAll: () => api.get('/users/'),
  getById: (email) => api.get(`/users/${email}`),
  create: (data) => api.post('/users/', data),
  delete: (email) => api.delete(`/users/${email}`),
};

export const SiteAPI = {
  getAll: () => api.get('/sites/'),
  getById: (id) => api.get(`/sites/${id}`),
  create: (data) => api.post('/sites/', data),
  delete: (id) => api.delete(`/sites/${id}`),
};

export const StudyAPI = {
  getAll: () => api.get('/studies/'),
  getById: (id) => api.get(`/studies/${id}`),
  create: (data) => api.post('/studies/', data),
  delete: (id) => api.delete(`/studies/${id}`),
};

export const FileAPI = {
  upload: (formData) => api.post('/files/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  }),
  getDownloadUrl: (filename) => api.get(`/files/download/${encodeURIComponent(filename)}`),
};

export default api;
