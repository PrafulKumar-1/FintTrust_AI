import { defineStore } from 'pinia';
import api from '@/services/api';
import router from '@/router';

export const useAuthStore = defineStore('auth', {
  state: () => ({
    token: localStorage.getItem('token') || null,
    user: null,
  }),
  actions: {
    async login(credentials) {
      try {
        const response = await api.post('/auth/token', new URLSearchParams(credentials));
        this.token = response.data.access_token;
        localStorage.setItem('token', this.token);
        api.defaults.headers.common['Authorization'] = `Bearer ${this.token}`;
        await this.fetchUser();
        router.push('/');
      } catch (error) {
        console.error("Login failed:", error);
        // Handle login error (e.g., show a notification)
      }
    },
    async fetchUser() {
      if (this.token) {
        try {
          const response = await api.get('/users/me');
          this.user = response.data;
        } catch (error) {
          console.error("Failed to fetch user:", error);
          this.logout(); // If token is invalid, log out
        }
      }
    },
    logout() {
      this.token = null;
      this.user = null;
      localStorage.removeItem('token');
      delete api.defaults.headers.common['Authorization'];
      router.push('/login');
    },
  },
});