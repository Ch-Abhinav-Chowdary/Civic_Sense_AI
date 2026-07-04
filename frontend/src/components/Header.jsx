import React from 'react'
import { Link } from 'react-router-dom'
import { useDashboard } from '../contexts/DashboardContext'

function Header() {
  const { refresh } = useDashboard()

  return (
    <header className="bg-white shadow-sm border-b border-gray-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center">
            <Link to="/" className="text-2xl font-bold text-blue-600 hover:text-blue-700">
              CivicSense AI
            </Link>
            <span className="ml-3 px-2 py-1 text-xs font-semibold text-gray-600 bg-gray-100 rounded">
              Intelligent Public Service Prioritization
            </span>
          </div>
          <div className="flex items-center gap-4">
            <Link
              to="/ai-intelligence"
              className="px-4 py-2 text-blue-600 hover:text-blue-700 font-medium text-sm"
            >
              AI & Intelligence
            </Link>
            <Link
              to="/workflow"
              className="px-4 py-2 text-blue-600 hover:text-blue-700 font-medium text-sm"
            >
              Workflow
            </Link>
            <Link
              to="/complaints"
              className="px-4 py-2 text-blue-600 hover:text-blue-700 font-medium text-sm"
            >
              All Complaints
            </Link>
            <button
              onClick={refresh}
              className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
            >
              Refresh
            </button>
          </div>
        </div>
      </div>
    </header>
  )
}

export default Header

