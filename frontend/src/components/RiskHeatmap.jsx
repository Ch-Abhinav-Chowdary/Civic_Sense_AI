import React from 'react'
import { useState, useEffect } from 'react'
import { dashboardApi } from '../services/api'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'

function RiskHeatmap() {
  const [heatmapData, setHeatmapData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const loadHeatmap = async () => {
      try {
        const data = await dashboardApi.riskHeatmap()
        setHeatmapData(data)
      } catch (error) {
        console.error('Error loading heatmap:', error)
      } finally {
        setLoading(false)
      }
    }
    loadHeatmap()
  }, [])

  if (loading) {
    return (
      <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
        <h2 className="text-xl font-bold text-gray-900 mb-4">Risk Heatmap</h2>
        <div className="text-center py-8">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600 mx-auto"></div>
        </div>
      </div>
    )
  }

  if (!heatmapData || !heatmapData.wards || heatmapData.wards.length === 0) {
    return (
      <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
        <h2 className="text-xl font-bold text-gray-900 mb-4">Risk Heatmap</h2>
        <p className="text-gray-600">No heatmap data available.</p>
      </div>
    )
  }

  const chartData = heatmapData.wards
    .sort((a, b) => b.risk_score - a.risk_score)
    .slice(0, 10)
    .map((ward) => ({
      name: ward.ward_name || ward.ward_id,
      risk: (ward.risk_score * 100).toFixed(1),
      complaints: ward.complaint_count,
    }))

  return (
    <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
      <h2 className="text-xl font-bold text-gray-900 mb-4">Risk Heatmap by Ward</h2>
      <p className="text-sm text-gray-600 mb-4">
        Top 10 wards by risk score
      </p>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis
            dataKey="name"
            angle={-45}
            textAnchor="end"
            height={80}
            fontSize={12}
          />
          <YAxis />
          <Tooltip />
          <Bar dataKey="risk" fill="#ef4444" name="Risk Score (%)" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}

export default RiskHeatmap

