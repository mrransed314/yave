import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Interceptor para agregar token de autenticación
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Interceptor para manejar errores de autenticación
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      localStorage.removeItem('userRole')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

// API de clientes
export const clientsApi = {
  getAll: (params = {}) => api.get('/clients', { params }),
  getById: (id) => api.get(`/clients/${id}`),
  create: (data) => api.post('/clients', data),
  update: (id, data) => api.put(`/clients/${id}`, data),
  delete: (id) => api.delete(`/clients/${id}`),
}

// API de propiedades
export const propertiesApi = {
  getAll: (params = {}) => api.get('/properties', { params }),
  getById: (id) => api.get(`/properties/${id}`),
  create: (data) => api.post('/properties', data),
  update: (id, data) => api.put(`/properties/${id}`, data),
  delete: (id) => api.delete(`/properties/${id}`),
}

// API de chat
export const chatApi = {
  getByClient: (clientId) => api.get(`/chat/client/${clientId}`),
  create: (data) => api.post('/chat', data),
}

// API de tareas
export const tasksApi = {
  getAll: (params = {}) => api.get('/tasks', { params }),
  getPending: () => api.get('/tasks/pending'),
  create: (data) => api.post('/tasks', data),
  update: (id, data) => api.put(`/tasks/${id}`, data),
  delete: (id) => api.delete(`/tasks/${id}`),
}

// API de citas
export const appointmentsApi = {
  getAll: (params = {}) => api.get('/appointments', { params }),
  getById: (id) => api.get(`/appointments/${id}`),
  create: (data) => api.post('/appointments', data),
  update: (id, data) => api.put(`/appointments/${id}`, data),
  delete: (id) => api.delete(`/appointments/${id}`),
}

// API de funnel
export const funnelApi = {
  getAll: (params = {}) => api.get('/funnel', { params }),
  getById: (id) => api.get(`/funnel/${id}`),
  create: (data) => api.post('/funnel', data),
  createStage: (funnelId, data) => api.post(`/funnel/${funnelId}/stages`, data),
}

// API de dashboard
export const dashboardApi = {
  getStats: (params = {}) => api.get('/dashboard/stats', { params }),
  getFunnelDistribution: (params = {}) => api.get('/dashboard/funnel-distribution', { params }),
  getPhaseDistribution: (params = {}) => api.get('/dashboard/phase-distribution', { params }),
  getLeadSources: (params = {}) => api.get('/dashboard/lead-sources', { params }),
  getLeadSourcesReport: (params = {}) => api.get('/dashboard/lead-sources-report', { params }),
  getTemperatureDistribution: (params = {}) => api.get('/dashboard/temperature-distribution', { params }),
  getManualActions: () => api.get('/dashboard/manual-actions'),
  getGoogleAnalytics: () => api.get('/dashboard/google-analytics'),
  getTasks: (params = {}) => api.get('/dashboard/tasks', { params }),
}

// API de usuarios
export const usersApi = {
  getAll: (params = {}) => api.get('/users', { params }),
  getById: (id) => api.get(`/users/${id}`),
  create: (data) => api.post('/users', data),
  update: (id, data) => api.put(`/users/${id}`, data),
  delete: (id) => api.delete(`/users/${id}`),
}

// API de notas
export const notesApi = {
  getByClient: (clientId) => api.get(`/notes/client/${clientId}`),
  create: (data) => api.post('/notes', data),
  delete: (id) => api.delete(`/notes/${id}`),
}

// API de IA/Chatbot
export const aiApi = {
  analyzeSentiment: (message) => api.post('/ai/analyze-sentiment', { message }),
  generateResponse: (context, clientId) => api.post('/ai/generate-response', { context, client_id: clientId }),
  summarizeNeeds: (clientId) => api.post('/ai/summarize-needs', { client_id: clientId }),
}

// API de notificaciones
export const notificationsApi = {
  getAll: (params = {}) => api.get('/notifications', { params }),
  getUnreadCount: () => api.get('/notifications/unread-count'),
  markAsRead: (id) => api.put(`/notifications/${id}/read`),
  markAllAsRead: () => api.put('/notifications/read-all'),
}

// API de tags
export const tagsApi = {
  getAll: (params = {}) => api.get('/tags', { params }),
  getById: (id) => api.get(`/tags/${id}`),
  create: (data) => api.post('/tags', data),
  update: (id, data) => api.put(`/tags/${id}`, data),
  delete: (id) => api.delete(`/tags/${id}`),
  assignToClient: (tagId, clientId) => api.post(`/tags/${tagId}/assign/client/${clientId}`),
  unassignFromClient: (tagId, clientId) => api.delete(`/tags/${tagId}/unassign/client/${clientId}`),
}

// API de plantillas de mensajes
export const messageTemplatesApi = {
  getAll: (params = {}) => api.get('/message-templates', { params }),
  getById: (id) => api.get(`/message-templates/${id}`),
  create: (data) => api.post('/message-templates', data),
  update: (id, data) => api.put(`/message-templates/${id}`, data),
  delete: (id) => api.delete(`/message-templates/${id}`),
  process: (id, variables) => api.post(`/message-templates/${id}/process`, variables),
}

// API de finanzas
export const financeApi = {
  getPayments: (params = {}) => api.get('/finance/payments', { params }),
  createPayment: (data) => api.post('/finance/payments', data),
  updatePayment: (id, data) => api.put(`/finance/payments/${id}`, data),
  deletePayment: (id) => api.delete(`/finance/payments/${id}`),
  getExpenses: (params = {}) => api.get('/finance/expenses', { params }),
  createExpense: (data) => api.post('/finance/expenses', data),
  updateExpense: (id, data) => api.put(`/finance/expenses/${id}`, data),
  deleteExpense: (id) => api.delete(`/finance/expenses/${id}`),
  getSummary: (params = {}) => api.get('/finance/summary', { params }),
}

// API de exportación
export const exportApi = {
  exportClientsCSV: (params = {}) => api.get('/export/clients/csv', { params, responseType: 'blob' }),
  exportClientsPDF: (params = {}) => api.get('/export/clients/pdf', { params, responseType: 'blob' }),
  exportDashboardPDF: () => api.get('/export/dashboard/pdf', { responseType: 'blob' }),
}

// API de workflows
export const workflowsApi = {
  getAll: (params = {}) => api.get('/workflows', { params }),
  getById: (id) => api.get(`/workflows/${id}`),
  create: (data) => api.post('/workflows', data),
  update: (id, data) => api.put(`/workflows/${id}`, data),
  delete: (id) => api.delete(`/workflows/${id}`),
  getExecutions: (id, limit = 50) => api.get(`/workflows/${id}/executions`, { params: { limit } }),
}

// API de auditoría
export const auditApi = {
  getLogs: (params = {}) => api.get('/audit', { params }),
  getLogById: (id) => api.get(`/audit/${id}`),
}

export default api
