# Production Readiness Checklist

## HCM Extract

- [ ] Extract definition imported and validated in DEV.
- [ ] Data groups and records reviewed with HCM functional owner.
- [ ] Extract parameters validated for effective date and payroll name.
- [ ] Delivery option tested with encryption where required.
- [ ] Large-volume performance tested.
- [ ] Changes-only behavior validated.

## Fast Formula

- [ ] Formula specs reviewed.
- [ ] Formula HDL packages generated.
- [ ] Formula compiled successfully in DEV.
- [ ] Formula test cases pass for active, terminated, multiple assignment, retro, and no-data employees.
- [ ] Runtime errors reviewed.

## OIC Tools

- [ ] Submit tool activated.
- [ ] Monitor tool activated.
- [ ] Download tool activated.
- [ ] Transform tool activated.
- [ ] Deliver tool activated.
- [ ] Reconcile tool activated.
- [ ] Retry tool activated.
- [ ] OIC error handling configured.
- [ ] Instance tracing and audit retention configured.

## Security

- [ ] Service accounts use least privilege.
- [ ] PII masking validated.
- [ ] Payroll amounts not logged in full where not required.
- [ ] Credentials stored in approved vault/OIC connections.
- [ ] PGP/SFTP keys rotated and documented.

## Release

- [ ] Git tag created.
- [ ] OIC package exported.
- [ ] Extract XML package archived.
- [ ] HDL package archived.
- [ ] Postman evidence stored.
- [ ] Reconciliation report stored.
- [ ] Rollback plan approved.
