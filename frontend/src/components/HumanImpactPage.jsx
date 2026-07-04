import React, { useState, useEffect } from 'react'
import { useParams, useNavigate, Link } from 'react-router-dom'
import {
  ChartBarIcon,
  ExclamationTriangleIcon,
  UserGroupIcon,
  ClockIcon,
  InformationCircleIcon,
  ArrowLeftIcon,
} from '@heroicons/react/24/outline'
import { simulationsApi } from '../services/api'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, BarChart, Bar } from 'recharts'

function HumanImpactPage() {
  const params = useParams()
  // Handle both /impact/cluster/:clusterId and /clusters/:clusterId routes
  const clusterId = params.clusterId
  const incidentId = params.incidentId
  const navigate = useNavigate()
  const [simulation, setSimulation] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [timeWindow, setTimeWindow] = useState('48h')
  const [includeHistorical, setIncludeHistorical] = useState(true)

  useEffect(() => {
    if (clusterId || incidentId) {
      loadSimulation()
    }
  }, [clusterId, incidentId, timeWindow, includeHistorical])

  const loadSimulation = async () => {
    try {
      setLoading(true)
      setError(null)
      const request = {
        cluster_id: clusterId ? parseInt(clusterId) : null,
        incident_id: incidentId || null,
        time_window: timeWindow,
        include_historical: includeHistorical
      }
      const data = await simulationsApi.simulateImpact(request)
      setSimulation(data)
    } catch (err) {
      console.error('Error loading simulation:', err)
      setError(err.message || 'Failed to load impact simulation')
    } finally {
      setLoading(false)
    }
  }

  const getRiskColor = (risk) => {
    switch (risk) {
      case 'critical':
        return 'text-red-600 bg-red-50 border-red-200'
      case 'high':
        return 'text-orange-600 bg-orange-50 border-orange-200'
      case 'medium':
        return 'text-yellow-600 bg-yellow-50 border-yellow-200'
      default:
        return 'text-green-600 bg-green-50 border-green-200'
    }
  }

  const getRiskBadgeColor = (risk) => {
    switch (risk) {
      case 'critical':
        return 'bg-red-600'
      case 'high':
        return 'bg-orange-600'
      case 'medium':
        return 'bg-yellow-600'
      default:
        return 'bg-green-600'
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Running impact simulation...</p>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center max-w-md">
          <div className="text-red-600 text-xl mb-4">Error loading simulation</div>
          <p className="text-gray-600 mb-6">{error}</p>
          <div className="flex gap-4 justify-center">
            <button
              onClick={() => navigate(-1)}
              className="px-4 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700"
            >
              Go Back
            </button>
            <Link
              to="/"
              className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
            >
              Go to Dashboard
            </Link>
          </div>
        </div>
      </div>
    )
  }

  if (!simulation) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center max-w-md">
          <div className="text-gray-600 text-xl mb-4">No simulation data available</div>
          <Link
            to="/"
            className="inline-block mt-4 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
          >
            Go to Dashboard
          </Link>
        </div>
      </div>
    )
  }

  // Prepare chart data
  const chartData = simulation.timeline?.map(point => ({
    time: `${point.hours_ahead}h`,
    population: point.affected_population,
    risk: point.risk_level,
    confidence: (point.confidence * 100).toFixed(0)
  })) || []

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center gap-4">
            <button
              onClick={() => navigate(-1)}
              className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
              title="Go back"
            >
              <ArrowLeftIcon className="h-6 w-6 text-gray-600" />
            </button>
            <div className="flex-1">
              <h1 className="text-2xl font-bold text-gray-900">Human Impact Simulation</h1>
              <p className="text-sm text-gray-600 mt-1">
                Rule-based impact assessment (NOT prediction)
              </p>
            </div>
            <div className="flex items-center gap-4">
              {/* Time Window Selector */}
              <div className="flex items-center gap-2">
                <label className="text-sm font-medium text-gray-700">Time Window:</label>
                <select
                  value={timeWindow}
                  onChange={(e) => setTimeWindow(e.target.value)}
                  className="px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 text-sm"
                >
                  <option value="24h">24 hours</option>
                  <option value="48h">48 hours</option>
                  <option value="72h">72 hours</option>
                  <option value="1w">1 week</option>
                </select>
              </div>
              <label className="flex items-center gap-2 text-sm">
                <input
                  type="checkbox"
                  checked={includeHistorical}
                  onChange={(e) => setIncludeHistorical(e.target.checked)}
                  className="rounded"
                />
                <span className="text-gray-700">Include Historical</span>
              </label>
              <Link
                to="/"
                className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors text-sm font-medium"
              >
                Back to Dashboard
              </Link>
            </div>
          </div>
        </div>
      </div>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Key Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className={`bg-white rounded-lg shadow p-6 border-2 ${getRiskColor(simulation.risk_increase)}`}>
            <div className="flex items-center justify-between mb-4">
              <div className="flex items-center gap-2">
                <ExclamationTriangleIcon className="h-6 w-6" />
                <h3 className="text-lg font-semibold text-gray-900">Risk Level</h3>
              </div>
              <span className={`px-3 py-1 text-sm font-bold text-white rounded ${getRiskBadgeColor(simulation.risk_increase)}`}>
                {simulation.risk_increase.toUpperCase()}
              </span>
            </div>
            <p className="text-3xl font-bold text-gray-900">
              {simulation.risk_increase === 'critical' ? '🔴 Critical' :
               simulation.risk_increase === 'high' ? '🟠 High' :
               simulation.risk_increase === 'medium' ? '🟡 Medium' : '🟢 Low'}
            </p>
          </div>

          <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
            <div className="flex items-center gap-2 mb-4">
              <UserGroupIcon className="h-6 w-6 text-blue-600" />
              <h3 className="text-lg font-semibold text-gray-900">Affected Population</h3>
            </div>
            <p className="text-3xl font-bold text-blue-600">
              {simulation.affected_population.toLocaleString()}
            </p>
            <p className="text-sm text-gray-600 mt-2">People potentially impacted</p>
          </div>

          <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
            <div className="flex items-center gap-2 mb-4">
              <ChartBarIcon className="h-6 w-6 text-purple-600" />
              <h3 className="text-lg font-semibold text-gray-900">Confidence</h3>
            </div>
            <p className="text-3xl font-bold text-purple-600">
              {(simulation.confidence * 100).toFixed(0)}%
            </p>
            <p className="text-sm text-gray-600 mt-2">Simulation confidence level</p>
          </div>
        </div>

        {/* Explanation */}
        <div className="bg-white rounded-lg shadow p-6 border border-gray-200 mb-8">
          <h2 className="text-xl font-bold text-gray-900 mb-4 flex items-center gap-2">
            <InformationCircleIcon className="h-6 w-6 text-blue-600" />
            Impact Explanation
          </h2>
          <div className="space-y-2">
            {simulation.explanation?.map((item, idx) => (
              <div key={idx} className="flex items-start gap-2 p-3 bg-blue-50 rounded-lg">
                <div className="w-2 h-2 bg-blue-600 rounded-full mt-2"></div>
                <p className="text-gray-900">{item}</p>
              </div>
            ))}
          </div>
        </div>

        {/* Timeline Chart */}
        {simulation.timeline && simulation.timeline.length > 0 && (
          <div className="bg-white rounded-lg shadow p-6 border border-gray-200 mb-8">
            <h2 className="text-xl font-bold text-gray-900 mb-6 flex items-center gap-2">
              <ClockIcon className="h-6 w-6 text-gray-600" />
              Impact Timeline
            </h2>
            <ResponsiveContainer width="100%" height={400}>
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="time" />
                <YAxis label={{ value: 'Affected Population', angle: -90, position: 'insideLeft' }} />
                <Tooltip />
                <Legend />
                <Line 
                  type="monotone" 
                  dataKey="population" 
                  stroke="#3b82f6" 
                  strokeWidth={3}
                  name="Affected Population"
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        )}

        {/* Historical Correlations */}
        {simulation.historical_correlations && simulation.historical_correlations.length > 0 && (
          <div className="bg-white rounded-lg shadow p-6 border border-gray-200 mb-8">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Historical Correlations</h2>
            <div className="space-y-3">
              {simulation.historical_correlations.map((correlation, idx) => (
                <div key={idx} className="p-4 bg-gray-50 rounded-lg border border-gray-200">
                  <p className="font-medium text-gray-900">{correlation.description}</p>
                  {correlation.count && (
                    <p className="text-sm text-gray-600 mt-1">
                      {correlation.count} similar incidents
                      {correlation.avg_severity && ` (Avg severity: ${(correlation.avg_severity * 100).toFixed(0)}%)`}
                    </p>
                  )}
                  {correlation.confidence && (
                    <p className="text-sm text-gray-600 mt-1">
                      Confidence: {(correlation.confidence * 100).toFixed(0)}%
                    </p>
                  )}
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Mitigation Suggestions */}
        {simulation.mitigation_suggestions && simulation.mitigation_suggestions.length > 0 && (
          <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Mitigation Suggestions</h2>
            <div className="space-y-2">
              {simulation.mitigation_suggestions.map((suggestion, idx) => (
                <div key={idx} className="flex items-start gap-3 p-3 bg-green-50 rounded-lg border border-green-200">
                  <div className="w-6 h-6 bg-green-600 text-white rounded-full flex items-center justify-center text-sm font-bold flex-shrink-0">
                    {idx + 1}
                  </div>
                  <p className="text-gray-900">{suggestion}</p>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Disclaimer */}
        <div className="mt-8 p-4 bg-yellow-50 border border-yellow-200 rounded-lg">
          <div className="flex items-start gap-2">
            <InformationCircleIcon className="h-5 w-5 text-yellow-700 mt-0.5" />
            <div>
              <p className="text-sm font-medium text-yellow-900 mb-1">Simulation Disclaimer</p>
              <p className="text-sm text-yellow-800">
                This is a <strong>rule-based simulation</strong> based on historical patterns and risk factors. 
                It is <strong>NOT a prediction</strong> but an estimation to help prioritize response. 
                Actual impact may vary based on real-world conditions and response actions.
              </p>
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}

export default HumanImpactPage

