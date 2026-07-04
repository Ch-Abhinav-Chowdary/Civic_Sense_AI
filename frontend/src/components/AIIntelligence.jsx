import React, { useState, useEffect } from 'react'
import { 
  InformationCircleIcon, 
  ShieldCheckIcon,
  LightBulbIcon,
  ScaleIcon,
  ChartBarIcon
} from '@heroicons/react/24/outline'
import { aiMetadataApi } from '../services/api'

function AIIntelligence() {
  const [models, setModels] = useState(null)
  const [scoringLogic, setScoringLogic] = useState(null)
  const [explainability, setExplainability] = useState(null)
  const [fairness, setFairness] = useState(null)
  const [confidence, setConfidence] = useState(null)
  const [inputFeatures, setInputFeatures] = useState(null)
  const [loading, setLoading] = useState(true)
  const [activeTab, setActiveTab] = useState('models')

  useEffect(() => {
    const loadData = async () => {
      try {
        const [modelsData, scoringData, explainData, fairnessData, confidenceData, featuresData] = await Promise.all([
          aiMetadataApi.getModels(),
          aiMetadataApi.getScoringLogic(),
          aiMetadataApi.getExplainability(),
          aiMetadataApi.getFairness(),
          aiMetadataApi.getConfidenceRanges(),
          aiMetadataApi.getInputFeatures()
        ])
        setModels(modelsData)
        setScoringLogic(scoringData)
        setExplainability(explainData)
        setFairness(fairnessData)
        setConfidence(confidenceData)
        setInputFeatures(featuresData)
      } catch (error) {
        console.error('Error loading AI metadata:', error)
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
          <p className="mt-4 text-gray-600">Loading AI Intelligence information...</p>
        </div>
      </div>
    )
  }

  const tabs = [
    { id: 'models', name: 'AI Models', icon: ChartBarIcon },
    { id: 'scoring', name: 'Scoring Logic', icon: LightBulbIcon },
    { id: 'explainability', name: 'Explainability', icon: InformationCircleIcon },
    { id: 'fairness', name: 'Fairness & Inclusion', icon: ScaleIcon },
    { id: 'confidence', name: 'Confidence & Uncertainty', icon: ShieldCheckIcon }
  ]

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="flex items-center gap-3 mb-4">
            <ShieldCheckIcon className="h-8 w-8 text-blue-600" />
            <div>
              <h1 className="text-3xl font-bold text-gray-900">AI & Intelligence</h1>
              <p className="text-gray-600 mt-1">
                Transparent, explainable, and responsible AI decision-making
              </p>
            </div>
          </div>

          {/* Critical Notice */}
          <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-6">
            <div className="flex items-start gap-3">
              <InformationCircleIcon className="h-6 w-6 text-blue-600 mt-0.5" />
              <div>
                <h3 className="font-semibold text-blue-900 mb-1">Responsible AI Commitment</h3>
                <p className="text-sm text-blue-800">
                  This page exposes <strong>explainable AI metadata only</strong>. Raw model weights, 
                  parameters, and proprietary algorithms are <strong>never exposed</strong> for security 
                  and intellectual property protection. All AI decisions are transparent, traceable, and 
                  subject to human oversight.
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
        {/* Models Tab */}
        {activeTab === 'models' && models && (
          <div className="space-y-6">
            <div>
              <h2 className="text-2xl font-bold text-gray-900 mb-4">AI Models in Use</h2>
              <p className="text-gray-600 mb-6">
                {models.total_models} models deployed in production. All models are versioned, 
                monitored, and continuously improved.
              </p>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {models.models.map((model) => (
                <div key={model.id} className="bg-white rounded-lg shadow p-6 border border-gray-200">
                  <div className="flex items-start justify-between mb-4">
                    <div>
                      <h3 className="text-lg font-semibold text-gray-900">{model.name}</h3>
                      <p className="text-sm text-gray-500 mt-1">{model.type}</p>
                    </div>
                    <span className="px-2 py-1 text-xs font-semibold text-green-700 bg-green-100 rounded">
                      {model.deployment_status}
                    </span>
                  </div>
                  <p className="text-gray-600 mb-4">{model.purpose}</p>
                  {model.categories && (
                    <div className="mt-4">
                      <p className="text-sm font-medium text-gray-700 mb-2">Categories:</p>
                      <div className="flex flex-wrap gap-2">
                        {model.categories.map((cat) => (
                          <span key={cat} className="px-2 py-1 text-xs bg-gray-100 text-gray-700 rounded">
                            {cat.replace('_', ' ')}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}
                  <div className="mt-4 pt-4 border-t border-gray-200">
                    <p className="text-xs text-gray-500">Version: {model.version}</p>
                  </div>
                </div>
              ))}
            </div>
            <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
              <p className="text-sm text-yellow-800">
                <strong>Note:</strong> {models.note}
              </p>
            </div>
          </div>
        )}

        {/* Scoring Logic Tab */}
        {activeTab === 'scoring' && scoringLogic && (
          <div className="space-y-6">
            <div>
              <h2 className="text-2xl font-bold text-gray-900 mb-4">Scoring Logic & Decision Factors</h2>
              <p className="text-gray-600 mb-6">
                Transparent breakdown of how severity and human harm scores are calculated.
              </p>
            </div>

            <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
              <h3 className="text-xl font-semibold text-gray-900 mb-4">Severity Scoring Components</h3>
              <p className="text-gray-600 mb-6">{scoringLogic.severity_scoring.description}</p>
              
              <div className="space-y-4">
                {scoringLogic.severity_scoring.components.map((component, idx) => (
                  <div key={idx} className="border-l-4 border-blue-500 pl-4 py-2">
                    <div className="flex items-center justify-between mb-2">
                      <h4 className="font-semibold text-gray-900">{component.factor}</h4>
                      <span className="text-sm font-medium text-blue-600">
                        Weight: {(component.weight * 100).toFixed(0)}%
                      </span>
                    </div>
                    <p className="text-gray-600 text-sm mb-2">{component.description}</p>
                    {component.scoring && (
                      <div className="mt-2 text-sm">
                        <p className="font-medium text-gray-700 mb-1">Scoring:</p>
                        <ul className="list-disc list-inside text-gray-600 space-y-1">
                          {Object.entries(component.scoring).map(([key, value]) => (
                            <li key={key}>{key}: {typeof value === 'number' ? (value * 100).toFixed(0) + '%' : value}</li>
                          ))}
                        </ul>
                      </div>
                    )}
                    {component.keywords_examples && (
                      <div className="mt-2">
                        <p className="text-sm font-medium text-gray-700 mb-1">Example Keywords:</p>
                        <div className="flex flex-wrap gap-1">
                          {component.keywords_examples.map((kw, i) => (
                            <span key={i} className="px-2 py-0.5 text-xs bg-gray-100 text-gray-700 rounded">
                              {kw}
                            </span>
                          ))}
                        </div>
                      </div>
                    )}
                  </div>
                ))}
              </div>

              <div className="mt-6 pt-6 border-t border-gray-200">
                <h4 className="font-semibold text-gray-900 mb-3">Risk Levels</h4>
                <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                  {Object.entries(scoringLogic.severity_scoring.risk_levels).map(([level, info]) => (
                    <div key={level} className="p-3 bg-gray-50 rounded-lg">
                      <div className="flex items-center justify-between mb-2">
                        <span className="font-semibold text-gray-900 capitalize">{level}</span>
                        <span className="text-xs text-gray-500">
                          {info.min !== undefined ? `≥${(info.min * 100).toFixed(0)}%` : ''}
                          {info.max !== undefined ? ` <${(info.max * 100).toFixed(0)}%` : ''}
                        </span>
                      </div>
                      <p className="text-sm text-gray-600">{info.description}</p>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Explainability Tab */}
        {activeTab === 'explainability' && explainability && (
          <div className="space-y-6">
            <div>
              <h2 className="text-2xl font-bold text-gray-900 mb-4">AI Explainability</h2>
              <p className="text-gray-600 mb-6">
                How AI decisions are explained and what the AI does and does not decide.
              </p>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
                <h3 className="text-xl font-semibold text-gray-900 mb-4">What AI Decides</h3>
                <ul className="space-y-2">
                  {explainability.what_ai_decides.map((item, idx) => (
                    <li key={idx} className="flex items-start gap-2">
                      <span className="text-green-600 mt-1">✓</span>
                      <span className="text-gray-700">{item}</span>
                    </li>
                  ))}
                </ul>
              </div>

              <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
                <h3 className="text-xl font-semibold text-gray-900 mb-4">What AI Does NOT Decide</h3>
                <ul className="space-y-2">
                  {explainability.what_ai_does_not_decide.map((item, idx) => (
                    <li key={idx} className="flex items-start gap-2">
                      <span className="text-red-600 mt-1">✗</span>
                      <span className="text-gray-700">{item}</span>
                    </li>
                  ))}
                </ul>
              </div>
            </div>

            <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
              <h3 className="text-xl font-semibold text-gray-900 mb-4">Explanation Methods</h3>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                {explainability.explanation_methods.map((method, idx) => (
                  <div key={idx} className="p-4 bg-gray-50 rounded-lg">
                    <h4 className="font-semibold text-gray-900 mb-2">{method.method}</h4>
                    <p className="text-sm text-gray-600 mb-2">{method.description}</p>
                    <p className="text-xs text-gray-500">Used for: {method.used_for}</p>
                  </div>
                ))}
              </div>
            </div>

            <div className="bg-blue-50 border border-blue-200 rounded-lg p-6">
              <h3 className="text-lg font-semibold text-blue-900 mb-3">Human Oversight</h3>
              <div className="space-y-2 text-sm text-blue-800">
                <p><strong>Description:</strong> {explainability.human_oversight.description}</p>
                <p><strong>Manual Override:</strong> {explainability.human_oversight.manual_override}</p>
                <p><strong>Transparency:</strong> {explainability.human_oversight.transparency}</p>
                <p><strong>Accountability:</strong> {explainability.human_oversight.accountability}</p>
              </div>
            </div>
          </div>
        )}

        {/* Fairness Tab */}
        {activeTab === 'fairness' && fairness && (
          <div className="space-y-6">
            <div>
              <h2 className="text-2xl font-bold text-gray-900 mb-4">Fairness & Inclusion</h2>
              <p className="text-gray-600 mb-6">
                Measures taken to ensure equitable and inclusive AI decision-making.
              </p>
            </div>

            <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
              <h3 className="text-xl font-semibold text-gray-900 mb-4">Bias Mitigation Measures</h3>
              <div className="space-y-4">
                {fairness.bias_mitigation.map((measure, idx) => (
                  <div key={idx} className="border-l-4 border-green-500 pl-4 py-2">
                    <h4 className="font-semibold text-gray-900 mb-1">{measure.measure}</h4>
                    <p className="text-gray-600 text-sm mb-1">{measure.description}</p>
                    <p className="text-xs text-gray-500">Implementation: {measure.implementation}</p>
                  </div>
                ))}
              </div>
            </div>

            <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
              <h3 className="text-xl font-semibold text-gray-900 mb-4">Inclusion Features</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                {fairness.inclusion_features.map((feature, idx) => (
                  <div key={idx} className="flex items-center gap-2 p-3 bg-gray-50 rounded-lg">
                    <span className="text-green-600">✓</span>
                    <span className="text-gray-700">{feature}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Confidence Tab */}
        {activeTab === 'confidence' && confidence && (
          <div className="space-y-6">
            <div>
              <h2 className="text-2xl font-bold text-gray-900 mb-4">Confidence & Uncertainty</h2>
              <p className="text-gray-600 mb-6">
                How the system handles uncertainty and communicates confidence levels.
              </p>
            </div>

            <div className="bg-white rounded-lg shadow p-6 border border-gray-200">
              <h3 className="text-xl font-semibold text-gray-900 mb-4">Confidence Ranges</h3>
              <div className="space-y-6">
                <div>
                  <h4 className="font-semibold text-gray-900 mb-3">Classification Confidence</h4>
                  <p className="text-sm text-gray-600 mb-3">{confidence.classification_confidence.description}</p>
                  <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                    {Object.entries(confidence.classification_confidence.ranges).map(([level, info]) => (
                      <div key={level} className="p-3 bg-gray-50 rounded-lg">
                        <div className="flex items-center justify-between mb-2">
                          <span className="font-semibold text-gray-900 capitalize">{level}</span>
                          <span className="text-xs text-gray-500">
                            {info.min !== undefined ? `≥${(info.min * 100).toFixed(0)}%` : ''}
                            {info.max !== undefined ? ` <${(info.max * 100).toFixed(0)}%` : ''}
                          </span>
                        </div>
                        <p className="text-sm text-gray-600">{info.description}</p>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>

            <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-6">
              <h3 className="text-lg font-semibold text-yellow-900 mb-3">Uncertainty Handling</h3>
              <p className="text-sm text-yellow-800 mb-2">{confidence.uncertainty_handling.description}</p>
              <p className="text-sm text-yellow-800">
                <strong>Implementation:</strong> {confidence.uncertainty_handling.implementation}
              </p>
            </div>
          </div>
        )}
      </main>
    </div>
  )
}

export default AIIntelligence

