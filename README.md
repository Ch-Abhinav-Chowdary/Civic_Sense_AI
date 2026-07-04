# CivicSense AI – Intelligent Listening & Prioritization System for Public Services

## Problem Statement

Governments receive massive volumes of citizen complaints across multiple channels but lack the intelligence to identify and prioritize issues that pose the greatest risk to human life and vulnerable communities, allowing preventable public service failures to escalate into crises.

## Solution

CivicSense AI is an AI-powered decision-intelligence layer that aggregates citizen signals from multiple platforms, evaluates human risk and urgency, and helps officials act on the most critical public service issues in real time.

**Not another complaint app. A human-impact–driven intelligence layer for governance.**

## Key Differentiators

- **Existing systems store complaints** → **CivicSense understands human impact and urgency**
- **Existing systems react to volume and visibility** → **CivicSense prioritizes risk, harm, and vulnerable populations**
- **Existing systems operate in silos** → **CivicSense unifies multi-channel, cross-platform citizen signals**

## Target Users

### Primary Users
- Municipal Commissioners
- District Collectors
- Disaster Management Cells
- Health & Sanitation Department Officers

### Secondary Users
- Citizens (indirect beneficiaries)
- NGOs & emergency response teams
- Policy analysts

## System Architecture

```
Citizen Signals (multiple channels)
        ↓
Multi-Channel Ingestion Layer
        ↓
Unified Complaint Data Model
        ↓
AI Intelligence Engine
        ↓
Priority & Human Risk Scores
        ↓
Officer Dashboards + Alerts
        ↓
Action, Resolution, Feedback Loop
```

## Core Features

1. **Multi-Channel Complaint Ingestion**
   - Government portals (CSV/API)
   - Twitter/X (keyword & geo-based)
   - WhatsApp (bot-based)
   - Call center transcripts
   - Offline kiosk uploads

2. **AI-Based Classification & Severity Scoring**
   - Automatic complaint categorization
   - Human harm risk scoring
   - Incident clustering & deduplication

3. **Early-Warning & Pattern Detection**
   - Spike detection
   - Gradual escalation alerts
   - Chronic failure identification

4. **Officer Dashboard**
   - High-risk incident prioritization
   - Ward-level risk heatmaps
   - Escalation predictions
   - Vulnerable population focus

5. **Explainability & Transparency**
   - AI explanation mode ("Why this is urgent")
   - Human impact simulation
   - Responsible AI compliance

## Azure Services Used

- **Azure AI Foundry** - Orchestration and workflow management
- **Azure Machine Learning** - Model training and deployment
- **Azure Cognitive Services** - Language detection and translation
- **Azure Event Grid/Service Bus** - Event-driven ingestion
- **Azure SQL/Cosmos DB** - Data storage
- **Azure App Service** - Web hosting
- **Azure Communication Services** - Alerts and notifications

## Project Structure

```
civicSense AI/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── models/         # Data models
│   │   ├── services/       # Business logic
│   │   ├── ml/             # ML models and inference
│   │   └── ingestion/      # Multi-channel ingestion
│   └── requirements.txt
├── frontend/               # React/Next.js dashboard
│   ├── src/
│   │   ├── components/     # UI components
│   │   ├── pages/         # Dashboard pages
│   │   └── services/      # API clients
│   └── package.json
├── ml_models/             # ML model training scripts
├── azure/                 # Azure infrastructure as code
├── docs/                  # Documentation
└── README.md
```

## Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js 18+
- Azure account with required services enabled

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

### Azure Configuration
1. Create Azure resources using scripts in `azure/` directory
2. Configure environment variables (see `.env.example`)
3. Deploy models to Azure ML
4. Set up Event Grid subscriptions

## MVP Scope

- Twitter/X + government portal ingestion
- English + one Indian language support
- AI-based complaint classification
- Severity & human harm scoring
- Incident deduplication and clustering
- Simple officer dashboard with ranked priorities

## Impact Metrics

- Reduction in time to detect high-risk issues
- Increase in resolution speed for critical incidents
- Improved visibility for underserved wards
- Earlier identification of public health risk patterns

## Responsible AI

- Bias-aware weighting
- Explainable AI outputs
- Fairness & inclusion safeguards
- Full audit logs
- Privacy-safe complaint handling

## License

MIT License

## Team

Built for Imagine Cup competition

