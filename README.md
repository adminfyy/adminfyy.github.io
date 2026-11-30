# vue-project

This template should help get you started developing with Vue 3 in Vite.

## Recommended IDE Setup

[VSCode](https://code.visualstudio.com/) + [Volar](https://marketplace.visualstudio.com/items?itemName=Vue.volar) (and disable Vetur) + [TypeScript Vue Plugin (Volar)](https://marketplace.visualstudio.com/items?itemName=Vue.vscode-typescript-vue-plugin).

## Type Support for `.vue` Imports in TS

TypeScript cannot handle type information for `.vue` imports by default, so we replace the `tsc` CLI with `vue-tsc` for type checking. In editors, we need [TypeScript Vue Plugin (Volar)](https://marketplace.visualstudio.com/items?itemName=Vue.vscode-typescript-vue-plugin) to make the TypeScript language service aware of `.vue` types.

If the standalone TypeScript plugin doesn't feel fast enough to you, Volar has also implemented a [Take Over Mode](https://github.com/johnsoncodehk/volar/discussions/471#discussioncomment-1361669) that is more performant. You can enable it by the following steps:

1. Disable the built-in TypeScript Extension
    1) Run `Extensions: Show Built-in Extensions` from VSCode's command palette
    2) Find `TypeScript and JavaScript Language Features`, right click and select `Disable (Workspace)`
2. Reload the VSCode window by running `Developer: Reload Window` from the command palette.

## Customize configuration

See [Vite Configuration Reference](https://vitejs.dev/config/).

## 环境要求

- Node.js 20（与 Docker 前端构建环境一致）
- Python 3.12（仅本地运行后端时需要）
- Docker 与 Docker Compose（仅容器部署时需要）

## Project Setup

### 安装前端依赖

首次拉取项目或 CI 环境建议使用 `npm ci`，严格按照锁文件安装：

```sh
npm ci
```

日常开发也可以使用：

```sh
npm install
```

### 安装并配置后端（Windows）

```powershell
Copy-Item backend/.env.example backend/.env
npm run api:setup
```

复制配置后，在 `backend/.env` 中填写 `LLM_API_KEY`，并按需修改模型和访问口令。该文件包含本地密钥，不要提交到仓库。

### Compile and Hot-Reload for Development

```sh
npm run dev
```

### Type-Check, Compile and Minify for Production

```sh
npm run build
```

### Run Unit Tests with [Vitest](https://vitest.dev/)

```sh
npm run test:unit
```

### Run End-to-End Tests with [Cypress](https://www.cypress.io/)

```sh
npm run build
npm run test:e2e # or `npm run test:e2e:ci` for headless testing
```

### Lint with [ESLint](https://eslint.org/)

```sh
npm run lint
```

### 本地服务状态检测

另开一个终端启动后端：

```sh
npm run api:dev
```

后端启动后，请求公开的健康检查接口：

```sh
curl http://localhost:8000/api/health
```

正常响应示例：

```json
{
  "status": "ok",
  "model": "your-model",
  "configured": true
}
```

- `status: "ok"`：后端进程及路由正常。
- `model`：当前配置的大模型名称。
- `configured: true`：已配置 `LLM_API_KEY`；它只表示配置存在，不代表已验证密钥有效或模型服务可用。

### 提交前检测

```sh
npm run lint
npm run test:unit
npm run build-only
```

如需执行端到端检测，在构建后运行：

```sh
npm run test:e2e:ci
```

其中 `build-only` 与 Docker 构建使用的命令一致，只构建前端，不执行仓库当前的 TypeScript 类型检查。

### Docker 部署状态检测

在部署目录执行：

```sh
docker compose ps
docker compose logs --tail=100 app
docker compose logs --tail=100 caddy
curl https://2yjs.top/api/health
```

重点确认容器处于 `running` 状态、日志没有持续报错，并且线上健康接口返回 `status: "ok"`。
