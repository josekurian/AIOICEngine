# BuildAccelerator

This directory converts the Payroll Workspace Agent into a build accelerator for HCM Extract and Fast Formula integrations.

## Main commands

```bash
cp .env.build.sample .env.build
./AIOICBuildAccelerator.sh check
./AIOICBuildAccelerator.sh run-e2e-mock
./AIOICBuildAccelerator.sh harvest-metadata
./AIOICBuildAccelerator.sh build-dbi-catalog
./AIOICBuildAccelerator.sh package-sample-formulas
./AIOICBuildAccelerator.sh generate-oic-tools-manifest
./AIOICBuildAccelerator.sh generate-postman
```

## Live-mode safety

LIVE extract submission and target delivery are disabled unless explicitly enabled in `.env.build`:

```bash
ALLOW_EXTRACT_SUBMIT=true
ALLOW_TARGET_DELIVERY=true
```
