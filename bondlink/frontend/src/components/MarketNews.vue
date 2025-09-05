<template>
  <div class="market-news card">
    <h3>Market News & Sentiment</h3>
    <ul>
      <li>
        SEBI introduces new liquidity window for corporate bonds. 
        <span class="positive">(Positive)</span>
      </li>
      <li>
        RBI holds repo rate steady, bond yields react. 
        <span class="neutral">(Neutral)</span>
      </li>
      <li>
        Issuer XYZ Corp faces credit rating downgrade. 
        <span class="negative">(Negative)</span>
      </li>
    </ul>
  </div>
</template>

<style scoped>
.card {
  border: 1px solid #ccc;
  padding: 1rem;
  border-radius: 8px;
}

ul {
  list-style: none;
  padding: 0;
}

li {
  margin-bottom: 0.5rem;
}

.positive {
  color: #28a745;
  font-weight: bold;
}

.neutral {
  color: #6c757d;
  font-weight: bold;
}

.negative {
  color: #dc3545;
  font-weight: bold;
}
</style>