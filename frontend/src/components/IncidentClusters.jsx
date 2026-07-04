import React, { useState } from 'react'
import { Link } from 'react-router-dom'
import { useDashboard } from '../contexts/DashboardContext'
import { mlApi, dashboardApi } from '../services/api'
import {
  ChevronRightIcon,
  InformationCircleIcon,
  EyeIcon,
  ChartBarIcon,
} from '@heroicons/react/24/outline'
import { format } from 'date-fns'

function IncidentClusters() {
  const { clusters } = useDashboard()
  const [selectedCluster, setSelectedCluster] = useState(null)
  const [explanation, setExplanation] = useState(null)
  const [simulation, setSimulation] = useState(null)
  const [loadingExplanation, setLoadingExplanation] = useState(false)

  const getRiskColor = (score) => {
    if (score >= 0.8) return 'text-red-600 bg-red-50'
    if (score >= 0.6) return 'text-orange-600 bg-orange-50'
    if (score >= 0.4) return 'text-yellow-600 bg-yellow-50'
    return 'text-green-600 bg-green-50'
  }

  const getRiskLevel = (score) => {
    if (score >= 0.8) return 'Critical'
    if (score >= 0.6) return 'High'
    if (score >= 0.4) return 'Medium'
    return 'Low'
  }

  const handleViewDetails = async (cluster) => {
    setSelectedCluster(cluster)
    setLoadingExplanation(true)
    try {
      const [explanationData, simulationData] = await Promise.all([
        mlApi.explain(cluster.id),
        dashboardApi.humanImpactSimulation(cluster.id, 72),
      ])
      setExplanation(explanationData)
      setSimulation(simulationData)
    } catch (error) {
      console.error('Error loading details:', error)
    } finally {
      setLoadingExplanation(false)
    }
  }

  if (!clusters || clusters.length === 0) {
    return (
      <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
        <h2 className="text-xl font-bold text-gray-900 mb-4">
          High-Priority Incident Clusters
        </h2>
        <p className="text-gray-600">No incident clusters found.</p>
      </div>
    )
  }

  return (
    <div className="bg-white rounded-lg shadow border border-gray-200">
      <div className="p-6 border-b border-gray-200">
        <h2 className="text-xl font-bold text-gray-900">
          High-Priority Incident Clusters
        </h2>
        <p className="mt-1 text-sm text-gray-600">
          Issues ranked by human impact and urgency
        </p>
      </div>
      <div className="divide-y divide-gray-200">
        {clusters.map((cluster) => (
          <div
            key={cluster.id}
            className="p-6 hover:bg-gray-50 transition-colors"
          >
            <div className="flex items-start justify-between">
              <div className="flex-1">
                <div className="flex items-center gap-3 mb-2">
                  <h3 className="text-lg font-semibold text-gray-900">
                    {cluster.cluster_name || `Incident #${cluster.id}`}
                  </h3>
                  <span
                    className={`px-2 py-1 text-xs font-semibold rounded ${getRiskColor(
                      cluster.max_severity_score
                    )}`}
                  >
                    {getRiskLevel(cluster.max_severity_score)}
                  </span>
                </div>
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-4 text-sm">
                  <div>
                    <p className="text-gray-600">Category</p>
                    <p className="font-medium text-gray-900">
                      {cluster.service_category}
                    </p>
                  </div>
                  <div>
                    <p className="text-gray-600">Location</p>
                    <p className="font-medium text-gray-900">
                      {cluster.primary_location_ward ||
                        cluster.primary_location_city ||
                        'Unknown'}
                    </p>
                  </div>
                  <div>
                    <p className="text-gray-600">Complaints</p>
                    <p className="font-medium text-gray-900">
                      {cluster.complaint_count}
                    </p>
                  </div>
                  <div>
                    <p className="text-gray-600">Severity</p>
                    <p className="font-medium text-gray-900">
                      {(cluster.max_severity_score * 100).toFixed(0)}%
                    </p>
                  </div>
                </div>
                {cluster.ai_explanation && (
                  <div className="mt-4 p-3 bg-blue-50 rounded-lg">
                    <div className="flex items-start gap-2">
                      <InformationCircleIcon className="h-5 w-5 text-blue-600 mt-0.5" />
                      <p className="text-sm text-blue-900">
                        {cluster.ai_explanation}
                      </p>
                    </div>
                  </div>
                )}
              </div>
              <div className="ml-4 flex gap-2">
                <Link
                  to={`/impact/cluster/${cluster.id}`}
                  className="px-4 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700 transition-colors flex items-center gap-2"
                >
                  <ChartBarIcon className="h-4 w-4" />
                  Impact Simulation
                </Link>
                <button
                  onClick={() => handleViewDetails(cluster)}
                  className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors flex items-center gap-2"
                >
                  View Details
                  <ChevronRightIcon className="h-4 w-4" />
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>

      {selectedCluster && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
          <div className="bg-white rounded-lg max-w-4xl w-full max-h-[90vh] overflow-y-auto">
            <div className="p-6 border-b border-gray-200">
              <div className="flex items-center justify-between">
                <h3 className="text-2xl font-bold text-gray-900">
                  {selectedCluster.cluster_name}
                </h3>
                <button
                  onClick={() => {
                    setSelectedCluster(null)
                    setExplanation(null)
                    setSimulation(null)
                  }}
                  className="text-gray-400 hover:text-gray-600"
                >
                  ✕
                </button>
              </div>
            </div>
            <div className="p-6 space-y-6">
              {loadingExplanation ? (
                <div className="text-center py-8">
                  <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600 mx-auto"></div>
                  <p className="mt-4 text-gray-600">Loading details...</p>
                </div>
              ) : (
                <>
                  {explanation && (
                    <div>
                      <h4 className="text-lg font-semibold text-gray-900 mb-3">
                        AI Explanation
                      </h4>
                      <div className="bg-blue-50 p-4 rounded-lg">
                        <p className="text-gray-900 mb-2">
                          {explanation.explanation_text}
                        </p>
                        <div className="mt-3">
                          <p className="text-sm font-medium text-gray-700 mb-1">
                            Key Factors:
                          </p>
                          <ul className="list-disc list-inside text-sm text-gray-600">
                            {explanation.key_factors?.map((factor, idx) => (
                              <li key={idx}>{factor}</li>
                            ))}
                          </ul>
                        </div>
                      </div>
                    </div>
                  )}
                  {simulation && (
                    <div>
                      <h4 className="text-lg font-semibold text-gray-900 mb-3">
                        Human Impact Simulation
                      </h4>
                      <div className="bg-gray-50 p-4 rounded-lg">
                        <p className="text-sm text-gray-600 mb-4">
                          Projected impact if no action is taken:
                        </p>
                        {simulation.simulation_timeline?.map((point, idx) => (
                          <div
                            key={idx}
                            className="mb-3 pb-3 border-b border-gray-200 last:border-0"
                          >
                            <div className="flex justify-between items-center">
                              <span className="text-sm font-medium text-gray-700">
                                +{point.hours_ahead}h
                              </span>
                              <span
                                className={`px-2 py-1 text-xs font-semibold rounded ${getRiskColor(
                                  point.predicted_severity
                                )}`}
                              >
                                {point.risk_level}
                              </span>
                            </div>
                            <p className="text-sm text-gray-600 mt-1">
                              Estimated affected: {point.estimated_affected} people (confidence: {(point.confidence * 100).toFixed(0)}%)
                            </p>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                  
                  {selectedCluster.complaints && selectedCluster.complaints.length > 0 && (
                    <div>
                      <h4 className="text-lg font-semibold text-gray-900 mb-3">
                        Complaints in This Cluster ({selectedCluster.complaints.length})
                      </h4>
                      <div className="space-y-2 max-h-60 overflow-y-auto">
                        {selectedCluster.complaints.map((complaint) => (
                          <Link
                            key={complaint.id}
                            to={`/complaints/${complaint.id}`}
                            className="block p-3 bg-gray-50 hover:bg-gray-100 rounded-lg border border-gray-200 transition-colors"
                          >
                            <div className="flex items-center justify-between">
                              <div className="flex-1">
                                <p className="text-sm font-medium text-gray-900">
                                  Complaint #{complaint.id}
                                </p>
                                <p className="text-xs text-gray-600 mt-1 line-clamp-2">
                                  {complaint.complaint_text?.substring(0, 100)}
                                  {complaint.complaint_text?.length > 100 ? '...' : ''}
                                </p>
                              </div>
                              <EyeIcon className="h-5 w-5 text-blue-600 ml-4" />
                            </div>
                            <div className="flex items-center gap-3 mt-2">
                              <span className={`px-2 py-1 text-xs font-semibold rounded ${getRiskColor(complaint.severity_score || 0)}`}>
                                {getRiskLevel(complaint.severity_score || 0)}
                              </span>
                              <span className="text-xs text-gray-500">
                                {complaint.location_ward || complaint.location_city || 'Unknown location'}
                              </span>
                            </div>
                          </Link>
                        ))}
                      </div>
                    </div>
                  )}
                </>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default IncidentClusters

