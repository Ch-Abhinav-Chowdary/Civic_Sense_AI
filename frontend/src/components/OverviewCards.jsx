import React from 'react'
import { useDashboard } from '../contexts/DashboardContext'
import {
  ExclamationTriangleIcon,
  ArrowTrendingUpIcon,
  CheckCircleIcon,
  UserGroupIcon,
} from '@heroicons/react/24/outline'

function OverviewCards() {
  const { overview } = useDashboard()

  if (!overview) return null

  const cards = [
    {
      title: 'Total Complaints',
      value: overview.total_complaints,
      icon: ArrowTrendingUpIcon,
      color: 'blue',
    },
    {
      title: 'Critical Incidents',
      value: overview.critical_incidents,
      icon: ExclamationTriangleIcon,
      color: 'red',
    },
    {
      title: 'High Priority',
      value: overview.high_priority_incidents,
      icon: ExclamationTriangleIcon,
      color: 'orange',
    },
    {
      title: 'Resolved Today',
      value: overview.resolved_today,
      icon: CheckCircleIcon,
      color: 'green',
    },
    {
      title: 'Vulnerable Affected',
      value: overview.vulnerable_population_affected,
      icon: UserGroupIcon,
      color: 'purple',
    },
    {
      title: 'Avg Resolution',
      value: `${overview.avg_resolution_time_hours.toFixed(1)}h`,
      icon: CheckCircleIcon,
      color: 'blue',
    },
  ]

  const colorClasses = {
    blue: 'bg-blue-100 text-blue-600',
    red: 'bg-red-100 text-red-600',
    orange: 'bg-orange-100 text-orange-600',
    green: 'bg-green-100 text-green-600',
    purple: 'bg-purple-100 text-purple-600',
  }

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      {cards.map((card) => {
        const Icon = card.icon
        return (
          <div
            key={card.title}
            className="bg-white rounded-lg shadow p-6 border border-gray-200"
          >
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600">{card.title}</p>
                <p className="mt-2 text-3xl font-bold text-gray-900">
                  {card.value}
                </p>
              </div>
              <div className={`p-3 rounded-full ${colorClasses[card.color]}`}>
                <Icon className="h-6 w-6" />
              </div>
            </div>
          </div>
        )
      })}
    </div>
  )
}

export default OverviewCards

