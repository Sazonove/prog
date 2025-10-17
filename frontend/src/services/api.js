import axios from 'axios'

const API = axios.create({
    baseURL: '/api',
});

export const updateUser = (email, data) => {
  return API.put(`/auth/users/${encodeURIComponent(email)}`, data);
};

export const getUserProgress = (email) => {
    return API.get(`/progress/${encodeURIComponent(email)}`);
};

export const updateUserProgress = (email, lesson_id, status) => {
    return API.patch(`/progress/${encodeURIComponent(email)}`, {
        lesson_id: lesson_id,
        status,
    });
};

export default API;