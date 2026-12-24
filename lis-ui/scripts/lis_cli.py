"""Command line client for the persistent local LIS UI browser driver."""
import argparse
import json
import os
import socket
import subprocess
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path
from task_paths import task_output, task_root
from session_state import DEFAULT_URL, SESSION_JS, check_reuse, read_feedback


def main():
    parser=argparse.ArgumentParser(description='LIS core system UI operation CLI')
    parser.add_argument('--port',type=int,default=18796)
    sub=parser.add_subparsers(dest='command',required=True)
    start=sub.add_parser('start');start.add_argument('--out');start.add_argument('--headed',action='store_true');start.add_argument('--url')
    sub.add_parser('status');sub.add_parser('stop');sub.add_parser('recover');sub.add_parser('feedback')
    action=sub.add_parser('action');action.add_argument('--stdin',action='store_true');action.add_argument('--file')
    menu=sub.add_parser('menu');menu.add_argument('id')
    sub.add_parser('windows');sub.add_parser('snapshot')
    menus=sub.add_parser('menus');menus.add_argument('query',nargs='?',default='')
    inspect=sub.add_parser('inspect');inspect.add_argument('--page',default='0');inspect.add_argument('--frame',default='fraInterface')
    for name in ['click','dblclick','fill','select','check','press','open-window','download','upload','code','calendar','explain']:
        cmd=sub.add_parser(name);cmd.add_argument('selector');cmd.add_argument('value',nargs='?');cmd.add_argument('--page',default='0');cmd.add_argument('--frame',default='fraInterface')
    args=parser.parse_args()
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    def request(data=None):
        req=urllib.request.Request(f'http://127.0.0.1:{args.port}'+('/health' if data is None else '/action'),
            data=None if data is None else json.dumps(data,ensure_ascii=False).encode('utf-8'),headers={'Content-Type':'application/json'})
        with opener.open(req,timeout=115 if data is not None else 3) as response: return json.load(response)
    def driver_health():
        # Windows can spend ~2s rejecting a connection to a closed local port.
        # Probe briefly; once connected, retain the normal HTTP read timeout.
        with socket.create_connection(('127.0.0.1',args.port),timeout=.2):
            pass
        return request()
    def session_status(health):
        # Works with older drivers too. All browser reads run on the driver's UI thread.
        state=request({'op':'eval','page':'0','frame':'top','expression':SESSION_JS})
        if state.get('status') != 'completed':
            return {**health,'session':{'state':'unknown','menuInventoryUsable':False,'error':state.get('error')}}
        return {**health,'session':state['result']}
    if args.command=='start':
        target_url=args.url or os.environ.get('LIS_URL','').strip() or DEFAULT_URL
        try: result=driver_health()
        except Exception:
            root=Path(__file__).parent
            out=task_output(args.out, 'cli-'+datetime.now().strftime('%Y%m%d-%H%M%S'))
            out.mkdir(parents=True,exist_ok=True)
            env={**os.environ,'PYTHONUTF8':'1'}
            with (out/'driver.log').open('wb') as log:
                child=subprocess.Popen([sys.executable,'-u',str(root/'live_driver.py'),'--url',target_url,'--serve',str(args.port),'--out',str(out.resolve())]+(['--headed'] if args.headed else []),
                    cwd=root,env=env,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,
                    creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0,start_new_session=os.name!='nt')
            deadline=time.monotonic()+60
            while True:
                try: result=driver_health();break
                except Exception:
                    if child.poll() is not None:
                        raise RuntimeError('Browser driver exited; see '+str(out/'driver.log'))
                    if time.monotonic()>deadline:
                        raise RuntimeError('Browser startup has not finished; see '+str(out/'driver.log'))
                    time.sleep(.1)
        else:
            result=session_status(result)
            check_reuse(result,result['session'],target_url,args.headed)
            task_base=task_root()
            existing=Path(result['artifacts']).resolve()
            requested=task_output(args.out) if args.out else None
            if (requested is not None and requested!=existing) or (requested is None and not existing.is_relative_to(task_base)):
                out=requested or task_output(None,'cli-'+datetime.now().strftime('%Y%m%d-%H%M%S'))
                moved=request({'op':'set_output','out':str(out)})
                if moved.get('status')!='completed':
                    raise RuntimeError('Existing driver could not switch task output: '+str(moved))
                result=request()
    elif args.command=='status': result=session_status(request())
    elif args.command=='feedback': result={'status':'completed','result':{'messages':read_feedback(request)}}
    else:
        if args.command=='stop': data={'op':'close'}
        elif args.command=='recover': data={'op':'recover'}
        elif args.command=='action':
            raw=Path(args.file).read_text('utf-8') if args.file else sys.stdin.read()
            data=json.loads(raw)
        elif args.command=='menu': data={'op':'menu','id':args.id}
        elif args.command=='windows': data={'op':'pages'}
        elif args.command=='menus': data={'op':'menu_search','query':args.query}
        elif args.command=='snapshot': data={'op':'evidence','label':'cli-snapshot'}
        elif args.command=='inspect': data={'op':'inspect','page':args.page,'frame':args.frame}
        else:
            data={'op':{'open-window':'open_window','upload':'file','calendar':'calendar_day'}.get(args.command,args.command),'selector':args.selector,'page':args.page,'frame':args.frame}
            if args.command=='fill': data['text']=args.value or ''
            elif args.command=='select': data['value']=args.value
            elif args.command=='press': data['key']=args.value
            elif args.command=='check': data['checked']=args.value not in ['false','0','off']
            elif args.command=='upload': data['files']=[args.value] if args.value else []
            elif args.command=='code': data['value']=args.value
            elif args.command=='calendar': data['day']=int(args.value)
        if isinstance(data,list):
            results=[]
            for command in data:
                reply=request(command)
                results.append(reply)
                if reply.get('status')=='failed':
                    break
            result={'status':'failed' if any(r.get('status')=='failed' for r in results) else 'completed','results':results}
        else:
            result=request(data)
        if args.command=='stop':
            deadline=time.monotonic()+12
            while time.monotonic()<deadline:
                try: driver_health()
                except Exception: break
                time.sleep(.1)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 1 if result.get('status')=='failed' else 0


if __name__=='__main__':
    try: raise SystemExit(main())
    except Exception as error:
        print(json.dumps({'status':'failed','error':str(error)},ensure_ascii=False))
        raise SystemExit(1)
