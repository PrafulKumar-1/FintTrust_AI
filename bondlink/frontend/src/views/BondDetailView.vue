<template>
  <div class="bond-detail-view" v-if="bond">
    <h1>{{ bond.name }} ({{ bond.isin }})</h1>
    <div class="details-grid">
      <div class="bond-info">
        <h3>Bond Details</h3>
        <ul>
          <li><strong>Issuer:</strong> {{ bond.issuer }}</li>
          <li><strong>Coupon Rate:</strong> {{ bond.coupon_rate }}%</li>
          <li><strong>Maturity Date:</strong> {{ bond.maturity_date }}</li>
          <li><strong>Credit Rating:</strong> {{ bond.credit_rating }}</li>
          <li><strong>Face Value:</strong> ₹{{ bond.face_value }}</li>
        </ul>
      </div>
      <TradeTicket :bond="bond" />
    </div>
  </div>
  <div v-else>
    <p>Loading bond details...</p>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useBondsStore } from '@/stores/bonds';
import TradeTicket from '@/components/TradeTicket.vue';

const props = defineProps({
  isin: {
    type: String,
    required: true
  }
});

const bondsStore = useBondsStore();
const bond = ref(null);

onMounted(async () => {
  // Ensure bonds are fetched if not already present
  if (bondsStore.bonds.length === 0) {
    await bondsStore.fetchBonds();
  }
  await bondsStore.fetchBondByIsin(props.isin);
  bond.value = bondsStore.currentBond;
});
</script>

<style scoped>
.bond-detail-view {
  padding: 2rem;
  max-width: 1000px;
  margin: 0 auto;
}
.details-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
  margin-top: 2rem;
}
.bond-info ul {
  list-style: none;
  padding: 0;
}
.bond-info li {
  padding: 0.5rem 0;
  border-bottom: 1px solid #eee;
}
</style>
