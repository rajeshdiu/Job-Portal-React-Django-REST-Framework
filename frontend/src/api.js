import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000/api/",
});

// Attach access token automatically
API.interceptors.request.use((req) => {
  const token = localStorage.getItem("access");
  if (token) {
    req.headers.Authorization = `Bearer ${token}`;
  }
  return req;
});

// ================= AUTH =================

export const registerUser = (data) =>
  API.post("auth/register/", data);

export const loginUser = async (data) => {
  const response = await API.post("auth/login/", data);
  localStorage.setItem("access", response.data.access);
  localStorage.setItem("refresh", response.data.refresh);
  return response;
};

export const logoutUser = () => {
  localStorage.removeItem("access");
  localStorage.removeItem("refresh");
};

export const refreshToken = async () => {
  const refresh = localStorage.getItem("refresh");
  const response = await API.post("auth/token/refresh/", {
    refresh,
  });
  localStorage.setItem("access", response.data.access);
};

// ================= JOBS =================

export const getJobs = () =>
  API.get("jobs/JobListCreateView/");

export const createJob = (data) =>
  API.post("jobs/JobListCreateView/", data);

export const getJobDetail = (id) =>
  API.get(`jobs/${id}/`);

export const deleteJob = (id) =>
  API.delete(`jobs/${id}/`);

// ================= NOTIFICATIONS =================

export const getNotifications = () =>
  API.get("notifications/notifications/");

export const markAsRead = (id) =>
  API.post(`notifications/read/${id}/`);

export const markAllRead = () =>
  API.post("notifications/read-all/");
