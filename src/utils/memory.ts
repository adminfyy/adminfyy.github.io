export interface MemoryItem {
  id: number;
  content: string;
  source: "manual" | "auto";
  createdAt: string;
  updatedAt: string;
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`/api${path}`, {
      ...init,
      headers: { "Content-Type": "application/json", ...(init?.headers || {}) },
    });
  } catch {
    throw new Error("无法连接后端服务，请稍后重试。");
  }

  if (!response.ok) {
    let detail = "";
    try {
      const data = (await response.json()) as { detail?: unknown };
      if (typeof data.detail === "string") detail = data.detail;
    } catch {
      detail = "";
    }
    throw new Error(detail || `请求失败（${response.status}）`);
  }

  return (await response.json()) as T;
}

export function listMemories(): Promise<MemoryItem[]> {
  return request<MemoryItem[]>("/memories");
}

export function createMemory(content: string): Promise<MemoryItem> {
  return request<MemoryItem>("/memories", {
    method: "POST",
    body: JSON.stringify({ content }),
  });
}

export function updateMemory(id: number, content: string): Promise<MemoryItem> {
  return request<MemoryItem>(`/memories/${id}`, {
    method: "PATCH",
    body: JSON.stringify({ content }),
  });
}

export function deleteMemory(id: number): Promise<void> {
  return request<void>(`/memories/${id}`, { method: "DELETE" });
}

export function clearMemories(): Promise<void> {
  return request<void>("/memories", { method: "DELETE" });
}
