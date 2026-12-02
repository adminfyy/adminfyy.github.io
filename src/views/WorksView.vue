<script setup lang="ts">
import { works } from "@/data/works";
</script>

<template>
  <main class="works-page">
    <header class="works-hero">
      <p class="kicker">PORTFOLIO</p>
      <h1>作品集</h1>
      <p class="lead">
        前端工程、浏览器实验与交互小游戏的集合，点击任意卡片即可进入体验。
      </p>
    </header>

    <section class="works-grid">
      <router-link
        v-for="(work, index) in works"
        :key="work.to"
        :to="work.to"
        class="work-card"
        :style="{ animationDelay: `${index * 0.06}s` }"
      >
        <div class="work-emoji">{{ work.emoji }}</div>
        <div class="work-body">
          <div class="work-head">
            <span class="work-title">{{ work.title }}</span>
            <span class="work-tag">{{ work.tag }}</span>
          </div>
          <p class="work-desc">{{ work.desc }}</p>
        </div>
        <span class="work-arrow">→</span>
      </router-link>
    </section>

    <router-link class="back-link" to="/">← 返回 AI 助手</router-link>
  </main>
</template>

<style scoped>
.works-page {
  width: 100%;
  max-width: 960px;
  margin: 0 auto;
  display: grid;
  gap: 1.5rem;
  animation: rise-in 0.5s var(--ease-out) both;
}

@keyframes rise-in {
  from {
    opacity: 0;
    transform: translateY(12px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.works-hero {
  padding: 2rem;
  border-radius: var(--radius-xl);
  background: linear-gradient(135deg, #312e81, #4f46e5 50%, #7c3aed);
  color: #fff;
  box-shadow: var(--shadow-xl);
  position: relative;
  overflow: hidden;
}

.works-hero::before {
  content: "";
  position: absolute;
  inset: 0;
  background: radial-gradient(
      circle at 78% 10%,
      rgba(255, 255, 255, 0.14),
      transparent 36%
    ),
    radial-gradient(
      circle at 20% 92%,
      rgba(167, 139, 250, 0.2),
      transparent 42%
    );
  pointer-events: none;
}

.kicker {
  text-transform: uppercase;
  letter-spacing: 0.12em;
  font-size: 12px;
  opacity: 0.75;
  font-weight: 600;
}

.works-hero h1 {
  font-family: var(--font-display);
  font-size: clamp(1.8rem, 4.5vw, 2.6rem);
  line-height: 1.12;
  margin: 0.4rem 0 0.6rem;
  color: #fff;
  letter-spacing: -0.03em;
}

.lead {
  max-width: 52ch;
  opacity: 0.88;
  line-height: 1.65;
  font-size: 0.95rem;
}

.works-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 0.9rem;
}

.work-card {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
  padding: 1rem 1.1rem;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  background: var(--surface-glass);
  text-decoration: none;
  color: var(--color-text);
  position: relative;
  overflow: hidden;
  animation: rise-in 0.5s var(--ease-out) both;
  transition: border-color var(--duration-normal) var(--ease-out),
    transform var(--duration-normal) var(--ease-out),
    box-shadow var(--duration-normal) var(--ease-out);
}

.work-card::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, var(--accent-500), var(--accent-400));
  transform: scaleX(0);
  transition: transform var(--duration-slow) var(--ease-out);
}

.work-card:hover {
  border-color: var(--color-border-hover);
  transform: translateY(-3px);
  box-shadow: var(--shadow-md);
}

.work-card:hover::before {
  transform: scaleX(1);
}

.work-card:hover .work-arrow {
  transform: translateX(3px);
  opacity: 1;
}

.work-emoji {
  flex: none;
  font-size: 2rem;
  line-height: 1;
}

.work-body {
  flex: 1;
  min-width: 0;
}

.work-head {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.35rem;
}

.work-title {
  font-weight: 600;
  font-size: 1rem;
  color: var(--color-heading);
}

.work-tag {
  flex: none;
  padding: 0.1rem 0.5rem;
  border: 1px solid rgba(99, 102, 241, 0.18);
  border-radius: var(--radius-pill);
  background: var(--accent-bg-subtle);
  color: var(--accent-600);
  font-size: 10px;
  font-weight: 500;
  white-space: nowrap;
}

.work-desc {
  margin: 0;
  font-size: 0.86rem;
  line-height: 1.55;
  color: var(--color-text-secondary);
}

.work-arrow {
  flex: none;
  font-size: 1.15rem;
  color: var(--accent-500);
  opacity: 0.4;
  padding-top: 0.1rem;
  transition: transform var(--duration-fast) ease,
    opacity var(--duration-fast) ease;
}

.back-link {
  justify-self: start;
  color: var(--accent-600);
  font-weight: 500;
  font-size: 0.9rem;
  transition: color var(--duration-fast) ease;
}

.back-link:hover {
  color: var(--accent-500);
}

@media (min-width: 720px) {
  .works-grid {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}

@media (max-width: 640px) {
  .works-page {
    gap: 1rem;
  }
  .works-hero {
    padding: 1.25rem;
    border-radius: var(--radius-lg);
  }
  .works-grid {
    grid-template-columns: 1fr;
  }
}
</style>
