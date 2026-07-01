
# OIC Package Files

Place exported OIC package `.par` files here.

Expected sample names:

- `PKG_HCM_PAY_PRE_RUN_VALIDATION.par`
- `PKG_HCM_PAY_RECONCILIATION.par`
- `PKG_HCM_PAY_HDL_TRIAGE.par`
- `PKG_HCM_PAY_RAG_KB.par`
- `PKG_HCM_HIRE_TO_PAYROLL_AI.par`
- `PKG_HCM_PAY_FAULT_REMEDIATE_AI.par`
- `PKG_HCM_PAY_EXEC_CONTROL_AI.par`

Then run:

```bash
./scripts/hcm_payroll_accelerator.sh import-all-packages
```
