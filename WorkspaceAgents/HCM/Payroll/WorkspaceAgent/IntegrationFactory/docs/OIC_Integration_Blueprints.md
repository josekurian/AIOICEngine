# OIC Integration Blueprints

## Outbound: HCM Extract to SFTP
Fusion HCM Extract -> WebCenter Content -> OIC HCM Adapter Receive Files -> Stage File Read Segments -> Transform -> Validate -> PGP Encrypt -> SFTP -> Ack -> Reconcile.

## Outbound: HCM Extract to REST
Fusion HCM Extract -> WebCenter Content -> OIC HCM Adapter Receive Files -> Stage File -> Transform to JSON -> REST target -> Retry -> Reconcile.

## Outbound: BIP Report
BI Publisher report -> OIC report invocation -> Download output -> Transform/format -> Target delivery -> Audit.

## Outbound: HCM Extract + FF + BIP
HCM Extract records -> Fast Formula derived columns -> BIP template for grouping/totals/header/trailer -> UCM -> OIC.

## Inbound: Payroll HDL
Business App/API -> OIC REST trigger -> AI validation -> Human approval -> HDL generation -> UCM upload -> Import and Load -> Monitor -> Reconcile.

## Inbound: Benefits Carrier Ack
Carrier file -> OIC schedule/SFTP poll -> Parse errors -> AI classification -> Create correction tasks -> Retry/correct -> Reconcile.
