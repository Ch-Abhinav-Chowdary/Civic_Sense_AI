# CivicSense AI API Documentation

## Base URL
`http://localhost:8000/api/v1`

## Endpoints

### Complaints

#### List Complaints
```
GET /complaints
Query Parameters:
- skip: int (default: 0)
- limit: int (default: 100)
- category: string (optional)
- ward: string (optional)
- status: string (optional)
- min_severity: float (optional, 0.0-1.0)
```

#### Get Complaint
```
GET /complaints/{complaint_id}
```

#### Update Complaint
```
PUT /complaints/{complaint_id}
Body: {
  "status": "resolved",
  "resolution_notes": "..."
}
```

#### List Incident Clusters
```
GET /complaints/clusters
Query Parameters:
- skip: int (default: 0)
- limit: int (default: 50)
- min_severity: float (optional)
- status: string (optional)
```

### Dashboard

#### Overview
```
GET /dashboard/overview
Query Parameters:
- ward: string (optional)
- district: string (optional)
- days: int (default: 7)
```

#### Risk Heatmap
```
GET /dashboard/risk-heatmap
Query Parameters:
- district: string (optional)
- category: string (optional)
```

#### Escalation Predictions
```
GET /dashboard/escalation-predictions
Query Parameters:
- hours_ahead: int (default: 48)
- min_risk: float (default: 0.5)
```

#### Human Impact Simulation
```
GET /dashboard/human-impact-simulation/{cluster_id}
Query Parameters:
- hours_ahead: int (default: 72)
```

### Ingestion

#### Ingest Twitter
```
POST /ingestion/twitter
Body: {
  "tweets": [...],
  "keywords": [...],
  "geo_bounds": {...}
}
```

#### Ingest WhatsApp
```
POST /ingestion/whatsapp
Body: {
  "message_text": "...",
  "sender_phone": "...",
  "timestamp": "...",
  "location": {...}
}
```

### ML/AI

#### Explain Priority
```
POST /ml/explain
Body: {
  "cluster_id": 123
}
```

