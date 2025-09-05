<template>
  <div class="trade-ticket">
    <h3>Place Order for {{ bond.name }}</h3>
    <form @submit.prevent="submitOrder">
      <div class="form-group">
        <label>Side</label>
        <div class="side-selector">
          <button type="button" :class="{ active: side === 'BUY' }" @click="side = 'BUY'">Buy</button>
          <button type="button" :class="{ active: side === 'SELL' }" @click="side = 'SELL'">Sell</button>
        </div>
      </div>
      <div class="form-group">
        <label for="quantity">Quantity (Fractions)</label>
        <input id="quantity" type="number" v-model.number="quantity" placeholder="e.g., 1000" required />
      </div>
      <div class="form-group">
        <label for="price">Price (per Fraction)</label>
        <input id="price" type="number" step="0.01" v-model.number="price" placeholder="e.g., 1.02" required />
      </div>
      <div class="order-summary">
        <p>Estimated Total: <strong>₹{{ estimatedTotal.toFixed(2) }}</strong></p>
      </div>
      <button type="submit" :disabled="isLoading">
        {{ isLoading? 'Submitting...' : 'Submit Order' }}
      </button>
      <p v-if="error" class="error">{{ error }}</p>
      <p v-if="successMessage" class="success">{{ successMessage }}</p>
    </form>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue';
import api from '@/services/api';

const props = defineProps({
  bond: {
    type: Object,
    required: true
  }
});

const side = ref('BUY');
const quantity = ref(null);
const price = ref(null);
const isLoading = ref(false);
const error = ref('');
const successMessage = ref('');

const estimatedTotal = computed(() => {
  return (quantity.value || 0) * (price.value || 0);
});

async function submitOrder() {
  isLoading.value = true;
  error.value = '';
  successMessage.value = '';
  try {
    const orderData = {
      bond_isin: props.bond.isin,
      side: side.value,
      order_type: 'LIMIT',
      quantity: quantity.value,
      price: price.value
    };
    const response = await api.post('/trading/orders', orderData);
    successMessage.value = `Order submitted successfully! Order ID: ${response.data.id}, Status: ${response.data.status}`;
    quantity.value = null;
    price.value = null;
  } catch (err) {
    error.value = err.response?.data?.detail || 'An error occurred while submitting the order.';
  } finally {
    isLoading.value = false;
  }
}
</script>

<template>
  <div class="trade-ticket">
    <h3>Place Order for {{ bond.name }}</h3>
    <form @submit.prevent="submitOrder">
      <div class="form-group">
        <label>Side</label>
        <div class="side-selector">
          <button type="button" :class="{ active: side === 'BUY' }" @click="side = 'BUY'">Buy</button>
          <button type="button" :class="{ active: side === 'SELL' }" @click="side = 'SELL'">Sell</button>
        </div>
      </div>
      <div class="form-group">
        <label for="quantity">Quantity (Fractions)</label>
        <input id="quantity" type="number" v-model.number="quantity" placeholder="e.g., 1000" required />
      </div>
      <div class="form-group">
        <label for="price">Price (per Fraction)</label>
        <input id="price" type="number" step="0.01" v-model.number="price" placeholder="e.g., 1.02" required />
      </div>
      <div class="order-summary">
        <p>Estimated Total: <strong>₹{{ estimatedTotal.toFixed(2) }}</strong></p>
      </div>
      <button type="submit" :disabled="isLoading">
        {{ isLoading ? 'Submitting...' : 'Submit Order' }}
      </button>
      <p v-if="error" class="error">{{ error }}</p>
      <p v-if="successMessage" class="success">{{ successMessage }}</p>
    </form>
  </div>
</template>

<style scoped>
.trade-ticket {
  border: 1px solid #ccc;
  padding: 1.5rem;
  border-radius: 8px;
  background-color: #fff;
}

.form-group {
  margin-bottom: 1rem;
}

.side-selector {
  display: flex;
  gap: 0.5rem;
}

.side-selector button {
  flex: 1;
  padding: 0.5rem;
  border: 1px solid #ccc;
  background-color: #f0f0f0;
  cursor: pointer;
}

.side-selector button.active {
  background-color: #007bff;
  color: white;
  border-color: #007bff;
}

.order-summary {
  margin: 1rem 0;
  padding: 0.5rem;
  background-color: #f8f9fa;
  border-radius: 4px;
}

.error {
  color: #dc3545;
  margin-top: 1rem;
}

.success {
  color: #28a745;
  margin-top: 1rem;
}
</style>