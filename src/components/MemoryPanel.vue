<template>
  <div
    v-if="visible"
    class="mem-mask"
    @click.self="close"
    role="dialog"
    aria-modal="true"
    aria-label="记忆管理"
  >
    <div class="mem-panel">
      <div class="mem-head">
        <div>
          <h3 class="mem-title">长期记忆</h3>
          <p class="mem-sub">跨会话记住你的偏好与事实，自动个性化回答。</p>
        </div>
        <div class="mem-head-actions">
          <button
            v-if="list.length"
            class="mem-link danger"
            type="button"
            @click="handleClear"
          >
            清空全部
          </button>
          <button
            class="mem-close"
            type="button"
            @click="close"
            aria-label="关闭"
          >
            ×
          </button>
        </div>
      </div>

      <div class="mem-add">
        <input
          v-model="newContent"
          class="mem-input"
          type="text"
          placeholder="例如：我喜欢简洁的回答"
          maxlength="200"
          @keydown.enter="handleAdd"
        />
        <button
          class="mem-btn primary"
          type="button"
          :disabled="adding || !newContent.trim()"
          @click="handleAdd"
        >
          {{ adding ? "添加中…" : "添加" }}
        </button>
      </div>
      <p v-if="error" class="mem-error">{{ error }}</p>

      <div v-if="loading" class="mem-tip">加载中…</div>
      <div v-else-if="!list.length" class="mem-empty">
        还没有记忆。在对话里说「我喜欢…」会被自动记住，也可以用上面的输入框手动添加。
      </div>
      <ul v-else class="mem-list">
        <li v-for="item in list" :key="item.id" class="mem-item">
          <div class="mem-item-main">
            <template v-if="editingId === item.id">
              <input
                v-model="editingContent"
                class="mem-input small"
                type="text"
                maxlength="200"
                @keydown.enter="handleSave(item)"
                @keydown.esc="cancelEdit"
              />
              <div class="mem-item-actions">
                <button
                  class="mem-link"
                  type="button"
                  @click="handleSave(item)"
                >
                  保存
                </button>
                <button class="mem-link" type="button" @click="cancelEdit">
                  取消
                </button>
              </div>
            </template>
            <template v-else>
              <p class="mem-content">{{ item.content }}</p>
              <div class="mem-meta">
                <span class="mem-tag" :class="item.source">{{
                  item.source === "auto" ? "自动" : "手动"
                }}</span>
                <span class="mem-time">{{ formatTime(item.updatedAt) }}</span>
              </div>
              <div class="mem-item-actions">
                <button class="mem-link" type="button" @click="startEdit(item)">
                  编辑
                </button>
                <button
                  class="mem-link danger"
                  type="button"
                  @click="handleDelete(item)"
                >
                  删除
                </button>
              </div>
            </template>
          </div>
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch } from "vue";
import {
  type MemoryItem,
  clearMemories,
  createMemory,
  deleteMemory,
  listMemories,
  updateMemory,
} from "../utils/memory";

const props = defineProps<{ visible: boolean }>();
const emit = defineEmits<{ (e: "close"): void; (e: "change"): void }>();

const list = ref<MemoryItem[]>([]);
const loading = ref(false);
const error = ref("");
const newContent = ref("");
const adding = ref(false);
const editingId = ref<number | null>(null);
const editingContent = ref("");

function close() {
  emit("close");
}

async function load() {
  loading.value = true;
  error.value = "";
  try {
    list.value = await listMemories();
  } catch (e) {
    error.value = e instanceof Error ? e.message : "加载失败";
  } finally {
    loading.value = false;
  }
}

watch(
  () => props.visible,
  (val) => {
    if (val) {
      load();
      editingId.value = null;
    }
  }
);

async function handleAdd() {
  const content = newContent.value.trim();
  if (!content) return;
  adding.value = true;
  error.value = "";
  try {
    await createMemory(content);
    newContent.value = "";
    await load();
    emit("change");
  } catch (e) {
    error.value = e instanceof Error ? e.message : "添加失败";
  } finally {
    adding.value = false;
  }
}

function startEdit(item: MemoryItem) {
  editingId.value = item.id;
  editingContent.value = item.content;
}

function cancelEdit() {
  editingId.value = null;
  editingContent.value = "";
}

async function handleSave(item: MemoryItem) {
  const content = editingContent.value.trim();
  if (!content) return;
  try {
    await updateMemory(item.id, content);
    cancelEdit();
    await load();
    emit("change");
  } catch (e) {
    error.value = e instanceof Error ? e.message : "保存失败";
  }
}

async function handleDelete(item: MemoryItem) {
  if (!confirm(`确定删除这条记忆？\n「${item.content}」`)) return;
  try {
    await deleteMemory(item.id);
    await load();
    emit("change");
  } catch (e) {
    error.value = e instanceof Error ? e.message : "删除失败";
  }
}

async function handleClear() {
  if (!confirm(`确定清空全部 ${list.value.length} 条记忆？此操作不可撤销。`))
    return;
  try {
    await clearMemories();
    await load();
    emit("change");
  } catch (e) {
    error.value = e instanceof Error ? e.message : "清空失败";
  }
}

function formatTime(iso: string): string {
  try {
    return new Date(iso).toLocaleString("zh-CN", { hour12: false });
  } catch {
    return iso;
  }
}
</script>

<style scoped>
.mem-mask {
  position: fixed;
  inset: 0;
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1rem;
  background: rgba(0, 0, 0, 0.55);
  backdrop-filter: blur(3px);
  animation: fade-in 0.2s var(--ease-out) both;
}
.mem-panel {
  width: 100%;
  max-width: 560px;
  max-height: 82vh;
  display: flex;
  flex-direction: column;
  gap: 0.9rem;
  padding: 1.25rem;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  background: var(--surface-glass);
  box-shadow: var(--shadow-md);
  overflow-y: auto;
}
.mem-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem;
}
.mem-title {
  margin: 0;
  font-size: 1.05rem;
  font-weight: 600;
  color: var(--color-text);
}
.mem-sub {
  margin: 0.25rem 0 0;
  font-size: 0.78rem;
  color: var(--color-text-secondary);
}
.mem-close {
  border: none;
  background: transparent;
  color: var(--color-text-secondary);
  font-size: 1.4rem;
  line-height: 1;
  cursor: pointer;
  padding: 0.2rem 0.4rem;
}
.mem-close:hover {
  color: var(--color-text);
}
.mem-head-actions {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}
.mem-add {
  display: flex;
  gap: 0.5rem;
}
.mem-input {
  flex: 1;
  min-width: 0;
  padding: 0.5rem 0.65rem;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  background: var(--bg-0);
  color: var(--color-text);
  font: inherit;
}
.mem-input.small {
  width: 100%;
}
.mem-input:focus {
  outline: none;
  border-color: var(--accent, #7c9aff);
}
.mem-btn {
  padding: 0.5rem 0.9rem;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  background: var(--bg-2);
  color: var(--color-text);
  font: inherit;
  cursor: pointer;
  white-space: nowrap;
}
.mem-btn.primary {
  background: var(--accent, #7c9aff);
  border-color: var(--accent, #7c9aff);
  color: #fff;
}
.mem-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
.mem-error {
  margin: -0.4rem 0 0;
  font-size: 0.8rem;
  color: #ff7a7a;
}
.mem-tip,
.mem-empty {
  padding: 1.5rem 0.5rem;
  text-align: center;
  font-size: 0.85rem;
  color: var(--color-text-secondary);
}
.mem-list {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}
.mem-item {
  padding: 0.65rem 0.75rem;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  background: var(--bg-0);
}
.mem-item-main {
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}
.mem-content {
  margin: 0;
  font-size: 0.9rem;
  color: var(--color-text);
  word-break: break-word;
}
.mem-meta {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.72rem;
  color: var(--color-text-secondary);
}
.mem-tag {
  padding: 0.05rem 0.4rem;
  border-radius: var(--radius-pill);
  background: var(--bg-2);
}
.mem-tag.auto {
  background: rgba(124, 154, 255, 0.18);
  color: #a9bfff;
}
.mem-time {
  opacity: 0.8;
}
.mem-item-actions {
  display: flex;
  gap: 0.75rem;
}
.mem-link {
  border: none;
  background: transparent;
  padding: 0;
  font: inherit;
  font-size: 0.78rem;
  color: var(--color-text-secondary);
  cursor: pointer;
}
.mem-link:hover {
  color: var(--color-text);
}
.mem-link.danger:hover {
  color: #ff7a7a;
}
@keyframes fade-in {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}
</style>
