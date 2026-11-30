import Vue from "vue";
import { createPinia, PiniaVuePlugin } from "pinia";

import App from "./App.vue";
import router from "./router";

import "./assets/main.css";
import { registerGlobalErrorHandlers } from "./utils/globalError";

Vue.use(PiniaVuePlugin);
registerGlobalErrorHandlers(router);

new Vue({
  router,
  pinia: createPinia(),
  render: (h) => h(App),
}).$mount("#app");
