import React, { useState } from 'react'
import { useDashboard } from '../contexts/DashboardContext'
import { clustersApi } from '../services/api'
import OverviewCards from './OverviewCards'
import IncidentClusters from './IncidentClusters'
import RiskHeatmap from './RiskHeatmap'
import EscalationPredictions from './EscalationPredictions'
import Header from './Header'

function Dashboard() {
  const { loading, error, refresh, clusters } = useDashboard()
  const [generating, setGenerating] = useState(false)

  const handleGenerateClusters = async () => {
    try {
      setGenerating(true)
      const result = await clustersApi.generate(0.3)
      alert(`✅ ${result.message}`)
      refresh()
    } catch (err) {
      console.error('Error generating clusters:', err)
      alert('Failed to generate clusters. Please try again.')
    } finally {
      setGenerating(false)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading dashboard...</p>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <div className="text-red-600 text-xl mb-4">Error loading dashboard</div>
          <p className="text-gray-600">{error}</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Header />
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-8 flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">CivicSense AI Dashboard</h1>
            <p className="mt-2 text-gray-600">
              Intelligent prioritization of critical public service issues
            </p>
          </div>
          {(!clusters || clusters.length === 0) && (
            <button
              onClick={handleGenerateClusters}
              disabled={generating}
              className="px-4 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
            >
              {generating ? (
                <>
                  <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
                  Generating...
                </>
              ) : (
                'Generate Clusters'
              )}
            </button>
          )}
        </div>

        <div className="space-y-6">
          <OverviewCards />
          <IncidentClusters />
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <RiskHeatmap />
            <EscalationPredictions />
          </div>
        </div>
      </main>
    </div>
  )
}

export default Dashboard

