# Azure Infrastructure Setup

This directory contains scripts and configuration for deploying CivicSense AI to Azure.

## Required Azure Services

1. **Azure AI Foundry** - Orchestration and workflow management
2. **Azure Machine Learning** - Model training and deployment
3. **Azure Cognitive Services** - Language detection and translation
4. **Azure Event Grid/Service Bus** - Event-driven ingestion
5. **Azure SQL Database or Cosmos DB** - Data storage
6. **Azure App Service** - Web hosting for backend and frontend
7. **Azure Communication Services** - Alerts and notifications
8. **Azure Key Vault** - Secrets management

## Setup Steps

1. Create Azure Resource Group
2. Deploy Azure ML Workspace
3. Deploy Azure AI Foundry
4. Configure Event Grid subscriptions
5. Deploy models to Azure ML
6. Set up App Service for backend
7. Configure environment variables
8. Deploy frontend to Static Web Apps or App Service

## Configuration

Update the `.env` file in the backend directory with your Azure credentials.

