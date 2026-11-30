<script setup lang="ts">
import { clearGlobalError, globalErrorState } from "@/utils/globalError";
</script>

<template>
  <div class="app-shell">
    <div v-if="globalErrorState.message" class="global-error" role="alert">
      <span class="global-error-text">{{ globalErrorState.message }}</span>
      <button
        class="global-error-close"
        type="button"
        @click="clearGlobalError"
      >
        关闭
      </button>
    </div>
    <router-view />
  </div>
</template>

<style scoped>
.global-error {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  margin-bottom: 1rem;
  padding: 0.65rem 0.9rem;
  border: 1px solid #fecaca;
  border-radius: var(--radius-md);
  background: #fef2f2;
  color: #991b1b;
  font-size: 0.9rem;
  line-height: 1.5;
  animation: rise-in 0.3s var(--ease-out) both;
}

.global-error-text {
  word-break: break-word;
}

.global-error-close {
  flex-shrink: 0;
  border: 1px solid #fca5a5;
  background: #fee2e2;
  color: #991b1b;
  border-radius: var(--radius-sm);
  padding: 0.2rem 0.6rem;
  font-size: 0.8rem;
  cursor: pointer;
}
</style>
