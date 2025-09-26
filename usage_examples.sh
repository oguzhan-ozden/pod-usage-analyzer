#!/bin/bash

# Pod Resource Usage Analysis - Usage Examples

echo "🚀 Pod Resource Usage Analysis - Usage Examples"
echo "================================================"

# Basic usage examples
echo ""
echo "1️⃣ Analyze all namespaces (English output - default):"
echo "python3 pod_usage_analyzer.py"

echo ""
echo "1️⃣.1 Analyze all namespaces (Turkish output):"
echo "python3 pod_usage_analyzer.py --language tr"

echo ""
echo "2️⃣ Analyze specific namespace:"
echo "python3 pod_usage_analyzer.py -n production"

echo ""
echo "2️⃣.1 Analyze multiple namespaces:"
echo "python3 pod_usage_analyzer.py --namespaces production staging payment"

echo ""
echo "3️⃣ Test metrics server connection:"
echo "python3 pod_usage_analyzer.py --check-metrics"

echo ""
echo "3️⃣.1 List available contexts:"
echo "python3 pod_usage_analyzer.py -c list"

echo ""
echo "3️⃣.2 Analyze in different context:"
echo "python3 pod_usage_analyzer.py -c oguz-eu-west-1-prod -n production"

echo ""
echo "3️⃣.3 Show all HPA information:"
echo "python3 pod_usage_analyzer.py -n finance --show-all-hpa"

echo ""
echo "3️⃣.4 Filter pods:"
echo "python3 pod_usage_analyzer.py -n finance --filter-pods payment-provider"

echo ""
echo "3️⃣.5 Filtering + HPA information:"
echo "python3 pod_usage_analyzer.py -n finance --filter-pods api-gateway --show-all-hpa"

echo ""
echo "3️⃣.6 Include downsize suggestions:"
echo "python3 pod_usage_analyzer.py -n production --suggest-downsize"

echo ""
echo "4️⃣ Language options:"
echo "# English output (default)"
echo "python3 pod_usage_analyzer.py --language en"
echo "python3 pod_usage_analyzer.py -l en"
echo ""
echo "# Turkish output"
echo "python3 pod_usage_analyzer.py --language tr"
echo "python3 pod_usage_analyzer.py -l tr"

echo ""
echo "5️⃣ Save results to file:"
echo "python3 pod_usage_analyzer.py -n production > analysis_\$(date +%Y%m%d_%H%M%S).txt"

echo ""
echo "6️⃣ Show only high usage pods:"
echo "python3 pod_usage_analyzer.py -n production | grep -A 10 'HIGH RESOURCE'"

echo ""
echo "7️⃣ Multi-namespace analysis:"
echo "for ns in production staging development; do"
echo "  echo \"=== \$ns namespace ===\""
echo "  python3 pod_usage_analyzer.py -n \$ns"
echo "  echo \"\""
echo "done"

echo ""
echo "8️⃣ Cronjob usage (weekly report):"
echo "# Add to crontab:"
echo "# 0 9 * * 1 /usr/bin/python3 /path/to/pod_usage_analyzer.py -n production >> /var/log/pod-analysis.log 2>&1"

echo ""
echo "9️⃣ Quick health check script:"
echo "#!/bin/bash"
echo "NAMESPACE=\"production\""
echo "LANGUAGE=\"en\"  # or \"tr\" for Turkish"
echo "python3 pod_usage_analyzer.py -n \$NAMESPACE -l \$LANGUAGE | grep -E '🔴|🚨' > /tmp/pod_issues.txt"
echo "if [ -s /tmp/pod_issues.txt ]; then"
echo "  echo \"⚠️ Pod issues detected:\""
echo "  cat /tmp/pod_issues.txt"
echo "  exit 1"
echo "else"
echo "  echo \"✅ All pods are in normal state\""
echo "  exit 0"
echo "fi"

echo ""
echo "🔟 Advanced filtering and analysis:"
echo "# Analyze only API services in production with Turkish output"
echo "python3 pod_usage_analyzer.py -n production --filter-pods api --language tr --show-all-hpa"

echo ""
echo "1️⃣1️⃣ Cross-context analysis:"
echo "#!/bin/bash"
echo "CONTEXTS=(\"context1\" \"context2\" \"context3\")"
echo "for ctx in \"\${CONTEXTS[@]}\"; do"
echo "  echo \"=== Context: \$ctx ===\""
echo "  python3 pod_usage_analyzer.py -c \$ctx -n production"
echo "  echo \"\""
echo "done"

echo ""
echo "💡 Tips:"
echo "- Run the script regularly for trend analysis"
echo "- Consider increasing resource requests for high-usage pods"
echo "- Adjust HPA max replica count based on needs"
echo "- Script works without metrics server but won't get real-time data"
echo "- Use --language tr for Turkish output, --language en for English (default)"
echo "- Combine with --suggest-downsize to get resource reduction recommendations"