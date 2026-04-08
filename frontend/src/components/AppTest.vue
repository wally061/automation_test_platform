<template>
  <div class="app-test-container">
    <h2>APP自动化测试</h2>
    
    <!-- 功能导航标签 -->
    <div class="nav-tabs">
      <button 
        v-for="tab in tabs" 
        :key="tab.key"
        :class="['tab-btn', { active: activeTab === tab.key }]"
        @click="activeTab = tab.key"
      >
        {{ tab.label }}
      </button>
    </div>
    
    <!-- 移动设备管理 -->
    <div v-if="activeTab === 'devices'" class="tab-content">
      <div class="section-header">
        <h3>移动设备管理</h3>
        <button @click="showDeviceDialog = true" class="btn btn-primary">添加设备</button>
      </div>
      
      <!-- 设备列表 -->
      <div class="device-list">
        <table class="data-table">
          <thead>
            <tr>
              <th>设备名称</th>
              <th>设备类型</th>
              <th>UDID</th>
              <th>系统版本</th>
              <th>设备型号</th>
              <th>设备厂商</th>
              <th>状态</th>
              <th>IP地址</th>
              <th>端口</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="device in devices" :key="device.id">
              <td>{{ device.name }}</td>
              <td>{{ device.device_type }}</td>
              <td>{{ device.udid }}</td>
              <td>{{ device.os_version }}</td>
              <td>{{ device.model }}</td>
              <td>{{ device.manufacturer }}</td>
              <td>
                <span :class="['status-badge', device.status]">{{ device.status }}</span>
              </td>
              <td>{{ device.ip_address || '-' }}</td>
              <td>{{ device.port || '-' }}</td>
              <td class="actions">
                <button @click="editDevice(device)" class="btn btn-sm btn-info">编辑</button>
                <button @click="deleteDevice(device.id)" class="btn btn-sm btn-danger">删除</button>
                <button @click="updateDeviceStatus(device.id, 'online')" class="btn btn-sm btn-success" v-if="device.status !== 'online'">上线</button>
                <button @click="updateDeviceStatus(device.id, 'offline')" class="btn btn-sm btn-warning" v-if="device.status === 'online'">下线</button>
              </td>
            </tr>
          </tbody>
        </table>
        
        <div v-if="devices.length === 0" class="empty-state">
          <p>暂无设备数据，请先添加设备</p>
        </div>
      </div>
      
      <!-- 添加/编辑设备对话框 -->
      <div v-if="showDeviceDialog" class="dialog-overlay" @click="closeDeviceDialog">
        <div class="dialog" @click.stop>
          <div class="dialog-header">
            <h3>{{ editingDevice ? '编辑设备' : '添加设备' }}</h3>
            <button @click="closeDeviceDialog" class="close-btn">&times;</button>
          </div>
          <div class="dialog-content">
            <form @submit.prevent="saveDevice">
              <div class="form-group">
                <label>设备名称</label>
                <input v-model="deviceForm.name" type="text" required>
              </div>
              
              <div class="form-group">
                <label>设备类型</label>
                <select v-model="deviceForm.device_type" required>
                  <option value="android">Android</option>
                  <option value="ios">iOS</option>
                </select>
              </div>
              
              <div class="form-group">
                <label>设备UDID</label>
                <input v-model="deviceForm.udid" type="text" required>
              </div>
              
              <div class="form-group">
                <label>系统版本</label>
                <input v-model="deviceForm.os_version" type="text" required>
              </div>
              
              <div class="form-group">
                <label>设备型号</label>
                <input v-model="deviceForm.model" type="text" required>
              </div>
              
              <div class="form-group">
                <label>设备厂商</label>
                <input v-model="deviceForm.manufacturer" type="text" required>
              </div>
              
              <div class="form-group">
                <label>IP地址</label>
                <input v-model="deviceForm.ip_address" type="text">
              </div>
              
              <div class="form-group">
                <label>端口</label>
                <input v-model.number="deviceForm.port" type="number">
              </div>
              
              <div class="form-group">
                <label>设备描述</label>
                <textarea v-model="deviceForm.description" rows="3"></textarea>
              </div>
              
              <div class="form-actions">
                <button type="button" @click="closeDeviceDialog" class="btn btn-secondary">取消</button>
                <button type="submit" class="btn btn-primary">{{ editingDevice ? '保存' : '添加' }}</button>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>
    
    <!-- APP应用信息 -->
    <div v-if="activeTab === 'apps'" class="tab-content">
      <div class="section-header">
        <h3>APP应用信息</h3>
        <button @click="showAppDialog = true" class="btn btn-primary">添加应用</button>
      </div>
      
      <!-- 应用列表 -->
      <div class="app-list">
        <table class="data-table">
          <thead>
            <tr>
              <th>应用名称</th>
              <th>包名/Bundle ID</th>
              <th>平台</th>
              <th>版本</th>
              <th>应用路径</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="app in apps" :key="app.id">
              <td>{{ app.name }}</td>
              <td>{{ app.package_name }}</td>
              <td>{{ app.platform }}</td>
              <td>{{ app.version }}</td>
              <td>{{ app.path }}</td>
              <td class="actions">
                <button @click="editApp(app)" class="btn btn-sm btn-info">编辑</button>
                <button @click="deleteApp(app.id)" class="btn btn-sm btn-danger">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
        
        <div v-if="apps.length === 0" class="empty-state">
          <p>暂无应用数据，请先添加应用</p>
        </div>
      </div>
      
      <!-- 添加/编辑应用对话框 -->
      <div v-if="showAppDialog" class="dialog-overlay" @click="closeAppDialog">
        <div class="dialog" @click.stop>
          <div class="dialog-header">
            <h3>{{ editingApp ? '编辑应用' : '添加应用' }}</h3>
            <button @click="closeAppDialog" class="close-btn">&times;</button>
          </div>
          <div class="dialog-content">
            <form @submit.prevent="saveApp">
              <div class="form-group">
                <label>应用名称</label>
                <input v-model="appForm.name" type="text" required>
              </div>
              
              <div class="form-group">
                <label>包名/Bundle ID</label>
                <input v-model="appForm.package_name" type="text" required>
              </div>
              
              <div class="form-group">
                <label>平台</label>
                <select v-model="appForm.platform" required>
                  <option value="android">Android</option>
                  <option value="ios">iOS</option>
                </select>
              </div>
              
              <div class="form-group">
                <label>应用版本</label>
                <input v-model="appForm.version" type="text" required>
              </div>
              
              <div class="form-group">
                <label>应用路径</label>
                <input v-model="appForm.path" type="text" required>
              </div>
              
              <div class="form-group">
                <label>应用描述</label>
                <textarea v-model="appForm.description" rows="3"></textarea>
              </div>
              
              <div class="form-actions">
                <button type="button" @click="closeAppDialog" class="btn btn-secondary">取消</button>
                <button type="submit" class="btn btn-primary">{{ editingApp ? '保存' : '添加' }}</button>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 测试套件 -->
    <div v-if="activeTab === 'suites'" class="tab-content">
      <div class="section-header">
        <h3>测试套件</h3>
        <button @click="showSuiteDialog = true" class="btn btn-primary">添加套件</button>
      </div>
      
      <!-- 套件列表 -->
      <div class="suite-list">
        <table class="data-table">
          <thead>
            <tr>
              <th>套件名称</th>
              <th>描述</th>
              <th>创建人</th>
              <th>创建时间</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="suite in suites" :key="suite.id">
              <td>{{ suite.name }}</td>
              <td>{{ suite.description || '-' }}</td>
              <td>{{ suite.created_by ? suite.created_by.username : '-' }}</td>
              <td>{{ formatDate(suite.created_at) }}</td>
              <td class="actions">
                <button @click="viewSuiteTests(suite.id)" class="btn btn-sm btn-info">查看用例</button>
                <button @click="editSuite(suite)" class="btn btn-sm btn-warning">编辑</button>
                <button @click="deleteSuite(suite.id)" class="btn btn-sm btn-danger">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
        
        <div v-if="suites.length === 0" class="empty-state">
          <p>暂无测试套件，请先添加套件</p>
        </div>
      </div>
    </div>
    
    <!-- 测试用例 -->
    <div v-if="activeTab === 'test-cases'" class="tab-content">
      <div class="section-header">
        <h3>测试用例</h3>
        <button @click="showTestCaseDialog = true" class="btn btn-primary">添加用例</button>
      </div>
      
      <!-- 用例列表 -->
      <div class="testcase-list">
        <table class="data-table">
          <thead>
            <tr>
              <th>用例名称</th>
              <th>所属套件</th>
              <th>应用</th>
              <th>设备</th>
              <th>状态</th>
              <th>创建人</th>
              <th>创建时间</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="testcase in testcases" :key="testcase.id">
              <td>{{ testcase.name }}</td>
              <td>{{ testcase.suite ? testcase.suite.name : '-' }}</td>
              <td>{{ testcase.app ? testcase.app.name : '-' }}</td>
              <td>{{ testcase.device ? testcase.device.name : '-' }}</td>
              <td>{{ testcase.status }}</td>
              <td>{{ testcase.created_by ? testcase.created_by.username : '-' }}</td>
              <td>{{ formatDate(testcase.created_at) }}</td>
              <td class="actions">
                <button @click="executeTestCase(testcase.id)" class="btn btn-sm btn-success">执行</button>
                <button @click="recordScript(testcase.id)" class="btn btn-sm btn-primary">录制</button>
                <button @click="editTestCase(testcase)" class="btn btn-sm btn-info">编辑</button>
                <button @click="deleteTestCase(testcase.id)" class="btn btn-sm btn-danger">删除</button>
              </td>
            </tr>
          </tbody>
        </table>
        
        <div v-if="testcases.length === 0" class="empty-state">
          <p>暂无测试用例，请先添加用例</p>
        </div>
      </div>
    </div>
    
    <!-- 测试结果 -->
    <div v-if="activeTab === 'results'" class="tab-content">
      <div class="section-header">
        <h3>测试结果</h3>
      </div>
      
      <!-- 结果列表 -->
      <div class="result-list">
        <table class="data-table">
          <thead>
            <tr>
              <th>测试用例</th>
              <th>设备</th>
              <th>状态</th>
              <th>开始时间</th>
              <th>结束时间</th>
              <th>执行时长</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="result in results" :key="result.id">
              <td>{{ result.test_case.name }}</td>
              <td>{{ result.device ? result.device.name : '-' }}</td>
              <td>
                <span :class="['status-badge', result.status]">{{ result.status }}</span>
              </td>
              <td>{{ formatDate(result.start_time) }}</td>
              <td>{{ formatDate(result.end_time) }}</td>
              <td>{{ result.duration.toFixed(2) }}秒</td>
              <td class="actions">
                <button @click="viewResult(result.id)" class="btn btn-sm btn-info">查看详情</button>
              </td>
            </tr>
          </tbody>
        </table>
        
        <div v-if="results.length === 0" class="empty-state">
          <p>暂无测试结果</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { appTestApi } from '../api/index.js';

export default {
  name: 'AppTest',
  data() {
    return {
      activeTab: 'devices',
      tabs: [
        { key: 'devices', label: '移动设备' },
        { key: 'apps', label: '应用信息' },
        { key: 'suites', label: '测试套件' },
        { key: 'test-cases', label: '测试用例' },
        { key: 'results', label: '测试结果' }
      ],
      
      // 移动设备
      devices: [],
      showDeviceDialog: false,
      editingDevice: null,
      deviceForm: {
        name: '',
        device_type: 'android',
        udid: '',
        os_version: '',
        model: '',
        manufacturer: '',
        status: 'offline',
        ip_address: '',
        port: null,
        description: ''
      },
      
      // APP应用
      apps: [],
      showAppDialog: false,
      editingApp: null,
      appForm: {
        name: '',
        package_name: '',
        platform: 'android',
        version: '',
        path: '',
        description: ''
      },
      
      // 测试套件
      suites: [],
      showSuiteDialog: false,
      editingSuite: null,
      suiteForm: {
        name: '',
        description: ''
      },
      
      // 测试用例
      testcases: [],
      showTestCaseDialog: false,
      editingTestCase: null,
      testCaseForm: {
        name: '',
        description: '',
        suite: null,
        app: null,
        device: null,
        status: 'active'
      },
      
      // 测试结果
      results: []
    };
  },
  
  mounted() {
    this.loadDevices();
    this.loadApps();
    this.loadSuites();
    this.loadTestCases();
    this.loadResults();
  },
  
  methods: {
    // 设备管理方法
    loadDevices() {
      appTestApi.getDevices().then(data => {
        this.devices = data;
      }).catch(error => {
        console.error('加载设备列表失败:', error);
      });
    },
    
    editDevice(device) {
      this.editingDevice = device;
      this.deviceForm = {
        name: device.name,
        device_type: device.device_type,
        udid: device.udid,
        os_version: device.os_version,
        model: device.model,
        manufacturer: device.manufacturer,
        ip_address: device.ip_address || '',
        port: device.port || null,
        description: device.description || ''
      };
      this.showDeviceDialog = true;
    },
    
    closeDeviceDialog() {
      this.showDeviceDialog = false;
      this.editingDevice = null;
      this.resetDeviceForm();
    },
    
    resetDeviceForm() {
      this.deviceForm = {
        name: '',
        device_type: 'android',
        udid: '',
        os_version: '',
        model: '',
        manufacturer: '',
        status: 'offline',
        ip_address: '',
        port: null,
        description: ''
      };
    },
    
    saveDevice() {
      const deviceData = {
        ...this.deviceForm
      };
      
      if (this.editingDevice) {
        // 更新设备
        appTestApi.updateDevice(this.editingDevice.id, deviceData).then(() => {
          this.loadDevices();
          this.closeDeviceDialog();
        }).catch(error => {
          console.error('更新设备失败:', error);
        });
      } else {
        // 添加设备
        appTestApi.createDevice(deviceData).then(() => {
          this.loadDevices();
          this.closeDeviceDialog();
        }).catch(error => {
          console.error('添加设备失败:', error);
        });
      }
    },
    
    deleteDevice(id) {
      if (confirm('确定要删除该设备吗？')) {
        appTestApi.deleteDevice(id).then(() => {
          this.loadDevices();
        }).catch(error => {
          console.error('删除设备失败:', error);
        });
      }
    },
    
    updateDeviceStatus(id, status) {
      appTestApi.updateDeviceStatus(id, { status }).then(() => {
        this.loadDevices();
      }).catch(error => {
        console.error('更新设备状态失败:', error);
      });
    },
    
    // 应用管理方法
    loadApps() {
      appTestApi.getApps().then(data => {
        this.apps = data;
      }).catch(error => {
        console.error('加载应用列表失败:', error);
      });
    },
    
    editApp(app) {
      this.editingApp = app;
      this.appForm = {
        name: app.name,
        package_name: app.package_name,
        platform: app.platform,
        version: app.version,
        path: app.path,
        description: app.description || ''
      };
      this.showAppDialog = true;
    },
    
    closeAppDialog() {
      this.showAppDialog = false;
      this.editingApp = null;
      this.resetAppForm();
    },
    
    resetAppForm() {
      this.appForm = {
        name: '',
        package_name: '',
        platform: 'android',
        version: '',
        path: '',
        description: ''
      };
    },
    
    saveApp() {
      const appData = {
        ...this.appForm
      };
      
      if (this.editingApp) {
        // 更新应用
        appTestApi.updateApp(this.editingApp.id, appData).then(() => {
          this.loadApps();
          this.closeAppDialog();
        }).catch(error => {
          console.error('更新应用失败:', error);
        });
      } else {
        // 添加应用
        appTestApi.createApp(appData).then(() => {
          this.loadApps();
          this.closeAppDialog();
        }).catch(error => {
          console.error('添加应用失败:', error);
        });
      }
    },
    
    deleteApp(id) {
      if (confirm('确定要删除该应用吗？')) {
        appTestApi.deleteApp(id).then(() => {
          this.loadApps();
        }).catch(error => {
          console.error('删除应用失败:', error);
        });
      }
    },
    
    // 套件管理方法
    loadSuites() {
      appTestApi.getSuites().then(data => {
        this.suites = data;
      }).catch(error => {
        console.error('加载套件列表失败:', error);
      });
    },
    
    editSuite(suite) {
      this.editingSuite = suite;
      this.suiteForm = {
        name: suite.name,
        description: suite.description || ''
      };
      this.showSuiteDialog = true;
    },
    
    closeSuiteDialog() {
      this.showSuiteDialog = false;
      this.editingSuite = null;
      this.resetSuiteForm();
    },
    
    resetSuiteForm() {
      this.suiteForm = {
        name: '',
        description: ''
      };
    },
    
    saveSuite() {
      const suiteData = {
        ...this.suiteForm
      };
      
      if (this.editingSuite) {
        // 更新套件
        appTestApi.updateSuite(this.editingSuite.id, suiteData).then(() => {
          this.loadSuites();
          this.closeSuiteDialog();
        }).catch(error => {
          console.error('更新套件失败:', error);
        });
      } else {
        // 添加套件
        appTestApi.createSuite(suiteData).then(() => {
          this.loadSuites();
          this.closeSuiteDialog();
        }).catch(error => {
          console.error('添加套件失败:', error);
        });
      }
    },
    
    deleteSuite(id) {
      if (confirm('确定要删除该套件吗？')) {
        appTestApi.deleteSuite(id).then(() => {
          this.loadSuites();
        }).catch(error => {
          console.error('删除套件失败:', error);
        });
      }
    },
    
    viewSuiteTests(suiteId) {
      // 跳转到该套件的测试用例列表（这里可以添加筛选逻辑）
      console.log('查看套件', suiteId, '的测试用例');
    },
    
    // 测试用例方法
    loadTestCases() {
      appTestApi.getTestCases().then(data => {
        this.testcases = data;
      }).catch(error => {
        console.error('加载测试用例失败:', error);
      });
    },
    
    editTestCase(testCase) {
      this.editingTestCase = testCase;
      this.testCaseForm = {
        name: testCase.name,
        description: testCase.description || '',
        suite: testCase.suite ? testCase.suite.id : null,
        app: testCase.app ? testCase.app.id : null,
        device: testCase.device ? testCase.device.id : null,
        status: testCase.status
      };
      this.showTestCaseDialog = true;
    },
    
    closeTestCaseDialog() {
      this.showTestCaseDialog = false;
      this.editingTestCase = null;
      this.resetTestCaseForm();
    },
    
    resetTestCaseForm() {
      this.testCaseForm = {
        name: '',
        description: '',
        suite: null,
        app: null,
        device: null,
        status: 'active'
      };
    },
    
    saveTestCase() {
      const testCaseData = {
        ...this.testCaseForm
      };
      
      if (this.editingTestCase) {
        // 更新测试用例
        appTestApi.updateTestCase(this.editingTestCase.id, testCaseData).then(() => {
          this.loadTestCases();
          this.closeTestCaseDialog();
        }).catch(error => {
          console.error('更新测试用例失败:', error);
        });
      } else {
        // 添加测试用例
        appTestApi.createTestCase(testCaseData).then(() => {
          this.loadTestCases();
          this.closeTestCaseDialog();
        }).catch(error => {
          console.error('添加测试用例失败:', error);
        });
      }
    },
    
    deleteTestCase(id) {
      if (confirm('确定要删除该测试用例吗？')) {
        appTestApi.deleteTestCase(id).then(() => {
          this.loadTestCases();
        }).catch(error => {
          console.error('删除测试用例失败:', error);
        });
      }
    },
    
    executeTestCase(id) {
      appTestApi.executeTestCase(id).then(() => {
        alert('测试执行已开始');
        this.loadResults();
      }).catch(error => {
        console.error('执行测试用例失败:', error);
      });
    },
    
    recordScript(id) {
      appTestApi.recordScript(id).then(() => {
        alert('脚本录制已开始');
      }).catch(error => {
        console.error('录制脚本失败:', error);
      });
    },
    
    // 测试结果方法
    loadResults() {
      appTestApi.getResults().then(data => {
        this.results = data;
      }).catch(error => {
        console.error('加载测试结果失败:', error);
      });
    },
    
    viewResult(id) {
      console.log('查看测试结果详情:', id);
    },
    
    // 通用方法
    formatDate(dateString) {
      if (!dateString) return '-';
      const date = new Date(dateString);
      return date.toLocaleString('zh-CN');
    }
  }
};
</script>

<style scoped>
.app-test-container {
  padding: 20px;
}

.nav-tabs {
  display: flex;
  margin-bottom: 20px;
  border-bottom: 1px solid #ddd;
}

.tab-btn {
  padding: 10px 20px;
  background-color: #f0f0f0;
  border: none;
  cursor: pointer;
  font-size: 14px;
  margin-right: 2px;
  border-top-left-radius: 4px;
  border-top-right-radius: 4px;
  transition: all 0.2s;
}

.tab-btn.active {
  background-color: #409eff;
  color: white;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
  background-color: white;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.data-table th, .data-table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #eee;
}

.data-table th {
  background-color: #f5f7fa;
  font-weight: 500;
  color: #606266;
}

.actions {
  display: flex;
  gap: 5px;
}

.btn {
  padding: 6px 12px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.2s;
}

.btn-primary {
  background-color: #409eff;
  color: white;
}

.btn-primary:hover {
  background-color: #66b1ff;
}

.btn-secondary {
  background-color: #909399;
  color: white;
}

.btn-secondary:hover {
  background-color: #a6a9ad;
}

.btn-success {
  background-color: #67c23a;
  color: white;
}

.btn-success:hover {
  background-color: #85ce61;
}

.btn-danger {
  background-color: #f56c6c;
  color: white;
}

.btn-danger:hover {
  background-color: #f78989;
}

.btn-info {
  background-color: #90caf9;
  color: white;
}

.btn-info:hover {
  background-color: #bbdefb;
}

.btn-warning {
  background-color: #e6a23c;
  color: white;
}

.btn-warning:hover {
  background-color: #ebb563;
}

.btn-sm {
  padding: 4px 8px;
  font-size: 12px;
}

.status-badge {
  display: inline-block;
  padding: 4px 8px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-badge.online {
  background-color: #e1f3d8;
  color: #67c23a;
}

.status-badge.offline {
  background-color: #fef0f0;
  color: #f56c6c;
}

.status-badge.busy {
  background-color: #fdf6ec;
  color: #e6a23c;
}

.status-badge.maintenance {
  background-color: #f0f9ff;
  color: #409eff;
}

.status-badge.pass {
  background-color: #e1f3d8;
  color: #67c23a;
}

.status-badge.fail {
  background-color: #fef0f0;
  color: #f56c6c;
}

.status-badge.error {
  background-color: #fef0f0;
  color: #f56c6c;
}

.status-badge.skipped {
  background-color: #f5f7fa;
  color: #909399;
}

.dialog-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.dialog {
  background-color: white;
  border-radius: 4px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  width: 80%;
  max-width: 600px;
  max-height: 80vh;
  overflow-y: auto;
}

.dialog-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 20px;
  border-bottom: 1px solid #eee;
}

.dialog-header h3 {
  margin: 0;
  font-size: 18px;
  color: #303133;
}

.close-btn {
  background: none;
  border: none;
  font-size: 20px;
  cursor: pointer;
  color: #909399;
}

.close-btn:hover {
  color: #606266;
}

.dialog-content {
  padding: 20px;
}

.form-group {
  margin-bottom: 15px;
}

.form-group label {
  display: block;
  margin-bottom: 5px;
  font-weight: 500;
  color: #303133;
}

.form-group input,
.form-group select,
.form-group textarea {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid #dcdfe6;
  border-radius: 4px;
  font-size: 14px;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  outline: none;
  border-color: #409eff;
  box-shadow: 0 0 0 2px rgba(64, 158, 255, 0.2);
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 20px;
}

.empty-state {
  text-align: center;
  padding: 50px 0;
  color: #909399;
}
</style>
