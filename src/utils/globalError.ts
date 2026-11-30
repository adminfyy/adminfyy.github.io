import Vue from "vue";
import { reactive } from "vue";
import type VueRouter from "vue-router";

// 全局错误状态：任何未捕获的组件/路由/运行时错误都会在这里暴露，
// 由 App.vue 渲染成可读提示，避免用户只看到白屏。
export const globalErrorState = reactive({ message: "" });

export function setGlobalError(message: string): void {
  globalErrorState.message = message;
}

export function clearGlobalError(): void {
  globalErrorState.message = "";
}

function formatError(error: unknown): string {
  if (error instanceof Error) return error.message || "未知错误";
  if (typeof error === "string") return error;
  try {
    return JSON.stringify(error);
  } catch {
    return "未知错误";
  }
}

// 部署后旧页面引用的 chunk 已被清理，或弱网下懒加载失败，刷新一次通常即可恢复。
let reloadedOnChunkError = false;
function isChunkError(error: unknown): boolean {
  const message = formatError(error);
  return /loading chunk|failed to fetch dynamically imported module|importing a module script failed|error loading dynamically imported module|load chunk failed/i.test(
    message
  );
}

function handleError(error: unknown, source: string): void {
  if (!reloadedOnChunkError && isChunkError(error)) {
    reloadedOnChunkError = true;
    window.location.reload();
    return;
  }
  console.error(`[${source}]`, error);
  setGlobalError(formatError(error));
}

export function registerGlobalErrorHandlers(router: VueRouter): void {
  Vue.config.errorHandler = (error, _vm, info) => {
    handleError(error, `组件错误${info ? `（${info}）` : ""}`);
  };

  router.onError((error) => {
    handleError(error, "路由加载");
  });

  window.addEventListener(
    "error",
    (event) => {
      // 跨域脚本的 "Script error." 没有可读信息，忽略以免误导
      if (!event.message || event.message === "Script error.") return;
      const target = event.target as HTMLElement | null;
      // 图片/脚本/样式等资源加载失败不弹全局提示，避免误报
      if (
        target &&
        target !== window &&
        ["IMG", "SCRIPT", "LINK", "SOURCE"].includes(target.tagName)
      ) {
        return;
      }
      handleError(event.error || event.message, "运行时");
    },
    true
  );

  window.addEventListener("unhandledrejection", (event) => {
    handleError(event.reason, "异步请求");
  });
}
