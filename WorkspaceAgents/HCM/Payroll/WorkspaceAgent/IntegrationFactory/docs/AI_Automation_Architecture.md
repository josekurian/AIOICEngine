# AI Automation Architecture

```text
Business User / Scheduler / Postman / External Agent
        |
        v
OIC REST Wrapper: /agent/hcm/integration-factory/run
        |
        v
HCM Integration Factory Workspace Agent
        |
        +--> Project Architect Agent
        +--> HCM Extract Agent
        +--> Fast Formula Agent
        +--> BIP Report Agent
        +--> OIC Integration Agent
        +--> Test Automation Agent
        +--> Observability Agent
        +--> Governance Agent
        |
        v
OIC Projects + Packages + Integration Tools
        |
        v
Fusion HCM / UCM / BIP / HDL / SFTP / REST Targets
```
