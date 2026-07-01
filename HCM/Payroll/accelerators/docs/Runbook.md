
# HCM Payroll Accelerator Runbook

```bash
./scripts/hcm_payroll_accelerator.sh check
./scripts/hcm_payroll_accelerator.sh mock-server
./scripts/hcm_payroll_accelerator.sh run-tests
```

Place `.par` files in `packages/`, then run:

```bash
./scripts/hcm_payroll_accelerator.sh import-package packages/PKG_HCM_PAY_PRE_RUN_VALIDATION.par
./scripts/hcm_payroll_accelerator.sh activate-package-integrations
./scripts/hcm_payroll_accelerator.sh configure-resources
./scripts/hcm_payroll_accelerator.sh run-usecase pre_run_validation
./scripts/hcm_payroll_accelerator.sh run-all-usecases
```
