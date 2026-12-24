"""Replay a concrete JSON interaction case through the installed persistent CLI driver."""
import argparse
import json
import urllib.request
from datetime import datetime
from pathlib import Path
from task_paths import task_output, task_root


def main():
    parser=argparse.ArgumentParser();parser.add_argument('case');parser.add_argument('--port',type=int,default=18796);parser.add_argument('--out')
    args=parser.parse_args();case=json.loads(Path(args.case).read_text('utf-8'))
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    def request(command):
        req=urllib.request.Request(f'http://127.0.0.1:{args.port}/action',json.dumps(command,ensure_ascii=False).encode(),{'Content-Type':'application/json'})
        with opener.open(req,timeout=115) as response: return json.load(response)
    out=task_output(args.out, 'cases', Path(args.case).stem+'-'+datetime.now().strftime('%Y%m%d-%H%M%S')+'.result.json')
    out.parent.mkdir(parents=True,exist_ok=True)
    with opener.open(f'http://127.0.0.1:{args.port}/health',timeout=3) as response:
        health=json.load(response)
    if not Path(health['artifacts']).resolve().is_relative_to(task_root()):
        switched=request({'op':'set_output','out':str(task_output(None,'session-'+datetime.now().strftime('%Y%m%d-%H%M%S')))})
        if switched.get('status')!='completed':
            raise RuntimeError('Browser evidence still belongs to another task; start a compatible driver first')
    report={'case':case.get('name',Path(args.case).stem),'started':datetime.now().isoformat(),'steps':[],'passed':False}
    for step in case['steps']:
        action=step.get('action',step)
        print(json.dumps({'running':step.get('name',action['op'])},ensure_ascii=False),flush=True)
        result=request(action)
        report['steps'].append({'name':step.get('name',action['op']),'response':result})
        out.write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf-8')
        if result.get('status')=='failed':
            report['evidence']=request({'op':'evidence','label':'failed-case'})
            break
    else: report['passed']=True
    report['finished']=datetime.now().isoformat()
    report['evidence']=request({'op':'evidence','label':case.get('name','case')})
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf-8')
    print(json.dumps({'passed':report['passed'],'steps':len(report['steps']),'report':str(out)},ensure_ascii=False),flush=True)
    return 0 if report['passed'] else 1


if __name__=='__main__': raise SystemExit(main())
