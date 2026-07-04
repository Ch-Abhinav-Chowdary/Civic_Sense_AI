import React, { createContext, useContext, useState, useEffect } from 'react'
import { dashboardApi, clustersApi } from '../services/api'

const DashboardContext = createContext(undefined)

export function DashboardProvider({ children }) {
  const [overview, setOverview] = useState(null)
  const [clusters, setClusters] = useState([])
  const [escalationPredictions, setEscalationPredictions] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const refresh = async () => {
    setLoading(true)
    setError(null)
    try {
      const [overviewData, clustersData, predictionsData] = await Promise.all([
        dashboardApi.overview({ days: 7 }),
        clustersApi.list({ limit: 20, min_severity: 0.5 }),
        dashboardApi.escalationPredictions({ hours_ahead: 48, min_risk: 0.5 }),
      ])
      setOverview(overviewData)
      setClusters(clustersData)
      setEscalationPredictions(predictionsData)
    } catch (err) {
      setError(err.message || 'Failed to load dashboard data')
      console.error('Dashboard error:', err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    refresh()
    // Refresh every 5 minutes
    const interval = setInterval(refresh, 5 * 60 * 1000)
    return () => clearInterval(interval)
  }, [])

  return (
    <DashboardContext.Provider
      value={{
        overview,
        clusters,
        escalationPredictions,
        loading,
        error,
        refresh,
      }}
    >
      {children}
    </DashboardContext.Provider>
  )
}

export function useDashboard() {
  const context = useContext(DashboardContext)
  if (context === undefined) {
    throw new Error('useDashboard must be used within a DashboardProvider')
  }
  return context
}

