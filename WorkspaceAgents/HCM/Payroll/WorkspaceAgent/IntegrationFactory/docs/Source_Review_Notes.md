# Source Review Notes

Oracle HCM Adapter documentation supports HCM REST, HDL, Atom feeds, WebCenter upload, HCM Extract bulk data support, Stage File processing and connection workflow.

The Soalicious HCM Extract bulk article outlines a practical flow: define HCM Extract, deliver to WebCenter Content, create a scheduled OIC integration, store the processed document id in a schedule parameter, map it to `lastProcessedDocumentId`, and read the file using Stage File segments.

The Oracle A-Team HCM Extract with FF and BI Template article demonstrates a pattern where Fast Formula calculates a derived value and BI Publisher template/style sheet performs summary/average formatting before output is sent through UCM and OIC to a third-party system.

The BizInsight URL was referenced by the user; if unavailable during fetch, validate implementation details against Oracle documentation and your own Fusion/OIC tenant behavior.
