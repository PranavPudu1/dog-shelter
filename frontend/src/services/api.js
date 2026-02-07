import axios from 'axios';

// Create an axios "instance" with default settings.
// Every request made with this instance will automatically:
// 1. Prefix the URL with '' (empty — because Vite proxy handles /api)
// 2. Include the JWT token if the user is logged in
const api = axios.create();

// "Interceptor" — runs before every request is sent.
// It grabs the JWT token from localStorage and adds it to the Authorization header.
// This way you don't have to manually add the token to every single API call.
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default api;
