import React, { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { EyeIcon, MagnifyingGlassIcon } from '@heroicons/react/24/outline'
import { complaintsApi } from '../services/api'
import ComplaintCard from './ComplaintCard'

function ComplaintList() {
  const [complaints, setComplaints] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [filters, setFilters] = useState({
    category: '',
    ward: '',
    status: '',
    min_severity: '',
  })
  const [selectedComplaint, setSelectedComplaint] = useState(null)

  useEffect(() => {
    loadComplaints()
  }, [filters])

  const loadComplaints = async () => {
    try {
      setLoading(true)
      setError(null)
      const params = {
        limit: 50,
        ...Object.fromEntries(
          Object.entries(filters).filter(([_, v]) => v !== '')
        ),
      }
      if (params.min_severity) {
        params.min_severity = parseFloat(params.min_severity)
      }
      const data = await complaintsApi.list(params)
      setComplaints(data.complaints || [])
    } catch (err) {
      console.error('Error loading complaints:', err)
      setError(err.message || 'Failed to load complaints')
    } finally {
      setLoading(false)
    }
  }

  const getRiskColor = (score) => {
    if (score >= 0.8) return 'text-red-600 bg-red-50 border-red-200'
    if (score >= 0.6) return 'text-orange-600 bg-orange-50 border-orange-200'
    if (score >= 0.4) return 'text-yellow-600 bg-yellow-50 border-yellow-200'
    return 'text-green-600 bg-green-50 border-green-200'
  }

  const getRiskLevel = (score) => {
    if (score >= 0.8) return 'Critical'
    if (score >= 0.6) return 'High'
    if (score >= 0.4) return 'Medium'
    return 'Low'
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading complaints...</p>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <div className="text-red-600 text-xl mb-4">Error loading complaints</div>
          <p className="text-gray-600">{error}</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">All Complaints</h1>
          <p className="text-gray-600">Browse and filter all complaints in the system</p>
        </div>
      </div>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Filters */}
        <div className="bg-white rounded-lg shadow p-6 border border-gray-200 mb-6">
          <div className="flex items-center gap-2 mb-4">
            <MagnifyingGlassIcon className="h-5 w-5 text-gray-600" />
            <h2 className="text-lg font-semibold text-gray-900">Filters</h2>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Category</label>
              <select
                value={filters.category}
                onChange={(e) => setFilters({ ...filters, category: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              >
                <option value="">All Categories</option>
                <option value="water_supply">Water Supply</option>
                <option value="healthcare">Healthcare</option>
                <option value="sanitation">Sanitation</option>
                <option value="roads_transport">Roads & Transport</option>
                <option value="power">Power</option>
                <option value="public_safety">Public Safety</option>
              </select>
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Ward</label>
              <input
                type="text"
                value={filters.ward}
                onChange={(e) => setFilters({ ...filters, ward: e.target.value })}
                placeholder="Enter ward"
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Status</label>
              <select
                value={filters.status}
                onChange={(e) => setFilters({ ...filters, status: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              >
                <option value="">All Statuses</option>
                <option value="pending">Pending</option>
                <option value="in_progress">In Progress</option>
                <option value="resolved">Resolved</option>
                <option value="closed">Closed</option>
              </select>
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Min Severity</label>
              <input
                type="number"
                min="0"
                max="1"
                step="0.1"
                value={filters.min_severity}
                onChange={(e) => setFilters({ ...filters, min_severity: e.target.value })}
                placeholder="0.0 - 1.0"
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </div>
        </div>

        {/* Complaints List */}
        {selectedComplaint ? (
          <div>
            <button
              onClick={() => setSelectedComplaint(null)}
              className="mb-4 px-4 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700"
            >
              ← Back to List
            </button>
            <ComplaintCard complaint={selectedComplaint} />
          </div>
        ) : (
          <div className="space-y-4">
            {complaints.length === 0 ? (
              <div className="bg-white rounded-lg shadow p-12 text-center border border-gray-200">
                <p className="text-gray-600 text-lg">No complaints found matching your filters.</p>
              </div>
            ) : (
              complaints.map((complaint) => (
                <div
                  key={complaint.id}
                  className="bg-white rounded-lg shadow p-6 border border-gray-200 hover:shadow-lg transition-shadow"
                >
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <div className="flex items-center gap-3 mb-3">
                        <h3 className="text-lg font-semibold text-gray-900">
                          Complaint #{complaint.id}
                        </h3>
                        <span className={`px-2 py-1 text-xs font-semibold rounded ${getRiskColor(complaint.severity_score || 0)}`}>
                          {getRiskLevel(complaint.severity_score || 0)}
                        </span>
                        <span className="px-2 py-1 text-xs font-semibold bg-gray-100 text-gray-700 rounded">
                          {complaint.status?.toUpperCase() || 'PENDING'}
                        </span>
                      </div>
                      <p className="text-gray-700 mb-3 line-clamp-2">
                        {complaint.complaint_text}
                      </p>
                      <div className="flex flex-wrap gap-4 text-sm text-gray-600">
                        {complaint.service_category && (
                          <span>Category: <strong>{complaint.service_category.replace('_', ' ')}</strong></span>
                        )}
                        {complaint.location_ward && (
                          <span>Ward: <strong>{complaint.location_ward}</strong></span>
                        )}
                        {complaint.location_city && (
                          <span>City: <strong>{complaint.location_city}</strong></span>
                        )}
                        <span>Severity: <strong>{(complaint.severity_score * 100).toFixed(0)}%</strong></span>
                      </div>
                    </div>
                    <div className="ml-4 flex flex-col gap-2">
                      <Link
                        to={`/complaints/${complaint.id}`}
                        className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors flex items-center gap-2 text-sm font-medium"
                      >
                        <EyeIcon className="h-4 w-4" />
                        View Details
                      </Link>
                      <button
                        onClick={() => setSelectedComplaint(complaint)}
                        className="px-4 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-colors text-sm font-medium"
                      >
                        Quick View
                      </button>
                    </div>
                  </div>
                </div>
              ))
            )}
          </div>
        )}
      </main>
    </div>
  )
}

export default ComplaintList

