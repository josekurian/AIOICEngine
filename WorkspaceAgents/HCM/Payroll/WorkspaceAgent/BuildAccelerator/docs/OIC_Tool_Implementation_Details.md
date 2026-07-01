# OIC Tool Implementation Details

## Overview

The build accelerator assumes one OIC project with seven REST-triggered tool integrations. These tools can be registered as OIC AI Agent tools and can also be called directly from Postman, scheduler scripts, business applications, or external agents.

## Tool 1: AIOIC_HCM_EXTRACT_SUBMIT

### REST trigger

```http
POST /submitExtract
```

### Required input

```json
{
  "extractName": "AIOIC Payroll Employee Delta Extract",
  "flowPatternName": "AIOIC Payroll Employee Delta Extract",
  "flowInstanceName": "AIOIC_PAYROLL_EXTRACT_20260615",
  "legislativeDataGroup": "US Legislative Data Group",
  "parameters": {
    "Effective Date": "2026-06-15",
    "Payroll Name": "US Biweekly Payroll",
    "Changes Only": "Y"
  },
  "approvalReference": "APPROVED-IN-DEV-ONLY"
}
```

### OIC steps

1. Validate approvalReference for non-mock environments.
2. Map request parameters to the HCM flow submission service or supported HCM Cloud Adapter operation.
3. Submit the extract flow.
4. Return flow instance name, flow instance ID, and initial status.
5. Write audit record.

## Tool 2: AIOIC_HCM_EXTRACT_MONITOR

### REST trigger

```http
POST /monitorExtract
```

### OIC steps

1. Accept flow instance ID or flow instance name.
2. Query flow instance status.
3. Query child/checklist task statuses where available.
4. Return status, task list, error messages, and diagnostic references.
5. If failed, classify error and call the Workspace Agent for suggested remediation.

## Tool 3: AIOIC_HCM_EXTRACT_DOWNLOAD

### REST trigger

```http
POST /downloadExtractOutput
```

### OIC steps

1. Locate delivered output document in WebCenter Content or configured SFTP location.
2. Download output file.
3. Decrypt/decompress when required.
4. Validate file exists and has nonzero size.
5. Return file metadata and record count preview.

## Tool 4: AIOIC_HCM_EXTRACT_TRANSFORM

### REST trigger

```http
POST /transformExtractOutput
```

### OIC steps

1. Read downloaded file.
2. Validate schema and delimiter.
3. Map to target schema using OIC mapper, XSLT, JavaScript, or stage-file transformations.
4. Mask PII in logs.
5. Return target payload/file reference.

## Tool 5: AIOIC_HCM_EXTRACT_DELIVER

### REST trigger

```http
POST /deliverExtractOutput
```

### OIC steps

1. Validate approval for live target delivery.
2. Deliver output to SFTP, REST, SOAP, database, queue, or file target.
3. Capture acknowledgement.
4. Return accepted/rejected counts and target reference ID.

## Tool 6: AIOIC_HCM_EXTRACT_RECONCILE

### REST trigger

```http
POST /reconcileExtractRun
```

### OIC steps

1. Compare expected source population count.
2. Compare extract file record count.
3. Compare transformed record count.
4. Compare target accepted/rejected count.
5. Return MATCHED or MISMATCH with root cause candidates.

## Tool 7: AIOIC_HCM_EXTRACT_RETRY

### REST trigger

```http
POST /retryFailedExtractRun
```

### OIC steps

1. Check failed stage.
2. Verify retry limit.
3. Verify idempotency key or prior target acknowledgement.
4. Retry only safe failed stage.
5. Return retry status and updated audit record.

## Required OIC resources

- HCM Cloud Adapter connection
- REST/SOAP invoke connection if required by HCM flow services
- WebCenter/UCM connection or HCM Adapter UCM operation
- SFTP connection for target delivery
- REST target connection where needed
- Lookups for LDG, payroll, extract parameters, target endpoints
- Certificates/PGP keys for secure delivery
- Error hospital integration or human approval integration

## Testing expectations

Each tool must have:

- Positive test
- Missing required field test
- Security/approval test
- Retry/idempotency test
- Large file test where relevant
- PII masking validation
- Failure simulation
- Reconciliation evidence
