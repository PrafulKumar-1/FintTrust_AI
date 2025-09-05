import { defineStore } from 'pinia';
import api from '@/services/api';

export const useBondsStore = defineStore('bonds', {
  state: () => ({
    bonds: [],
    currentBond: null,
    isLoading: false,
  }),
  actions: {
    async fetchBonds() {
      this.isLoading = true;
      try {
        const response = await api.get('/bonds/');
        this.bonds = response.data;
      } catch (error) {
        console.error("Failed to fetch bonds:", error);
      } finally {
        this.isLoading = false;
      }
    },
    async fetchBondByIsin(isin) {
      this.isLoading = true;
      try {
        // This endpoint doesn't exist yet, but shows the pattern
        // const response = await api.get(`/bonds/${isin}`);
        // For now, find it in the list
        this.currentBond = this.bonds.find(b => b.isin === isin) || null;
      } catch (error) {
        console.error(`Failed to fetch bond ${isin}:`, error);
      } finally {
        this.isLoading = false;
      }
    },
  },
});