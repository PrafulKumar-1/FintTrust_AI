<template>
  <div class="bond-list">
    <h3>Available Bonds</h3>
    <div v-if="bondsStore.isLoading">Loading...</div>
    <table v-else>
      <thead>
        <tr>
          <th>ISIN</th>
          <th>Name</th>
          <th>Coupon</th>
          <th>Maturity</th>
          <th>Rating</th>
          <th>Action</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="bond in bondsStore.bonds" :key="bond.isin">
          <td>{{ bond.isin }}</td>
          <td>{{ bond.name }}</td>
          <td>{{ bond.coupon_rate }}%</td>
          <td>{{ bond.maturity_date }}</td>
          <td>{{ bond.credit_rating }}</td>
          <td>
            <router-link :to="{ name: 'bond-detail', params: { isin: bond.isin } }">Trade</router-link>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { onMounted } from 'vue';
import { useBondsStore } from '@/stores/bonds';

const bondsStore = useBondsStore();

onMounted(() => {
  bondsStore.fetchBonds();
});
</script>

<style scoped>
table { width: 100%; border-collapse: collapse; margin-top: 1rem; }
th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
th { background-color: #f2f2f2; }
</style>