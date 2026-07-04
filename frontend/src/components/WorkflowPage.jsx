import React, { useState, useEffect } from 'react'
import { 
  UserGroupIcon,
  ArrowPathIcon,
  ClockIcon,
  ExclamationTriangleIcon,
  ChartBarIcon
} from '@heroicons/react/24/outline'
import { workflowApi } from '../services/api'

function WorkflowPage() {
  const [roles, setRoles] = useState(null)
  const [escalation, setEscalation] = useState(null)
  const [handoffs, setHandoffs] = useState(null)
  const [metrics, setMetrics] = useState(null)
  const [loading, setLoading] = useState(true)
  const [activeTab, setActiveTab] = useState('roles')

  useEffect(() => {
    const loadData = async () => {
      try {
        const [rolesData, escalationData, handoffsData, metricsData] = await Promise.all([
          workflowApi.getRoles(),
          workflowApi.getEscalation(),
          workflowApi.getHandoffs(),
          workflowApi.getMetrics()
        ])
        setRoles(rolesData)
        setEscalation(escalationData)
        setHandoffs(handoffsData)
        setMetrics(metricsData)
      } catch (error) {
        console.error('Error loading workflow data:', error)
      } finally {
        setLoading(false)
      }
    }
    loadData()
  }, [])

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading workflow information...</p>
        </div>
      </div>
    )
  }

  const tabs = [
    { id: 'roles', name: 'Roles & Responsibilities', icon: UserGroupIcon },
    { id: 'escalation', name: 'Escalation & SLA', icon: ArrowPathIcon },
    { id: 'handoffs', name: 'Responsibility Handoffs', icon: ArrowPathIcon },
    { id: 'workflow', name: 'Workflow Stages', icon: ClockIcon },
    { id: 'metrics', name: 'Performance Metrics', icon: ChartBarIcon }
  ]

  const getLevelColor = (level) => {
    switch(level) {
      case 'executive': return 'bg-purple-100 text-purple-700'
      case 'departmental': return 'bg-blue-100 text-blue-700'
      case 'operational': return 'bg-green-100 text-green-700'
      default: return 'bg-gray-100 text-gray-700'
    }
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="flex items-center gap-3 mb-4">
            <UserGroupIcon className="h-8 w-8 text-blue-600" />
            <div>
              <h1 className="text-3xl font-bold text-gray-900">Stakeholder & Workflow</h1>
              <p className="text-gray-600 mt-1">
                Institutional workflows, roles, and responsibility management
              </p>
            </div>
          </div>

          {/* Key Message */}
          <div className="bg-green-50 border border-green-200 rounded-lg p-4 mb-6">
            <div className="flex items-start gap-3">
              <ExclamationTriangleIcon className="h-6 w-6 text-green-600 mt-0.5" />
              <div>
                <h3 className="font-semibold text-green-900 mb-1">Institutional Understanding</h3>
                <p className="text-sm text-green-800">
                  This system is designed with deep understanding of government workflows, 
                  role hierarchies, and institutional realities. It supports—not replaces—human 
                  decision-making within existing organizational structures.
                </p>
              </div>
            </div>
          </div>

          {/* Tabs */}
          <div className="border-b border-gray-200">
            <nav className="-mb-px flex space-x-8">
              {tabs.map((tab) => {
                const Icon = tab.icon
                return (
                  <button
                    key={tab.id}
                    onClick={() => setActiveTab(tab.id)}
                    className={`
                      flex items-center gap-2 py-4 px-1 border-b-2 font-medium text-sm
                      ${activeTab === tab.id
                        ? 'border-blue-500 text-blue-600'
                        : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                      }
                    `}
                  >
                    <Icon className="h-5 w-5" />
                    {tab.name}
                  </button>
                )
              })}
            </nav>
          </div>
        </div>
      </div>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Roles Tab */}
        {activeTab === 'roles' && roles && (
          <div className="space-y-6">
            <div>
              <h2 className="text-2xl font-bold text-gray-900 mb-4">Roles & Responsibilities</h2>
              <p className="text-gray-600 mb-6">
                Clear definition of roles, responsibilities, and authority levels in the system.
              </p>
            </div>
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {roles.roles.map((role) => (
                <div key={role.id} className="bg-white rounded-lg shadow p-6 border border-gray-200">
                  <div className="flex items-start justify-between mb-4">
                    <div>
                      <h3 className="text-lg font-semibold text-gray-900">{role.name}</h3>
                      <p className="text-sm text-gray-500 mt-1">{role.jurisdiction}</p>
                    </div>
                    <span className={`px-2 py-1 text-xs font-semibold rounded ${getLevelColor(role.level)}`}>
                      {role.level}
                    </span>
                  </div>
                  
                  <div className="mb-4">
                    <h4 className="text-sm font-semibold text-gray-700 mb-2">Responsibilities:</h4>
                    <ul className="space-y-1">
                      {role.responsibilities.map((resp, idx) => (
                        <li key={idx} className="text-sm text-gray-600 flex items-start gap-2">
                          <span className="text-blue-600 mt-1">•</span>
                          <span>{resp}</span>
                        </li>
                      ))}
                    </ul>
                  </div>

                  <div className="pt-4 border-t border-gray-200 space-y-2 text-sm">
                    <div className="flex justify-between">
                      <span className="text-gray-600">Response Time:</span>
                      <span className="font-medium text-gray-900">{role.typical_response_time}</span>
                    </div>
                    {role.escalation_to && (
                      <div className="flex justify-between">
                        <span className="text-gray-600">Escalates To:</span>
                        <span className="font-medium text-gray-900 capitalize">
                          {role.escalation_to.replace('_', ' ')}
                        </span>
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Escalation Tab */}
        {activeTab === 'escalation' && escalation && (
          <div className="space-y-6">
            <div>
              <h2 className="text-2xl font-bold text-gray-900 mb-4">Escalation Rules & SLA</h2>
              <p className="text-gray-600 mb-6">
                Automatic escalation triggers and Service Level Agreement (SLA) rules.
              </p>
            </div>

            <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
              <h3 className="text-xl font-semibold text-gray-900 mb-4">SLA Rules by Severity</h3>
              <div className="overflow-x-auto">
                <table className="min-w-full divide-y divide-gray-200">
                  <thead className="bg-gray-50">
                    <tr>
                      <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase">Severity</th>
                      <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase">Acknowledgment</th>
                      <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase">Response</th>
                      <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase">Resolution</th>
                      <th className="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase">Escalation If Breached</th>
                    </tr>
                  </thead>
                  <tbody className="bg-white divide-y divide-gray-200">
                    {escalation.sla_rules.map((sla, idx) => (
                      <tr key={idx}>
                        <td className="px-4 py-3">
                          <span className={`px-2 py-1 text-xs font-semibold rounded ${
                            sla.severity_level === 'critical' ? 'bg-red-100 text-red-700' :
                            sla.severity_level === 'high' ? 'bg-orange-100 text-orange-700' :
                            sla.severity_level === 'medium' ? 'bg-yellow-100 text-yellow-700' :
                            'bg-green-100 text-green-700'
                          }`}>
                            {sla.severity_level}
                          </span>
                        </td>
                        <td className="px-4 py-3 text-sm text-gray-900">{sla.acknowledgment_time}</td>
                        <td className="px-4 py-3 text-sm text-gray-900">{sla.response_time}</td>
                        <td className="px-4 py-3 text-sm text-gray-900">{sla.resolution_time}</td>
                        <td className="px-4 py-3 text-sm text-gray-600">{sla.escalation_if_breached}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>

            <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
              <h3 className="text-xl font-semibold text-gray-900 mb-4">Escalation Triggers</h3>
              <div className="space-y-4">
                {escalation.escalation_triggers.map((trigger, idx) => (
                  <div key={idx} className="border-l-4 border-blue-500 pl-4 py-2">
                    <h4 className="font-semibold text-gray-900 mb-1">{trigger.trigger.replace('_', ' ').toUpperCase()}</h4>
                    <p className="text-sm text-gray-600 mb-2">{trigger.description}</p>
                    {trigger.thresholds && (
                      <div className="text-sm text-gray-600">
                        <strong>Thresholds:</strong> {Object.entries(trigger.thresholds).map(([k, v]) => `${k}: ${v}`).join(', ')}
                      </div>
                    )}
                    {trigger.threshold && (
                      <div className="text-sm text-gray-600">
                        <strong>Threshold:</strong> {trigger.threshold}
                      </div>
                    )}
                    <p className="text-sm text-blue-600 mt-1">
                      <strong>Action:</strong> {trigger.action}
                    </p>
                  </div>
                ))}
              </div>
            </div>

            <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
              <h3 className="text-xl font-semibold text-gray-900 mb-4">Escalation Paths</h3>
              <div className="space-y-4">
                {escalation.escalation_paths.map((path, idx) => (
                  <div key={idx} className="border border-gray-200 rounded-lg p-4">
                    <div className="flex items-center gap-2 mb-2">
                      <span className="font-semibold text-gray-700 capitalize">{path.from.replace('_', ' ')}</span>
                      <ArrowPathIcon className="h-4 w-4 text-gray-400" />
                      <span className="font-semibold text-gray-700 capitalize">{path.to.replace('_', ' ')}</span>
                    </div>
                    <div className="mt-2">
                      <p className="text-sm font-medium text-gray-700 mb-1">Conditions:</p>
                      <ul className="list-disc list-inside text-sm text-gray-600 space-y-1">
                        {path.conditions.map((condition, i) => (
                          <li key={i}>{condition}</li>
                        ))}
                      </ul>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Handoffs Tab */}
        {activeTab === 'handoffs' && handoffs && (
          <div className="space-y-6">
            <div>
              <h2 className="text-2xl font-bold text-gray-900 mb-4">Responsibility Handoffs</h2>
              <p className="text-gray-600 mb-6">
                How responsibility moves between roles and departments.
              </p>
            </div>

            <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
              <h3 className="text-xl font-semibold text-gray-900 mb-4">Handoff Scenarios</h3>
              <div className="space-y-4">
                {handoffs.handoff_scenarios.map((scenario, idx) => (
                  <div key={idx} className="border-l-4 border-green-500 pl-4 py-3">
                    <h4 className="font-semibold text-gray-900 mb-1">{scenario.scenario}</h4>
                    <p className="text-sm text-gray-600 mb-2">{scenario.description}</p>
                    <p className="text-sm text-blue-600 mb-1">
                      <strong>Handoff:</strong> {scenario.handoff}
                    </p>
                    <p className="text-sm text-gray-500 italic">Example: {scenario.example}</p>
                  </div>
                ))}
              </div>
            </div>

            <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
              <h3 className="text-xl font-semibold text-gray-900 mb-4">Handoff Protocols</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {Object.entries(handoffs.handoff_protocols).map(([key, value]) => (
                  <div key={key} className="p-3 bg-gray-50 rounded-lg">
                    <h4 className="font-semibold text-gray-900 mb-1 capitalize">{key.replace('_', ' ')}</h4>
                    <p className="text-sm text-gray-600">{value}</p>
                  </div>
                ))}
              </div>
            </div>

            <div className="bg-blue-50 border border-blue-200 rounded-lg p-6">
              <h3 className="text-lg font-semibold text-blue-900 mb-3">Accountability</h3>
              <div className="space-y-2 text-sm text-blue-800">
                <p><strong>Description:</strong> {handoffs.accountability.description}</p>
                <p><strong>Tracking:</strong> {handoffs.accountability.tracking}</p>
                <p><strong>Review:</strong> {handoffs.accountability.review}</p>
              </div>
            </div>
          </div>
        )}

        {/* Workflow Stages Tab */}
        {activeTab === 'workflow' && roles && (
          <div className="space-y-6">
            <div>
              <h2 className="text-2xl font-bold text-gray-900 mb-4">Workflow Stages</h2>
              <p className="text-gray-600 mb-6">
                How an issue moves through the system from ingestion to resolution.
              </p>
            </div>

            <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
              <div className="space-y-4">
                {roles.workflow_stages.map((stage, idx) => (
                  <div key={idx} className="flex items-start gap-4 pb-4 border-b border-gray-200 last:border-0">
                    <div className="flex-shrink-0 w-8 h-8 rounded-full bg-blue-100 text-blue-600 flex items-center justify-center font-semibold text-sm">
                      {idx + 1}
                    </div>
                    <div className="flex-1">
                      <div className="flex items-center justify-between mb-1">
                        <h4 className="font-semibold text-gray-900 capitalize">{stage.stage.replace('_', ' ')}</h4>
                        <span className="text-xs text-gray-500">{stage.duration}</span>
                      </div>
                      <p className="text-sm text-gray-600 mb-1">{stage.description}</p>
                      <p className="text-xs text-gray-500">Responsible: {stage.responsible}</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Metrics Tab */}
        {activeTab === 'metrics' && metrics && (
          <div className="space-y-6">
            <div>
              <h2 className="text-2xl font-bold text-gray-900 mb-4">Performance Metrics</h2>
              <p className="text-gray-600 mb-6">
                Key performance indicators tracked to measure workflow efficiency.
              </p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {Object.entries(metrics).map(([key, metric]) => (
                <div key={key} className="bg-white rounded-lg shadow p-6 border border-gray-200">
                  <h3 className="text-lg font-semibold text-gray-900 mb-2 capitalize">
                    {key.replace('_', ' ')}
                  </h3>
                  <p className="text-sm text-gray-600 mb-3">{metric.description}</p>
                  <div className="mb-3">
                    <span className="text-sm font-medium text-gray-700">Target: </span>
                    <span className="text-sm font-semibold text-green-600">{metric.target}</span>
                  </div>
                  <div>
                    <p className="text-xs text-gray-500 mb-1">Tracked by:</p>
                    <div className="flex flex-wrap gap-1">
                      {metric.tracked_by.map((item, idx) => (
                        <span key={idx} className="px-2 py-1 text-xs bg-gray-100 text-gray-700 rounded">
                          {item.replace('_', ' ')}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </main>
    </div>
  )
}

export default WorkflowPage

