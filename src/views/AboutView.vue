<script setup lang="ts">
const skillGroups = [
  {
    title: "Frontend",
    items: ["Vue 2/3", "React", "TypeScript", "JavaScript", "HTML/CSS"],
  },
  {
    title: "Engineering",
    items: ["Vite", "Vitest", "Git", "Docs Pipeline"],
  },
  {
    title: "Cross-platform",
    items: ["HarmonyOS", "Electron", "uni-app", "RN", "MobX", "Backbone"],
  },
];

const workContents = [
  "负责 H5/前端业务需求拆解、方案设计与模块开发落地。",
  "参与桌面端通信能力建设，处理进程通信、窗口管理与页面联动。",
  "推进跨端页面迭代（Web/小程序/混合端），提升可维护性与交付效率。",
  "进行前后端联调、线上问题排查与性能优化，保障稳定发布。",
];

const works = [
  {
    title: "AI Chat",
    desc: "带长期记忆的 AI 对话助手，支持多会话、自动记忆、消息一键保存与导出。",
    tag: "Vue · FastAPI",
    to: "/",
  },
  {
    title: "WASM 教学",
    desc: "WebAssembly 入门：二进制结构、WAT 语法、JS 调用与线性内存。",
    tag: "WebAssembly",
    to: "/wasm",
  },
  {
    title: "Canvas 实验",
    desc: "Canvas 图形、粒子与交互动效实验，展示逐帧渲染与状态驱动。",
    tag: "Canvas 2D",
    to: "/canvas",
  },
  {
    title: "3D 场景",
    desc: "Three.js 三维场景实验：模型、材质与光照效果演示。",
    tag: "Three.js",
    to: "/three",
  },
  {
    title: "文本排版",
    desc: "基于 pretext 的文本排版与渲染效果实验。",
    tag: "Typography",
    to: "/pretext",
  },
  {
    title: "井字棋",
    desc: "前端状态管理与交互逻辑小游戏，胜负判定与节奏反馈。",
    tag: "Game",
    to: "/tic-tac-toe",
  },
];
</script>

<template>
  <div class="about">
    <p class="eyebrow">About</p>
    <h1>Resume</h1>
    <p class="intro">
      adminfoo · Frontend Engineer · 9Y+ Experience · 技术改变生活
    </p>

    <section class="block">
      <h2>Profile</h2>
      <p>
        专注前端工程效率与交付质量，具备 Web、桌面端、跨端与 HarmonyOS
        应用研发经验。
      </p>
    </section>

    <section class="block">
      <h2>Selected Works</h2>
      <div class="work-grid">
        <router-link
          v-for="work in works"
          :key="work.to"
          :to="work.to"
          class="work-card"
        >
          <div class="work-head">
            <span class="work-title">{{ work.title }}</span>
            <span class="work-tag">{{ work.tag }}</span>
          </div>
          <p class="work-desc">{{ work.desc }}</p>
        </router-link>
      </div>
    </section>

    <section class="block">
      <h2>Core Skills</h2>
      <div v-for="group in skillGroups" :key="group.title" class="skill-group">
        <p class="group-title">{{ group.title }}</p>
        <div class="chip-list">
          <span v-for="item in group.items" :key="item" class="chip">{{
            item
          }}</span>
        </div>
      </div>
    </section>

    <section class="block">
      <h2>Engineering Focus</h2>
      <ul>
        <li>熟悉组件化、路由与状态管理，能快速完成业务模块落地。</li>
        <li>重视工程规范与自动化测试，长期维护 GitHub 项目迭代记录。</li>
        <li>有跨团队需求评审与前后端协作经验。</li>
      </ul>
    </section>

    <section class="block">
      <h2>Work Content</h2>
      <ul>
        <li v-for="item in workContents" :key="item">{{ item }}</li>
      </ul>
    </section>

    <section class="block">
      <h2>Education</h2>
      <p>福大</p>
    </section>

    <section class="block">
      <h2>Contact</h2>
      <p>Phone: 156****0033</p>
      <p>Email: 2877****@qq.com</p>
      <p>Location: 福建 · 厦门（模糊展示）</p>
    </section>
  </div>
</template>

<style scoped>
.about {
  border: 1px solid var(--color-border);
  border-radius: var(--radius-xl);
  background: var(--surface-glass);
  padding: 1.5rem;
  animation: rise-in 0.5s var(--ease-out) both;
  box-shadow: var(--shadow-sm);
}

.eyebrow {
  font-size: 11px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--color-text-secondary);
  font-weight: 600;
}

h1 {
  margin: 0.3rem 0 0.6rem;
  font-family: var(--font-display);
  letter-spacing: -0.02em;
}

.intro {
  margin-bottom: 0.9rem;
  color: var(--color-text-secondary);
  font-size: 0.92rem;
}

.block {
  margin-top: 0.95rem;
  border-top: 1px solid var(--color-border);
  padding-top: 0.8rem;
}

h2 {
  font-size: 1rem;
  margin-bottom: 0.45rem;
  letter-spacing: -0.01em;
}

.chip-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
}
.skill-group + .skill-group {
  margin-top: 0.5rem;
}

.group-title {
  font-size: 11px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--color-text-secondary);
  margin-bottom: 0.3rem;
  font-weight: 600;
}

.chip {
  border: 1px solid var(--color-border);
  border-radius: var(--radius-pill);
  padding: 0.2rem 0.6rem;
  background: var(--accent-bg-subtle);
  color: var(--accent-600);
  font-size: 0.92rem;
}

.work-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(13rem, 1fr));
  gap: 0.6rem;
}

.work-card {
  display: block;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: 0.75rem 0.85rem;
  background: var(--surface-glass);
  text-decoration: none;
  color: var(--color-text);
  transition: border-color 0.2s var(--ease-out), transform 0.2s var(--ease-out),
    box-shadow 0.2s var(--ease-out);
}

.work-card:hover {
  border-color: var(--accent);
  transform: translateY(-2px);
  box-shadow: var(--shadow-sm);
}

.work-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  margin-bottom: 0.35rem;
}

.work-title {
  font-weight: 600;
  font-size: 0.95rem;
}

.work-tag {
  flex: none;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-pill);
  padding: 0.05rem 0.5rem;
  background: var(--accent-bg-subtle);
  color: var(--accent-600);
  font-size: 0.72rem;
  white-space: nowrap;
}

.work-desc {
  margin: 0;
  color: var(--color-text-secondary);
  font-size: 0.85rem;
  line-height: 1.5;
}

ul {
  padding-left: 1.1rem;
  color: var(--color-text-secondary);
  font-size: 0.92rem;
}
</style>
