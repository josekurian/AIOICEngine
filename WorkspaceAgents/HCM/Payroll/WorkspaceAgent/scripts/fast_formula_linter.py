#!/usr/bin/env python3
import re, sys, json, pathlib

def analyze(text):
    findings=[]
    upper = text.upper()
    if 'RETURN' not in upper:
        findings.append({'severity':'ERROR','code':'MISSING_RETURN','message':'Formula has no RETURN statement.'})
    if re.search(r'/\s*0(\D|$)', text):
        findings.append({'severity':'ERROR','code':'DIVIDE_BY_ZERO_LITERAL','message':'Formula divides by literal zero.'})
    dbis = sorted(set(re.findall(r'\b(?:PER|PAY|CMP|BEN|ANC|HWM)_[A-Z0-9_]+\b', upper)))
    defaults = sorted(set(re.findall(r'DEFAULT\s+FOR\s+([A-Z0-9_]+)\s+IS', upper)))
    for dbi in dbis:
        if dbi not in defaults:
            findings.append({'severity':'WARNING','code':'MISSING_DEFAULT_FOR_DBI','message':f'DBI {dbi} has no DEFAULT statement; consider adding one if nullable.'})
    if 'WHILE' in upper and not re.search(r'EXIT|LOOP_COUNTER|L_COUNTER|MAX_ITER', upper):
        findings.append({'severity':'WARNING','code':'WHILE_WITHOUT_VISIBLE_GUARD','message':'WHILE loop found without obvious iteration guard.'})
    if re.search(r'CALL_FORMULA\s*\(', upper):
        findings.append({'severity':'INFO','code':'CALLED_FORMULA_CHECK','message':'Formula calls another formula; validate called formula exists and input/output types match.'})
    if re.search(r'TO_NUMBER\s*\(', upper) and not re.search(r'IS_NUMBER|REGEXP|VALIDATE', upper):
        findings.append({'severity':'WARNING','code':'INVALID_NUMBER_RISK','message':'TO_NUMBER used without visible numeric validation.'})
    return findings

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: fast_formula_linter.py <formula_file>')
        sys.exit(2)
    p = pathlib.Path(sys.argv[1])
    result = {'file': str(p), 'findings': analyze(p.read_text())}
    print(json.dumps(result, indent=2))
    sys.exit(1 if any(f['severity']=='ERROR' for f in result['findings']) else 0)
