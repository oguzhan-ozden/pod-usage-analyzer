#!/usr/bin/env python3
"""
Pod Kaynak Kullanım Analizi Script'i
Bu script kubectl kullanarak Kubernetes pod'larının CPU ve memory kullanımını analiz eder.
"""

import subprocess
import json
import argparse
import sys
from typing import Dict, List, Tuple
from datetime import datetime
import re

# Language dictionaries
LANGUAGES = {
    'en': {
        'analyzing_pods': "🔍 Starting pod resource usage analysis...",
        'context': "🌐 Kubernetes Context",
        'cluster': "🏗️  Cluster",
        'namespace': "📊 Namespace",
        'all_namespaces': "All namespaces",
        'pod_filter': "🔍 Pod Filter: pods containing '{filter}'",
        'separator': "=" * 80,
        'getting_metrics': "📈 Getting pod metrics...",
        'getting_hpa': "🔄 Getting HPA information...",
        'total_pods_found': "📋 Total {count} pods found.",
        'filter_applied': "🔍 Filter applied: {filtered} pods selected from {total} pods",
        'filtered_pods_found': "📋 {type} {count} pods found.",
        'high_usage_services': "🚨 SERVICES WITH HIGH RESOURCE USAGE:",
        'pod_count': "Pod Count",
        'high_usage_pod_count': "High Usage Pod Count", 
        'total_cpu_request': "Total CPU Request",
        'total_memory_request': "Total Memory Request",
        'max_cpu_usage': "Max CPU Usage",
        'max_memory_usage': "Max Memory Usage",
        'problem_pods': "Problem Pods",
        'max_replica_services': "🚨 SERVICES RUNNING AT MAXIMUM REPLICA COUNT:",
        'current_replicas': "Current Replicas",
        'maximum_replicas': "Maximum Replicas",
        'hpa_cpu_target': "HPA CPU Target",
        'hpa_cpu_current': "HPA CPU Current", 
        'hpa_memory_target': "HPA Memory Target",
        'hpa_memory_current': "HPA Memory Current",
        'all_hpa_info': "📊 ALL HPA INFORMATION",
        'no_hpa_found': "❌ No HPA found in this namespace.",
        'no_filtered_hpa': "❌ No HPA found matching filter '{filter}'.",
        'hpa_found': "📋 {count} HPA found.",
        'min_replicas': "Min Replicas",
        'max_replicas': "Max Replicas",
        'desired_replicas': "Desired Replicas",
        'cpu_target': "CPU Target",
        'cpu_current': "CPU Current",
        'cpu_status': "CPU Status",
        'memory_target': "Memory Target", 
        'memory_current': "Memory Current",
        'memory_status': "Memory Status",
        'status_high': "🔴 HIGH ({diff}% over)",
        'status_normal': "🟡 NORMAL",
        'status_low': "🟢 LOW",
        'running_at_max': "⚠️  Running at max replica!",
        'summary_report': "📊 SUMMARY REPORT",
        'environment': "🌐 Environment",
        'high_usage_service_count': "🔴 Number of services with high resource usage",
        'max_replica_service_count': "🚨 Number of services running at maximum replica",
        'total_hpa_service_count': "🔄 Total number of services with HPA defined",
        'recommendations': "⚠️  RECOMMENDATIONS:",
        'high_usage_recommendations': "1. For services with high resource usage:",
        'resource_requests_increase': "   - Increase resource requests values",
        'hpa_threshold_review': "   - Review HPA threshold values",
        'pod_limits_check': "   - Check pod resource limits",
        'service_replica_optimize': "   - Optimize service replica count",
        'max_replica_recommendations': "2. For services running at maximum replica:",
        'hpa_max_increase': "   - Consider increasing HPA max replica count",
        'threshold_optimize': "   - Optimize CPU/Memory target thresholds",
        'pod_efficiency_improve': "   - Improve pod resource efficiency",
        'analysis_completed': "🕒 Analysis completed",
        'resource_optimization': "💡 SERVICE-LEVEL RESOURCE OPTIMIZATION RECOMMENDATIONS",
        'optimization_needed': "🔧 SERVICES REQUIRING OPTIMIZATION ({count} services):",
        'cpu_recommendation': "💾 CPU Recommendation",
        'memory_recommendation': "🧠 Memory Recommendation",
        'current_request': "Current Request",
        'average_usage': "Average Usage", 
        'recommended_request': "Recommended Request",
        'optimal_services': "✅ SERVICES WITH OPTIMAL RESOURCE USAGE ({count} services):",
        'general_optimization': "📋 GENERAL OPTIMIZATION GUIDE:",
        'deployment_yaml_update': "1. Deployment YAML update:",
        'use_recommended_values': "   • Use the recommended request values above",
        'apply_same_values': "   • Apply same values to all pods",
        'apply_kubectl': "   • Apply with kubectl apply -f deployment.yaml",
        'example_yaml': "2. Example YAML update:",
        'monitoring': "3. Monitoring:",
        'monitor_after_change': "   • Monitor for 1-2 weeks after changes",
        'review_hpa_thresholds': "   • Also review HPA thresholds",
        'fine_tuning': "   • Do fine-tuning if necessary",
        'kubectl_failed': "❌ Kubectl command failed",
        'error_message': "Error message",
        'kubectl_not_found': "❌ kubectl command not found. Make sure kubectl is installed and in PATH.",
        'json_parse_error': "❌ JSON parse error",
        'context_changed': "✅ Context changed",
        'context_change_failed': "❌ Context could not be changed",
        'error': "Error",
        'available_contexts': "📋 Available Kubernetes Contexts:",
        'current_context': "🌐 Current context",
        'metrics_server_test': "🔍 Testing metrics server connection...",
        'metrics_server_ok': "✅ Metrics server accessible. {count} pod metrics found.",
        'metrics_server_failed': "❌ Metrics server not accessible or no pods found.",
        'analysis_interrupted': "⏹️  Analysis interrupted by user.",
        'unexpected_error': "❌ Unexpected error",
        'cores': "cores",
        'no_data': "N/A",
        'abnormal_cpu': "⚠️  Abnormal CPU value detected: {value}, limiting to 1000m",
        'abnormal_memory': "⚠️  Abnormal memory value detected: {value}",
        'parse_failed': "⚠️  Resource value could not be parsed: {value} ({error})",
        'no_usage_data': "Valid usage data not found",
        'increase_request': "Increase request value! Current usage {current}%, target {target}%",
        'can_decrease': "You can decrease request value. Current usage only {current}%",
        'optimal_usage': "Current request value is appropriate ({current}% usage)",
        'optimal_usage_downsize_disabled': "Current request value is appropriate ({current}% usage) - Downsize suggestion disabled",
        'current': "Current",
        'request': "Request",
        'recommended': "Recommended",
        'filtered': "Filtered",
        'total': "Total",
        'no_pod_info': "❌ Could not get pod information.",
        'filter_hpa': "🔍 Filter: HPAs containing '{filter}'",
        'namespace_analysis_starting': "🔍 {namespace} ANALYSIS STARTING",
        'all_namespaces_upper': "ALL NAMESPACES",
        'namespace_analysis_completed': "✅ {namespace} analysis completed",
        'example_yaml_content': """   spec:
     template:
       spec:
         containers:
         - name: app
           resources:
             requests:
               cpu: "100m"      # ← Recommended value
               memory: "128Mi"   # ← Recommended value""",
        'filter_services': "🔍 Filter: services containing '{filter}'",
        'namespace_display': "📂 Namespace"
    },
    'tr': {
        'analyzing_pods': "🔍 Pod kullanım analizi başlatılıyor...",
        'context': "🌐 Kubernetes Context",
        'cluster': "🏗️  Cluster", 
        'namespace': "📊 Namespace",
        'all_namespaces': "Tüm namespace'ler",
        'pod_filter': "🔍 Pod Filter: '{filter}' içeren pod'lar",
        'separator': "=" * 80,
        'getting_metrics': "📈 Pod metrics alınıyor...",
        'getting_hpa': "🔄 HPA bilgileri alınıyor...",
        'total_pods_found': "📋 Toplam {count} pod bulundu.",
        'filter_applied': "🔍 Filter uygulandı: {total} pod'dan {filtered} pod seçildi",
        'filtered_pods_found': "📋 {type} {count} pod bulundu.",
        'high_usage_services': "🚨 YÜKSEK KAYNAK KULLANIMI OLAN SERVİSLER:",
        'pod_count': "Pod Sayısı",
        'high_usage_pod_count': "Yüksek Kullanım Olan Pod Sayısı",
        'total_cpu_request': "Toplam CPU Request",
        'total_memory_request': "Toplam Memory Request", 
        'max_cpu_usage': "Max CPU Usage",
        'max_memory_usage': "Max Memory Usage",
        'problem_pods': "Problemli Pod'lar",
        'max_replica_services': "🚨 MAXIMUM REPLICA SAYISINDA ÇALIŞAN SERVİSLER:",
        'current_replicas': "Mevcut Replicas",
        'maximum_replicas': "Maximum Replicas",
        'hpa_cpu_target': "HPA CPU Target",
        'hpa_cpu_current': "HPA CPU Current",
        'hpa_memory_target': "HPA Memory Target", 
        'hpa_memory_current': "HPA Memory Current",
        'all_hpa_info': "📊 TÜM HPA BİLGİLERİ",
        'no_hpa_found': "❌ Bu namespace'de HPA bulunamadı.",
        'no_filtered_hpa': "❌ '{filter}' filtresi ile eşleşen HPA bulunamadı.",
        'hpa_found': "📋 {count} HPA bulundu.",
        'min_replicas': "Min Replicas",
        'max_replicas': "Max Replicas",
        'desired_replicas': "Desired Replicas",
        'cpu_target': "CPU Target",
        'cpu_current': "CPU Current",
        'cpu_status': "CPU Status",
        'memory_target': "Memory Target",
        'memory_current': "Memory Current", 
        'memory_status': "Memory Status",
        'status_high': "🔴 YÜKSEK ({diff}% fazla)",
        'status_normal': "🟡 NORMAL",
        'status_low': "🟢 DÜŞÜK",
        'running_at_max': "⚠️  Max replica'da çalışıyor!",
        'summary_report': "📊 ÖZET RAPOR",
        'environment': "🌐 Environment",
        'high_usage_service_count': "🔴 Yüksek kaynak kullanımı olan servis sayısı",
        'max_replica_service_count': "🚨 Maximum replica'da çalışan servis sayısı",
        'total_hpa_service_count': "🔄 Toplam HPA tanımlı servis sayısı",
        'recommendations': "⚠️  ÖNERİLER:",
        'high_usage_recommendations': "1. Yüksek kaynak kullanımı olan servisler için:",
        'resource_requests_increase': "   - Resource requests değerlerini artırın",
        'hpa_threshold_review': "   - HPA threshold değerlerini gözden geçirin",
        'pod_limits_check': "   - Pod resource limits kontrol edin",
        'service_replica_optimize': "   - Servis replica sayısını optimize edin",
        'max_replica_recommendations': "2. Maximum replica'da çalışan servisler için:",
        'hpa_max_increase': "   - HPA max replica sayısını artırmayı değerlendirin",
        'threshold_optimize': "   - CPU/Memory target threshold'larını optimize edin",
        'pod_efficiency_improve': "   - Pod resource efficiency'yi artırın",
        'analysis_completed': "🕒 Analiz tamamlandı",
        'resource_optimization': "💡 SERVİS BAZINDA KAYNAK OPTİMİZASYON ÖNERİLERİ",
        'optimization_needed': "🔧 OPTİMİZASYON GEREKLİ SERVİSLER ({count} servis):",
        'cpu_recommendation': "💾 CPU Önerisi",
        'memory_recommendation': "🧠 Memory Önerisi",
        'current_request': "Mevcut Request",
        'average_usage': "Ortalama Kullanım",
        'recommended_request': "Önerilen Request",
        'optimal_services': "✅ OPTİMAL KAYNAK KULLANAN SERVİSLER ({count} servis):",
        'general_optimization': "📋 GENEL OPTİMİZASYON REHBERİ:",
        'deployment_yaml_update': "1. Deployment YAML güncelleme:",
        'use_recommended_values': "   • Yukarıdaki önerilen request değerlerini kullanın",
        'apply_same_values': "   • Tüm pod'lar için aynı değerleri uygulayın",
        'apply_kubectl': "   • kubectl apply -f deployment.yaml ile uygulayın",
        'example_yaml': "2. Örnek YAML güncellemesi:",
        'monitoring': "3. Monitoring:",
        'monitor_after_change': "   • Değişiklik sonrası 1-2 hafta izleyin",
        'review_hpa_thresholds': "   • HPA threshold'larını da gözden geçirin",
        'fine_tuning': "   • Gerekirse fine-tuning yapın",
        'kubectl_failed': "❌ Kubectl komutu başarısız",
        'error_message': "Hata mesajı",
        'kubectl_not_found': "❌ kubectl komutu bulunamadı. Kubectl'in yüklü ve PATH'de olduğundan emin olun.",
        'json_parse_error': "❌ JSON parse hatası",
        'context_changed': "✅ Context değiştirildi",
        'context_change_failed': "❌ Context değiştirilemedi",
        'error': "Hata",
        'available_contexts': "📋 Mevcut Kubernetes Context'leri:",
        'current_context': "🌐 Şu anki context",
        'metrics_server_test': "🔍 Metrics server bağlantısı test ediliyor...",
        'metrics_server_ok': "✅ Metrics server erişilebilir. {count} pod metrics bulundu.",
        'metrics_server_failed': "❌ Metrics server erişilemiyor veya pod bulunamadı.",
        'analysis_interrupted': "⏹️  Analiz kullanıcı tarafından durduruldu.",
        'unexpected_error': "❌ Beklenmeyen hata",
        'cores': "cores",
        'no_data': "N/A",
        'abnormal_cpu': "⚠️  Anormal CPU değeri tespit edildi: {value}, 1000m olarak sınırlandırılıyor",
        'abnormal_memory': "⚠️  Anormal memory değeri tespit edildi: {value}",
        'parse_failed': "⚠️  Resource değeri parse edilemedi: {value} ({error})",
        'no_usage_data': "Geçerli kullanım verisi bulunamadı",
        'increase_request': "Request değerini artırın! Mevcut kullanım %{current}, hedef %{target}",
        'can_decrease': "Request değerini azaltabilirsiniz. Mevcut kullanım sadece %{current}",
        'optimal_usage': "Mevcut request değeri uygun (%{current} kullanım)",
        'optimal_usage_downsize_disabled': "Mevcut request değeri uygun (%{current} kullanım) - Azaltma önerisi devre dışı",
        'current': "Mevcut",
        'request': "Request",
        'recommended': "Önerilen",
        'filtered': "Filtrelenmiş",
        'total': "Toplam",
        'no_pod_info': "❌ Pod bilgisi alınamadı.",
        'filter_hpa': "🔍 Filter: '{filter}' içeren HPA'lar",
        'namespace_analysis_starting': "🔍 {namespace} ANALİZİ BAŞLIYOR",
        'all_namespaces_upper': "TÜM NAMESPACE'LER",
        'namespace_analysis_completed': "✅ {namespace} analizi tamamlandı",
        'example_yaml_content': """   spec:
     template:
       spec:
         containers:
         - name: app
           resources:
             requests:
               cpu: "100m"      # ← Önerilen değer
               memory: "128Mi"   # ← Önerilen değer""",
        'filter_services': "🔍 Filter: '{filter}' içeren servisler",
        'namespace_display': "📂 Namespace"
    }
}

class PodUsageAnalyzer:
    def __init__(self, namespace: str = None, show_all_hpa: bool = False, filter_pods: str = None, 
                 suggest_downsize: bool = False, language: str = 'en'):
        self.namespace = namespace
        self.namespace_flag = f"-n {namespace}" if namespace else "--all-namespaces"
        self.show_all_hpa = show_all_hpa
        self.filter_pods = filter_pods
        self.suggest_downsize = suggest_downsize
        self.language = language
        self.texts = LANGUAGES.get(language, LANGUAGES['en'])  # Default to English if language not found
        
    def get_text(self, key: str, **kwargs) -> str:
        """Get localized text with optional formatting"""
        text = self.texts.get(key, key)
        if kwargs:
            return text.format(**kwargs)
        return text
        
    def run_kubectl_command(self, command: str) -> str:
        """Kubectl komutunu çalıştırır ve sonucu döndürür"""
        try:
            full_command = f"kubectl {command}"
            result = subprocess.run(
                full_command.split(), 
                capture_output=True, 
                text=True, 
                check=True
            )
            return result.stdout
        except subprocess.CalledProcessError as e:
            print(f"{self.get_text('kubectl_failed')}: {e}")
            print(f"{self.get_text('error_message')}: {e.stderr}")
            return ""
        except FileNotFoundError:
            print(self.get_text('kubectl_not_found'))
            sys.exit(1)

    def get_pods_info(self) -> List[Dict]:
        """Pod bilgilerini JSON formatında alır"""
        command = f"get pods {self.namespace_flag} -o json"
        output = self.run_kubectl_command(command)
        
        if not output:
            return []
            
        try:
            data = json.loads(output)
            return data.get('items', [])
        except json.JSONDecodeError as e:
            print(f"{self.get_text('json_parse_error')}: {e}")
            return []

    def get_pod_metrics(self) -> Dict:
        """Pod metrics bilgilerini alır (metrics-server gerekli)"""
        command = f"top pods {self.namespace_flag} --no-headers"
        output = self.run_kubectl_command(command)
        
        metrics = {}
        if output:
            for line in output.strip().split('\n'):
                if line.strip():
                    parts = line.split()
                    if len(parts) >= 3:
                        # Namespace varsa
                        if self.namespace is None and len(parts) >= 4:
                            namespace = parts[0]
                            pod_name = parts[1]
                            cpu = parts[2]
                            memory = parts[3]
                        else:
                            pod_name = parts[0]
                            cpu = parts[1]
                            memory = parts[2]
                            namespace = self.namespace or 'default'
                        
                        metrics[f"{namespace}/{pod_name}"] = {
                            'cpu': cpu,
                            'memory': memory
                        }
        
        return metrics

    def get_hpa_info(self) -> Dict:
        """Horizontal Pod Autoscaler bilgilerini alır"""
        command = f"get hpa {self.namespace_flag} -o json"
        output = self.run_kubectl_command(command)
        
        hpa_info = {}
        if output:
            try:
                data = json.loads(output)
                for hpa in data.get('items', []):
                    name = hpa['metadata']['name']
                    namespace = hpa['metadata']['namespace']
                    spec = hpa['spec']
                    status = hpa.get('status', {})
                    
                    # Target metrics parse et
                    target_cpu = None
                    target_memory = None
                    current_cpu = None
                    current_memory = None
                    
                    # Spec'den target değerleri al
                    metrics = spec.get('metrics', []) or []
                    for metric in metrics:
                        if metric and metric.get('type') == 'Resource':
                            resource = metric.get('resource', {}) or {}
                            resource_name = resource.get('name')
                            target = resource.get('target', {}) or {}
                            
                            if resource_name == 'cpu':
                                target_cpu = target.get('averageUtilization')
                            elif resource_name == 'memory':
                                target_memory = target.get('averageUtilization')
                    
                    # Status'den current değerleri al
                    current_metrics = status.get('currentMetrics', []) or []
                    for metric in current_metrics:
                        if metric and metric.get('type') == 'Resource':
                            resource = metric.get('resource', {}) or {}
                            resource_name = resource.get('name')
                            current = resource.get('current', {}) or {}
                            
                            if resource_name == 'cpu':
                                current_cpu = current.get('averageUtilization')
                            elif resource_name == 'memory':
                                current_memory = current.get('averageUtilization')
                    
                    hpa_info[f"{namespace}/{name}"] = {
                        'min_replicas': spec.get('minReplicas', 1),
                        'max_replicas': spec.get('maxReplicas', 1),
                        'current_replicas': status.get('currentReplicas', 0),
                        'desired_replicas': status.get('desiredReplicas', 0),
                        'target_cpu': target_cpu,
                        'target_memory': target_memory,
                        'current_cpu': current_cpu,
                        'current_memory': current_memory,
                        # Backward compatibility için eski field'lar
                        'target_cpu_old': spec.get('targetCPUUtilizationPercentage'),
                        'current_cpu_old': status.get('currentCPUUtilizationPercentage')
                    }
            except json.JSONDecodeError:
                pass
                
        return hpa_info

    def parse_resource_value(self, value: str, resource_type: str) -> float:
        """Kubernetes resource değerlerini parse eder"""
        if not value:
            return 0.0
            
        try:
            # CPU değerleri (m = milli-cores)
            if resource_type == 'cpu':
                if value.endswith('m'):
                    cpu_value = float(value[:-1])
                    # Çok büyük değerleri sınırla (muhtemelen hatalı veri)
                    if cpu_value > 1000000:  # 1 milyon milli-core'dan büyükse
                        print(self.get_text('abnormal_cpu', value=value))
                        return 1.0  # 1 core olarak sınırla
                    return cpu_value / 1000.0  # milli-cores to cores
                else:
                    return float(value)
            
            # Memory değerleri
            elif resource_type == 'memory':
                multipliers = {
                    'Ki': 1024,
                    'Mi': 1024**2,
                    'Gi': 1024**3,
                    'Ti': 1024**4,
                    'K': 1000,
                    'M': 1000**2,
                    'G': 1000**3,
                    'T': 1000**4
                }
                
                for suffix, multiplier in multipliers.items():
                    if value.endswith(suffix):
                        mem_value = float(value[:-len(suffix)])
                        # Çok büyük değerleri sınırla
                        if mem_value > 1000000:  # 1TB'den büyükse
                            print(self.get_text('abnormal_memory', value=value))
                            return 0.0
                        return mem_value * multiplier
                
                # Suffix yoksa bytes olarak kabul et
                raw_value = float(value)
                if raw_value > 1000000000000:  # 1TB'den büyükse
                    print(self.get_text('abnormal_memory', value=value))
                    return 0.0
                return raw_value
        
        except ValueError as e:
            print(self.get_text('parse_failed', value=value, error=e))
            return 0.0
        
        return 0.0

    def format_memory(self, bytes_value: float) -> str:
        """Memory değerini okunabilir formatta gösterir"""
        if bytes_value >= 1024**3:
            return f"{bytes_value / (1024**3):.2f}Gi"
        elif bytes_value >= 1024**2:
            return f"{bytes_value / (1024**2):.2f}Mi"
        elif bytes_value >= 1024:
            return f"{bytes_value / 1024:.2f}Ki"
        else:
            return f"{bytes_value:.0f}B"

    def set_context(self, context: str = None) -> bool:
        """Kubernetes context'ini değiştirir"""
        if not context:
            return True  # Context değişikliği yok
            
        try:
            result = subprocess.run(
                ["kubectl", "config", "use-context", context], 
                capture_output=True, 
                text=True, 
                check=True
            )
            print(f"{self.get_text('context_changed')}: {context}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"{self.get_text('context_change_failed')}: {context}")
            print(f"{self.get_text('error')}: {e.stderr}")
            return False

    def get_current_context(self) -> tuple:
        """Mevcut Kubernetes context bilgilerini alır"""
        try:
            # Current context
            result = subprocess.run(
                ["kubectl", "config", "current-context"], 
                capture_output=True, 
                text=True, 
                check=True
            )
            current_context = result.stdout.strip()
            
            # Context details
            result = subprocess.run(
                ["kubectl", "config", "get-contexts", current_context, "--no-headers"], 
                capture_output=True, 
                text=True, 
                check=True
            )
            context_details = result.stdout.strip().split()
            cluster = context_details[2] if len(context_details) > 2 else "unknown"
            
            return current_context, cluster
        except subprocess.CalledProcessError:
            return "unknown", "unknown"

    def list_available_contexts(self) -> List[str]:
        """Mevcut context'leri listeler"""
        try:
            result = subprocess.run(
                ["kubectl", "config", "get-contexts", "-o", "name"], 
                capture_output=True, 
                text=True, 
                check=True
            )
            contexts = result.stdout.strip().split('\n')
            return [ctx.strip() for ctx in contexts if ctx.strip()]
        except subprocess.CalledProcessError:
            return []

    def should_include_pod(self, pod_name: str) -> bool:
        """Pod'un filtreye uyup uymadığını kontrol eder"""
        if not self.filter_pods:
            return True
        return self.filter_pods.lower() in pod_name.lower()

    def extract_service_name(self, pod_name: str) -> str:
        """Pod isminden service ismini çıkarır (deployment hash'ini kaldırır)"""
        # Kubernetes deployment pattern'i: service-name-hash-randomid
        # Örnek: payment-provider-test-58d9cdf678-n28vv -> payment-provider-test
        
        parts = pod_name.split('-')
        if len(parts) < 3:
            return pod_name
            
        # Son iki kısmı kaldır (hash ve random id)
        # Hash genellikle 10 karakter, random id 5 karakter
        if len(parts[-1]) == 5 and len(parts[-2]) == 10:
            return '-'.join(parts[:-2])
        elif len(parts[-1]) == 5:  # Sadece random id varsa
            return '-'.join(parts[:-1])
        else:
            return pod_name

    def analyze_pod_usage(self):
        """Ana analiz fonksiyonu"""
        # Context bilgilerini al
        current_context, cluster = self.get_current_context()
        
        print(self.get_text('analyzing_pods'))
        print(f"{self.get_text('context')}: {current_context}")
        print(f"{self.get_text('cluster')}: {cluster}")
        print(f"{self.get_text('namespace')}: {self.namespace or self.get_text('all_namespaces')}")
        if self.filter_pods:
            print(self.get_text('pod_filter', filter=self.filter_pods))
        print(self.get_text('separator'))
        
        # Pod bilgilerini al
        pods = self.get_pods_info()
        if not pods:
            print(self.get_text('no_pod_info'))
            return
            
        # Metrics bilgilerini al
        print(self.get_text('getting_metrics'))
        metrics = self.get_pod_metrics()
        
        # HPA bilgilerini al
        print(self.get_text('getting_hpa'))
        hpa_info = self.get_hpa_info()
        
        # Deployment ve ReplicaSet bilgilerini al
        deployment_replicas = self.get_deployment_replicas()
        
        print(f"\n{self.get_text('total_pods_found', count=len(pods))}\n")
        
        # Pod filtreleme uygula
        if self.filter_pods:
            original_count = len(pods)
            pods = [pod for pod in pods if self.should_include_pod(pod['metadata']['name'])]
            filtered_count = len(pods)
            print(self.get_text('filter_applied', total=original_count, filtered=filtered_count))
            
        filter_type = self.get_text('filtered') if self.filter_pods else self.get_text('total')
        print(f"\n{self.get_text('filtered_pods_found', type=filter_type, count=len(pods))}\n")

        # Analiz sonuçları - Service bazında grupla
        service_usage = {}
        max_replica_services = []
        
        # Pod'ları service'lere göre grupla
        for pod in pods:
            pod_name = pod['metadata']['name']
            namespace = pod['metadata']['namespace']
            pod_key = f"{namespace}/{pod_name}"
            
            # Service ismini pod isminden çıkar (deployment hash'ini kaldır)
            service_name = self.extract_service_name(pod_name)
            service_key = f"{namespace}/{service_name}"
            
            # Resource requests ve limits
            requests = self.get_pod_resources(pod, 'requests')
            limits = self.get_pod_resources(pod, 'limits')
            
            # Current metrics
            current_metrics = metrics.get(pod_key, {})
            
            # Usage analizi
            usage_analysis = self.analyze_resource_usage(
                requests, limits, current_metrics
            )
            
            # Service bazında biriktir
            if service_key not in service_usage:
                service_usage[service_key] = {
                    'pods': [],
                    'total_pods': 0,
                    'high_usage_pods': 0,
                    'total_cpu_request': 0,
                    'total_memory_request': 0,
                    'avg_cpu_usage': 0,
                    'avg_memory_usage': 0,
                    'max_cpu_usage': 0,
                    'max_memory_usage': 0,
                    'has_high_usage': False
                }
            
            service_data = service_usage[service_key]
            service_data['pods'].append({
                'name': pod_name,
                'analysis': usage_analysis
            })
            service_data['total_pods'] += 1
            service_data['total_cpu_request'] += usage_analysis['cpu_request']
            service_data['total_memory_request'] += usage_analysis['memory_request']
            
            if usage_analysis['high_usage']:
                service_data['high_usage_pods'] += 1
                service_data['has_high_usage'] = True
            
            # CPU ve Memory usage'ları topla
            if usage_analysis['cpu_usage_percent'] > 0:
                service_data['max_cpu_usage'] = max(service_data['max_cpu_usage'], usage_analysis['cpu_usage_percent'])
            if usage_analysis['memory_usage_percent'] > 0:
                service_data['max_memory_usage'] = max(service_data['max_memory_usage'], usage_analysis['memory_usage_percent'])
        
        # High usage olan servisleri filtrele ve göster
        high_usage_services = [service for service, data in service_usage.items() if data['has_high_usage']]
        
        print(self.get_text('high_usage_services'))
        print("-" * 80)
        
        for service_key in sorted(high_usage_services):
            service_data = service_usage[service_key]
            
            print(f"\n🔴 {service_key}")
            print(f"   {self.get_text('pod_count')}: {service_data['total_pods']}")
            print(f"   {self.get_text('high_usage_pod_count')}: {service_data['high_usage_pods']}")
            print(f"   {self.get_text('total_cpu_request')}: {service_data['total_cpu_request']:.3f} {self.get_text('cores')}")
            print(f"   {self.get_text('total_memory_request')}: {self.format_memory(service_data['total_memory_request'])}")
            print(f"   {self.get_text('max_cpu_usage')}: {service_data['max_cpu_usage']:.1f}%")
            print(f"   {self.get_text('max_memory_usage')}: {service_data['max_memory_usage']:.1f}%")
            
            # En problemli pod'ları göster
            problem_pods = [pod for pod in service_data['pods'] if pod['analysis']['high_usage']]
            if problem_pods:
                print(f"   {self.get_text('problem_pods')}:")
                for pod in problem_pods[:3]:  # En fazla 3 pod göster
                    analysis = pod['analysis']
                    print(f"     - {pod['name']}: CPU {analysis['cpu_usage_percent']:.1f}%, Memory {analysis['memory_usage_percent']:.1f}%")
        
        # Maximum replica'da çalışan servisler
        print(f"\n\n{self.get_text('max_replica_services')}")
        print("-" * 80)
        
        # Deployment'ların replica durumunu kontrol et
        for deployment_name, replica_info in deployment_replicas.items():
            # Deployment filtreleme uygula
            if self.filter_pods:
                deployment_short_name = deployment_name.split('/')[-1]  # namespace kısmını çıkar
                if not self.should_include_pod(deployment_short_name):
                    continue
                    
            if replica_info['current'] == replica_info['max_from_hpa']:
                max_replica_services.append(deployment_name)
                print(f"\n🔴 {deployment_name}")
                print(f"   {self.get_text('current_replicas')}: {replica_info['current']}")
                print(f"   {self.get_text('maximum_replicas')}: {replica_info['max_from_hpa']}")
                
                # Bu deployment'a ait HPA bilgilerini göster
                hpa_key = deployment_name
                if hpa_key in hpa_info:
                    hpa = hpa_info[hpa_key]
                    # CPU bilgileri
                    cpu_target = hpa.get('target_cpu') or hpa.get('target_cpu_old')
                    cpu_current = hpa.get('current_cpu') or hpa.get('current_cpu_old')
                    
                    if cpu_target is not None:
                        print(f"   {self.get_text('hpa_cpu_target')}: {cpu_target}%")
                    if cpu_current is not None:
                        print(f"   {self.get_text('hpa_cpu_current')}: {cpu_current}%")
                    
                    # Memory bilgileri
                    memory_target = hpa.get('target_memory')
                    memory_current = hpa.get('current_memory')
                    
                    if memory_target is not None:
                        print(f"   {self.get_text('hpa_memory_target')}: {memory_target}%")
                    if memory_current is not None:
                        print(f"   {self.get_text('hpa_memory_current')}: {memory_current}%")
        
        # Tüm HPA bilgilerini göster (eğer istenmişse)
        if self.show_all_hpa:
            self.print_all_hpa_info(hpa_info, deployment_replicas)
        
        # Özet rapor
        self.print_summary_report(high_usage_services, max_replica_services, hpa_info, service_usage)

    def get_pod_resources(self, pod: Dict, resource_type: str) -> Dict:
        """Pod'un resource requests/limits bilgilerini alır"""
        resources = {'cpu': 0.0, 'memory': 0.0}
        
        containers = pod['spec'].get('containers', [])
        for container in containers:
            container_resources = container.get('resources', {}).get(resource_type, {})
            
            if 'cpu' in container_resources:
                resources['cpu'] += self.parse_resource_value(
                    container_resources['cpu'], 'cpu'
                )
            
            if 'memory' in container_resources:
                resources['memory'] += self.parse_resource_value(
                    container_resources['memory'], 'memory'
                )
        
        return resources

    def analyze_resource_usage(self, requests: Dict, limits: Dict, 
                             current_metrics: Dict) -> Dict:
        """Resource kullanım analizi yapar"""
        analysis = {
            'high_usage': False,
            'cpu_request': requests['cpu'],
            'memory_request': requests['memory'],
            'cpu_current': current_metrics.get('cpu', 'N/A'),
            'memory_current': current_metrics.get('memory', 'N/A'),
            'cpu_usage_percent': 0.0,
            'memory_usage_percent': 0.0,
            'cpu_recommendation': None,
            'memory_recommendation': None
        }
        
        # CPU usage percentage ve tavsiyeleri
        if requests['cpu'] > 0 and current_metrics.get('cpu'):
            try:
                current_cpu = self.parse_resource_value(
                    current_metrics['cpu'], 'cpu'
                )
                analysis['cpu_usage_percent'] = (current_cpu / requests['cpu']) * 100
                
                # CPU tavsiyesi hesapla
                analysis['cpu_recommendation'] = self.calculate_resource_recommendations(
                    current_cpu, requests['cpu'], threshold=70.0, resource_type='cpu'
                )
                
                if analysis['cpu_usage_percent'] > 80:
                    analysis['high_usage'] = True
            except:
                pass
        
        # Memory usage percentage ve tavsiyeleri
        if requests['memory'] > 0 and current_metrics.get('memory'):
            try:
                current_memory = self.parse_resource_value(
                    current_metrics['memory'], 'memory'
                )
                analysis['memory_usage_percent'] = (current_memory / requests['memory']) * 100
                
                # Memory tavsiyesi hesapla
                analysis['memory_recommendation'] = self.calculate_resource_recommendations(
                    current_memory, requests['memory'], threshold=70.0, resource_type='memory'
                )
                
                if analysis['memory_usage_percent'] > 80:
                    analysis['high_usage'] = True
            except:
                pass
        
        return analysis

    def calculate_resource_recommendations(self, current_usage: float, 
                                         requested: float, threshold: float = 70.0, resource_type: str = 'cpu') -> Dict:
        """
        Kaynak kullanım önerilerini hesaplar
        
        Args:
            current_usage: Şu anki kullanım miktarı (bytes veya cores)
            requested: Request edilen miktar (bytes veya cores)
            threshold: Eşik değeri yüzdesi (varsayılan %70)
        
        Returns:
            Dict: Öneriler ve hesaplamalar içeren sözlük
        """
        if requested <= 0 or current_usage <= 0:
            return {
                'recommended_request': requested,
                'current_usage_percent': 0,
                'recommendation': "Geçerli kullanım verisi bulunamadı",
                'action': "none"
            }
        
        # Mevcut kullanım yüzdesi
        current_usage_percent = (current_usage / requested) * 100
        
        # Önerilen request hesaplama
        # Eğer kullanım threshold'dan yüksekse, kullanımın threshold'a denk gelecek şekilde request artır
        if current_usage_percent > threshold:
            # Mevcut kullanım, hedef threshold'da olacak şekilde request hesapla
            recommended_request = current_usage / (threshold / 100)
            
            # %20 güvenlik marjı ekle
            recommended_request *= 1.2
            
            # Standart Kubernetes değerlerine yuvarla
            if resource_type == 'cpu':
                recommended_request = self.round_cpu_recommendation(recommended_request)
            else:  # memory
                recommended_request = self.round_memory_recommendation(recommended_request)
            
            action = "increase"
            recommendation = self.get_text('increase_request', current=f"{current_usage_percent:.1f}", target=f"{threshold}")
            
        elif self.suggest_downsize and current_usage_percent < (threshold * 0.5):  # %35'ten düşükse (threshold %70 ise)
            # Kullanım çok düşük, kaynak israfı var (sadece flag aktifse)
            recommended_request = current_usage / (threshold * 0.7 / 100)  # %49 seviyesinde olacak şekilde ayarla
            
            # Standart Kubernetes değerlerine yuvarla
            if resource_type == 'cpu':
                recommended_request = self.round_cpu_recommendation(recommended_request)
            else:  # memory
                recommended_request = self.round_memory_recommendation(recommended_request)
            
            action = "decrease"
            recommendation = self.get_text('can_decrease', current=f"{current_usage_percent:.1f}")
            
        else:
            # Kullanım optimal aralıkta veya azaltma önerisi kapalı
            recommended_request = requested
            action = "optimal"
            if current_usage_percent < (threshold * 0.5) and not self.suggest_downsize:
                recommendation = self.get_text('optimal_usage_downsize_disabled', current=f"{current_usage_percent:.1f}")
            else:
                recommendation = self.get_text('optimal_usage', current=f"{current_usage_percent:.1f}")
        
        return {
            'recommended_request': recommended_request,
            'current_usage_percent': current_usage_percent,
            'recommendation': recommendation,
            'action': action,
            'efficiency_score': min(100, (threshold / max(current_usage_percent, 1)) * 100) if current_usage_percent > threshold else 100
        }

    def format_resource_recommendation(self, resource_type: str, current_usage: float, 
                                     requested: float, recommended: float) -> str:
        """Kaynak önerilerini formatlı string olarak döndürür"""
        if resource_type == 'cpu':
            current_str = f"{current_usage:.3f} cores"
            requested_str = f"{requested:.3f} cores"  
            recommended_str = f"{recommended:.3f} cores"
        else:  # memory
            current_str = self.format_memory(current_usage)
            requested_str = self.format_memory(requested)
            recommended_str = self.format_memory(recommended)
        
        return f"{self.get_text('current')}: {current_str}, {self.get_text('request')}: {requested_str}, {self.get_text('recommended')}: {recommended_str}"

    def round_cpu_recommendation(self, cpu_cores: float) -> float:
        """CPU önerisini Kubernetes standart değerlerine yuvarlar"""
        # CPU cores to millicores
        millicores = cpu_cores * 1000
        
        # Standart CPU değerleri (millicores)
        cpu_standards = [
            10, 25, 50, 100, 150, 200, 250, 300, 400, 500, 
            750, 1000, 1500, 2000, 3000, 4000, 6000, 8000, 12000, 16000
        ]
        
        # %10 tolerans ile en yakın standart değeri bul
        # Eğer hesaplanan değer standart değerin %10'u içindeyse, o standart değeri kullan
        for standard in cpu_standards:
            if millicores <= standard * 1.1:  # %10 tolerans
                return standard / 1000.0
        
        # Hiçbiri uygun değilse en büyük standart değeri döndür
        return max(cpu_standards) / 1000.0

    def round_memory_recommendation(self, memory_bytes: float) -> float:
        """Memory önerisini Kubernetes standart değerlerine yuvarlar"""
        # Memory standart değerleri (bytes)
        memory_standards = [
            64 * 1024**2,    # 64Mi
            128 * 1024**2,   # 128Mi
            256 * 1024**2,   # 256Mi
            512 * 1024**2,   # 512Mi
            1 * 1024**3,     # 1Gi
            2 * 1024**3,     # 2Gi
            4 * 1024**3,     # 4Gi
            8 * 1024**3,     # 8Gi
            16 * 1024**3,    # 16Gi
            32 * 1024**3,    # 32Gi
        ]
        
        # %10 tolerans ile en yakın standart değeri bul
        # Eğer hesaplanan değer standart değerin %10'u içindeyse, o standart değeri kullan
        for standard in memory_standards:
            if memory_bytes <= standard * 1.1:  # %10 tolerans
                return standard
        
        # Hiçbiri uygun değilse en büyük standart değeri döndür
        return max(memory_standards)

    def get_deployment_replicas(self) -> Dict:
        """Deployment replica bilgilerini alır"""
        command = f"get deployments {self.namespace_flag} -o json"
        output = self.run_kubectl_command(command)
        
        deployments = {}
        if output:
            try:
                data = json.loads(output)
                for deployment in data.get('items', []):
                    name = deployment['metadata']['name']
                    namespace = deployment['metadata']['namespace']
                    deployment_key = f"{namespace}/{name}"
                    
                    spec = deployment['spec']
                    status = deployment.get('status', {})
                    
                    deployments[deployment_key] = {
                        'desired': spec.get('replicas', 1),
                        'current': status.get('replicas', 0),
                        'ready': status.get('readyReplicas', 0),
                        'available': status.get('availableReplicas', 0),
                        'max_from_hpa': spec.get('replicas', 1)  # HPA ile güncellenecek
                    }
            except json.JSONDecodeError:
                pass
        
        # HPA bilgileri ile max replica sayılarını güncelle
        hpa_info = self.get_hpa_info()
        for hpa_key, hpa_data in hpa_info.items():
            if hpa_key in deployments:
                deployments[hpa_key]['max_from_hpa'] = hpa_data['max_replicas']
        
        return deployments

    def print_all_hpa_info(self, hpa_info: Dict, deployment_replicas: Dict):
        """Tüm HPA bilgilerini detaylı olarak gösterir"""
        print(f"\n\n{self.get_text('all_hpa_info')}")
        if self.filter_pods:
            print(self.get_text('filter_hpa', filter=self.filter_pods))
        print("=" * 80)
        
        if not hpa_info:
            print(self.get_text('no_hpa_found'))
            return
            
        # HPA'ları filtreleme uygula
        filtered_hpas = {}
        for hpa_name, hpa_data in hpa_info.items():
            if self.filter_pods:
                hpa_short_name = hpa_name.split('/')[-1]  # namespace kısmını çıkar
                if not self.should_include_pod(hpa_short_name):
                    continue
            filtered_hpas[hpa_name] = hpa_data
            
        if not filtered_hpas:
            print(self.get_text('no_filtered_hpa', filter=self.filter_pods))
            return
            
        print(f"{self.get_text('hpa_found', count=len(filtered_hpas))}\n")
            
        # HPA'ları alfabetik sırala
        sorted_hpas = sorted(filtered_hpas.items())
        
        for hpa_name, hpa_data in sorted_hpas:
            print(f"\n🔄 {hpa_name}")
            
            # Replica bilgileri
            min_replicas = hpa_data.get('min_replicas', self.get_text('no_data'))
            max_replicas = hpa_data.get('max_replicas', self.get_text('no_data'))
            current_replicas = hpa_data.get('current_replicas', self.get_text('no_data'))
            desired_replicas = hpa_data.get('desired_replicas', self.get_text('no_data'))
            
            print(f"   {self.get_text('min_replicas')}: {min_replicas}")
            print(f"   {self.get_text('max_replicas')}: {max_replicas}")
            print(f"   {self.get_text('current_replicas')}: {current_replicas}")
            print(f"   {self.get_text('desired_replicas')}: {desired_replicas}")
            
            # CPU Metrics
            cpu_target = hpa_data.get('target_cpu') or hpa_data.get('target_cpu_old')
            cpu_current = hpa_data.get('current_cpu') or hpa_data.get('current_cpu_old')
            
            if cpu_target is not None or cpu_current is not None:
                print(f"   {self.get_text('cpu_target')}: {cpu_target}%" if cpu_target is not None else f"   {self.get_text('cpu_target')}: {self.get_text('no_data')}")
                print(f"   {self.get_text('cpu_current')}: {cpu_current}%" if cpu_current is not None else f"   {self.get_text('cpu_current')}: {self.get_text('no_data')}")
                
                # CPU utilization durumu
                if cpu_target and cpu_current:
                    if cpu_current > cpu_target:
                        status = self.get_text('status_high', diff=cpu_current - cpu_target)
                    elif cpu_current > cpu_target * 0.8:
                        status = self.get_text('status_normal')
                    else:
                        status = self.get_text('status_low')
                    print(f"   {self.get_text('cpu_status')}: {status}")
            
            # Memory Metrics
            memory_target = hpa_data.get('target_memory')
            memory_current = hpa_data.get('current_memory')
            
            if memory_target is not None or memory_current is not None:
                print(f"   {self.get_text('memory_target')}: {memory_target}%" if memory_target is not None else f"   {self.get_text('memory_target')}: {self.get_text('no_data')}")
                print(f"   {self.get_text('memory_current')}: {memory_current}%" if memory_current is not None else f"   {self.get_text('memory_current')}: {self.get_text('no_data')}")
                
                # Memory utilization durumu
                if memory_target and memory_current:
                    if memory_current > memory_target:
                        status = self.get_text('status_high', diff=memory_current - memory_target)
                    elif memory_current > memory_target * 0.8:
                        status = self.get_text('status_normal')
                    else:
                        status = self.get_text('status_low')
                    print(f"   {self.get_text('memory_status')}: {status}")
            
            # Deployment replica durumu
            if hpa_name in deployment_replicas:
                dep_info = deployment_replicas[hpa_name]
                if dep_info['current'] == dep_info['max_from_hpa']:
                    print(f"   {self.get_text('running_at_max')}")

    def print_summary_report(self, high_usage_services: List, 
                           max_replica_services: List, hpa_info: Dict, service_usage: Dict):
        """Özet rapor yazdırır"""
        current_context, cluster = self.get_current_context()
        
        print(f"\n\n{self.get_text('summary_report')}")
        print("=" * 80)
        print(f"{self.get_text('environment')}: {current_context}")
        print(f"{self.get_text('cluster')}: {cluster}")
        print(f"{self.get_text('namespace_display')}: {self.namespace or self.get_text('all_namespaces')}")
        if self.filter_pods:
            print(self.get_text('filter_services', filter=self.filter_pods))
        
        print(f"{self.get_text('high_usage_service_count')}: {len(high_usage_services)}")
        print(f"{self.get_text('max_replica_service_count')}: {len(max_replica_services)}")
        print(f"{self.get_text('total_hpa_service_count')}: {len(hpa_info)}")
        
        print(f"\n{self.get_text('recommendations')}")
        print("-" * 40)
        
        if high_usage_services:
            print(self.get_text('high_usage_recommendations'))
            print(self.get_text('resource_requests_increase'))
            print(self.get_text('hpa_threshold_review'))
            print(self.get_text('pod_limits_check'))
            print(self.get_text('service_replica_optimize'))
        
        if max_replica_services:
            print(self.get_text('max_replica_recommendations'))
            print(self.get_text('hpa_max_increase'))
            print(self.get_text('threshold_optimize'))
            print(self.get_text('pod_efficiency_improve'))
        
        print(f"\n{self.get_text('analysis_completed')}: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Detaylı kaynak optimizasyon önerileri
        self.print_resource_optimization_recommendations(service_usage)

    def print_resource_optimization_recommendations(self, service_usage: Dict):
        """Servis bazında kaynak optimizasyon önerilerini yazdırır"""
        print(f"\n\n{self.get_text('resource_optimization')}")
        print("=" * 80)
        
        optimization_needed = []
        optimal_services = []
        
        # Her servis için ortalama kullanım ve önerileri hesapla
        for service_key, service_data in service_usage.items():
            service_recommendation = self.calculate_service_level_recommendations(service_data)
            service_recommendation['service_name'] = service_key
            service_recommendation['total_pods'] = service_data['total_pods']
            
            if service_recommendation['needs_optimization']:
                optimization_needed.append(service_recommendation)
            else:
                optimal_services.append(service_key)
        
        # Optimizasyon gerekli servisler
        if optimization_needed:
            print(f"\n{self.get_text('optimization_needed', count=len(optimization_needed))}")
            print("-" * 60)
            
            for service_rec in optimization_needed:
                print(f"\n🔍 {service_rec['service_name']} ({service_rec['total_pods']} pod)")
                
                # CPU önerisi
                if service_rec['cpu_optimization']:
                    cpu_opt = service_rec['cpu_optimization']
                    action_icon = "📈" if cpu_opt['action'] == 'increase' else "📉"
                    print(f"   {self.get_text('cpu_recommendation')}: {action_icon}")
                    print(f"     {self.get_text('current_request')}: {int(cpu_opt['current_request'] * 1000)}m")
                    print(f"     {self.get_text('average_usage')}: {int(cpu_opt['avg_usage'] * 1000)}m ({cpu_opt['avg_usage_percent']:.1f}%)")
                    print(f"     {self.get_text('recommended_request')}: {int(cpu_opt['recommended_request'] * 1000)}m")
                    print(f"     📊 {cpu_opt['recommendation']}")
                
                # Memory önerisi
                if service_rec['memory_optimization']:
                    mem_opt = service_rec['memory_optimization']
                    action_icon = "📈" if mem_opt['action'] == 'increase' else "📉"
                    print(f"   {self.get_text('memory_recommendation')}: {action_icon}")
                    print(f"     {self.get_text('current_request')}: {self.format_memory(mem_opt['current_request'])}")
                    print(f"     {self.get_text('average_usage')}: {self.format_memory(mem_opt['avg_usage'])} ({mem_opt['avg_usage_percent']:.1f}%)")
                    print(f"     {self.get_text('recommended_request')}: {self.format_memory(mem_opt['recommended_request'])}")
                    print(f"     📊 {mem_opt['recommendation']}")
        
        # Optimal servisler
        if optimal_services:
            print(f"\n{self.get_text('optimal_services', count=len(optimal_services))}")
            print("-" * 60)
            for service_name in sorted(optimal_services):
                print(f"   🟢 {service_name}")
        
        # Genel optimizasyon tavsiyeleri
        if optimization_needed:
            print(f"\n{self.get_text('general_optimization')}")
            print("-" * 40)
            print(self.get_text('deployment_yaml_update'))
            print(self.get_text('use_recommended_values'))
            print(self.get_text('apply_same_values'))
            print(self.get_text('apply_kubectl'))
            print("")
            print(self.get_text('example_yaml'))
            print(self.get_text('example_yaml_content'))
            print("")
            print(self.get_text('monitoring'))
            print(self.get_text('monitor_after_change'))
            print(self.get_text('review_hpa_thresholds'))
            print(self.get_text('fine_tuning'))

    def calculate_service_level_recommendations(self, service_data: Dict) -> Dict:
        """Servis seviyesinde ortalama kullanım ve önerileri hesaplar"""
        result = {
            'needs_optimization': False,
            'cpu_optimization': None,
            'memory_optimization': None
        }
        
        valid_cpu_pods = []
        valid_memory_pods = []
        
        # Geçerli metrikleri olan pod'ları topla
        for pod_data in service_data['pods']:
            analysis = pod_data['analysis']
            
            # CPU verileri
            if (analysis['cpu_request'] > 0 and 
                analysis.get('cpu_recommendation') and 
                analysis['cpu_recommendation']['current_usage_percent'] > 0):
                valid_cpu_pods.append(analysis)
            
            # Memory verileri  
            if (analysis['memory_request'] > 0 and 
                analysis.get('memory_recommendation') and 
                analysis['memory_recommendation']['current_usage_percent'] > 0):
                valid_memory_pods.append(analysis)
        
        # CPU önerisi hesapla
        if valid_cpu_pods:
            avg_cpu_request = sum(p['cpu_request'] for p in valid_cpu_pods) / len(valid_cpu_pods)
            avg_cpu_usage_percent = sum(p['cpu_recommendation']['current_usage_percent'] for p in valid_cpu_pods) / len(valid_cpu_pods)
            avg_cpu_usage = avg_cpu_request * (avg_cpu_usage_percent / 100)
            
            cpu_recommendation = self.calculate_resource_recommendations(
                avg_cpu_usage, avg_cpu_request, threshold=70.0, resource_type='cpu'
            )
            
            if cpu_recommendation['action'] != 'optimal':
                result['cpu_optimization'] = {
                    'current_request': avg_cpu_request,
                    'avg_usage': avg_cpu_usage,
                    'avg_usage_percent': avg_cpu_usage_percent,
                    'recommended_request': cpu_recommendation['recommended_request'],
                    'action': cpu_recommendation['action'],
                    'recommendation': cpu_recommendation['recommendation']
                }
                result['needs_optimization'] = True
        
        # Memory önerisi hesapla
        if valid_memory_pods:
            avg_memory_request = sum(p['memory_request'] for p in valid_memory_pods) / len(valid_memory_pods)
            avg_memory_usage_percent = sum(p['memory_recommendation']['current_usage_percent'] for p in valid_memory_pods) / len(valid_memory_pods)
            avg_memory_usage = avg_memory_request * (avg_memory_usage_percent / 100)
            
            memory_recommendation = self.calculate_resource_recommendations(
                avg_memory_usage, avg_memory_request, threshold=70.0, resource_type='memory'
            )
            
            if memory_recommendation['action'] != 'optimal':
                result['memory_optimization'] = {
                    'current_request': avg_memory_request,
                    'avg_usage': avg_memory_usage,
                    'avg_usage_percent': avg_memory_usage_percent,
                    'recommended_request': memory_recommendation['recommended_request'],
                    'action': memory_recommendation['action'],
                    'recommendation': memory_recommendation['recommendation']
                }
                result['needs_optimization'] = True
        
        return result


def main():
    parser = argparse.ArgumentParser(
        description="Kubernetes Pod kaynak kullanım analizi - Context bilgisi dahil"
    )
    parser.add_argument(
        '-n', '--namespace',
        help='Analiz edilecek namespace (varsayılan: tüm namespace\'ler)'
    )
    parser.add_argument(
        '--namespaces',
        nargs='+',
        help='Analiz edilecek namespace\'ler (birden fazla namespace için boşlukla ayırın)'
    )
    parser.add_argument(
        '--check-metrics',
        action='store_true',
        help='Metrics server bağlantısını test et'
    )
    parser.add_argument(
        '-c', '--context',
        help='Kullanılacak Kubernetes context (varsayılan: mevcut context). "list" yazarak mevcut context\'leri görebilirsiniz'
    )
    parser.add_argument(
        '--show-all-hpa',
        action='store_true',
        help='Tüm HPA bilgilerini göster (sadece problem olanları değil)'
    )
    parser.add_argument(
        '--filter-pods',
        help='Pod isimlerini filtreleme (örnek: payment-provider, api-gateway). Pod isimleri bu pattern\'i içerenler gösterilir'
    )
    parser.add_argument(
        '--suggest-downsize',
        action='store_true',
        help='Düşük kaynak kullanımında azaltma önerileri göster (varsayılan: kapalı, sadece artırma önerileri)'
    )
    parser.add_argument(
        '--language', '-l',
        choices=['en', 'tr'],
        default='en',
        help='Output language - Çıktı dili (en: English, tr: Türkçe) (default: en)'
    )
    
    args = parser.parse_args()
    
    # Context listesini göster
    if args.context == "list":
        analyzer = PodUsageAnalyzer(suggest_downsize=args.suggest_downsize, language=args.language)
        contexts = analyzer.list_available_contexts()
        current_context, _ = analyzer.get_current_context()
        
        print(analyzer.get_text('available_contexts'))
        print("=" * 50)
        for ctx in contexts:
            marker = "⭐" if ctx == current_context else "  "
            print(f"{marker} {ctx}")
        print(f"\n{analyzer.get_text('current_context')}: {current_context}")
        return
    
    if args.check_metrics:
        analyzer = PodUsageAnalyzer(suggest_downsize=args.suggest_downsize, language=args.language)
        # Context değiştir
        if args.context:
            if not analyzer.set_context(args.context):
                return
        
        print(analyzer.get_text('metrics_server_test'))
        metrics = analyzer.get_pod_metrics()
        if metrics:
            print(analyzer.get_text('metrics_server_ok', count=len(metrics)))
        else:
            print(analyzer.get_text('metrics_server_failed'))
        return
    
    # Namespace(ler) belirleme
    namespaces_to_analyze = []
    if args.namespaces:
        namespaces_to_analyze = args.namespaces
    elif args.namespace:
        namespaces_to_analyze = [args.namespace]
    else:
        namespaces_to_analyze = [None]  # Tüm namespace'ler
    
    try:
        # İlk analyzer'ı context değişimi için oluştur
        initial_analyzer = PodUsageAnalyzer(suggest_downsize=args.suggest_downsize, language=args.language)
        
        # Context değiştir
        if args.context:
            if not initial_analyzer.set_context(args.context):
                return
        
        for namespace in namespaces_to_analyze:
            if len(namespaces_to_analyze) > 1:
                print(f"\n{'='*80}")
                namespace_display = namespace or initial_analyzer.get_text('all_namespaces_upper')
                print(initial_analyzer.get_text('namespace_analysis_starting', namespace=namespace_display))
                print(f"{'='*80}")
            
            analyzer = PodUsageAnalyzer(namespace, args.show_all_hpa, args.filter_pods, args.suggest_downsize, args.language)
            analyzer.analyze_pod_usage()
            
            if len(namespaces_to_analyze) > 1 and namespace != namespaces_to_analyze[-1]:
                print(f"\n{'='*80}")
                namespace_display = namespace or initial_analyzer.get_text('all_namespaces_upper')
                print(initial_analyzer.get_text('namespace_analysis_completed', namespace=namespace_display))
                print(f"{'='*80}")
                
    except KeyboardInterrupt:
        initial_analyzer = PodUsageAnalyzer(language=args.language)
        print(f"\n\n{initial_analyzer.get_text('analysis_interrupted')}")
    except Exception as e:
        initial_analyzer = PodUsageAnalyzer(language=args.language)
        print(f"\n{initial_analyzer.get_text('unexpected_error')}: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
