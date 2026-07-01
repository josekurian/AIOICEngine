#!/usr/bin/env bash
set -euo pipefail
TARGET="/Users/josekurian/AIOICEngine"
mkdir -p \
  "$TARGET"/{docs,config,openapi,postman,packages,metadata/{oic,fusion,normalized},kg/{schema,data,queries},rag/{corpus,opensearch_queries,evaluations},agents,prompt_templates,integrations/{wrappers,tools,exports},scripts,tests/{smoke,payloads,expected},reports/{templates,output},logs,approvals,release,observability}
echo "Directory structure created at $TARGET"
