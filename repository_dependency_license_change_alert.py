#!/usr/bin/env python
import argparse, json, csv, sys

def load(path):
    rows={}
    with open(path,encoding='utf-8') as f:
        if path.endswith('.json'):
            data=json.load(f)
            for r in data: rows[r['name']]={'version':r.get('version',''),'license':r.get('license','UNKNOWN')}
        else:
            for r in csv.DictReader(f): rows[r['name']]={'version':r.get('version',''),'license':r.get('license','UNKNOWN')}
    return rows

def main(argv=None):
    p=argparse.ArgumentParser(description='Compare dependency license inventories and flag new or changed licenses.')
    p.add_argument('before'); p.add_argument('after'); p.add_argument('--deny', default='GPL-3.0,AGPL-3.0,SSPL-1.0')
    a=p.parse_args(argv); before,after=load(a.before),load(a.after); deny={x.strip() for x in a.deny.split(',') if x.strip()}
    alerts=[]
    for name,info in after.items():
        old=before.get(name)
        if not old: reason='new dependency'
        elif old['license']!=info['license']: reason=f"license changed from {old['license']}"
        else: continue
        alerts.append({'name':name,'version':info['version'],'license':info['license'],'reason':reason,'denied':info['license'] in deny})
    print(json.dumps({'ok': not any(a['denied'] for a in alerts),'alerts':alerts},indent=2))
    return 1 if any(a['denied'] for a in alerts) else 0
if __name__=='__main__': raise SystemExit(main())
