import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import * as api from './api'
import router from './router'

const app = createApp(App)

// 将API模块挂载到Vue实例上
app.config.globalProperties.$api = api

// 使用路由
app.use(router)

app.mount('#app')