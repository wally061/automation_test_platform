<template>
  <div class="home-container">
    <header class="header">
      <div class="logo">自动化测试平台</div>
      <div class="user-info">
        <span>欢迎，{{ username }}</span>
        <button class="logout-btn" @click="logout">退出登录</button>
      </div>
    </header>
    
    <div class="main-content">
      <aside class="sidebar">
        <nav>
          <ul>
            <li @click="activeMenu = 'dashboard'" :class="{ active: activeMenu === 'dashboard' }">
              <span class="menu-icon">📊</span>
              仪表盘
            </li>
            <li @click="activeMenu = 'userManagement'" :class="{ active: activeMenu === 'userManagement' }">
              <span class="menu-icon">👥</span>
              用户管理
            </li>
            <li @click="activeMenu = 'apiTest'" :class="{ active: activeMenu === 'apiTest' }">
              <span class="menu-icon">🔌</span>
              API自动化测试
              <ul class="submenu">
                <li @click="activeSubMenu = 'environments'" :class="{ active: activeSubMenu === 'environments' }">
                  测试环境
                </li>
                <li @click="activeSubMenu = 'testSuites'" :class="{ active: activeSubMenu === 'testSuites' }">
                  测试集
                </li>
                <li @click="activeSubMenu = 'testCases'" :class="{ active: activeSubMenu === 'testCases' }">
                  测试用例
                </li>
                <li @click="activeSubMenu = 'results'" :class="{ active: activeSubMenu === 'results' }">
                  测试结果
                </li>
              </ul>
            </li>
            <li @click="activeMenu = 'webTest'" :class="{ active: activeMenu === 'webTest' }">
              <span class="menu-icon">🌐</span>
              Web自动化测试
            </li>
            <li @click="activeMenu = 'appTest'" :class="{ active: activeMenu === 'appTest' }">
              <span class="menu-icon">📱</span>
              APP自动化测试
            </li>
            <li @click="activeMenu = 'performanceTest'" :class="{ active: activeMenu === 'performanceTest' }">
              <span class="menu-icon">⚡</span>
              性能测试
            </li>
            <li @click="activeMenu = 'taskScheduler'" :class="{ active: activeMenu === 'taskScheduler' }">
              <span class="menu-icon">⏰</span>
              任务调度
            </li>
          </ul>
        </nav>
      </aside>
      
      <section class="content">
        <div class="content-header">
          <h1>{{ getPageTitle() }}</h1>
        </div>
        <div class="content-body">
          <!-- 仪表盘 -->
          <div v-if="activeMenu === 'dashboard'" class="dashboard">
            <div class="dashboard-stats">
              <div class="stat-card">
                <div class="stat-icon">👥</div>
                <div class="stat-info">
                  <div class="stat-number">{{ userCount }}</div>
                  <div class="stat-label">用户总数</div>
                </div>
              </div>
              <div class="stat-card">
                <div class="stat-icon">🔌</div>
                <div class="stat-info">
                  <div class="stat-number">{{ apiTestCaseCount }}</div>
                  <div class="stat-label">API测试用例</div>
                </div>
              </div>
              <div class="stat-card">
                <div class="stat-icon">✅</div>
                <div class="stat-info">
                  <div class="stat-number">{{ passedTestCount }}</div>
                  <div class="stat-label">通过测试</div>
                </div>
              </div>
              <div class="stat-card">
                <div class="stat-icon">❌</div>
                <div class="stat-info">
                  <div class="stat-number">{{ failedTestCount }}</div>
                  <div class="stat-label">失败测试</div>
                </div>
              </div>
            </div>
            <div class="dashboard-charts">
              <div class="chart-card">
                <h3>测试执行趋势</h3>
                <div class="chart-placeholder">图表占位</div>
              </div>
              <div class="chart-card">
                <h3>测试通过率</h3>
                <div class="chart-placeholder">图表占位</div>
              </div>
            </div>
          </div>
          
          <!-- 用户管理 -->
          <div v-else-if="activeMenu === 'userManagement'" class="user-management">
            <h2>用户管理</h2>
            <div class="action-bar">
              <button class="add-btn">添加用户</button>
              <div class="search-box">
                <input type="text" placeholder="搜索用户" />
                <button class="search-btn">搜索</button>
              </div>
            </div>
            <div class="user-table">
              <table>
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>用户名</th>
                    <th>邮箱</th>
                    <th>角色</th>
                    <th>创建时间</th>
                    <th>状态</th>
                    <th>操作</th>
                  </tr>
                </thead>
                <tbody>
                  <!-- 用户列表数据将通过API获取 -->
                  <tr v-for="user in users" :key="user.id">
                    <td>{{ user.id }}</td>
                    <td>{{ user.username }}</td>
                    <td>{{ user.email }}</td>
                    <td>{{ user.role }}</td>
                    <td>{{ formatDate(user.created_at) }}</td>
                    <td>
                      <span class="status" :class="user.is_active ? 'active' : 'inactive'">
                        {{ user.is_active ? '活跃' : '禁用' }}
                      </span>
                    </td>
                    <td>
                      <button class="edit-btn">编辑</button>
                      <button class="delete-btn">删除</button>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
          
          <!-- API自动化测试 -->
          <div v-else-if="activeMenu === 'apiTest'" class="api-test">
            <div v-if="activeSubMenu === 'environments'" class="api-environments">
              <h2>API测试环境</h2>
              <button class="add-btn">添加环境</button>
              <!-- 环境列表 -->
              <div class="environment-list">
                <div class="environment-card" v-for="env in environments" :key="env.id">
                  <div class="env-header">
                    <h3>{{ env.name }}</h3>
                    <div class="env-actions">
                      <button class="edit-btn">编辑</button>
                      <button class="delete-btn">删除</button>
                    </div>
                  </div>
                  <div class="env-body">
                    <p><strong>基础URL:</strong> {{ env.base_url }}</p>
                    <p><strong>描述:</strong> {{ env.description }}</p>
                    <p><strong>状态:</strong> <span :class="env.is_active ? 'active' : 'inactive'">{{ env.is_active ? '活跃' : '禁用' }}</span></p>
                  </div>
                </div>
              </div>
            </div>
            
            <div v-else-if="activeSubMenu === 'testSuites'" class="api-test-suites">
              <h2>API测试集</h2>
              <button class="add-btn">添加测试集</button>
              <!-- 测试集列表 -->
            </div>
            
            <div v-else-if="activeSubMenu === 'testCases'" class="api-test-cases">
              <h2>API测试用例</h2>
              <button class="add-btn">添加测试用例</button>
              <!-- 测试用例列表 -->
            </div>
            
            <div v-else-if="activeSubMenu === 'results'" class="api-test-results">
              <h2>API测试结果</h2>
              <!-- 测试结果列表 -->
            </div>
          </div>
          
          <!-- Web自动化测试 -->
          <div v-else-if="activeMenu === 'webTest'" class="web-test">
            <WebTest />
          </div>
          
          <!-- 其他模块 -->
          <div v-else class="module-placeholder">
            <h2>{{ getPageTitle() }}</h2>
            <p>该模块正在开发中...</p>
          </div>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getCurrentInstance } from 'vue'
import WebTest from './WebTest.vue'

const router = useRouter()
const instance = getCurrentInstance()
const api = instance.appContext.config.globalProperties.$api

const username = ref('管理员') // 实际应从登录信息或API获取

const activeMenu = ref('dashboard')
const activeSubMenu = ref('environments')

// 模拟数据
const users = ref([
  { id: 1, username: 'admin', email: 'admin@example.com', role: '管理员', created_at: '2025-12-20', is_active: true },
  { id: 2, username: 'test1', email: 'test1@example.com', role: '测试人员', created_at: '2025-12-21', is_active: true }
])

const environments = ref([
  { id: 1, name: '开发环境', base_url: 'http://dev.example.com', description: '开发环境', is_active: true },
  { id: 2, name: '测试环境', base_url: 'http://test.example.com', description: '测试环境', is_active: true },
  { id: 3, name: '生产环境', base_url: 'http://prod.example.com', description: '生产环境', is_active: false }
])

const userCount = ref(2)
const apiTestCaseCount = ref(15)
const passedTestCount = ref(12)
const failedTestCount = ref(3)

const logout = async () => {
  try {
    // 调用退出登录API
    await api.userApi.logout()
  } catch (error) {
    console.error('退出登录失败:', error)
  } finally {
    // 清除token
    localStorage.removeItem('token')
    // 跳转到登录页面
    router.push('/login')
  }
}

const getPageTitle = () => {
  if (activeMenu.value === 'dashboard') return '仪表盘'
  if (activeMenu.value === 'userManagement') return '用户管理'
  if (activeMenu.value === 'apiTest') {
    if (activeSubMenu.value === 'environments') return 'API测试环境'
    if (activeSubMenu.value === 'testSuites') return 'API测试集'
    if (activeSubMenu.value === 'testCases') return 'API测试用例'
    if (activeSubMenu.value === 'results') return 'API测试结果'
    return 'API自动化测试'
  }
  if (activeMenu.value === 'webTest') return 'Web自动化测试'
  if (activeMenu.value === 'appTest') return 'APP自动化测试'
  if (activeMenu.value === 'performanceTest') return '性能测试'
  if (activeMenu.value === 'taskScheduler') return '任务调度'
  return '页面'
}

const formatDate = (dateString) => {
  const date = new Date(dateString)
  // 兼容不同浏览器的日期格式化
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')
  return `${year}-${month}-${day}`
}

// 页面加载时获取数据
onMounted(() => {
  // 这里可以添加API调用，获取用户列表、环境列表等数据
  console.log('Home页面加载完成')
})
</script>

<style scoped>
.home-container {
  display: -webkit-flex;
  display: -moz-flex;
  display: -ms-flex;
  display: -o-flex;
  display: flex;
  -webkit-flex-direction: column;
  -moz-flex-direction: column;
  -ms-flex-direction: column;
  -o-flex-direction: column;
  flex-direction: column;
  min-height: 100vh;
  height: auto;
}

@media (max-width: 768px) {
  .home-container {
    overflow-x: hidden;
  }
}

.header {
  display: -webkit-flex;
  display: -moz-flex;
  display: -ms-flex;
  display: -o-flex;
  display: flex;
  -webkit-justify-content: space-between;
  -moz-justify-content: space-between;
  -ms-justify-content: space-between;
  -o-justify-content: space-between;
  justify-content: space-between;
  -webkit-align-items: center;
  -moz-align-items: center;
  -ms-align-items: center;
  -o-align-items: center;
  align-items: center;
  padding: 0 20px;
  height: 60px;
  background-color: #fff;
  -webkit-box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  -moz-box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

/* 在小屏幕设备上调整头部导航栏 */
@media (max-width: 480px) {
  .header {
    padding: 0 10px;
    height: auto;
    min-height: 60px;
    -webkit-flex-wrap: wrap;
    -moz-flex-wrap: wrap;
    -ms-flex-wrap: wrap;
    -o-flex-wrap: wrap;
    flex-wrap: wrap;
    -webkit-justify-content: center;
    -moz-justify-content: center;
    -ms-justify-content: center;
    -o-justify-content: center;
    justify-content: center;
  }
  
  .logo {
    font-size: 16px;
    margin-bottom: 10px;
  }
  
  .user-info {
    -webkit-justify-content: center;
    -moz-justify-content: center;
    -ms-justify-content: center;
    -o-justify-content: center;
    justify-content: center;
    width: 100%;
  }
  
  .user-info span {
    margin-right: 10px;
    font-size: 14px;
  }
  
  .logout-btn {
    padding: 6px 12px;
    font-size: 14px;
  }
}

.logo {
  font-size: 20px;
  font-weight: bold;
  color: #409eff;
}

.user-info {
  display: -webkit-flex;
  display: -moz-flex;
  display: -ms-flex;
  display: -o-flex;
  display: flex;
  -webkit-align-items: center;
  -moz-align-items: center;
  -ms-align-items: center;
  -o-align-items: center;
  align-items: center;
}

.user-info span {
  margin-right: 20px;
}

.logout-btn {
  padding: 8px 16px;
  background-color: #f56c6c;
  color: white;
  border: none;
  -webkit-border-radius: 4px;
  -moz-border-radius: 4px;
  border-radius: 4px;
  cursor: pointer;
}

.logout-btn:hover {
  background-color: #f78989;
}

.main-content {
  display: -webkit-flex;
  display: -moz-flex;
  display: -ms-flex;
  display: -o-flex;
  display: flex;
  -webkit-flex: 1;
  -moz-flex: 1;
  -ms-flex: 1;
  -o-flex: 1;
  flex: 1;
  overflow: auto;
}

@media (max-width: 768px) {
  .main-content {
    -webkit-flex-direction: column;
    -moz-flex-direction: column;
    -ms-flex-direction: column;
    -o-flex-direction: column;
    flex-direction: column;
  }
}

.sidebar {
  width: 220px;
  min-width: 220px;
  max-width: 220px;
  background-color: #304156;
  color: white;
  overflow-y: auto;
  -webkit-flex-shrink: 0;
  -moz-flex-shrink: 0;
  -ms-flex-shrink: 0;
  -o-flex-shrink: 0;
  flex-shrink: 0;
}

@media (max-width: 768px) {
  .sidebar {
    width: 100%;
    min-width: 100%;
    max-width: 100%;
    max-height: 200px;
  }
}

.sidebar ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.sidebar li {
  padding: 12px 16px;
  cursor: pointer;
  display: -webkit-flex;
  display: -moz-flex;
  display: -ms-flex;
  display: -o-flex;
  display: flex;
  -webkit-align-items: center;
  -moz-align-items: center;
  -ms-align-items: center;
  -o-align-items: center;
  align-items: center;
  -webkit-transition: background-color 0.3s;
  -moz-transition: background-color 0.3s;
  -ms-transition: background-color 0.3s;
  -o-transition: background-color 0.3s;
  transition: background-color 0.3s;
}

.sidebar li:hover {
  background-color: #263445;
}

.sidebar li.active {
  background-color: #1890ff;
}

.menu-icon {
  margin-right: 10px;
  font-size: 16px;
}

.submenu {
  background-color: #263445;
}

.submenu li {
  padding-left: 40px;
}

@media (max-width: 768px) {
  .submenu li {
    padding-left: 30px;
  }
}

.content {
  -webkit-flex: 1;
  -moz-flex: 1;
  -ms-flex: 1;
  -o-flex: 1;
  flex: 1;
  padding: 20px;
  background-color: #f5f7fa;
  overflow-y: auto;
}

/* 在小屏幕设备上调整内容区的内边距 */
@media (max-width: 768px) {
  .content {
    padding: 15px;
  }
  
  .content-body {
    padding: 15px;
  }
}

@media (max-width: 480px) {
  .content {
    padding: 10px;
  }
  
  .content-body {
    padding: 10px;
  }
}

.content-header {
  margin-bottom: 20px;
}

.content-header h1 {
  font-size: 24px;
  color: #333;
  margin: 0;
}

.content-body {
  background-color: white;
  padding: 20px;
  -webkit-border-radius: 8px;
  -moz-border-radius: 8px;
  border-radius: 8px;
  -webkit-box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  -moz-box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}

/* 仪表盘样式 */
.dashboard-stats {
  display: -webkit-box;
  display: -ms-flexbox;
  display: flex;
  -ms-flex-wrap: wrap;
  flex-wrap: wrap;
  margin-bottom: 30px;
}

/* Grid fallback for older browsers */
@supports (display: grid) {
  .dashboard-stats {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
  }
}

.dashboard-stats > * {
  -webkit-box-flex: 1;
  -ms-flex: 1 1 200px;
  flex: 1 1 200px;
  margin: 10px;
}

/* 在小屏幕设备上进一步调整统计卡片的最小宽度 */
@media (max-width: 480px) {
  .dashboard-stats {
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)) !important;
    gap: 15px;
  }
  
  .dashboard-stats > * {
    flex: 1 1 150px;
    margin: 8px;
  }
}

.stat-card {
  background-color: white;
  padding: 20px;
  -webkit-border-radius: 8px;
  -moz-border-radius: 8px;
  border-radius: 8px;
  -webkit-box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  -moz-box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  display: -webkit-flex;
  display: -moz-flex;
  display: -ms-flex;
  display: -o-flex;
  display: flex;
  -webkit-align-items: center;
  -moz-align-items: center;
  -ms-align-items: center;
  -o-align-items: center;
  align-items: center;
}

.stat-icon {
  font-size: 36px;
  margin-right: 20px;
}

.stat-number {
  font-size: 24px;
  font-weight: bold;
  color: #333;
}

.stat-label {
  color: #666;
}

.dashboard-charts {
  display: -webkit-box;
  display: -ms-flexbox;
  display: flex;
  -ms-flex-wrap: wrap;
  flex-wrap: wrap;
}

/* Grid fallback for older browsers */
@supports (display: grid) {
  .dashboard-charts {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
    gap: 20px;
  }
}

.dashboard-charts > * {
  -webkit-box-flex: 1;
  -ms-flex: 1 1 400px;
  flex: 1 1 400px;
  margin: 10px;
}

/* 在小屏幕设备上调整图表卡片的布局 */
@media (max-width: 768px) {
  .dashboard-charts {
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)) !important;
    gap: 15px;
  }
  
  .dashboard-charts > * {
    flex: 1 1 250px;
    margin: 8px;
  }
}

@media (max-width: 480px) {
  .dashboard-charts {
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)) !important;
    gap: 10px;
  }
  
  .dashboard-charts > * {
    flex: 1 1 200px;
    margin: 5px;
  }
}

.chart-card {
  background-color: white;
  padding: 20px;
  -webkit-border-radius: 8px;
  -moz-border-radius: 8px;
  border-radius: 8px;
  -webkit-box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  -moz-box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}

.chart-placeholder {
  height: 200px;
  background-color: #f5f7fa;
  display: -webkit-flex;
  display: -moz-flex;
  display: -ms-flex;
  display: -o-flex;
  display: flex;
  -webkit-justify-content: center;
  -moz-justify-content: center;
  -ms-justify-content: center;
  -o-justify-content: center;
  justify-content: center;
  -webkit-align-items: center;
  -moz-align-items: center;
  -ms-align-items: center;
  -o-align-items: center;
  align-items: center;
  color: #909399;
  -webkit-border-radius: 4px;
  -moz-border-radius: 4px;
  border-radius: 4px;
}

/* 用户管理样式 */
.action-bar {
  display: -webkit-flex;
  display: -moz-flex;
  display: -ms-flex;
  display: -o-flex;
  display: flex;
  -webkit-justify-content: space-between;
  -moz-justify-content: space-between;
  -ms-justify-content: space-between;
  -o-justify-content: space-between;
  justify-content: space-between;
  margin-bottom: 20px;
  -webkit-flex-wrap: wrap;
  -moz-flex-wrap: wrap;
  -ms-flex-wrap: wrap;
  -o-flex-wrap: wrap;
  flex-wrap: wrap;
  -webkit-align-items: center;
  -moz-align-items: center;
  -ms-align-items: center;
  -o-align-items: center;
  align-items: center;
}

/* 表格容器，用于在小屏幕上横向滚动 */
.user-table {
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
}

.add-btn {
  padding: 10px 20px;
  background-color: #67c23a;
  color: white;
  border: none;
  -webkit-border-radius: 4px;
  -moz-border-radius: 4px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  margin-bottom: 10px;
}

.add-btn:hover {
  background-color: #85ce61;
}

.search-box {
  display: -webkit-flex;
  display: -moz-flex;
  display: -ms-flex;
  display: -o-flex;
  display: flex;
}

.search-box input {
  padding: 8px 12px;
  border: 1px solid #ddd;
  -webkit-border-radius: 4px 0 0 4px;
  -moz-border-radius: 4px 0 0 4px;
  border-radius: 4px 0 0 4px;
  outline: none;
}

.search-btn {
  padding: 8px 16px;
  background-color: #409eff;
  color: white;
  border: none;
  -webkit-border-radius: 0 4px 4px 0;
  -moz-border-radius: 0 4px 4px 0;
  border-radius: 0 4px 4px 0;
  cursor: pointer;
}

.user-table table {
  width: 100%;
  border-collapse: collapse;
}

.user-table th,
.user-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #eee;
}

.user-table th {
  background-color: #f5f7fa;
  font-weight: bold;
  color: #333;
}

.status {
  padding: 4px 8px;
  -webkit-border-radius: 10px;
  -moz-border-radius: 10px;
  border-radius: 10px;
  font-size: 12px;
}

.status.active {
  background-color: #e1f3d8;
  color: #67c23a;
}

.status.inactive {
  background-color: #fef0f0;
  color: #f56c6c;
}

.edit-btn {
  padding: 6px 12px;
  background-color: #409eff;
  color: white;
  border: none;
  -webkit-border-radius: 4px;
  -moz-border-radius: 4px;
  border-radius: 4px;
  cursor: pointer;
  margin-right: 5px;
  margin-bottom: 5px;
}

.edit-btn:hover {
  background-color: #66b1ff;
}

.delete-btn {
  padding: 6px 12px;
  background-color: #f56c6c;
  color: white;
  border: none;
  -webkit-border-radius: 4px;
  -moz-border-radius: 4px;
  border-radius: 4px;
  cursor: pointer;
}

.delete-btn:hover {
  background-color: #f78989;
}

/* API测试环境样式 */
.environment-list {
  display: -webkit-box;
  display: -ms-flexbox;
  display: flex;
  -ms-flex-wrap: wrap;
  flex-wrap: wrap;
  margin-top: 20px;
}

/* Grid fallback for older browsers */
@supports (display: grid) {
  .environment-list {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
    gap: 20px;
  }
}

.environment-list > * {
  -webkit-box-flex: 1;
  -ms-flex: 1 1 350px;
  flex: 1 1 350px;
  margin: 10px;
}

/* 在小屏幕设备上调整环境卡片的布局 */
@media (max-width: 768px) {
  .environment-list {
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)) !important;
    gap: 15px;
  }
  
  .environment-list > * {
    flex: 1 1 280px;
    margin: 8px;
  }
}

@media (max-width: 480px) {
  .environment-list {
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)) !important;
    gap: 10px;
  }
  
  .environment-list > * {
    flex: 1 1 200px;
    margin: 5px;
  }
}

.environment-card {
  background-color: white;
  border: 1px solid #eee;
  -webkit-border-radius: 8px;
  -moz-border-radius: 8px;
  border-radius: 8px;
  -webkit-box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  -moz-box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

.env-header {
  display: -webkit-flex;
  display: -moz-flex;
  display: -ms-flex;
  display: -o-flex;
  display: flex;
  -webkit-justify-content: space-between;
  -moz-justify-content: space-between;
  -ms-justify-content: space-between;
  -o-justify-content: space-between;
  justify-content: space-between;
  -webkit-align-items: center;
  -moz-align-items: center;
  -ms-align-items: center;
  -o-align-items: center;
  align-items: center;
  padding: 15px;
  background-color: #f5f7fa;
}

.env-header h3 {
  margin: 0;
  color: #333;
}

.env-body {
  padding: 15px;
}

.env-body p {
  margin: 8px 0;
  color: #666;
}

/* 通用样式 */
h2 {
  margin-top: 0;
  color: #333;
}

.module-placeholder {
  text-align: center;
  padding: 50px;
  color: #909399;
}
</style>