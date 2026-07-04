import React from 'react'
import { useDashboard } from '../contexts/DashboardContext'
import { ArrowTrendingUpIcon } from '@heroicons/react/24/outline'

function EscalationPredictions() {
  const { escalationPredictions } = useDashboard()

  if (!escalationPredictions || escalationPredictions.length === 0) {
    return (
      <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
        <h2 className="text-xl font-bold text-gray-900 mb-4">
          Escalation Predictions
        </h2>
        <p className="text-gray-600">No escalation predictions available.</p>
      </div>
    )
  }

  return (
    <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
      <div className="flex items-center gap-2 mb-4">
        <ArrowTrendingUpIcon className="h-6 w-6 text-orange-600" />
        <h2 className="text-xl font-bold text-gray-900">
          Escalation Predictions
        </h2>
      </div>
      <p className="text-sm text-gray-600 mb-4">
        Issues likely to escalate in the next 48 hours
      </p>
      <div className="space-y-3">
        {escalationPredictions.slice(0, 5).map((prediction) => (
          <div
            key={prediction.cluster_id}
            className="p-4 bg-orange-50 rounded-lg border border-orange-200"
          >
            <div className="flex items-start justify-between mb-2">
              <h3 className="font-semibold text-gray-900">
                {prediction.cluster_name}
              </h3>
              <span className="text-xs font-semibold text-orange-600 bg-orange-100 px-2 py-1 rounded">
                {(prediction.escalation_probability * 100).toFixed(0)}% risk
              </span>
            </div>
            <div className="text-sm text-gray-600 space-y-1">
              <p>
                Current: {(prediction.current_severity * 100).toFixed(0)}% → Predicted:{' '}
                {(prediction.predicted_severity * 100).toFixed(0)}%
              </p>
              <p>Impact increase: {prediction.estimated_impact_increase}</p>
              <p className="text-orange-700 font-medium mt-2">
                {prediction.recommended_action}
              </p>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default EscalationPredictions

