import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: `${API_URL}/api/v1`,
  headers: {
    'Content-Type': 'application/json',
  },
})

// API functions
export const complaintsApi = {
  list: async (params = {}) => {
    const response = await api.get('/complaints', { params })
    return response.data
  },
  
  get: async (id) => {
    const response = await api.get(`/complaints/${id}`)
    return response.data
  },
  
  update: async (id, data) => {
    const response = await api.put(`/complaints/${id}`, data)
    return response.data
  },
}

export const clustersApi = {
  list: async (params = {}) => {
    const response = await api.get('/complaints/clusters', { params })
    return response.data
  },
  
  get: async (id) => {
    const response = await api.get(`/complaints/clusters/${id}`)
    return response.data
  },
  
  generate: async (minSeverity = 0.3) => {
    const response = await api.post(`/complaints/clusters/generate?min_severity=${minSeverity}`)
    return response.data
  },
}

export const dashboardApi = {
  overview: async (params = {}) => {
    const response = await api.get('/dashboard/overview', { params })
    return response.data
  },
  
  riskHeatmap: async (params = {}) => {
    const response = await api.get('/dashboard/risk-heatmap', { params })
    return response.data
  },
  
  escalationPredictions: async (params = {}) => {
    const response = await api.get('/dashboard/escalation-predictions', { params })
    return response.data
  },
  
  vulnerablePopulations: async (params = {}) => {
    const response = await api.get('/dashboard/vulnerable-populations', { params })
    return response.data
  },
  
  humanImpactSimulation: async (clusterId, hoursAhead = 72) => {
    const response = await api.get(
      `/dashboard/human-impact-simulation/${clusterId}`,
      { params: { hours_ahead: hoursAhead } }
    )
    return response.data
  },
}

export const mlApi = {
  explain: async (clusterId) => {
    const response = await api.post('/ml/explain', { cluster_id: clusterId })
    return response.data
  },
}

export const aiMetadataApi = {
  getModels: async () => {
    const response = await api.get('/ai/models')
    return response.data
  },
  
  getScoringLogic: async () => {
    const response = await api.get('/ai/scoring-logic')
    return response.data
  },
  
  getExplainability: async () => {
    const response = await api.get('/ai/explainability')
    return response.data
  },
  
  getFairness: async () => {
    const response = await api.get('/ai/fairness')
    return response.data
  },
  
  getConfidenceRanges: async () => {
    const response = await api.get('/ai/confidence-ranges')
    return response.data
  },
  
  getInputFeatures: async () => {
    const response = await api.get('/ai/input-features')
    return response.data
  },
}

export const workflowApi = {
  getRoles: async () => {
    const response = await api.get('/workflows/roles')
    return response.data
  },
  
  getEscalation: async () => {
    const response = await api.get('/workflows/escalation')
    return response.data
  },
  
  getHandoffs: async () => {
    const response = await api.get('/workflows/handoffs')
    return response.data
  },
  
  getMetrics: async () => {
    const response = await api.get('/workflows/metrics')
    return response.data
  },
}

export const simulationsApi = {
  simulateImpact: async (request) => {
    const response = await api.post('/simulations/impact', request)
    return response.data
  },
}

export default api

