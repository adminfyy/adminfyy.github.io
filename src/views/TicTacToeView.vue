<script setup lang="ts">
import { computed, ref, watch } from "vue";

import { checkWinner, chooseComputerMove, isDraw } from "@/utils/ticTacToe";
import type { Board, Player } from "@/utils/ticTacToe";

type Mode = "pvp" | "pve";

const mode = ref<Mode>("pvp");
const board = ref<Board>(Array(9).fill(null));
const currentPlayer = ref<Player>("X");

const winner = computed(() => checkWinner(board.value));
const draw = computed(() => isDraw(board.value));

const xWins = ref(0);
const oWins = ref(0);
const draws = ref(0);
let scored = false;
const history = ref<{ index: number; player: Player }[]>([]);

watch([winner, draw], ([nextWinner, nextDraw]) => {
  if (scored) return;
  if (nextWinner === "X") {
    xWins.value += 1;
    scored = true;
  } else if (nextWinner === "O") {
    oWins.value += 1;
    scored = true;
  } else if (nextDraw) {
    draws.value += 1;
    scored = true;
  }
});

const statusText = computed(() => {
  if (winner.value) return `胜者：${winner.value}`;
  if (draw.value) return "平局";
  if (mode.value === "pve")
    return currentPlayer.value === "X" ? "你的回合（X）" : "电脑思考中...";
  return `当前回合：${currentPlayer.value}`;
});

const resetGame = () => {
  board.value = Array(9).fill(null);
  currentPlayer.value = "X";
  history.value = [];
  scored = false;
};

const switchMode = (nextMode: Mode) => {
  mode.value = nextMode;
  resetGame();
};

const placeMove = (index: number, player: Player) => {
  board.value.splice(index, 1, player);
  history.value.push({ index, player });
};

const undo = () => {
  if (!history.value.length) return;
  if (mode.value === "pve") {
    for (let i = 0; i < 2 && history.value.length; i++) {
      const last = history.value.pop();
      if (last) board.value.splice(last.index, 1, null);
    }
    currentPlayer.value = "X";
  } else {
    const last = history.value.pop();
    if (!last) return;
    board.value.splice(last.index, 1, null);
    currentPlayer.value = last.player;
  }
  scored = false;
};

const togglePlayer = () => {
  currentPlayer.value = currentPlayer.value === "X" ? "O" : "X";
};

const makeComputerMove = () => {
  const move = chooseComputerMove(board.value, "O", "X");
  if (move === null) return;
  placeMove(move, "O");
};

const handleCellClick = (index: number) => {
  if (board.value[index] || winner.value || draw.value) return;

  if (mode.value === "pvp") {
    placeMove(index, currentPlayer.value);
    if (!checkWinner(board.value) && !isDraw(board.value)) togglePlayer();
    return;
  }

  if (currentPlayer.value !== "X") return;
  placeMove(index, "X");

  if (checkWinner(board.value) || isDraw(board.value)) return;

  currentPlayer.value = "O";
  makeComputerMove();

  if (!checkWinner(board.value) && !isDraw(board.value)) {
    currentPlayer.value = "X";
  }
};
</script>

<template>
  <main class="game-page">
    <router-link class="back-works" to="/works">← 返回作品集</router-link>
    <section class="hero">
      <p class="eyebrow">Game</p>
      <h1>井字棋（九宫格）</h1>
      <p>支持本地双人和人机对战（先赢、再防、再占位）。</p>
    </section>

    <section class="demo-note">
      <h2>说明</h2>
      <p>经典井字棋，演示前端状态管理与简单的 AI 决策。</p>
      <ul>
        <li>切换「本地双人」或「人机对战」模式。</li>
        <li>点击空格落子，先连成一线者获胜。</li>
        <li>人机模式下电脑按「先赢、再防、再占位」策略应对。</li>
        <li>计分板统计 X 胜、O 胜与平局，切换模式时保留比分。</li>
      </ul>
    </section>

    <section class="panel">
      <div class="mode-switch">
        <button :class="{ active: mode === 'pvp' }" @click="switchMode('pvp')">
          本地双人
        </button>
        <button :class="{ active: mode === 'pve' }" @click="switchMode('pve')">
          人机对战
        </button>
      </div>
      <div class="scoreboard">
        <span>X 胜 {{ xWins }}</span>
        <span>O 胜 {{ oWins }}</span>
        <span>平局 {{ draws }}</span>
      </div>
      <p class="status">{{ statusText }}</p>

      <div class="board">
        <button
          v-for="(cell, index) in board"
          :key="index"
          class="cell"
          @click="handleCellClick(index)"
        >
          {{ cell || "" }}
        </button>
      </div>

      <button class="reset" @click="undo">悔棋</button>
      <button class="reset" @click="resetGame">重新开始</button>
    </section>
  </main>
</template>

<style scoped>
.game-page {
  display: grid;
  gap: 1rem;
  animation: rise-in 0.5s var(--ease-out) both;
}

.hero {
  border-radius: var(--radius-xl);
  padding: 1rem;
  color: #fff;
  background: linear-gradient(135deg, #312e81, #6366f1 50%, #8b5cf6);
  box-shadow: var(--shadow-lg);
  position: relative;
  overflow: hidden;
}
.hero::before {
  content: "";
  position: absolute;
  inset: 0;
  background: radial-gradient(
    circle at 84% 10%,
    rgba(255, 255, 255, 0.08),
    transparent 30%
  );
  pointer-events: none;
}

.eyebrow {
  text-transform: uppercase;
  letter-spacing: 0.12em;
  font-size: 11px;
  opacity: 0.7;
  font-weight: 600;
}

h1 {
  margin: 0.3rem 0;
  font-family: var(--font-display);
  letter-spacing: -0.02em;
}

.panel {
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: 1rem;
  background: var(--surface-glass);
}

.mode-switch {
  display: flex;
  gap: 0.5rem;
}

.mode-switch button,
.reset {
  border: 1px solid var(--color-border);
  border-radius: var(--radius-pill);
  background: var(--bg-0);
  color: var(--accent-600);
  padding: 0.35rem 0.75rem;
  cursor: pointer;
  font-size: 0.92rem;
  transition: all var(--duration-fast) ease;
}

.mode-switch button:hover,
.reset:hover {
  background: var(--accent-bg-subtle);
}

.mode-switch button.active {
  border-color: var(--accent-500);
  background: var(--accent-bg-light);
  font-weight: 600;
}

.status {
  margin: 0.75rem 0;
  font-size: 0.95rem;
}

.board {
  width: min(360px, 100%);
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.5rem;
}

.cell {
  aspect-ratio: 1 / 1;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  background: var(--bg-0);
  color: var(--color-heading);
  font-size: clamp(1.5rem, 5vw, 1.8rem);
  cursor: pointer;
  transition: background var(--duration-fast) ease;
}
.cell:hover {
  background: var(--accent-bg-subtle);
}

.reset {
  margin-top: 0.75rem;
}

.back-works {
  display: inline-block;
  margin-bottom: 0.25rem;
  color: var(--accent-600);
  font-size: 0.88rem;
  font-weight: 500;
}
.back-works:hover {
  color: var(--accent-500);
}
.demo-note {
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: 1rem 1.1rem;
  background: var(--surface-glass);
}
.demo-note h2 {
  margin: 0 0 0.5rem;
  font-size: 1rem;
  color: var(--color-heading);
}
.demo-note p {
  margin: 0 0 0.5rem;
  font-size: 0.9rem;
  line-height: 1.6;
  color: var(--color-text-secondary);
}
.demo-note ul {
  margin: 0;
  padding-left: 1.1rem;
  display: grid;
  gap: 0.3rem;
}
.demo-note li {
  font-size: 0.86rem;
  line-height: 1.5;
  color: var(--color-text-secondary);
}
.scoreboard {
  display: flex;
  gap: 0.75rem;
  margin: 0.75rem 0 0.25rem;
  flex-wrap: wrap;
  font-size: 0.86rem;
  color: var(--color-text-secondary);
}
.scoreboard span {
  border: 1px solid var(--color-border);
  border-radius: var(--radius-pill);
  padding: 0.2rem 0.6rem;
  background: var(--bg-0);
}
</style>
