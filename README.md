# 🚀 Cloud-Native FastAPI Observability Stack

![Python](https://img.shields.io/badge/Python-3.9-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Deployed-326CE5?logo=kubernetes&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-Monitoring-E6522C?logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-Dashboards-F46800?logo=grafana&logoColor=white)

## 📌 Project Overview
This repository contains a production-ready, cutting-edge observability pipeline for a modern FastAPI application. It is designed with core DevOps principles, integrating automated metric scraping, real-time visualization, and intelligent alerting routing directly to Slack.

## 🏗️ Architecture Flow
The system is built on a robust Kubernetes microservices architecture:
1. **FastAPI Application:** Instruments real-time metrics (`/metrics`).
2. **Prometheus ServiceMonitor:** Automatically discovers and scrapes the app metrics.
3. **Grafana:** Visualizes the live status (UP/DOWN) through dynamic dashboards.
4. **Alertmanager:** Evaluates custom `PrometheusRules` (e.g., Pod crashes, Target down).
5. **Slack Webhook Integration:** Routes critical alerts directly to the designated Slack channel for instant incident response.

## 📁 Repository Structure
```
fastapi-monitoring/
│── main.py                # FastAPI application with Prometheus instrumentation
│── Dockerfile             # Multi-stage optimized Docker build
│── app-deploy.yaml        # K8s Deployment & ClusterIP Service
│── servicemonitor.yaml    # Prometheus CRD for target discovery
│── alerting-rule.yaml     # Custom alert rules for downtime detection
│── slack-config.yaml      # Alertmanager configurations and webhook routing
└── README.md              # Project documentation
```
## 🛠️ Prerequisites
Kubernetes Cluster (Docker Desktop / Minikube / EKS / AKS)

kubectl configured

Helm (for Kube-Prometheus-Stack)

A Slack Workspace with an Incoming Webhook URL

## 🚀 Deployment Instructions
1. Install the Prometheus Operator (Helm)
```
helm repo add prometheus-community [https://prometheus-community.github.io/helm-charts](https://prometheus-community.github.io/helm-charts)
helm repo update
helm install my-release prometheus-community/kube-prometheus-stack --namespace monitoring --create-namespace
```
2. Build the Application Image
```
docker build -t my-fastapi-app:local .
```
3. Setup Slack Secrets
Replace ```YOUR_WEBHOOK_URL``` with your actual Slack webhook before running:
Get slack webhook url from: https://api.slack.com/apps , create workspace before and click on "generate token"
```
kubectl create secret generic slack-webhook-secret --from-literal=url='YOUR_WEBHOOK_URL' -n monitoring
```
4. Deploy the Stack
Apply the Kubernetes manifests to spin up the entire observability pipeline:

```
kubectl apply -f app-deploy.yaml
kubectl apply -f servicemonitor.yaml
kubectl apply -f alerting-rule.yaml
kubectl apply -f slack-config.yaml
```
6. Access Grafana & Retrieve Password
Wait for the pods to be in the Running state, then extract the auto-generated Grafana admin password:

```
# For Linux/Mac/GitBash
kubectl get secret my-release-grafana -n monitoring -o jsonpath="{.data.admin-password}" | base64 --decode

# For Windows (PowerShell)
$pass = kubectl get secret my-release-grafana -n monitoring -o jsonpath="{.data.admin-password}"; [System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String($pass))
```
Port-forward the Grafana service to access the UI:

```
kubectl port-forward svc/my-release-grafana 3000:80 -n monitoring
```
Open http://localhost:3000 in your browser. Login with Username: admin and the decoded password.

7. 💥 Trigger the Incident Response (Crash Test)
Test the MTTR capabilities by intentionally scaling down the application. Alertmanager will route a critical downtime alert to Slack within 1-2 minutes.

```
kubectl scale deployment fastapi-app --replicas=0
```
# ScreenShorts

![grafana when fastapi one pod running](assets/grafana.png)

![grafana when app is down](assets/grafana_nodata.png)

![slack alert feed](assets/slack-alerts.png)