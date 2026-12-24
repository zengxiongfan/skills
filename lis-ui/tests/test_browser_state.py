"""Browser regressions using local DOM fixtures, not LIS business acceptance."""
import html
import json
import os
import socket
import subprocess
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit
from pathlib import Path
import sys
import unittest

from playwright.sync_api import sync_playwright

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
from lis_structure import resolve_frame
from session_state import SESSION_JS, FEEDBACK_JS, check_reuse, same_application
from frame_observer import capture_frames
from interaction_ops import choose_code


def iframe(name, content, hidden=False):
    return '<iframe name="' + name + '" ' + ('style="display:none" ' if hidden else '') + 'srcdoc="' + html.escape(content, quote=True) + '"></iframe>'


class ReuseTests(unittest.TestCase):
    def test_origin_port_and_context_path_are_all_checked(self):
        self.assertTrue(same_application('http://localhost:8080/lis/', 'http://localhost:8080/lis/index.jsp'))
        self.assertTrue(same_application('https://example.test/', 'https://example.test:443/index.jsp'))
        for actual in ['http://localhost:8080/lis-old/index.jsp', 'http://localhost:8081/lis/',
                       'https://localhost:8080/lis/', 'https://other.test/lis/', 'about:blank']:
            with self.subTest(actual=actual):
                self.assertFalse(same_application('http://localhost:8080/lis/', actual))

    def test_reuse_allows_login_page_but_refuses_other_environment_and_headless(self):
        health={'headless':False,'baseUrl':'http://localhost:8080/lis/'}
        session={'state':'menu_ready','mainUrl':'http://localhost:8080/lis/index.jsp'}
        check_reuse(health, session, health['baseUrl'], True)
        with self.assertRaisesRegex(ValueError, 'another application'):
            check_reuse(health, session, 'https://uat.example.test/')
        check_reuse(health, {**session,'state':'login_required'}, health['baseUrl'])
        with self.assertRaisesRegex(ValueError, 'unknown'):
            check_reuse(health, {**session,'state':'unknown'}, health['baseUrl'])
        with self.assertRaisesRegex(ValueError, 'headless'):
            check_reuse({**health,'headless':True}, session, health['baseUrl'], True)
        with self.assertRaisesRegex(ValueError, 'another application'):
            check_reuse(health, {**session,'mainUrl':'https://uat.example.test/'}, health['baseUrl'])


class BrowserStateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw=sync_playwright().start()
        cls.browser=cls.pw.chromium.launch(headless=os.environ.get('LIS_TEST_HEADED') != '1')
        cls.snapshot=(SCRIPTS/'frame_snapshot.js').read_text('utf-8')

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def setUp(self):
        self.page=self.browser.new_page()
        self.addCleanup(self.page.close)

    def load(self, content, frame_count):
        self.page.set_content(content)
        self.page.wait_for_function('(n) => {const count=w=>1+[...Array(w.frames.length)].reduce((s,_,i)=>s+count(w.frames[i]),0); return count(window)===n}', arg=frame_count)
        for frame in self.page.frames:
            frame.wait_for_load_state('load')

    def test_optional_observer_records_button_recovery_without_form_values(self):
        self.page.set_content('''<title>组件观测验证</title><input type=password value="fixture-secret">
          <button id=sample onclick="this.disabled=true;setTimeout(()=>this.disabled=false,100)">保存</button>''')
        self.page.evaluate((SCRIPTS/'ui_observer.js').read_text('utf-8'))
        self.page.locator('#sample').click()
        self.page.wait_for_function('window.__lisUiProbe.beats>0 && !document.querySelector("#sample").disabled')
        observed=self.page.evaluate('window.__lisUiProbe')
        states=[event['disabled'] for event in observed['buttonEvents'] if event['id']=='sample']
        self.assertEqual(states,[True,False])
        self.assertNotIn('fixture-secret',json.dumps(observed))
        self.assertTrue(observed['lastBeatAt'])

    def test_login_overrides_cached_menu_and_does_not_read_password(self):
        menu='<script>window.MenuTree={nodes:{"0_1":"cached"}}</script>'
        login='<input type=password value="fixture-secret"><button id=logon>登录</button>'
        self.load(iframe('fraMenu',menu)+iframe('fraInterface',login), 3)
        result=self.page.evaluate(SESSION_JS)
        self.assertEqual(result['state'], 'login_required')
        self.assertFalse(result['menuInventoryUsable'])
        self.assertNotIn('fixture-secret', str(result))
        snapshot=self.page.evaluate(self.snapshot)
        self.assertNotIn('fixture-secret', str(snapshot))

    def test_menu_readiness_does_not_claim_server_authentication(self):
        self.load(iframe('fraMenu','<script>window.MenuTree={nodes:{"0_1":"item"}}</script>'), 2)
        self.assertEqual(self.page.evaluate(SESSION_JS)['state'], 'menu_ready')

    def test_feedback_readiness_uses_visible_controls_instead_of_picture_parameter(self):
        self.page.set_content('<h1>系统信息</h1><p>正在保存数据</p><input id=butSubmit type=button value=确定 style="display:none">')
        self.assertEqual(self.page.evaluate(FEEDBACK_JS)['state'],'pending')
        self.page.set_content('<h1>系统信息</h1><p>操作成功!</p><input id=butSubmit type=button value=确定>')
        state=self.page.evaluate(FEEDBACK_JS)
        self.assertEqual(state['state'],'feedback')
        self.assertIn('操作成功',state['text'])

    def test_hidden_login_frame_does_not_override_menu(self):
        menu='<script>window.MenuTree={nodes:{"0_1":"item"}}</script>'
        login='<input type=password><button id=logon>登录</button>'
        self.load(iframe('fraMenu',menu)+iframe('hidden',login, True),3)
        self.assertEqual(self.page.evaluate(SESSION_JS)['state'], 'menu_ready')

    def test_nested_business_shells_resolve_to_the_terminal_frame(self):
        inner=iframe('fraInterface','<input id=inner value=inner>')
        self.load(iframe('fraInterface','<input id=outer value=outer>'+inner),3)
        self.assertEqual(resolve_frame(self.page,'fraInterface').locator('#inner').input_value(),'inner')
        self.assertEqual(resolve_frame(self.page,'top/0/0').locator('#inner').input_value(),'inner')
        snapshot=self.page.evaluate(self.snapshot)
        self.assertEqual(snapshot['frames'][2]['indexPath'],'top/0/0')
        outer=self.page.main_frame.child_frames[0]
        with self.page.expect_event('framedetached', predicate=lambda f: f is outer):
            self.page.locator('iframe').evaluate('(e)=>e.remove()')
        with self.assertRaisesRegex(ValueError, 'no longer exists'):
            resolve_frame(self.page,'top/0/0')

    def test_sibling_business_frames_are_ambiguous(self):
        self.load(iframe('fraInterface','one')+iframe('fraInterface','two'),3)
        with self.assertRaisesRegex(ValueError, 'Ambiguous'):
            resolve_frame(self.page,'fraInterface')

    def test_sliding_tabs_choose_visible_business_frame_and_preserve_inactive_data(self):
        self.load('<div style="position:relative;width:600px;height:200px;overflow:hidden">'+
                  '<div id=panes style="position:absolute;left:0;width:2000px;display:flex">'+
                  iframe('fraInterface','<input id=first value=unsaved>')+
                  iframe('fraInterface','<input id=second value=two>')+'</div></div>',3)
        # Each frame occupies the viewport width: only one pane can be actionable.
        self.page.locator('iframe').evaluate_all('(es)=>es.forEach(e=>{e.style.width="600px";e.style.flexShrink="0"})')
        self.assertEqual(resolve_frame(self.page).locator('#first').input_value(),'unsaved')
        self.page.locator('#panes').evaluate('(e)=>e.style.left="-604px"')
        self.assertEqual(resolve_frame(self.page).locator('#second').input_value(),'two')
        self.page.locator('#panes').evaluate('(e)=>e.style.left="0px"')
        self.assertEqual(resolve_frame(self.page).locator('#first').input_value(),'unsaved')

    def test_cross_origin_frame_capture_keeps_business_controls_and_paths(self):
        def respond(route):
            if route.request.url.startswith('http://portal.test/'):
                content='<frameset cols="*"><frame name=fraInterface src="http://nbs.test/business"></frameset>'
            else:
                content='<form action="Save.jsp" target="fraSubmit"><input id=condition onchange="this.title=1"></form>'
            route.fulfill(status=200,content_type='text/html',body=content)
        self.page.route('**/*',respond)
        self.page.goto('http://portal.test/')
        self.assertEqual(self.page.locator('body').count(),0)
        self.assertEqual(self.page.evaluate('document.body.tagName'),'FRAMESET')
        result=capture_frames(self.page,self.page.main_frame,self.snapshot)
        self.assertEqual(len(result['frames']),2)
        business=result['frames'][1]
        self.assertEqual(business['indexPath'],'top/0')
        self.assertTrue(business['frameVisible'])
        self.assertEqual(business['controls'][0]['id'],'condition')
        self.assertIn('change',business['controls'][0]['events'])
        self.assertEqual(business['forms'][0]['target'],'fraSubmit')

    def test_snapshot_reports_component_events_forms_and_unique_selectors(self):
        content='''<form id=fm action="Save.jsp" target="fraSubmit" method=post>
          <input id=duplicate onchange="this.title='changed'" onblur="this.title='blurred'">
          <input id=duplicate><div class=easyui-tabs><button role=tab>页签</button></div>
          <div class=datagrid-mask>loading</div></form>'''
        self.load(content+iframe('fraSubmit','<button id=hiddenButton>hidden frame control</button>',True),2)
        snapshot=self.page.evaluate(self.snapshot)
        top=snapshot['frames'][0]
        self.assertEqual(top['forms'][0]['target'],'fraSubmit')
        fields=[c for c in top['controls'] if c.get('id')=='duplicate']
        self.assertEqual(len(fields),2)
        for field in fields:
            self.assertEqual(self.page.locator(field['selector']).count(),1)
        self.assertIn('change',fields[0]['events'])
        self.assertIn('blur',fields[0]['events'])
        self.assertTrue(any(h['kind']=='tabs' for h in top['componentHints']))
        self.assertTrue(any(h['kind']=='loading_mask' for h in top['componentHints']))
        self.assertFalse(snapshot['frames'][1]['frameVisible'])

    def test_code_picker_verifies_code_and_name_in_both_mapping_orders(self):
        for order in [[0,1],[1,0]]:
            with self.subTest(order=order):
                self.page.set_content('''<input id=field ondblclick="openCodes()"><input id=other><input id=stale value=untouched>
                  <span id=spanCode><select name=codeselect size=3><option value=44>44-旧字段选项</option></select></span>
                  <script>
                  var targets=[document.querySelector('#stale')],order=[0],rows=[['44','广东省']];
                  window.mCs={getVar:k=>k==='ShowCodeObj'?targets:order};
                  window.mVs={getVar:k=>rows};
                  function openCodes(){setTimeout(()=>{
                    targets=[document.querySelector('#field'),document.querySelector('#other')];
                    order=ORDER;
                    document.querySelector('#spanCode').innerHTML='<select name=codeselect size=3 onclick="commit(this)"><option value=44>44-广东省</option></select>';
                  },80);}
                  function commit(s){targets.forEach((e,i)=>e.value=rows[0][order[i]]);s.style.display='none';targets[0].focus();}
                  // Reproduces a name field keyup handler that can undo Enter's writeback.
                  document.querySelector('#field').onkeyup=()=>{targets.forEach(e=>e.value='');};
                  </script>'''.replace('ORDER',str(order)))
                result=choose_code(self.page.main_frame,'#field','44')
                self.assertEqual(result['selectedCode'],'44')
                self.assertEqual(result['fieldValue'],['44','广东省'][order[0]])
                self.assertTrue(all(b['actual']==b['expected'] for b in result['writebacks']))
                self.assertEqual(self.page.locator('#stale').input_value(),'untouched')


class LoginFlowTests(unittest.TestCase):
    """Exercise the real CLI/driver against a local login form and fresh menus."""
    def test_start_fill_click_recover_and_login_again(self):
        class Site(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def reply(self, body):
                data=body.encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type','text/html; charset=utf-8')
                self.send_header('Content-Length',str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def do_GET(self):
                route=urlsplit(self.path)
                if route.path=='/':
                    self.reply('<frameset cols="25%,75%"><frame name=fraMenu src="/empty">'
                               '<frame id=fraInterface name=fraInterface src="/login"></frameset>')
                elif route.path=='/login':
                    self.reply('<form method=post action="/login" target="_top">'
                               '<input id=UserCode2 name=user><input id=PWD2 name=password type=password>'
                               '<button id=logon>登录</button></form>')
                elif route.path=='/menu':
                    account=parse_qs(route.query)['account'][0]
                    self.reply('<script>window.MenuTree={divider:"_",nodes:{"0_3003":'+
                               json.dumps({'text':'承保处理','url':'../app/'+account+'.jsp'})+
                               '},getAttribute:(v,k)=>v[k]||""};</script>')
                else:
                    self.reply('<p>Ready</p>')

            def do_POST(self):
                fields=parse_qs(self.rfile.read(int(self.headers['Content-Length'])).decode())
                if fields.get('password')!=['test & + value']:
                    return self.reply('<p>Invalid login</p>')
                account=fields['user'][0]
                self.reply('<frameset cols="25%,75%"><frame name=fraMenu src="/menu?account='+account+'">'
                           '<frame name=fraInterface src="/home"></frameset>')

        site=ThreadingHTTPServer(('127.0.0.1',0),Site)
        threading.Thread(target=site.serve_forever,daemon=True).start()
        self.addCleanup(site.server_close)
        self.addCleanup(site.shutdown)
        with socket.socket() as reservation:
            reservation.bind(('127.0.0.1',0))
            port=reservation.getsockname()[1]
        target_url=f'http://127.0.0.1:{site.server_port}/'
        env={**os.environ,'LIS_URL':'http://127.0.0.1:1/wrong-deployment/','PYTHONUTF8':'1'}
        for key in ('LIS_USER','LIS_PASSWORD','LIS_KB_ROOT','LIS_MENU_SCOPE_FILE'):
            env.pop(key,None)
        def cli(*args,input=None):
            done=subprocess.run([sys.executable,str(SCRIPTS/'lis_cli.py'),'--port',str(port),*args],
                                capture_output=True,encoding='utf-8',env=env,timeout=75,input=input)
            self.assertEqual(done.returncode,0,done.stdout+done.stderr)
            return json.loads(done.stdout)
        with tempfile.TemporaryDirectory(prefix='lis-login-test-') as output:
            try:
                started=cli('start','--headed','--url',target_url,'--out',output)
                self.assertFalse(started['headless'])
                self.assertEqual(started['baseUrl'],target_url)
                self.assertGreater(started['startup']['driverReadySeconds'],0)
                self.assertEqual(cli('status')['session']['state'],'login_required')
                cli('inspect')
                # Starting again on the login page reuses the same driver.
                self.assertEqual(cli('start','--headed','--url',target_url,'--out',output)['artifacts'],started['artifacts'])
                for account in ('first','second'):
                    if account=='first':
                        cli('fill','#UserCode2',account)
                        cli('fill','#PWD2','test & + value')
                        cli('click','#logon')
                    else:
                        result=cli('action','--stdin',input=json.dumps([
                            {'op':'fill','selector':'#UserCode2','text':account},
                            {'op':'fill','selector':'#PWD2','text':'test & + value'},
                            {'op':'click','selector':'#logon'}]))
                        self.assertEqual(len(result['results']),3)
                        self.assertTrue(all(r['status']=='completed' for r in result['results']))
                    menus=cli('menus')['result']
                    self.assertEqual([n['url'] for n in menus],['../app/'+account+'.jsp'])
                    self.assertEqual(cli('status')['session']['state'],'menu_ready')
                    if account=='first':
                        recovered=cli('recover')['result']
                        self.assertFalse(recovered['replayedBusinessActions'])
                        self.assertEqual(cli('status')['session']['state'],'login_required')
                failed=subprocess.run([sys.executable,str(SCRIPTS/'lis_cli.py'),'--port',str(port),'action','--stdin'],
                    input=json.dumps([{'op':'unsupported_probe'},{'op':'fill','selector':'#must_not_execute','text':'skipped'}]),
                    capture_output=True,encoding='utf-8',env=env,timeout=10)
                self.assertEqual(failed.returncode,1)
                self.assertEqual(len(json.loads(failed.stdout)['results']),1)
                records=json.loads((Path(output)/'session.json').read_text('utf-8'))['actions']
                self.assertEqual(sum(r['command']['op']=='click' for r in records),2)
            finally:
                cli('stop')
                # On Windows the listening socket can close just before the
                # detached process releases its stdout file handle.
                log=Path(output)/'driver.log'
                deadline=time.monotonic()+5
                while log.exists():
                    try:
                        log.rename(log.with_suffix('.closed'))
                    except PermissionError:
                        if time.monotonic()>=deadline:
                            raise
                        time.sleep(.05)
                    else:
                        break


if __name__ == '__main__':
    unittest.main()
