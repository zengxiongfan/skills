(() => {
  const frames = [];
  const visible = (element) => {
    const style = element.ownerDocument.defaultView.getComputedStyle(element);
    return Array.from(element.getClientRects()).some(r=>r.width>0 && r.height>0) && style.display !== 'none' && style.visibility !== 'hidden';
  };
  const selectorFor = (element) => {
    const doc = element.ownerDocument;
    if (element.id && doc.querySelectorAll('#' + CSS.escape(element.id)).length === 1)
      return '#' + CSS.escape(element.id);
    const parts = [];
    for (let e = element; e && e.nodeType === 1; e = e.parentElement) {
      const peers = e.parentElement ? Array.from(e.parentElement.children).filter(x => x.tagName === e.tagName) : [e];
      parts.unshift(e.tagName.toLowerCase() + (peers.length > 1 ? ':nth-of-type(' + (peers.indexOf(e) + 1) + ')' : ''));
      const candidate = parts.join(' > ');
      if (doc.querySelectorAll(candidate).length === 1) return candidate;
    }
    return null;
  };
  function walk(win, path, indexPath, frameVisible) {
    try {
      const doc = win.document;
      frames.push({
        path, indexPath, frameVisible, url: win.location.href, readyState: doc.readyState, title: doc.title,
        frameElement: win.frameElement ? {id:win.frameElement.id,name:win.frameElement.name} : null,
        scripts: Array.from(doc.scripts).filter(s=>s.src).map(s=>s.src),
        forms: Array.from(doc.forms).map(f=>({id:f.id,name:f.name,action:f.action,target:f.target,method:f.method,enctype:f.enctype})),
        activeElement: doc.activeElement ? {tag:doc.activeElement.tagName,id:doc.activeElement.id,name:doc.activeElement.name} : null,
        runtime: {jquery: win.jQuery?.fn?.jquery || null, mulLineEnter: typeof win.MulLineEnter,
          codePicker: typeof win.showCodeList, datePicker: typeof win.WdatePicker},
        componentHints: [
          ['code_list','select[name=codeselect]'],['calendar','.WdateDiv'],
          ['tabs','.easyui-tabs,.ui-tabs,[role=tablist]'],['tree','.tree,[role=tree]'],
          ['html_dialog','.window,.messager-window,.ui-dialog,[role=dialog]'],
          ['loading_mask','.datagrid-mask,.datagrid-mask-msg,.window-mask'],
          ['grid','.flexigrid,.datagrid,[role=grid]']
        ].flatMap(([kind,selector])=>Array.from(doc.querySelectorAll(selector)).slice(0,30)
          .map(e=>({kind,selector:selectorFor(e),visible:frameVisible && visible(e)}))),
        text: (doc.body?.innerText || '').slice(0, 18000),
        textTruncated: (doc.body?.innerText || '').length > 18000,
        controls: Array.from(doc.querySelectorAll('input:not([type=hidden]),select,textarea,button,a,[onclick],[ondblclick]'))
          .filter(visible).map(element => ({
            tag: element.tagName, type: element.type, id: element.id, name: element.name,
            selector: selectorFor(element),
            value: element.type === 'password' ? '[redacted]' : element.value,
            checked: element.matches('input[type=checkbox],input[type=radio]') ? element.checked : undefined,
            options: element.tagName === 'SELECT' ? Array.from(element.options).slice(0,100).map(o=>({value:o.value,text:o.text,selected:o.selected})) : undefined,
            text: element.type === 'password' ? '[redacted]' :
              (element.matches('input[type=button],input[type=submit],button,a,[onclick],[ondblclick]') ? (element.value || element.innerText || '').slice(0,180) : ''),
            readonly: !!element.readOnly, disabled: !!element.disabled,
            href: element.getAttribute('href'),
            onclick: element.getAttribute('onclick'), ondblclick: element.getAttribute('ondblclick'),
            events: Object.fromEntries(['change','blur','focus','keyup','keydown','contextmenu']
              .map(t=>[t,element.getAttribute('on'+t) || (element['on'+t] ? element['on'+t].toString().slice(0,500) : null)])
              .filter(([,handler])=>handler)),
            label: element.closest('td')?.previousElementSibling?.innerText?.trim() || ''
          }))
      });
      for (let index = 0; (typeof __lisSnapshotOptions === 'undefined' || __lisSnapshotOptions.recursive !== false) && index < win.frames.length; index++) {
        try {
          const child = win.frames[index];
          walk(child, path + '/' + (child.name || index), indexPath + '/' + index,
            frameVisible && !!child.frameElement && visible(child.frameElement));
        } catch(error) { frames.push({path:path+'/'+index,indexPath:indexPath+'/'+index,error:error.message}); }
      }
    } catch (error) { frames.push({path, indexPath, error: error.message}); }
  }
  walk(window, 'top', 'top', true);
  return {capturedAt: new Date().toISOString(), frames};
})()
