"""Small interaction primitives verified against the local issuance UI.

These operate visible controls; JavaScript is used only to observe framework state.
"""
import re


def find_calendar(page):
    for candidate in page.frames:
        if not (candidate.locator('.WdateDiv').count() or candidate.locator('td.Wday,td.Wwday').count()):
            continue
        if candidate.frame_element().is_visible():
            return candidate
    return None


def choose_code(frame, field_selector, code=None):
    """Choose a real option and verify the declared ShowCodeObj/Order bindings."""
    field = frame.locator(field_selector).filter(visible=True)
    field.wait_for(state='visible')
    old = frame.locator('select[name=codeselect]')
    previous = old.element_handle() if old.count() == 1 else None
    field_handle = field.element_handle()
    field.dblclick()
    # CCodeOperate replaces spanCode's select, sometimes after an EX callback.
    frame.wait_for_function("""([field,previous])=>{
      const w=field.ownerDocument.defaultView;
      const lists=[...field.ownerDocument.querySelectorAll('select[name=codeselect]')]
        .filter(s=>[...s.getClientRects()].some(r=>r.width>0&&r.height>0));
      if(lists.length!==1 || lists[0]===previous || !lists[0].options.length)return false;
      if(!w.mCs?.getVar)return true;
      return Array.from(w.mCs.getVar('ShowCodeObj')||[]).includes(field);
    }""",arg=[field_handle,previous],timeout=12000)
    if previous:
        previous.dispose()
    select = frame.locator('select[name=codeselect]').filter(visible=True)
    select.wait_for(state='visible')
    options = select.locator('option').evaluate_all('(options)=>options.map(o=>({value:o.value,text:o.text}))')
    if not options:
        raise RuntimeError('Code picker has no options')
    selected_code = options[0]['value'] if code is None else str(code)
    selected = next((o for o in options if o['value'] == selected_code), None)
    if selected is None:
        raise RuntimeError('Requested code is absent from the current field list: '+selected_code)
    # Read the row from the code cache when possible; text is only a two-column fallback.
    row = select.evaluate(r"""(s,code)=>{
      const w=s.ownerDocument.defaultView,h=s.getAttribute('onclick')||'';
      const m=h.match(/setFieldValue\s*\(\s*this\s*,\s*'([^']*)'\s*,\s*'([^']*)'\s*,\s*'([^']*)'/);
      if(!m || !w.mVs?.getVar)return null;
      const rows=w.mVs.getVar(m[1]+m[2]+m[3]);
      if(typeof rows!=='object')return null;
      const row=Array.from(rows).find(r=>String(r[0])===code);
      return row?Array.from(row).map(v=>v==null?'':String(v)):null;
    }""",selected_code)
    if row is None:
        prefix=selected_code+'-'
        row=[selected_code,selected['text'][len(prefix):]] if selected['text'].startswith(prefix) else [selected_code]
    bindings=field.evaluate_handle("""e=>{
      const w=e.ownerDocument.defaultView;
      const targets=w.mCs?.getVar? w.mCs.getVar('ShowCodeObj'):null;
      const order=w.mCs?.getVar? w.mCs.getVar('ShowCodeOrder'):null;
      return typeof targets==='object' && targets?.length
        ? {targets:Array.from(targets),order:Array.from(order||[])} : {targets:[e],order:[0]};
    }""")
    select.select_option(value=selected_code)
    # Enter's keyup can hit the refocused name input and reopen/clear its picker.
    # Clicking the actual selected option avoids that second field handler.
    if select.is_visible():
        select.locator('option:checked').click()
    writebacks=bindings.evaluate("""(b,row)=>b.targets.map((e,i)=>({
      id:e.id,name:e.name,column:b.order[i],actual:e.value,connected:e.isConnected,
      expected:row[b.order[i]],checked:b.order[i]<row.length && b.order[i]>=0
    }))""",row)
    bindings.dispose()
    actual = field_handle.input_value()
    field_handle.dispose()
    if not writebacks or any(not b['connected'] or not b['checked'] or b['actual']!=b['expected'] for b in writebacks):
        raise RuntimeError('Code picker bindings did not match; inspect current values before retry: '+str(writebacks))
    return {'options': options[:20], 'optionCount':len(options), 'optionsTruncated':len(options)>20,
            'selectedCode': selected_code,'fieldValue':actual,'writebacks':writebacks}


def choose_calendar_day(page, frame, field_selector, day):
    """My97 creates an inline blank/inherited-URL iframe: recognize its content."""
    frame.locator(field_selector + ' + img').click()
    calendar = None
    for _ in range(40):
        calendar = find_calendar(page)
        if calendar:
            break
        page.wait_for_timeout(100)
    if not calendar:
        raise RuntimeError('Calendar iframe was not observed')
    calendar.locator('body').wait_for()
    calendar.locator('td.Wday,td.Wwday,td.Wtoday,td.Wselday').filter(has_text=re.compile(r'^' + str(day) + r'$')).first.click()
    actual = frame.locator(field_selector).input_value()
    if not actual.endswith(f'-{day:02d}'):
        raise RuntimeError('Calendar day did not write back: ' + actual)
    return {'pickedDate': actual, 'calendarUrl': calendar.url}


def choose_grid_row(frame, grid_name, row_index=0):
    """MulLine selection is the row radio, not an arbitrary table cell."""
    if not re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$]*', grid_name):
        raise ValueError('Invalid grid identifier')
    frame.locator(f'#{grid_name}Sel{row_index}').check()
    frame.wait_for_function(f'{grid_name}.getSelNo() === {row_index + 1}', timeout=3000)
    return row_index + 1
