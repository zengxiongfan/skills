"""Read each Playwright frame in its own origin without disabling browser isolation."""
from datetime import datetime, timezone


VIEW_JS = """e=>{
  const r=e.getBoundingClientRect(), w=e.ownerDocument.defaultView;
  let l=Math.max(0,r.left),t=Math.max(0,r.top),right=Math.min(w.innerWidth,r.right),bottom=Math.min(w.innerHeight,r.bottom);
  for(let p=e.parentElement;p;p=p.parentElement){
    const s=w.getComputedStyle(p),b=p.getBoundingClientRect();
    if(/hidden|clip|auto|scroll/.test(s.overflowX)){l=Math.max(l,b.left);right=Math.min(right,b.right);}
    if(/hidden|clip|auto|scroll/.test(s.overflowY)){t=Math.max(t,b.top);bottom=Math.min(bottom,b.bottom);}
  }
  return right>l && bottom>t;
}"""


def frame_in_viewport(frame):
    while frame.parent_frame:
        element=frame.frame_element()
        if not element.is_visible() or not element.evaluate(VIEW_JS):
            return False
        frame=frame.parent_frame
    return True


def frame_inventory(page):
    records = []
    def walk(frame, path, inherited_visible, inherited_viewport):
        try:
            if frame.parent_frame:
                element = frame.frame_element()
                local_visible = element.is_visible()
                descriptor = element.evaluate('(e)=>({id:e.id,name:e.name})')
                local_viewport = element.evaluate(VIEW_JS)
            else:
                local_visible, descriptor, local_viewport = True, None, True
            visible = inherited_visible and local_visible
            viewport = inherited_viewport and visible and local_viewport
            records.append({'frame':frame,'indexPath':path,'frameVisible':visible,'inViewport':viewport,'frameElement':descriptor})
            for index, child in enumerate(frame.child_frames):
                if not child.is_detached():
                    walk(child, path+'/'+str(index), visible, viewport)
        except Exception as error:
            records.append({'frame':frame,'indexPath':path,'error':str(error)})
    walk(page.main_frame, 'top', True, True)
    return records


def capture_frames(page, root, script):
    frames = []
    inventory = frame_inventory(page)
    root_record = next((r for r in inventory if r['frame'] is root), None)
    if root_record is None:
        raise ValueError('Requested frame was detached; read windows again')
    root_path = root_record['indexPath']
    expression = '(options)=>{const __lisSnapshotOptions=options;return '+script+';}'
    for record in inventory:
        path = record['indexPath']
        if path != root_path and not path.startswith(root_path+'/'):
            continue
        frame = record['frame']
        meta = {k:v for k,v in record.items() if k != 'frame'}
        try:
            if 'error' in record:
                raise ValueError(record['error'])
            snapshot = frame.evaluate(expression, {'recursive':False})['frames'][0]
            snapshot.update(meta)
            snapshot['path'] = path
            for hint in snapshot.get('componentHints', []):
                hint['visible'] = record['frameVisible'] and hint['visible']
            frames.append(snapshot)
        except Exception as error:
            frames.append({**meta,'url':frame.url,'error':str(error)})
    return {'capturedAt':datetime.now(timezone.utc).isoformat(),'frames':frames}
