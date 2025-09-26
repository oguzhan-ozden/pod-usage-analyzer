# Pod Resource Usage Analysis

This Python script analyzes CPU and memory usage of pods in your Kubernetes cluster, helping you identify services that are continuously running at maximum pod count.

## 🚀 Features

- ✅ Namespace-based pod analysis
- ✅ CPU and memory usage metrics
- ✅ Resource requests vs actual usage comparison
- ✅ Detection of services running at maximum pod count
- ✅ HPA (Horizontal Pod Autoscaler) information
- ✅ Kubernetes context and cluster information
- ✅ Detailed reporting and recommendations
- ✅ Multi-language support (English/Turkish)

## 📋 Requirements

- Python 3.6+
- kubectl (must be in PATH)
- Kubernetes cluster access
- metrics-server (optional, for real-time metrics)

## 🔧 Installation

```bash
# Clone the repo or download files
git clone <repo_url>
cd pod-usage-info

# Make script executable
chmod +x pod_usage_analyzer.py
```

## 💻 Usage

### Basic Usage

```bash
# Analyze all namespaces (English output)
python3 pod_usage_analyzer.py

# Analyze all namespaces (Turkish output)
python3 pod_usage_analyzer.py --language tr

# Analyze specific namespace
python3 pod_usage_analyzer.py -n production

# Analyze specific namespace (short form)
python3 pod_usage_analyzer.py --namespace=kube-system

# Analyze multiple namespaces
python3 pod_usage_analyzer.py --namespaces production staging payment kube-system

# Analyze in different context
python3 pod_usage_analyzer.py -c oguz-eu-west-1-prod -n production

# List available contexts
python3 pod_usage_analyzer.py -c list

# Show all HPA information
python3 pod_usage_analyzer.py -n finance --show-all-hpa

# Filter pods (example: containing payment-provider)
python3 pod_usage_analyzer.py -n finance --filter-pods payment-provider

# Filtering + all HPA information
python3 pod_usage_analyzer.py -n finance --filter-pods api-gateway --show-all-hpa

# Include downsize suggestions
python3 pod_usage_analyzer.py -n production --suggest-downsize
```

### Language Options

```bash
# English output (default)
python3 pod_usage_analyzer.py --language en
python3 pod_usage_analyzer.py -l en

# Turkish output
python3 pod_usage_analyzer.py --language tr
python3 pod_usage_analyzer.py -l tr
```

### Metrics Server Test

```bash
# Test metrics server connection
python3 pod_usage_analyzer.py --check-metrics
```

### Example Output

```
🔍 Starting pod resource usage analysis...
🌐 Kubernetes Context: oguz-eu-west-1-prod
🏗️  Cluster: oguz-eu-west-1-prod
📊 Namespace: production
================================================================================
📈 Getting pod metrics...
🔄 Getting HPA information...

📋 Total 25 pods found.

🚨 SERVICES WITH HIGH RESOURCE USAGE:
--------------------------------------------------------------------------------

🔴 production/payment-provider-test
   Pod Count: 6
   High Usage Pod Count: 6
   Total CPU Request: 3.000 cores
   Total Memory Request: 3.00Gi
   Max CPU Usage: 0.8%
   Max Memory Usage: 104.5%
   Problem Pods:
     - payment-provider-test-58d9cdf678-bnmgr: CPU 0.4%, Memory 88.3%
     - payment-provider-test-58d9cdf678-c2hbw: CPU 0.6%, Memory 89.6%
     - payment-provider-test-58d9cdf678-cdnmt: CPU 0.6%, Memory 104.5%

🚨 SERVICES RUNNING AT MAXIMUM REPLICA COUNT:
--------------------------------------------------------------------------------

🔴 production/api-service
   Current Replicas: 10
   Maximum Replicas: 10
   HPA CPU Target: 70%
   HPA CPU Current: 85%

📊 SUMMARY REPORT
================================================================================
🌐 Environment: oguz-eu-west-1-prod
🏗️  Cluster: oguz-eu-west-1-prod
📂 Namespace: production
🔴 Number of services with high resource usage: 3
🚨 Number of services running at maximum replica: 2
🔄 Total number of services with HPA defined: 5

⚠️  RECOMMENDATIONS:
----------------------------------------
1. For services with high resource usage:
   - Increase resource requests values
   - Review HPA threshold values
   - Check pod resource limits
2. For services running at maximum replica:
   - Consider increasing HPA max replica count
   - Optimize CPU/Memory target thresholds
   - Improve pod resource efficiency

🕒 Analysis completed: 2025-09-23 14:30:45
```

## 📊 Analysis Criteria

### High Resource Usage
- CPU usage above 80%
- Memory usage above 80%

### Maximum Replica Status
- Current replica count = HPA max replica count
- HPA target thresholds exceeded

## 🔍 Troubleshooting

### Kubectl Not Found
```bash
# Check if kubectl is installed
kubectl version --client

# Add to PATH (macOS/Linux)
export PATH=$PATH:/usr/local/bin
```

### Metrics Server Access Error
```bash
# Check metrics server status
kubectl get deployment metrics-server -n kube-system

# Check metrics server pods
kubectl get pods -n kube-system -l k8s-app=metrics-server
```

### Permission Error
```bash
# Check RBAC permissions
kubectl auth can-i get pods --all-namespaces
kubectl auth can-i get hpa --all-namespaces
```

## 🛠️ Advanced Usage

### Running as Cronjob

```bash
# Weekly report crontab
0 9 * * 1 /usr/bin/python3 /path/to/pod_usage_analyzer.py -n production >> /var/log/pod-analysis.log 2>&1
```

### Save Output to File

```bash
# Save analysis results to file
python3 pod_usage_analyzer.py -n production > pod_analysis_$(date +%Y%m%d).txt
```

## 📝 Notes

- Script works without metrics-server but cannot get real-time CPU/Memory data
- Replica analysis cannot be performed for deployments without HPA
- Usage percentage cannot be calculated for pods without resource requests defined

## 🤝 Contributing

Please open an issue for bug reports and feature requests, or submit a pull request.

## 📄 License

This project is licensed under the MIT License.