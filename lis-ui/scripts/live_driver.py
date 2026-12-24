"""Incremental Playwright exploration over JSON lines; saves actions and evidence."""
import time
PROCESS_STARTED=time.monotonic()
import hashlib
import argparse
import json
import os
import queue
import sys
import threading
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from task_paths import task_output
from session_state import DEFAULT_URL, SESSION_JS
from frame_observer import capture_frames, frame_inventory

from playwright.sync_api import sync_playwright
from lis_structure import MENU_JS, resolve_frame
from menu_scope import classify, route_info
from interaction_ops import choose_code, choose_calendar_day, choose_grid_row, find_calendar


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--serve',type=int,default=0)
    parser.add_argument('--out')
    parser.add_argument('--url')
    parser.add_argument('--headed',action='store_true')
    parser.add_argument('--observe-ui',action='store_true',help='Read-only button mutation, timer heartbeat and error observation')
    args=parser.parse_args()
    root = Path(__file__).parent
    out = task_output(args.out, 'session-' + datetime.now().strftime('%Y%m%d-%H%M%S'))
    out.mkdir(parents=True,exist_ok=True)
    snap_js = (root / 'frame_snapshot.js').read_text('utf-8')
    startup={'importsSeconds':round(time.monotonic()-PROCESS_STARTED,4)}
    report = {'actions': [], 'dialogs': [], 'pageErrors': [], 'responses': [], 'downloads': [], 'startup':startup}
    current = {}
    ticket = None
    server = None
    active_action = {}
    def emit(data):
        nonlocal ticket
        if ticket is not None:
            ticket['result']=data
            ticket['event'].set()
            ticket=None
        print(json.dumps(data if not args.serve else {'status':data.get('status'),'op':data.get('command',{}).get('op'),'ready':data.get('ready')}, ensure_ascii=False, default=str), flush=True)
    def save():
        (out / 'session.json').write_text(json.dumps(report, ensure_ascii=False, indent=2, default=str), 'utf-8')
    stage_started=time.monotonic()
    with sync_playwright() as pw:
        startup['playwrightSeconds']=round(time.monotonic()-stage_started,4)
        stage_started=time.monotonic()
        browser = pw.chromium.launch(headless=not args.headed)
        startup['browserLaunchSeconds']=round(time.monotonic()-stage_started,4)
        stage_started=time.monotonic()
        context = browser.new_context(viewport={'width':1600,'height':1000}, locale='zh-CN', accept_downloads=True)
        if args.observe_ui:
            context.add_init_script(path=str(root/'ui_observer.js'))
        pages = {}
        navigation_versions = {}
        responses = []
        def attach(p):
            key = str(len(pages))
            pages[key] = p
            navigation_versions[key]=0
            def navigated(frame):
                if frame is p.main_frame:
                    navigation_versions[key]+=1
            p.on('framenavigated',navigated)
            def dialog(d):
                action = 'accept' if d.type == 'alert' or current.get('accept_confirm') else 'dismiss'
                report['dialogs'].append({'page':key,'type':d.type,'message':d.message,'action':action})
                d.accept() if action == 'accept' else d.dismiss()
            p.on('dialog',dialog)
            p.on('pageerror', lambda error: report['pageErrors'].append({'page':key,'error':str(error),
                'at':datetime.now().astimezone().isoformat(),'stack':getattr(error,'stack',None)}))
        context.on('page',attach)
        def response(r):
            responses.append(r)
            report['responses'].append({'url':r.url,'status':r.status,'method':r.request.method,
                'type':r.request.resource_type,'contentType':r.headers.get('content-type'),
                'requestBytes':len(r.request.post_data_buffer or b'')})
        context.on('response',response)
        page = context.new_page()
        page.set_default_timeout(45000)
        page.set_default_navigation_timeout(45000)
        base_url=args.url or os.environ.get('LIS_URL','').strip() or DEFAULT_URL
        startup['contextAndPageSeconds']=round(time.monotonic()-stage_started,4)
        stage_started=time.monotonic()
        page.goto(base_url,wait_until='domcontentloaded')
        startup['entryNavigationSeconds']=round(time.monotonic()-stage_started,4)
        startup['driverReadySeconds']=round(time.monotonic()-PROCESS_STARTED,4)
        menu = None
        by_id = {}
        scope = classify([])
        allowed = set()
        def refresh_menus():
            nonlocal menu, by_id, scope, allowed
            page.wait_for_function("() => (" + SESSION_JS + ").menuInventoryUsable",timeout=12000)
            menu = resolve_frame(page,'fraMenu')
            inventory = menu.evaluate(MENU_JS)
            by_id = {n['sourceId']:n for n in inventory}
            scope = classify(inventory)
            allowed = {n['sourceId'] for n in scope['allowed']}
            (out/'core-menu-scope.json').write_text(json.dumps(scope,ensure_ascii=False,indent=2),'utf-8')
        def open_menu(source_id):
            if source_id not in allowed:
                if any(n['sourceId']==source_id for n in scope.get('unclassified',[])):
                    raise ValueError('Menu ownership needs review; inspect menu/page/source and configure LIS_MENU_SCOPE_FILE: '+source_id)
                raise ValueError('Menu is not an identified LIS core candidate: '+source_id)
            node = by_id[source_id]
            chain, n = [], node
            while n:
                chain.insert(0,n)
                n = by_id.get(n['parent'])
            targets=[f for f in page.main_frame.child_frames if f.name=='fraInterface']
            if len(targets)!=1:
                raise ValueError('Expected one direct business shell; inspect windows')
            target=targets[0]
            for ancestor in chain:
                info = menu.evaluate("""key=>{const n=Object.values(MenuTree.node).find(n=>n.sourceIndex===key);return n?{id:n.id,expanded:n.isExpand,hasChild:n.hasChild}:null}""",ancestor['key'])
                if not info:
                    raise RuntimeError('Menu ancestor not rendered: '+ancestor['key'])
                link = menu.locator(f"#MenuTree_link_{info['id']}")
                if ancestor is node:
                    with target.expect_navigation(wait_until='domcontentloaded'):
                        link.click()
                elif info['hasChild'] and not info['expanded']:
                    link.click()
            # document.body is a FRAMESET element in UAT gateway shells.
            target.wait_for_function("document.readyState==='complete' && !!document.body")
            expected=route_info(node['url'])[0]
            deadline=time.monotonic()+30
            while True:
                business=resolve_frame(page,'fraInterface')
                if any(f.url.split('?')[0].lower().endswith('/'+expected.lower()) for f in page.frames) and business.url not in ['', 'about:blank'] and 'logintonbslinkpagemain.jsp' not in business.url.lower():
                    business.wait_for_function("document.readyState==='complete' && !!document.body")
                    return {'url':business.url,'title':business.title(),'text':business.locator('body').inner_text()[:1800]}
                if time.monotonic()>deadline:
                    raise RuntimeError('Menu shell navigated but business frame was not ready; inspect windows before retry')
                page.wait_for_timeout(100)
        def get_frame(p, command):
            value = command.get('frame','fraInterface')
            if value == 'calendar':
                calendar=find_calendar(p)
                if not calendar: raise ValueError('No visible calendar frame')
                return calendar
            return resolve_frame(p, value)
        def evidence(label):
            artifacts = []
            for key,p in list(pages.items()):
                if p.is_closed():
                    continue
                stem = f'{len(report["actions"]):03d}-{label}-page{key}'
                try:
                    data=capture_frames(p,p.main_frame,snap_js)
                    (out/(stem+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),'utf-8')
                    p.screenshot(path=str(out/(stem+'.png')),timeout=5000)
                    artifacts.append(stem)
                except Exception as error:
                    artifacts.append({'page':key,'captureError':str(error)})
            return artifacts
        def commands():
            nonlocal ticket, server
            if not args.serve:
                yield from sys.stdin
                return
            pending=queue.Queue()
            class Handler(BaseHTTPRequestHandler):
                def log_message(self,*_): pass
                def reply(self,code,data):
                    body=json.dumps(data,ensure_ascii=False,default=str).encode('utf-8')
                    self.send_response(code)
                    self.send_header('Content-Type','application/json; charset=utf-8')
                    self.send_header('Content-Length',str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)
                def do_GET(self):
                    if self.path!='/health': return self.reply(404,{'error':'not found'})
                    self.reply(200,{'ready':True,'baseUrl':base_url,'headless':not args.headed,'artifacts':str(out),'pages':len(pages),'coreMenus':len(allowed),
                                    'activeAction':dict(active_action),'observeUI':args.observe_ui,'startup':startup,
                                    'menuClassification':scope['classificationMode'],'unclassifiedMenus':len(scope.get('unclassified',[])),
                                    'scopeWarnings':scope.get('warnings',[])})
                def do_POST(self):
                    if self.path!='/action': return self.reply(404,{'error':'not found'})
                    length=int(self.headers.get('Content-Length','0'))
                    if length>1000000: return self.reply(413,{'error':'command too large'})
                    request={'event':threading.Event(),'command':json.loads(self.rfile.read(length))}
                    pending.put(request)
                    if not request['event'].wait(110): return self.reply(504,{'error':'action still running; inspect state before retry'})
                    self.reply(200,request['result'])
            server=ThreadingHTTPServer(('127.0.0.1',args.serve),Handler)
            threading.Thread(target=server.serve_forever,daemon=True).start()
            while True:
                try: ticket=pending.get(timeout=.1)
                except queue.Empty:
                    page.wait_for_timeout(50)
                    continue
                yield json.dumps(ticket['command'],ensure_ascii=False)
        emit({'ready':True,'artifacts':str(out),'coreMenus':len(allowed)})
        for line in commands():
            started_at=datetime.now().astimezone().isoformat()
            started_clock=time.monotonic()
            try:
                current = json.loads(line)
                op = current['op']
                active_action.update({k:current[k] for k in ('op','page','frame','selector') if k in current})
                active_action['startedAt']=started_at
                if op == 'close':
                    save()
                    emit({'status':'completed','closing':True})
                    break
                p=pages[str(current.get('page','0'))]
                f=get_frame(p,current) if op not in ['menu','menu_search','pages','evidence','responses','response_body','recover','set_output','close_page'] else None
                loc=f.locator(current['selector']) if f and 'selector' in current else None
                if loc and op not in ['eval','inspect']:
                    # Duplicate ids and hidden operation panels are present in this UI.
                    visible=loc.filter(visible=True)
                    if visible.count()==1: loc=visible
                before_dialogs=len(report['dialogs'])
                if op in ['menu','menu_search']:
                    refresh_menus()
                if op=='menu': result=open_menu(str(current['id']))
                elif op=='set_output':
                    destination=task_output(current['out'])
                    destination.mkdir(parents=True,exist_ok=True)
                    previous_out=str(out)
                    save()
                    out=destination
                    if args.serve:
                        task_log=(out/'driver.log').open('a',encoding='utf-8',buffering=1)
                        sys.stdout=sys.stderr=task_log
                    report={'actions': [], 'dialogs': [], 'pageErrors': [], 'responses': [], 'downloads': [], 'startup':startup}
                    responses.clear()
                    before_dialogs=0
                    (out/'core-menu-scope.json').write_text(json.dumps(scope,ensure_ascii=False,indent=2),'utf-8')
                    result={'previousOutput':previous_out,'artifacts':str(out),'browserSessionPreserved':True}
                elif op=='recover':
                    previous=evidence('before-recover')
                    page.goto(base_url,wait_until='domcontentloaded')
                    menu=None
                    by_id={}
                    scope=classify([])
                    allowed=set()
                    result={'session':page.evaluate(SESSION_JS),'previousEvidence':previous,'replayedBusinessActions':False}
                elif op=='menu_search': result=[n for n in scope['allowed']+scope.get('unclassified',[]) if current.get('query','').lower() in ('/'.join(n['path'])+' '+n['url']+' '+n['sourceId']).lower()][:200]
                elif op=='pages': result=[{'id':key,'closed':v.is_closed(),'url':v.url,'frames':[
                    {'index':v.frames.index(r['frame']),'name':r['frame'].name,'url':r['frame'].url,
                     **{k:item for k,item in r.items() if k not in ['frame']}} for r in frame_inventory(v)] if not v.is_closed() else []} for key,v in list(pages.items())]
                elif op=='inspect': result=capture_frames(p,f,snap_js)
                elif op=='eval': result=f.evaluate(current['expression'])
                elif op=='explain':
                    result=loc.evaluate("""element=>{
                        const w=element.ownerDocument.defaultView;
                        const events={};
                        for(const type of ['click','dblclick','change','blur','focus','keyup','keydown','contextmenu']){
                            const handler=element['on'+type];
                            if(handler)events[type]=handler.toString();
                        }
                        const functions={};
                        const todo=Object.values(events).join(String.fromCharCode(10));
                        for(const match of todo.matchAll(/([A-Za-z_$][\\w$]*(?:\\.[A-Za-z_$][\\w$]*)?)\\s*\\(/g)){
                            const name=match[1];
                            try{let value=name.split('.').reduce((o,k)=>o?.[k],w);
                                if(typeof value==='function'&&!['onclick','ondblclick'].includes(name))functions[name]=value.toString();
                            }catch(error){}
                        }
                        const form=element.form||element.closest('form');
                        return {url:w.location.href,element:{tag:element.tagName,id:element.id,name:element.name,type:element.type},
                            events,functions,form:form?{action:form.action,target:form.target,method:form.method,enctype:form.enctype}:null};
                    }""")
                    routes=set()
                    for body in list(result['events'].values())+list(result['functions'].values()):
                        routes.update(__import__('re').findall(r"[\"']([^\"']+\.jsp[^\"']*)",body))
                    result['jspRoutes']=sorted(routes)
                elif op=='wait': result=f.wait_for_function(current['expression'],timeout=current.get('timeout',12000)).json_value()
                elif op=='click': result=loc.click(button=current.get('button','left'))
                elif op=='dblclick': result=loc.dblclick()
                elif op=='fill':
                    text=current['text']
                    if loc.evaluate("e => e instanceof HTMLInputElement && e.type.toLowerCase() === 'password'"):
                        current['text']='[redacted]'
                    result=loc.fill(text)
                elif op=='press': result=loc.press(current['key'])
                elif op=='focus': result=loc.focus()
                elif op=='hover': result=loc.hover()
                elif op=='scroll':
                    loc.hover()
                    before=loc.evaluate('(e)=>({left:e.scrollLeft,top:e.scrollTop,width:e.scrollWidth,visibleWidth:e.clientWidth})')
                    p.mouse.wheel(current.get('x',0),current.get('y',0))
                    p.wait_for_timeout(150)
                    after=loc.evaluate('(e)=>({left:e.scrollLeft,top:e.scrollTop})')
                    method='mouse.wheel'
                    if current.get('x',0) and after['left']==before['left'] and before['width']>before['visibleWidth']:
                        loc.evaluate('(e,delta)=>e.scrollBy(delta.x,delta.y)',{'x':current.get('x',0),'y':current.get('y',0)})
                        after=loc.evaluate('(e)=>({left:e.scrollLeft,top:e.scrollTop})')
                        method='element.scrollBy'
                    result={'before':before,'after':after,'method':method}
                elif op=='select': result=loc.select_option(current['value'])
                elif op=='check': result=loc.check() if current.get('checked',True) else loc.uncheck()
                elif op=='file': result=loc.set_input_files(current.get('files',[]))
                elif op=='code': result=choose_code(f,current['selector'],current.get('value'))
                elif op=='calendar_day': result=choose_calendar_day(p,f,current['selector'],int(current['day']))
                elif op=='grid_select': result={'selectedRow':choose_grid_row(f,current['grid'],int(current.get('row',0)))}
                elif op=='verify':
                    checks=[]
                    for check in current['checks']:
                        if 'expression' in check: actual=f.evaluate(check['expression'])
                        else:
                            target=f.locator(check['selector'])
                            kind=check.get('property','value')
                            if kind=='value': actual=target.input_value()
                            elif kind=='text': actual=target.inner_text()
                            elif kind=='count': actual=target.count()
                            elif kind=='checked': actual=target.is_checked()
                            elif kind=='visible': actual=target.is_visible()
                            else: raise ValueError('Unsupported check property: '+kind)
                        matched=actual==check['equals'] if 'equals' in check else bool(actual)
                        checks.append({'check':check,'actual':actual,'passed':matched})
                    if not all(c['passed'] for c in checks): raise AssertionError(json.dumps(checks,ensure_ascii=False))
                    result={'checks':checks,'verified':True}
                elif op=='open_window':
                    before={key:v.url for key,v in pages.items() if not v.is_closed()}
                    before_navigation=dict(navigation_versions)
                    loc.dblclick() if current.get('double') else loc.click()
                    found=None
                    for _ in range(150):
                        for key,v in list(pages.items()):
                            if not v.is_closed() and (key not in before or v.url!=before[key] or navigation_versions[key]>before_navigation.get(key,0)):
                                found=(key,v)
                                break
                        if found: break
                        p.wait_for_timeout(100)
                    if not found: raise RuntimeError('No new or reused window navigation was observed')
                    key,window=found
                    window.wait_for_load_state('domcontentloaded')
                    result={'page':key,'url':window.url,'reused':key in before,'previousUrl':before.get(key)}
                elif op=='popup':
                    with p.expect_popup(timeout=15000) as event:
                        loc.dblclick() if current.get('double') else loc.click()
                    popup=event.value
                    popup.wait_for_load_state('domcontentloaded')
                    popup.set_default_timeout(45000)
                    result={'page':next(k for k,v in pages.items() if v is popup),'url':popup.url}
                elif op=='download':
                    with p.expect_download(timeout=20000) as event: loc.click()
                    download=event.value
                    dest=out/('download-'+str(len(report['downloads']))+'-'+Path(download.suggested_filename).name)
                    download.save_as(dest)
                    result={'name':download.suggested_filename,'path':str(dest),'bytes':dest.stat().st_size,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'failure':download.failure()}
                    report['downloads'].append(result)
                elif op=='close_page': result=p.close()
                elif op=='evidence': result=evidence(current.get('label','snapshot'))
                elif op=='responses': result=report['responses'][-current.get('last',12):]
                elif op=='response_body':
                    selected=next(r for r in reversed(responses) if current['contains'] in r.url)
                    body=selected.text()
                    (out/f'response-{len(report["actions"]):03d}.txt').write_text(body,'utf-8')
                    result={'status':selected.status,'url':selected.url,'text':body[:current.get('limit',10000)]}
                else: raise ValueError('Unknown operation: '+op)
                record={'command':current,'status':'completed','result':result,'dialogs':report['dialogs'][before_dialogs:]}
            except Exception as error:
                record={'command':current,'status':'failed','error':str(error)}
            record.update(startedAt=started_at,completedAt=datetime.now().astimezone().isoformat(),
                          durationSeconds=round(time.monotonic()-started_clock,3))
            active_action.clear()
            report['actions'].append(record)
            save()
            emit(record)
        browser.close()
        if server: server.shutdown()
    emit({'closed':True,'artifacts':str(out)})


if __name__=='__main__': main()
