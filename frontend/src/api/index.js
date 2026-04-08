import axios from 'axios';

// 创建axios实例
const api = axios.create({
  baseURL: 'http://127.0.0.1:8001/api/', // 后端API基础URL
  timeout: 30000, // 请求超时时间
  headers: {
    'Content-Type': 'application/json'
  }
});

// 请求拦截器
api.interceptors.request.use(
  config => {
    // 在发送请求之前做些什么，比如添加token
    const token = localStorage.getItem('token');
    if (token) {
      config.headers['Authorization'] = `Token ${token}`;
    }
    return config;
  },
  error => {
    // 对请求错误做些什么
    console.error('请求错误:', error);
    return Promise.reject(error);
  }
);

// 响应拦截器
api.interceptors.response.use(
  response => {
    // 对响应数据做点什么
    return response.data;
  },
  error => {
    // 对响应错误做点什么
    if (error.response) {
      // 请求已发出，但是不在2xx的范围
      console.error('响应错误:', error.response.data);
      console.error('状态码:', error.response.status);
      console.error('响应头:', error.response.headers);
      
      // 处理401未授权错误
      if (error.response.status === 401) {
        // 清除本地存储的token
        localStorage.removeItem('token');
        // 跳转到登录页面
        window.location.href = '/login';
      }
    } else if (error.request) {
      // 请求已发出，但没有收到响应
      console.error('请求失败:', error.request);
    } else {
      // 在设置请求时发生错误
      console.error('请求错误:', error.message);
    }
    return Promise.reject(error);
  }
);

// API请求函数
// 用户管理
export const userApi = {
  login: (data) => api.post('users/login/', data),
  logout: () => api.post('users/logout/'),
  getUsers: (params) => api.get('users/', { params }),
  getUser: (id) => api.get(`users/${id}/`),
  createUser: (data) => api.post('users/', data),
  updateUser: (id, data) => api.put(`users/${id}/`, data),
  deleteUser: (id) => api.delete(`users/${id}/`)
};

// API测试
export const apiTestApi = {
  // 测试环境
  getEnvironments: (params) => api.get('api-test/environments/', { params }),
  createEnvironment: (data) => api.post('api-test/environments/', data),
  updateEnvironment: (id, data) => api.put(`api-test/environments/${id}/`, data),
  deleteEnvironment: (id) => api.delete(`api-test/environments/${id}/`),
  
  // 测试集
  getSuites: (params) => api.get('api-test/suites/', { params }),
  createSuite: (data) => api.post('api-test/suites/', data),
  updateSuite: (id, data) => api.put(`api-test/suites/${id}/`, data),
  deleteSuite: (id) => api.delete(`api-test/suites/${id}/`),
  
  // 测试用例
  getTestCases: (params) => api.get('api-test/testcases/', { params }),
  getTestCase: (id) => api.get(`api-test/testcases/${id}/`),
  createTestCase: (data) => api.post('api-test/testcases/', data),
  updateTestCase: (id, data) => api.put(`api-test/testcases/${id}/`, data),
  deleteTestCase: (id) => api.delete(`api-test/testcases/${id}/`),
  executeTestCase: (id, data) => api.post(`api-test/testcases/${id}/execute/`, data),
  
  // 断言
  getAssertions: (params) => api.get('api-test/assertions/', { params }),
  createAssertion: (data) => api.post('api-test/assertions/', data),
  updateAssertion: (id, data) => api.put(`api-test/assertions/${id}/`, data),
  deleteAssertion: (id) => api.delete(`api-test/assertions/${id}/`),
  
  // 测试结果
  getResults: (params) => api.get('api-test/results/', { params }),
  getResult: (id) => api.get(`api-test/results/${id}/`)
};

// Web测试
export const webTestApi = {
  // 测试套件
  getSuites: (params) => api.get('web-test/suites/', { params }),
  createSuite: (data) => api.post('web-test/suites/', data),
  updateSuite: (id, data) => api.put(`web-test/suites/${id}/`, data),
  deleteSuite: (id) => api.delete(`web-test/suites/${id}/`),
  
  // 测试用例
  getTestCases: (params) => api.get('web-test/test-cases/', { params }),
  getTestCase: (id) => api.get(`web-test/test-cases/${id}/`),
  createTestCase: (data) => api.post('web-test/test-cases/', data),
  updateTestCase: (id, data) => api.put(`web-test/test-cases/${id}/`, data),
  deleteTestCase: (id) => api.delete(`web-test/test-cases/${id}/`),
  executeTestCase: (id, data) => api.post(`web-test/test-cases/${id}/execute/`, data),
  recordScript: (id, data) => api.post(`web-test/test-cases/${id}/record/`, data),
  
  // 页面元素
  getElements: (params) => api.get('web-test/elements/', { params }),
  createElement: (data) => api.post('web-test/elements/', data),
  updateElement: (id, data) => api.put(`web-test/elements/${id}/`, data),
  deleteElement: (id) => api.delete(`web-test/elements/${id}/`),
  
  // 测试步骤
  getSteps: (params) => api.get('web-test/steps/', { params }),
  createStep: (data) => api.post('web-test/steps/', data),
  updateStep: (id, data) => api.put(`web-test/steps/${id}/`, data),
  deleteStep: (id) => api.delete(`web-test/steps/${id}/`),
  
  // 测试脚本
  getScripts: (params) => api.get('web-test/scripts/', { params }),
  getScript: (id) => api.get(`web-test/scripts/${id}/`),
  updateScript: (id, data) => api.put(`web-test/scripts/${id}/`, data),
  generateScript: (id, data) => api.post(`web-test/scripts/${id}/generate/`, data),
  
  // 测试结果
  getResults: (params) => api.get('web-test/results/', { params }),
  getResult: (id) => api.get(`web-test/results/${id}/`)
};

// APP测试
export const appTestApi = {
  // 移动设备管理
  getDevices: (params) => api.get('app-test/devices/', { params }),
  getDevice: (id) => api.get(`app-test/devices/${id}/`),
  createDevice: (data) => api.post('app-test/devices/', data),
  updateDevice: (id, data) => api.put(`app-test/devices/${id}/`, data),
  deleteDevice: (id) => api.delete(`app-test/devices/${id}/`),
  updateDeviceStatus: (id, data) => api.post(`app-test/devices/${id}/update-status/`, data),
  deviceHeartbeat: (id) => api.post(`app-test/devices/${id}/heartbeat/`),
  
  // 测试套件
  getSuites: (params) => api.get('app-test/test-suites/', { params }),
  createSuite: (data) => api.post('app-test/test-suites/', data),
  updateSuite: (id, data) => api.put(`app-test/test-suites/${id}/`, data),
  deleteSuite: (id) => api.delete(`app-test/test-suites/${id}/`),
  
  // 应用信息
  getApps: (params) => api.get('app-test/apps/', { params }),
  createApp: (data) => api.post('app-test/apps/', data),
  updateApp: (id, data) => api.put(`app-test/apps/${id}/`, data),
  deleteApp: (id) => api.delete(`app-test/apps/${id}/`),
  
  // 测试用例
  getTestCases: (params) => api.get('app-test/test-cases/', { params }),
  getTestCase: (id) => api.get(`app-test/test-cases/${id}/`),
  createTestCase: (data) => api.post('app-test/test-cases/', data),
  updateTestCase: (id, data) => api.put(`app-test/test-cases/${id}/`, data),
  deleteTestCase: (id) => api.delete(`app-test/test-cases/${id}/`),
  executeTestCase: (id, data) => api.post(`app-test/test-cases/${id}/execute/`, data),
  recordScript: (id, data) => api.post(`app-test/test-cases/${id}/record/`, data),
  
  // 页面元素
  getElements: (params) => api.get('app-test/elements/', { params }),
  createElement: (data) => api.post('app-test/elements/', data),
  updateElement: (id, data) => api.put(`app-test/elements/${id}/`, data),
  deleteElement: (id) => api.delete(`app-test/elements/${id}/`),
  
  // 测试步骤
  getSteps: (params) => api.get('app-test/steps/', { params }),
  createStep: (data) => api.post('app-test/steps/', data),
  updateStep: (id, data) => api.put(`app-test/steps/${id}/`, data),
  deleteStep: (id) => api.delete(`app-test/steps/${id}/`),
  
  // 测试脚本
  getScripts: (params) => api.get('app-test/scripts/', { params }),
  getScript: (id) => api.get(`app-test/scripts/${id}/`),
  updateScript: (id, data) => api.put(`app-test/scripts/${id}/`, data),
  
  // 测试结果
  getResults: (params) => api.get('app-test/results/', { params }),
  getResult: (id) => api.get(`app-test/results/${id}/`)
};

export default api;