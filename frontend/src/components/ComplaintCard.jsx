import React from 'react'
import { Link } from 'react-router-dom'
import {
  MapPinIcon,
  ClockIcon,
  UserGroupIcon,
  ExclamationTriangleIcon,
  CheckCircleIcon,
  XCircleIcon,
  InformationCircleIcon,
} from '@heroicons/react/24/outline'
import { format } from 'date-fns'

function ComplaintCard({ complaint }) {
  if (!complaint) {
    return (
      <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
        <p className="text-gray-600">No complaint data available</p>
      </div>
    )
  }

  const getRiskColor = (score) => {
    const numScore = Number(score) || 0
    if (numScore >= 0.8) return 'text-red-600 bg-red-50 border-red-200'
    if (numScore >= 0.6) return 'text-orange-600 bg-orange-50 border-orange-200'
    if (numScore >= 0.4) return 'text-yellow-600 bg-yellow-50 border-yellow-200'
    return 'text-green-600 bg-green-50 border-green-200'
  }

  const getRiskLevel = (score) => {
    const numScore = Number(score) || 0
    if (numScore >= 0.8) return 'Critical'
    if (numScore >= 0.6) return 'High'
    if (numScore >= 0.4) return 'Medium'
    return 'Low'
  }

  const getStatusColor = (status) => {
    switch (status?.toLowerCase()) {
      case 'resolved':
        return 'bg-green-100 text-green-700 border-green-200'
      case 'in_progress':
        return 'bg-blue-100 text-blue-700 border-blue-200'
      case 'closed':
        return 'bg-gray-100 text-gray-700 border-gray-200'
      default:
        return 'bg-yellow-100 text-yellow-700 border-yellow-200'
    }
  }

  const getCategoryColor = (category) => {
    const colors = {
      water_supply: 'bg-blue-100 text-blue-700',
      healthcare: 'bg-red-100 text-red-700',
      sanitation: 'bg-green-100 text-green-700',
      roads_transport: 'bg-orange-100 text-orange-700',
      power: 'bg-yellow-100 text-yellow-700',
      public_safety: 'bg-purple-100 text-purple-700',
      education: 'bg-indigo-100 text-indigo-700',
      housing: 'bg-pink-100 text-pink-700',
    }
    return colors[category] || 'bg-gray-100 text-gray-700'
  }

  return (
    <div className="bg-white rounded-lg shadow-lg border border-gray-200 overflow-hidden">
      {/* Header Section */}
      <div className={`px-6 py-4 border-b-2 ${getRiskColor(complaint.severity_score ?? 0)}`}>
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <ExclamationTriangleIcon className="h-6 w-6" />
            <div>
              <h2 className="text-xl font-bold text-gray-900">Complaint #{complaint.id || 'N/A'}</h2>
              <p className="text-sm text-gray-600">
                {complaint.service_category ? (
                  <span className={`px-2 py-1 text-xs font-semibold rounded ${getCategoryColor(complaint.service_category)}`}>
                    {complaint.service_category.replace('_', ' ').toUpperCase()}
                  </span>
                ) : (
                  'Uncategorized'
                )}
              </p>
            </div>
          </div>
          <div className="flex items-center gap-3">
            <span className={`px-3 py-1 text-sm font-semibold rounded border ${getRiskColor(complaint.severity_score ?? 0)}`}>
              {getRiskLevel(complaint.severity_score ?? 0)} Risk
            </span>
            <span className={`px-3 py-1 text-sm font-semibold rounded border ${getStatusColor(complaint.status)}`}>
              {complaint.status?.toUpperCase() || 'PENDING'}
            </span>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="p-6 space-y-6">
        {/* Complaint Text */}
        <div>
          <h3 className="text-sm font-semibold text-gray-700 mb-2 flex items-center gap-2">
            <InformationCircleIcon className="h-5 w-5 text-blue-600" />
            Complaint Description
          </h3>
          <p className="text-gray-900 bg-gray-50 p-4 rounded-lg border border-gray-200">
            {complaint.complaint_text || 'No description provided'}
          </p>
        </div>

        {/* Key Metrics Grid */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <div className="bg-blue-50 p-4 rounded-lg border border-blue-200">
            <div className="flex items-center gap-2 mb-1">
              <ExclamationTriangleIcon className="h-5 w-5 text-blue-600" />
              <span className="text-sm font-medium text-gray-700">Severity Score</span>
            </div>
            <p className="text-2xl font-bold text-blue-600">
              {complaint.severity_score != null ? (Number(complaint.severity_score) * 100).toFixed(0) : 0}%
            </p>
          </div>

          <div className="bg-red-50 p-4 rounded-lg border border-red-200">
            <div className="flex items-center gap-2 mb-1">
              <UserGroupIcon className="h-5 w-5 text-red-600" />
              <span className="text-sm font-medium text-gray-700">Human Harm</span>
            </div>
            <p className="text-2xl font-bold text-red-600">
              {complaint.human_harm_score != null ? (Number(complaint.human_harm_score) * 100).toFixed(0) : 0}%
            </p>
          </div>

          <div className="bg-orange-50 p-4 rounded-lg border border-orange-200">
            <div className="flex items-center gap-2 mb-1">
              <ClockIcon className="h-5 w-5 text-orange-600" />
              <span className="text-sm font-medium text-gray-700">Unresolved</span>
            </div>
            <p className="text-2xl font-bold text-orange-600">
              {complaint.duration_unresolved_hours != null && complaint.duration_unresolved_hours > 0
                ? `${Math.floor(Number(complaint.duration_unresolved_hours) / 24)}d ${Math.floor(Number(complaint.duration_unresolved_hours) % 24)}h`
                : '0h'}
            </p>
          </div>

          <div className="bg-purple-50 p-4 rounded-lg border border-purple-200">
            <div className="flex items-center gap-2 mb-1">
              <CheckCircleIcon className="h-5 w-5 text-purple-600" />
              <span className="text-sm font-medium text-gray-700">Confidence</span>
            </div>
            <p className="text-2xl font-bold text-purple-600">
              {complaint.classification_confidence != null
                ? (Number(complaint.classification_confidence) * 100).toFixed(0)
                : 'N/A'}%
            </p>
          </div>
        </div>

        {/* Location Information */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="bg-gray-50 p-4 rounded-lg border border-gray-200">
            <h3 className="text-sm font-semibold text-gray-700 mb-3 flex items-center gap-2">
              <MapPinIcon className="h-5 w-5 text-gray-600" />
              Location Details
            </h3>
            <div className="space-y-2 text-sm">
              {complaint.location_ward && (
                <div className="flex justify-between">
                  <span className="text-gray-600">Ward:</span>
                  <span className="font-medium text-gray-900">{complaint.location_ward}</span>
                </div>
              )}
              {complaint.location_city && (
                <div className="flex justify-between">
                  <span className="text-gray-600">City:</span>
                  <span className="font-medium text-gray-900">{complaint.location_city}</span>
                </div>
              )}
              {complaint.location_district && (
                <div className="flex justify-between">
                  <span className="text-gray-600">District:</span>
                  <span className="font-medium text-gray-900">{complaint.location_district}</span>
                </div>
              )}
              {complaint.location_lat != null && complaint.location_lon != null && (
                <div className="flex justify-between">
                  <span className="text-gray-600">Coordinates:</span>
                  <span className="font-medium text-gray-900">
                    {Number(complaint.location_lat).toFixed(4)}, {Number(complaint.location_lon).toFixed(4)}
                  </span>
                </div>
              )}
            </div>
          </div>

          {/* Source & Timing */}
          <div className="bg-gray-50 p-4 rounded-lg border border-gray-200">
            <h3 className="text-sm font-semibold text-gray-700 mb-3 flex items-center gap-2">
              <ClockIcon className="h-5 w-5 text-gray-600" />
              Source & Timing
            </h3>
            <div className="space-y-2 text-sm">
              <div className="flex justify-between">
                <span className="text-gray-600">Source Channel:</span>
                <span className="font-medium text-gray-900 capitalize">
                  {complaint.source_channel?.replace('_', ' ') || 'Unknown'}
                </span>
              </div>
              {complaint.source_id && (
                <div className="flex justify-between">
                  <span className="text-gray-600">Source ID:</span>
                  <span className="font-medium text-gray-900 text-xs">{complaint.source_id}</span>
                </div>
              )}
              <div className="flex justify-between">
                <span className="text-gray-600">Language:</span>
                <span className="font-medium text-gray-900 uppercase">{complaint.language || 'EN'}</span>
              </div>
              {complaint.reported_at && (
                <div className="flex justify-between">
                  <span className="text-gray-600">Reported At:</span>
                  <span className="font-medium text-gray-900">
                    {format(new Date(complaint.reported_at), 'MMM dd, yyyy HH:mm')}
                  </span>
                </div>
              )}
              {complaint.created_at && (
                <div className="flex justify-between">
                  <span className="text-gray-600">Created:</span>
                  <span className="font-medium text-gray-900">
                    {format(new Date(complaint.created_at), 'MMM dd, yyyy HH:mm')}
                  </span>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Vulnerability Indicators */}
        {(complaint.vulnerable_population || complaint.elderly_density || complaint.low_income_area) && (
          <div className="bg-yellow-50 p-4 rounded-lg border border-yellow-200">
            <h3 className="text-sm font-semibold text-yellow-900 mb-3 flex items-center gap-2">
              <UserGroupIcon className="h-5 w-5 text-yellow-700" />
              Vulnerability Indicators
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
              {complaint.vulnerable_population && (
                <div className="flex items-center gap-2">
                  <div className="w-2 h-2 bg-yellow-600 rounded-full"></div>
                  <span className="text-sm text-yellow-800">Vulnerable Population Affected</span>
                </div>
              )}
              {complaint.elderly_density != null && Number(complaint.elderly_density) > 0 && (
                <div className="flex items-center gap-2">
                  <div className="w-2 h-2 bg-yellow-600 rounded-full"></div>
                  <span className="text-sm text-yellow-800">
                    Elderly Density: {(Number(complaint.elderly_density) * 100).toFixed(0)}%
                  </span>
                </div>
              )}
              {complaint.low_income_area && (
                <div className="flex items-center gap-2">
                  <div className="w-2 h-2 bg-yellow-600 rounded-full"></div>
                  <span className="text-sm text-yellow-800">Low-Income Area</span>
                </div>
              )}
            </div>
          </div>
        )}

        {/* Infrastructure Proximity */}
        {(complaint.proximity_to_hospital != null || complaint.proximity_to_school != null) && (
          <div className="bg-indigo-50 p-4 rounded-lg border border-indigo-200">
            <h3 className="text-sm font-semibold text-indigo-900 mb-3">Critical Infrastructure Proximity</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {complaint.proximity_to_hospital != null && (
                <div className="flex justify-between items-center">
                  <span className="text-sm text-indigo-700">Nearest Hospital:</span>
                  <span className="font-semibold text-indigo-900">
                    {Number(complaint.proximity_to_hospital).toFixed(2)} km
                  </span>
                </div>
              )}
              {complaint.proximity_to_school != null && (
                <div className="flex justify-between items-center">
                  <span className="text-sm text-indigo-700">Nearest School:</span>
                  <span className="font-semibold text-indigo-900">
                    {Number(complaint.proximity_to_school).toFixed(2)} km
                  </span>
                </div>
              )}
            </div>
          </div>
        )}

        {/* Resolution Information */}
        {complaint.status === 'resolved' && (
          <div className="bg-green-50 p-4 rounded-lg border border-green-200">
            <h3 className="text-sm font-semibold text-green-900 mb-3 flex items-center gap-2">
              <CheckCircleIcon className="h-5 w-5 text-green-700" />
              Resolution Details
            </h3>
            <div className="space-y-2 text-sm">
              {complaint.resolved_at && (
                <div className="flex justify-between">
                  <span className="text-green-700">Resolved At:</span>
                  <span className="font-medium text-green-900">
                    {format(new Date(complaint.resolved_at), 'MMM dd, yyyy HH:mm')}
                  </span>
                </div>
              )}
              {complaint.resolution_notes && (
                <div>
                  <span className="text-green-700 block mb-1">Resolution Notes:</span>
                  <p className="text-green-900 bg-white p-3 rounded border border-green-200">
                    {complaint.resolution_notes}
                  </p>
                </div>
              )}
            </div>
          </div>
        )}

        {/* Incident Cluster Link */}
        {complaint.incident_cluster_id && (
          <div className="bg-blue-50 p-4 rounded-lg border border-blue-200">
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-sm font-semibold text-blue-900 mb-1">Part of Incident Cluster</h3>
                <p className="text-sm text-blue-700">
                  This complaint is grouped with other related complaints in Cluster #{complaint.incident_cluster_id}
                </p>
              </div>
              <Link
                to={`/impact/cluster/${complaint.incident_cluster_id}`}
                className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors text-sm font-medium"
              >
                View Cluster
              </Link>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default ComplaintCard

