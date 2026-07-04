#!/bin/bash
# Script to deploy ML models to Azure Machine Learning

echo "Deploying CivicSense AI models to Azure ML..."

# Set your Azure ML workspace details
SUBSCRIPTION_ID="your-subscription-id"
RESOURCE_GROUP="your-resource-group"
WORKSPACE_NAME="your-workspace-name"

# Login to Azure (if not already logged in)
# az login

# Set subscription
az account set --subscription $SUBSCRIPTION_ID

# Register models
echo "Registering models..."
az ml model create --name complaint-classifier --path ./ml_models/classifier --resource-group $RESOURCE_GROUP --workspace-name $WORKSPACE_NAME
az ml model create --name severity-scorer --path ./ml_models/severity_scorer --resource-group $RESOURCE_GROUP --workspace-name $WORKSPACE_NAME
az ml model create --name complaint-embeddings --path ./ml_models/embeddings --resource-group $RESOURCE_GROUP --workspace-name $WORKSPACE_NAME

# Deploy endpoints
echo "Deploying endpoints..."
az ml online-endpoint create --name complaint-classifier-endpoint --resource-group $RESOURCE_GROUP --workspace-name $WORKSPACE_NAME
az ml online-deployment create --name classifier-deployment --endpoint-name complaint-classifier-endpoint --resource-group $RESOURCE_GROUP --workspace-name $WORKSPACE_NAME

echo "Model deployment complete!"

