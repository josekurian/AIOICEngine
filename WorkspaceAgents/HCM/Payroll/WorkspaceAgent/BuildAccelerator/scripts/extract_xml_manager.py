#!/usr/bin/env python3
import argparse, zipfile, json
from pathlib import Path
import xml.etree.ElementTree as ET
from datetime import datetime

def validate(xml_file: Path):
    tree=ET.parse(xml_file); root=tree.getroot()
    text=xml_file.read_text(errors='ignore')
    required=['Extract','DataGroup','Record','Attribute']
    findings=[]
    for token in required:
        if token.lower() not in text.lower(): findings.append(f'Missing expected token: {token}')
    return {'file':str(xml_file), 'rootTag':root.tag, 'valid': not findings, 'findings': findings}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root', required=True); ap.add_argument('action', choices=['validate','package']); ap.add_argument('--file', required=True)
    args=ap.parse_args(); root=Path(args.root); xml_file=Path(args.file)
    result=validate(xml_file)
    print(json.dumps(result, indent=2))
    if args.action=='package':
        outdir=root/'packages/extract_xml'; outdir.mkdir(parents=True, exist_ok=True)
        zip_path=outdir/(xml_file.stem + '_ExtractDefinitionPackage.zip')
        with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
            z.write(xml_file, xml_file.name)
            z.writestr('IMPORT_INSTRUCTIONS.md', f"""# Import {xml_file.name}

Generated: {datetime.utcnow().isoformat()}Z

Use Fusion HCM: My Client Groups > Data Exchange > Extract Definitions > Import Extract. Review data groups, records, attributes, parameters, and delivery options after import.
""")
            z.writestr('validation_result.json', json.dumps(result, indent=2))
        print(f'Wrote Extract XML package: {zip_path}')
if __name__=='__main__': main()
