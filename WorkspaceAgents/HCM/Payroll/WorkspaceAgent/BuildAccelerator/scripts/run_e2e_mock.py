#!/usr/bin/env python3
import json, csv, zipfile, re
from pathlib import Path
from datetime import datetime, timezone
import argparse, xml.etree.ElementTree as ET

def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True); path.write_text(json.dumps(obj, indent=2))

def safe(s): return re.sub(r'[^A-Za-z0-9_\-]+','_',s).strip('_')

def package_formula(root, spec_file):
    spec=json.loads(spec_file.read_text())
    code=spec.get('formulaCode', safe(spec['formulaName']).upper())
    outdir=root/'packages/hdl'/code; outdir.mkdir(parents=True, exist_ok=True)
    dat=f"METADATA|FastFormula|SourceSystemOwner|SourceSystemId|EffectiveStartDate|FormulaName|FormulaTypeName|Description|FormulaText\nMERGE|FastFormula|{spec.get('sourceSystemOwner','AIOICENGINE')}|{spec.get('sourceSystemId',code)}|{spec.get('effectiveStartDate','1951/01/01')}|{spec['formulaName']}|{spec.get('formulaType','Extract Rule')}|{spec.get('description','Generated')}|{code}.ff\n"
    (outdir/'FastFormula.dat').write_text(dat); (outdir/f'{code}.ff').write_text(spec['formulaText'].strip()+"\n")
    zip_path=root/'packages/hdl'/f'{code}_HDL.zip'
    with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
        z.write(outdir/'FastFormula.dat','FastFormula.dat'); z.write(outdir/f'{code}.ff',f'{code}.ff')
    return str(zip_path)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root', required=True); args=ap.parse_args(); root=Path(args.root)
    for d in ['metadata/harvested','metadata/catalogs','packages/hdl','packages/extract_xml','output/extracts','output/transformed','output/delivery','output/reconciliation','postman','reports']:
        (root/d).mkdir(parents=True, exist_ok=True)
    catalog={'generatedAt':datetime.now(timezone.utc).isoformat(),'source':'MOCK','dbis':[{'name':'PER_PER_PERSON_NUMBER','dataType':'TEXT','contexts':['PERSON_ID','EFFECTIVE_DATE']},{'name':'PER_ASG_ASSIGNMENT_NUMBER','dataType':'TEXT','contexts':['HR_ASSIGNMENT_ID','EFFECTIVE_DATE']}], 'formulaTypes':[{'name':'Extract Rule','requiredInputs':['EFFECTIVE_DATE']}], 'extracts':[{'name':'AIOIC Payroll Employee Delta Extract'}]}
    write_json(root/'metadata/harvested/fusion_hcm_metadata_catalog.json', catalog)
    write_json(root/'metadata/catalogs/fast_formula_dbi_context_catalog.json', {'dbiCatalogVersion':'01.00.0000','dbis':catalog['dbis'],'contexts':['EFFECTIVE_DATE','HR_ASSIGNMENT_ID','PERSON_ID']})
    packages=[package_formula(root, p) for p in sorted((root/'samples/formula_specs').glob('*.json'))]
    ET.parse(root/'samples/extract_xml/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.xml')
    extract_zip=root/'packages/extract_xml/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT_ExtractDefinitionPackage.zip'
    with zipfile.ZipFile(extract_zip,'w',zipfile.ZIP_DEFLATED) as z:
        z.write(root/'samples/extract_xml/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.xml','AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.xml')
        z.writestr('IMPORT_INSTRUCTIONS.md','Import in Fusion HCM Extract Definitions UI, then validate parameters and delivery options.')
    # generated tool manifest and minimal postman
    contracts=json.loads((root/'integrations/oic_tool_contracts/oic_extract_tool_contracts.json').read_text())
    write_json(root/'integrations/oic_tool_contracts/generated_oic_tools_manifest.json', {'project':'AIOIC HCM Payroll Build Accelerator','tools':contracts['tools']})
    write_json(root/'postman/AIOIC_HCM_Payroll_Build_Accelerator.postman_collection.json', {'info':{'name':'AIOIC HCM Payroll Build Accelerator'}, 'item':[{'name':t['name']} for t in contracts['tools']]})
    write_json(root/'output/extracts/submit_result.json', {'status':'SUBMITTED','flowInstanceId':'MOCK-FLOW-10001'})
    write_json(root/'output/extracts/monitor_result.json', {'status':'COMPLETED','flowInstanceId':'MOCK-FLOW-10001'})
    rows=[['PersonNumber','AssignmentNumber','PayrollName','EffectiveDate','ChangeType','RegularEarnings'],['100001','E100001','US Biweekly Payroll','2026-06-15','UPDATE','2500.00'],['100002','E100002','US Biweekly Payroll','2026-06-15','NEW','3100.00']]
    csv_path=root/'output/extracts/AIOIC_PAYROLL_EMPLOYEE_DELTA_EXTRACT.csv'
    with csv_path.open('w', newline='') as f: csv.writer(f).writerows(rows)
    employees=[dict(zip(rows[0], r)) for r in rows[1:]]
    write_json(root/'output/transformed/target_payroll_extract.json', {'recordCount':len(employees),'employees':employees})
    write_json(root/'output/reconciliation/reconciliation_report.json', {'extractRecordCount':2,'transformedRecordCount':2,'targetAcceptedCount':2,'targetRejectedCount':0,'status':'MATCHED'})
    write_json(root/'reports/mock_e2e_summary.json', {'status':'COMPLETED','formulaPackages':packages,'extractPackage':str(extract_zip)})
    print('Mock E2E flow completed')
    print(json.dumps({'status':'COMPLETED','packages':len(packages),'reconciliation':'MATCHED'}, indent=2))
if __name__=='__main__': main()
