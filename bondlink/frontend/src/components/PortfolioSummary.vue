<template>
  <div class="portfolio-summary card">
    <h3>Portfolio Summary</h3>
    <p>Total Value: <strong>₹1,23,456.78</strong></p>
    <p>Day's Gain/Loss: <span class="positive">+₹543.21 (+0.44%)</span></p>
  </div>
</template>

<script>
export default {
  name: 'PortfolioSummary'
}
</script>

<style scoped>
.card {
  border: 1px solid #ccc;
  padding: 1rem;
  border-radius: 8px;
}

.positive { color: #28a745; }
.negative { color: #dc3545; }
</style>