#!/usr/bin/env python3
import argparse, json
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root', required=True); args=ap.parse_args()
    root=Path(args.root)
    src=root/'metadata/harvested/fusion_hcm_metadata_catalog.json'
    if not src.exists(): raise SystemExit('Run harvest-metadata first')
    c=json.loads(src.read_text())
    catalog={
      'dbiCatalogVersion':'01.00.0000',
      'dbis': c.get('dbis',[]),
      'formulaTypes': c.get('formulaTypes',[]),
      'contexts': sorted({ctx for dbi in c.get('dbis',[]) for ctx in dbi.get('contexts',[])})
    }
    out=root/'metadata/catalogs/fast_formula_dbi_context_catalog.json'
    out.write_text(json.dumps(catalog, indent=2))
    print(f'Wrote DBI/context catalog: {out}')
if __name__=='__main__': main()
