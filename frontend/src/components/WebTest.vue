<template>
  <div class="web-test-container">
    <h2>Web自动化测试</h2>
    <div class="web-test-menu">
      <div class="menu-item" :class="{ active: activeTab === 'suites' }" @click="activeTab = 'suites'">
        测试套件管理
      </div>
      <div class="menu-item" :class="{ active: activeTab === 'cases' }" @click="activeTab = 'cases'">
        测试用例管理
      </div>
      <div class="menu-item" :class="{ active: activeTab === 'elements' }" @click="activeTab = 'elements'">
        页面元素管理
      </div>
      <div class="menu-item" :class="{ active: activeTab === 'scripts' }" @click="activeTab = 'scripts'">
        脚本管理
      </div>
      <div class="menu-item" :class="{ active: activeTab === 'results' }" @click="activeTab = 'results'">
        测试结果
      </div>
    </div>

    <!-- 测试套件管理 -->
    <div v-if="activeTab === 'suites'" class="tab-content">
      <h3>测试套件列表</h3>
      <div class="action-buttons">
        <button @click="showCreateSuiteDialog = true">创建新套件</button>
      </div>
      <table class="data-table">
        <thead>
          <tr>
            <th>名称</th>
            <th>描述</th>
            <th>创建人</th>
            <th>创建时间</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="suite in testSuites" :key="suite.id">
            <td>{{ suite.name }}</td>
            <td>{{ suite.description }}</td>
            <td>{{ suite.created_by?.username }}</td>
            <td>{{ formatDate(suite.created_at) }}</td>
            <td>
              <button @click="editSuite(suite)">编辑</button>
              <button @click="deleteSuite(suite.id)">删除</button>
            </td>
          </tr>
        </tbody>
      </table>

      <!-- 创建/编辑测试套件对话框 -->
      <div v-if="showCreateSuiteDialog || showEditSuiteDialog" class="dialog-overlay">
        <div class="dialog">
          <h3>{{ editingSuite ? '编辑测试套件' : '创建测试套件' }}</h3>
          <form @submit.prevent="saveSuite">
            <div class="form-group">
              <label>名称:</label>
              <input type="text" v-model="suiteForm.name" required>
            </div>
            <div class="form-group">
              <label>描述:</label>
              <textarea v-model="suiteForm.description"></textarea>
            </div>
            <div class="dialog-buttons">
              <button type="button" @click="cancelSuite">取消</button>
              <button type="submit">保存</button>
            </div>
          </form>
        </div>
      </div>
    </div>

    <!-- 测试用例管理 -->
    <div v-if="activeTab === 'cases'" class="tab-content">
      <h3>测试用例列表</h3>
      <div class="action-buttons">
        <button @click="showCreateCaseDialog = true">创建新用例</button>
      </div>
      <table class="data-table">
        <thead>
          <tr>
            <th>名称</th>
            <th>页面URL</th>
            <th>浏览器</th>
            <th>状态</th>
            <th>创建人</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="testCase in testCases" :key="testCase.id">
            <td>{{ testCase.name }}</td>
            <td>{{ testCase.url }}</td>
            <td>{{ testCase.browser }}</td>
            <td>{{ testCase.status === 'active' ? '激活' : '停用' }}</td>
            <td>{{ testCase.created_by?.username }}</td>
            <td>
              <button @click="editTestCase(testCase)">编辑</button>
              <button @click="deleteTestCase(testCase.id)">删除</button>
              <button @click="executeTestCase(testCase.id)">执行</button>
              <button @click="recordScript(testCase.id)">录制脚本</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- 页面元素管理 -->
    <div v-if="activeTab === 'elements'" class="tab-content">
      <h3>页面元素列表</h3>
      <table class="data-table">
        <thead>
          <tr>
            <th>名称</th>
            <th>所属用例</th>
            <th>定位方式</th>
            <th>定位值</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="element in webElements" :key="element.id">
            <td>{{ element.name }}</td>
            <td>{{ element.test_case?.name }}</td>
            <td>{{ element.locator_type }}</td>
            <td>{{ element.locator_value }}</td>
            <td>
              <button @click="editElement(element)">编辑</button>
              <button @click="deleteElement(element.id)">删除</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- 脚本管理 -->
    <div v-if="activeTab === 'scripts'" class="tab-content">
      <h3>测试脚本管理</h3>
      <div class="script-editor">
        <h4>脚本编辑器</h4>
        <textarea v-model="scriptContent" rows="20" placeholder="在这里编辑测试脚本..."></textarea>
        <div class="editor-buttons">
          <button @click="saveScript">保存脚本</button>
          <button @click="generateScript">生成脚本</button>
        </div>
      </div>
    </div>

    <!-- 测试结果 -->
    <div v-if="activeTab === 'results'" class="tab-content">
      <h3>测试结果列表</h3>
      <table class="data-table">
        <thead>
          <tr>
            <th>测试用例</th>
            <th>浏览器</th>
            <th>状态</th>
            <th>开始时间</th>
            <th>执行时长(秒)</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="result in testResults" :key="result.id">
            <td>{{ result.test_case?.name }}</td>
            <td>{{ result.browser }}</td>
            <td :class="`status-${result.status}`">
              {{ result.status === 'pass' ? '通过' : result.status === 'fail' ? '失败' : result.status === 'error' ? '错误' : '跳过' }}
            </td>
            <td>{{ formatDate(result.start_time) }}</td>
            <td>{{ result.duration }}</td>
            <td>
              <button @click="viewResultDetail(result.id)">查看详情</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import { webTestApi } from '../api/index.js'

export default {
  name: 'WebTest',
  data() {
    return {
      activeTab: 'suites',
      
      // 测试套件
      testSuites: [],
      showCreateSuiteDialog: false,
      showEditSuiteDialog: false,
      editingSuite: null,
      suiteForm: {
        name: '',
        description: ''
      },
      
      // 测试用例
      testCases: [],
      showCreateCaseDialog: false,
      
      // 页面元素
      webElements: [],
      
      // 测试脚本
      scriptContent: '',
      
      // 测试结果
      testResults: []
    }
  },
  mounted() {
    this.loadTestSuites()
    this.loadTestCases()
    this.loadWebElements()
    this.loadTestResults()
  },
  methods: {
    // 加载测试套件
    async loadTestSuites() {
      try {
        this.testSuites = await webTestApi.getSuites()
      } catch (error) {
        console.error('加载测试套件失败:', error)
        alert('加载测试套件失败')
      }
    },
    
    // 加载测试用例
    async loadTestCases() {
      try {
        this.testCases = await webTestApi.getTestCases()
      } catch (error) {
        console.error('加载测试用例失败:', error)
        alert('加载测试用例失败')
      }
    },
    
    // 加载页面元素
    async loadWebElements() {
      try {
        this.webElements = await webTestApi.getElements()
      } catch (error) {
        console.error('加载页面元素失败:', error)
        alert('加载页面元素失败')
      }
    },
    
    // 加载测试结果
    async loadTestResults() {
      try {
        this.testResults = await webTestApi.getResults()
      } catch (error) {
        console.error('加载测试结果失败:', error)
        alert('加载测试结果失败')
      }
    },
    
    // 创建测试套件
    saveSuite() {
      const suiteData = {
        name: this.suiteForm.name,
        description: this.suiteForm.description
      }
      
      if (this.editingSuite) {
        // 编辑现有套件
        webTestApi.updateSuite(this.editingSuite.id, suiteData)
          .then(() => {
            this.loadTestSuites()
            this.closeSuiteDialog()
          })
          .catch(error => {
            console.error('更新测试套件失败:', error)
            alert('更新测试套件失败')
          })
      } else {
        // 创建新套件
        webTestApi.createSuite(suiteData)
          .then(() => {
            this.loadTestSuites()
            this.closeSuiteDialog()
          })
          .catch(error => {
            console.error('创建测试套件失败:', error)
            alert('创建测试套件失败')
          })
      }
    },
    
    // 编辑测试套件
    editSuite(suite) {
      this.editingSuite = suite
      this.suiteForm = {
        name: suite.name,
        description: suite.description
      }
      this.showEditSuiteDialog = true
    },
    
    // 删除测试套件
    deleteSuite(id) {
      if (confirm('确定要删除这个测试套件吗？')) {
        webTestApi.deleteSuite(id)
          .then(() => {
            this.loadTestSuites()
          })
          .catch(error => {
            console.error('删除测试套件失败:', error)
            alert('删除测试套件失败')
          })
      }
    },
    
    // 关闭测试套件对话框
    closeSuiteDialog() {
      this.showCreateSuiteDialog = false
      this.showEditSuiteDialog = false
      this.editingSuite = null
      this.suiteForm = {
        name: '',
        description: ''
      }
    },
    
    // 取消创建/编辑测试套件
    cancelSuite() {
      this.closeSuiteDialog()
    },
    
    // 编辑测试用例
    editTestCase(testCase) {
      // TODO: 实现编辑测试用例功能
      alert('编辑测试用例功能开发中...')
    },
    
    // 删除测试用例
    deleteTestCase(id) {
      if (confirm('确定要删除这个测试用例吗？')) {
        webTestApi.deleteTestCase(id)
          .then(() => {
            this.loadTestCases()
          })
          .catch(error => {
            console.error('删除测试用例失败:', error)
            alert('删除测试用例失败')
          })
      }
    },
    
    // 执行测试用例
    executeTestCase(id) {
      if (confirm('确定要执行这个测试用例吗？')) {
        webTestApi.executeTestCase(id)
          .then(() => {
            alert('测试执行已开始')
            this.loadTestResults()
          })
          .catch(error => {
            console.error('执行测试用例失败:', error)
            alert('执行测试用例失败')
          })
      }
    },
    
    // 录制脚本
    recordScript(id) {
      if (confirm('确定要开始录制脚本吗？')) {
        webTestApi.recordScript(id)
          .then(() => {
            alert('脚本录制已开始')
          })
          .catch(error => {
            console.error('开始录制脚本失败:', error)
            alert('开始录制脚本失败')
          })
      }
    },
    
    // 编辑页面元素
    editElement(element) {
      // TODO: 实现编辑页面元素功能
      alert('编辑页面元素功能开发中...')
    },
    
    // 删除页面元素
    deleteElement(id) {
      if (confirm('确定要删除这个页面元素吗？')) {
        webTestApi.deleteElement(id)
          .then(() => {
            this.loadWebElements()
          })
          .catch(error => {
            console.error('删除页面元素失败:', error)
            alert('删除页面元素失败')
          })
      }
    },
    
    // 保存脚本
    saveScript() {
      // TODO: 实现保存脚本功能
      alert('保存脚本功能开发中...')
    },
    
    // 生成脚本
    generateScript() {
      // TODO: 实现生成脚本功能
      alert('生成脚本功能开发中...')
    },
    
    // 查看测试结果详情
    viewResultDetail(id) {
      // TODO: 实现查看测试结果详情功能
      alert('查看测试结果详情功能开发中...')
    },
    
    // 格式化日期
    formatDate(dateString) {
      const date = new Date(dateString)
      return date.toLocaleString()
    }
  }
}
</script>

<style scoped>
.web-test-container {
  padding: 20px;
}

.web-test-menu {
  display: flex;
  margin-bottom: 20px;
  border-bottom: 1px solid #ccc;
}

.menu-item {
  padding: 10px 20px;
  cursor: pointer;
  border-bottom: 2px solid transparent;
}

.menu-item.active {
  border-bottom-color: #4CAF50;
  color: #4CAF50;
}

.tab-content {
  margin-top: 20px;
}

.action-buttons {
  margin-bottom: 15px;
}

button {
  padding: 8px 12px;
  margin-right: 5px;
  background-color: #4CAF50;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

button:hover {
  background-color: #45a049;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
}

.data-table th, .data-table td {
  border: 1px solid #ddd;
  padding: 8px;
  text-align: left;
}

.data-table th {
  background-color: #f2f2f2;
}

.dialog-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
}

.dialog {
  background-color: white;
  padding: 20px;
  border-radius: 5px;
  width: 400px;
}

.form-group {
  margin-bottom: 15px;
}

.form-group label {
  display: block;
  margin-bottom: 5px;
}

.form-group input, .form-group textarea {
  width: 100%;
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.dialog-buttons {
  display: flex;
  justify-content: flex-end;
  margin-top: 20px;
}

.script-editor {
  margin-top: 20px;
}

.script-editor textarea {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-family: monospace;
  resize: vertical;
}

.editor-buttons {
  margin-top: 10px;
}

.status-pass {
  color: green;
}

.status-fail, .status-error {
  color: red;
}

.status-skipped {
  color: orange;
}
</style>
