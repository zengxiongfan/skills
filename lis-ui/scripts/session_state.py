"""Read current UI session state without credentials or backend requests."""
from urllib.parse import urlsplit, unquote


DEFAULT_URL = 'https://icis-uat.test-cignacmb.com/indexlis.jsp'

# A rendered menu is only a UI readiness signal, not proof of server authentication.
SESSION_JS = r"""(() => {
  const loginFrames=[], menuFrames=[], errors=[];
  function visible(e) {
    const s=e.ownerDocument.defaultView.getComputedStyle(e);
    return Array.from(e.getClientRects()).some(r=>r.width>0 && r.height>0) && s.display!=='none' && s.visibility!=='hidden';
  }
  function walk(w,path,ancestorVisible) {
    try {
      const d=w.document;
      const login=d.querySelector('#logon');
      if(ancestorVisible && login && visible(login) && d.querySelector('input[type=password]'))
        loginFrames.push({path,url:w.location.href});
      if(w.MenuTree?.nodes && Object.keys(w.MenuTree.nodes).length)
        menuFrames.push({path,url:w.location.href,nodeCount:Object.keys(w.MenuTree.nodes).length});
      for(let i=0;i<w.frames.length;i++) {
        const child=w.frames[i];
        walk(child,path+'/'+i,ancestorVisible && !!child.frameElement && visible(child.frameElement));
      }
    } catch(e) { errors.push({path,error:e.message}); }
  }
  walk(window,'top',true);
  const state=loginFrames.length?'login_required':menuFrames.length?'menu_ready':'unknown';
  return {state,mainUrl:location.href,loginFrames,menuFrames,errors,
    menuInventoryUsable:state==='menu_ready'};
})()"""


def same_application(expected, observed):
    """Match origin AND deployment root, keeping adjacent context paths distinct."""
    target, actual = urlsplit(expected), urlsplit(observed)
    if target.scheme.lower() not in ('http', 'https') or actual.scheme.lower() not in ('http', 'https'):
        return False
    def origin(url):
        return (url.scheme.lower(), (url.hostname or '').lower(), url.port or (443 if url.scheme.lower() == 'https' else 80))
    if origin(target) != origin(actual):
        return False
    root = unquote(target.path or '/')
    if not root.endswith('/'):
        root = root.rsplit('/', 1)[0] + '/'
    path = unquote(actual.path or '/')
    return path == root.rstrip('/') or path.startswith(root)


def check_reuse(health, session, expected_url, headed=False):
    observed = health.get('baseUrl') or session.get('mainUrl', '')
    if not same_application(expected_url, observed) or not same_application(expected_url, session.get('mainUrl', '')):
        raise ValueError('Existing driver targets another application: ' + observed +
                         '; requested ' + expected_url + '. Use its matching LIS_URL or a different --port; the existing browser was preserved.')
    if headed and health.get('headless') is not False:
        raise ValueError('Existing driver is headless. Preserve needed page data, stop it, then start --headed; the existing browser was preserved.')
    if session.get('state') not in ('menu_ready', 'login_required'):
        raise ValueError('Existing browser session is ' + session.get('state', 'unknown') +
                         '. Inspect current windows. No business actions were replayed.')


FEEDBACK_JS = r"""(() => {
  const button=document.querySelector('#butSubmit');
  const ready=!!button && !button.disabled && Array.from(button.getClientRects()).some(r=>r.width>0&&r.height>0);
  return {title:document.title,text:(document.body?.innerText||'').trim(),
    state:ready?'feedback':'pending',confirmSelector:ready?'#butSubmit':null};
})()"""


def read_feedback(request):
    """MessagePage picture=C can also report success: inspect content and controls."""
    response=request({'op':'pages'})
    if response.get('status') != 'completed':
        raise ValueError('Cannot inspect feedback windows: '+str(response.get('error')))
    messages=[]
    for page in response['result']:
        if not urlsplit(page['url']).path.lower().endswith('/common/jsp/messagepage.jsp'):
            continue
        if page['closed']:
            messages.append({'page':page['id'],'url':page['url'],'state':'closed'})
            continue
        observed=request({'op':'eval','page':page['id'],'frame':'top','expression':FEEDBACK_JS})
        state=observed['result'] if observed.get('status')=='completed' else {'state':'unavailable','error':observed.get('error')}
        messages.append({'page':page['id'],'url':page['url'],**state})
    return messages
