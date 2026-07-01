#!/usr/bin/env bash
set -euo pipefail
QUERY_NAME="${1:-payroll_validation_semantic}"
echo "RAG query placeholder for: ${QUERY_NAME}"
echo "Use config/rag_queries.yaml and call either OIC KnowledgeBaseSearch or OCI OpenSearch."
