import React from 'react'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import Dashboard from './components/Dashboard'
import AIIntelligence from './components/AIIntelligence'
import WorkflowPage from './components/WorkflowPage'
import ComplaintDetail from './components/ComplaintDetail'
import ComplaintList from './components/ComplaintList'
import HumanImpactPage from './components/HumanImpactPage'
import { DashboardProvider } from './contexts/DashboardContext'
import './App.css'

function App() {
  return (
    <BrowserRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <DashboardProvider>
        <div className="min-h-screen bg-gray-50">
          <nav className="bg-white shadow-sm border-b border-gray-200">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
              <div className="flex justify-between h-16">
                <div className="flex">
                  <Link to="/" className="flex items-center px-4 text-xl font-bold text-blue-600">
                    CivicSense AI
                  </Link>
                  <Link
                    to="/"
                    className="inline-flex items-center px-4 border-b-2 border-transparent text-sm font-medium text-gray-500 hover:text-gray-700 hover:border-gray-300"
                  >
                    Dashboard
                  </Link>
                  <Link
                    to="/ai-intelligence"
                    className="inline-flex items-center px-4 border-b-2 border-transparent text-sm font-medium text-gray-500 hover:text-gray-700 hover:border-gray-300"
                  >
                    AI & Intelligence
                  </Link>
                  <Link
                    to="/workflow"
                    className="inline-flex items-center px-4 border-b-2 border-transparent text-sm font-medium text-gray-500 hover:text-gray-700 hover:border-gray-300"
                  >
                    Stakeholder & Workflow
                  </Link>
                  <Link
                    to="/complaints"
                    className="inline-flex items-center px-4 border-b-2 border-transparent text-sm font-medium text-gray-500 hover:text-gray-700 hover:border-gray-300"
                  >
                    All Complaints
                  </Link>
                </div>
              </div>
            </div>
          </nav>
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/ai-intelligence" element={<AIIntelligence />} />
            <Route path="/workflow" element={<WorkflowPage />} />
            <Route path="/complaints" element={<ComplaintList />} />
            <Route path="/complaints/:id" element={<ComplaintDetail />} />
            <Route path="/impact/cluster/:clusterId" element={<HumanImpactPage />} />
            <Route path="/impact/incident/:incidentId" element={<HumanImpactPage />} />
            {/* Redirect old route for backward compatibility */}
            <Route path="/clusters/:clusterId" element={<HumanImpactPage />} />
          </Routes>
        </div>
      </DashboardProvider>
    </BrowserRouter>
  )
}

export default App
