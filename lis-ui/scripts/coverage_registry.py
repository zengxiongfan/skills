"""Explicit interaction coverage ledger. No inferred or silent 100% claims."""
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path

from bs4 import BeautifulSoup
from source_catalog import get_ui_root
from task_paths import task_output

ROOT=Path(__file__).resolve().parent
SKILL_ROOT=ROOT.parent
KNOWLEDGE_REGISTRY=ROOT / "coverage.json"


def archive_file(path, registry_root):
    """Keep raw evidence beside the task registry, never in the skill."""
    registry_root=task_output(str(registry_root)).resolve()
    evidence_root=registry_root / "evidence"
    path=Path(path).resolve()
    if not path.is_file():
        raise ValueError("Evidence file does not exist: " + str(path))
    if path.is_relative_to(evidence_root.resolve()):
        return path.relative_to(registry_root).as_posix()
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    dest=evidence_root / (digest[:16] + "-" + path.name)
    dest.parent.mkdir(parents=True,exist_ok=True)
    if not dest.exists():
        shutil.copy2(path,dest)
    elif hashlib.sha256(dest.read_bytes()).hexdigest()!=digest:
        raise ValueError("Evidence destination hash collision: " + str(dest))
    return dest.relative_to(registry_root).as_posix()


def audit_evidence(data, registry_root):
    """Check local task evidence and the curated knowledge references separately."""
    refs=[data.get("scopeFile")]
    items=data.get("families",[])+data.get("instances",[])
    refs += [e for item in items for e in item.get("evidence",[])]
    missing=[]
    for ref in sorted(set(x for x in refs if x)):
        path=(registry_root / ref).resolve()
        if not path.is_relative_to(registry_root.resolve()) or not path.is_file():
            missing.append(ref)
    knowledge_refs=sorted(set(item["reference"] for item in items if item.get("reference")))
    for ref in knowledge_refs:
        path=(SKILL_ROOT / ref).resolve()
        if not path.is_relative_to((SKILL_ROOT/'references').resolve()) or not path.is_file():
            missing.append(ref)
    return {"references":len(set(x for x in refs if x))+len(knowledge_refs),"missingOrExternal":missing}


FAMILIES={
 'frames': '多层 frame 识别与跨框架读取', 'menu':'多级菜单与参数化入口',
 'text':'文本输入、替换、清空', 'textarea':'多行文本', 'select':'原生下拉选择',
 'code':'代码选择、编码名称回填', 'dependent':'字段/表单联动', 'date_blur':'日期失焦格式化',
 'calendar_day':'日历选日', 'calendar_month_year':'日历跨年月', 'datetime':'含时分秒日期',
 'alert':'原生 alert 读取处理', 'confirm':'原生 confirm 分支', 'prompt':'原生 prompt 输入',
 'popup':'新窗口与窗口内框架', 'named_window':'命名窗口复用', 'nested_window':'连续多层窗口',
 'grid_select':'表格单选回填', 'grid_pagination':'表格分页', 'grid_edit':'表格单元格编辑',
 'grid_add_delete':'表格增删行', 'grid_check_all':'表格多选/全选', 'grid_sort':'表格排序',
 'grid_scroll':'长表横向滚动', 'grid_inline_code':'表格内代码选择联动', 'collapse':'区域折叠展开',
 'checkbox_radio':'复选与单选控件', 'upload_validation':'文件选择与格式校验',
 'upload_parse':'真实 multipart 上传、解析、回调', 'download_template':'模板下载',
 'download_export':'查询结果导出及文件内容核对', 'html_message':'HTML 消息/进度窗口',
 'tabs':'页签切换', 'keyboard':'键盘快捷操作', 'print':'打印预览/文件',
 'session_recovery':'会话失效与登录恢复', 'tree':'业务树选择/展开',
}


def build(scope_path, out):
    ui_root=get_ui_root()
    scope=json.loads(scope_path.read_text('utf-8'))
    sources=[]
    by_route={}
    for node in scope['allowed']:
        relative=node['url'].split('?',1)[0].removeprefix('../')
        by_route.setdefault(relative,[]).append(node['sourceId'])
    for relative,ids in by_route.items():
        path=(ui_root/relative).resolve()
        if not path.is_relative_to(ui_root) or not path.is_file():
            sources.append({'id':hashlib.sha256(relative.encode()).hexdigest()[:16],'route':relative,'menus':ids,'state':'missing_source'})
            continue
        raw=path.read_text('utf-8',errors='replace')
        text=re.sub(r'<%--.*?--%>|<!--.*?-->',lambda m:'\n'*m.group().count('\n'),raw,flags=re.S)
        soup=BeautifulSoup(text,'html.parser')
        for index,tag in enumerate(soup.find_all(True)):
            events={key:str(value) for key,value in tag.attrs.items() if key.startswith('on')}
            if tag.name not in ['input','select','textarea','button','a','frame','iframe'] and not events:
                continue
            if tag.name=='input' and str(tag.get('type','text')).lower()=='hidden':
                continue
            signature={'route':relative,'tag':tag.name,'index':index,'id':tag.get('id'),'name':tag.get('name'),
                       'type':tag.get('type'),'events':events}
            signature['key']=hashlib.sha256(json.dumps(signature,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
            sources.append({**signature,'menus':ids,'line':getattr(tag,'sourceline',None),'state':'not_executed','evidence':[]})
    existing=json.loads((out if out.exists() else KNOWLEDGE_REGISTRY).read_text('utf-8'))
    old={n['key']:n for n in existing.get('instances',[]) if 'key' in n}
    for item in sources:
        if item.get('key') in old:
            item['state']=old[item['key']]['state'];item['evidence']=old[item['key']].get('evidence',[])
    families=[{'key':key,'name':name,'state':'not_executed','evidence':[]} for key,name in FAMILIES.items()]
    old_families={f['key']:f for f in existing.get('families',[])}
    for family in families:
        if family['key'] in old_families: family.update(old_families[family['key']])
    data={'scopeFile':archive_file(scope_path,out.parent),'definition':'Type-level evidence and page-instance evidence are tracked separately. A verified type never marks all callers verified.',
          'families':families,'instances':sources,'declaredTarget':'100% of the discovered issuance interaction inventory; not achieved while any items remain unverified'}
    out.write_text(json.dumps(data,ensure_ascii=False,indent=2),'utf-8')
    return data


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--registry',help='Task registry path; status defaults to the curated knowledge checklist')
    sub=parser.add_subparsers(dest='command',required=True)
    cmd=sub.add_parser('build');cmd.add_argument('scope')
    cmd=sub.add_parser('record');cmd.add_argument('key');cmd.add_argument('evidence');cmd.add_argument('--note',required=True);cmd.add_argument('--state',choices=['verified','blocked','not_applicable'],default='verified')
    cmd=sub.add_parser('status');cmd.add_argument('--require-complete',action='store_true');cmd.add_argument('--instances',action='store_true')
    sub.add_parser('audit-evidence')
    args=parser.parse_args()
    if args.command in ['build','record']:
        path=task_output(args.registry,'coverage.json')
        path.parent.mkdir(parents=True,exist_ok=True)
    else:
        path=Path(args.registry).resolve() if args.registry else KNOWLEDGE_REGISTRY
    if args.command=='build':
        try: data=build(Path(args.scope),path)
        except ValueError as error: parser.error(str(error))
    else:
        source=KNOWLEDGE_REGISTRY if args.command=='record' and not path.exists() else path
        data=json.loads(source.read_text('utf-8'))
    if args.command=='record':
        evidence=Path(args.evidence).resolve()
        if not evidence.is_file(): parser.error('Evidence file does not exist')
        item=next((n for n in data['families']+data['instances'] if n.get('key')==args.key),None)
        if not item: parser.error('Coverage key not found')
        item.update({'state':args.state,'note':args.note})
        ref=archive_file(evidence,path.parent)
        if ref not in item.setdefault('evidence',[]): item['evidence'].append(ref)
        path.write_text(json.dumps(data,ensure_ascii=False,indent=2),'utf-8')
    if args.command=='audit-evidence':
        audit=audit_evidence(data,path.parent)
        print(json.dumps(audit,ensure_ascii=False,indent=2))
        return 1 if audit['missingOrExternal'] else 0
    family_complete=sum(f['state'] in ['verified','not_applicable'] for f in data['families'])
    instance_complete=sum(f['state'] in ['verified','not_applicable'] for f in data['instances'])
    audit=audit_evidence(data,path.parent)
    result={'families':{'verifiedOrNotApplicable':family_complete,'historicallyDocumented':sum(f['state']=='documented' for f in data['families']),'total':len(data['families'])},
            'instances':{'verifiedOrNotApplicable':instance_complete,'total':len(data['instances'])},
            'complete':family_complete==len(data['families']) and not audit['missingOrExternal'] and (not getattr(args,'instances',False) or instance_complete==len(data['instances'])),
            'missingEvidence':audit['missingOrExternal'],
            'acceptanceScope':'interaction forms; page instances are discovery inventory unless --instances is explicitly requested',
            'registry':str(path)}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if args.command=='status' and args.require_complete and not result['complete']: return 2
    return 0


if __name__=='__main__': raise SystemExit(main())
