export interface WorkItem {
  emoji: string;
  title: string;
  desc: string;
  tag: string;
  to: string;
}

export const works: WorkItem[] = [
  {
    emoji: "🤖",
    title: "AI Chat",
    desc: "带长期记忆的 AI 对话助手，支持多会话、自动记忆、消息一键保存与导出。",
    tag: "Vue · FastAPI",
    to: "/",
  },
  {
    emoji: "📦",
    title: "WASM 教学",
    desc: "WebAssembly 入门：二进制结构、WAT 语法、JS 调用与线性内存。",
    tag: "WebAssembly",
    to: "/wasm",
  },
  {
    emoji: "🎨",
    title: "Canvas 实验",
    desc: "Canvas 图形、粒子与交互动效实验，逐帧渲染与状态驱动。",
    tag: "Canvas 2D",
    to: "/canvas",
  },
  {
    emoji: "🧊",
    title: "3D 场景",
    desc: "Three.js 三维场景实验：模型、材质与光照效果演示。",
    tag: "Three.js",
    to: "/three",
  },
  {
    emoji: "✍️",
    title: "文本排版",
    desc: "基于 pretext 的文本排版与渲染效果实验。",
    tag: "Typography",
    to: "/pretext",
  },
  {
    emoji: "⭕",
    title: "井字棋",
    desc: "前端状态管理与交互逻辑小游戏，胜负判定与节奏反馈。",
    tag: "Game",
    to: "/tic-tac-toe",
  },
];
