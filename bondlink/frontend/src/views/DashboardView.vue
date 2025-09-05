<template>
  <div class="dashboard">
    <h1>My Dashboard</h1>
    <div v-if="auth.user" class="user-info">
      <p>Welcome, {{ auth.user.email }}</p>
      <p>KYC Status: <span :class="kycStatusClass">{{ auth.user.kyc_status }}</span></p>
    </div>
    <div class="grid">
      <PortfolioSummary />
      <MarketNews />
    </div>
    <BondList />
  </div>
</template>

<script setup>
import { computed } from 'vue';
import { useAuthStore } from '@/stores/auth';
import PortfolioSummary from '@/components/PortfolioSummary.vue';
import MarketNews from '@/components/MarketNews.vue';
import BondList from '@/components/BondList.vue';

const auth = useAuthStore();

const kycStatusClass = computed(() => {
  if (!auth.user) return '';
  return `status-${auth.user.kyc_status}`;
});
</script>

<style scoped>
.dashboard {
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}
.user-info {
  margin-bottom: 2rem;
  padding: 1rem;
  background-color: #f9f9f9;
  border-radius: 8px;
}
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
  margin-bottom: 2rem;
}
.status-validated {
  color: #28a745;
  font-weight: bold;
  text-transform: capitalize;
}
.status-pending {
  color: #ffc107;
  font-weight: bold;
  text-transform: capitalize;
}
.status-rejected {
  color: #dc3545;
  font-weight: bold;
  text-transform: capitalize;
}
</style>