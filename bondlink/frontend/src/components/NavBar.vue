<template>
  <nav class="navbar">
    <div class="nav-container">
      <router-link to="/" class="nav-logo">BondLink</router-link>
      <div class="nav-menu">
        <router-link to="/">Dashboard</router-link>
        <a href="#" @click.prevent="auth.logout" v-if="auth.user">Logout</a>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth';

const auth = useAuthStore();
</script>

<style scoped>
.navbar {
  background-color: #333;
  color: white;
  padding: 1rem;
}

.nav-container {
  display: flex;
  justify-content: space-between;
  align-items: center;
  max-width: 1200px;
  margin: 0 auto;
}

.nav-logo {
  font-weight: bold;
  font-size: 1.5rem;
  color: white;
  text-decoration: none;
}

.nav-menu a {
  color: white;
  text-decoration: none;
  margin-left: 1rem;
}
</style>