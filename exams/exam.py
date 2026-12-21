import json, sys, re, html, subprocess, os, base64, time
D=os.path.dirname(os.path.abspath(__file__))
# key: (exam id, result id from the practice URL's resultId, file name, md title, exam mode)
# exam mode (the site's "chế độ thi"): ✅/❌, explanations and the right answer stay hidden until `complete`.
EXAMS={
 '1':('100069','0803f7c5-62a3-4f5b-ae23-6d995cb7d3d8','SAP-C02-practice-exam-1-JBS','SAP-C02 – Practice Exam 1 (JBS)',False),
 '2':('100070','c684589a-c234-4a6c-bc29-19e91ed33254','SAP-C02-practice-exam-2-JBS','SAP-C02 – Practice Exam 2 (JBS)',False),
}
KEY=list(EXAMS)[-1]   # default: the newest exam; pick another with `exam.py -e 1 <cmd> ...`
if len(sys.argv)>2 and sys.argv[1]=='-e': KEY=sys.argv[2]; del sys.argv[1:3]
EXAM,RID,NAME,TITLE,EXAM_MODE=EXAMS[KEY]; JS=f'{D}/{NAME}.json'; MD=f'{D}/{NAME}.md'
API=f'https://dccfapi.onigix.com/api/exams/{EXAM}/results/{RID}'
L='ABCDEFGH'

CK=os.path.expanduser('~/.config/devcloudly/cookie.txt')
SB=os.path.expanduser('~/.config/devcloudly/supabase.json')
CKNAME='sb-scefprmirbvshsarxgrt-auth-token'
def read_session():
    c=open(CK).read().strip()
    parts=dict(p.split('=',1) for p in c.split('; '))
    raw=''.join(parts[f'{CKNAME}.{i}'] for i in range(10) if f'{CKNAME}.{i}' in parts)
    raw=raw[len('base64-'):]
    return json.loads(base64.urlsafe_b64decode(raw+'='*(-len(raw)%4)))
def write_session(sess):
    enc='base64-'+base64.urlsafe_b64encode(json.dumps(sess,separators=(',',':')).encode()).decode().rstrip('=')
    chunks=[enc[i:i+3180] for i in range(0,len(enc),3180)]
    c='; '.join(['locale=vi']+[f'{CKNAME}.{i}={ch}' for i,ch in enumerate(chunks)])
    tmp=CK+'.tmp'; open(tmp,'w').write(c); os.chmod(tmp,0o600); os.replace(tmp,CK)
def ensure_fresh():
    sess=read_session()
    if sess['expires_at']-time.time()>300: return
    cfg=json.load(open(SB))
    out=subprocess.run(['curl','-sS','--max-time','20','-X','POST','-H','apikey: '+cfg['key'],
        '-H','Content-Type: application/json','--data-binary',json.dumps({'refresh_token':sess['refresh_token']}),
        cfg['url']+'/auth/v1/token?grant_type=refresh_token'],capture_output=True,text=True).stdout
    new=json.loads(out)
    if 'access_token' not in new: sys.exit('REFRESH FAILED: '+out[:300])
    write_session(new); print('(token refreshed)', file=sys.stderr)
def call(method, path='', body=None):
    ensure_fresh()
    c=open(CK).read().strip()
    cmd=['curl','-sS','--max-time','20','-X',method,'-H',f'Authorization: {c}','-H',f'Cookie: {c}',
         '-H','Origin: https://devcloudly.onigix.com','-H','Content-Type: application/json',API+path]
    if body is not None: cmd[1:1]=['--data-binary',json.dumps(body)]
    out=subprocess.run(cmd,capture_output=True,text=True).stdout
    return json.loads(out)
def text(h):
    def alt(m):
        name=re.sub(r'\.[a-zA-Z]+$','',m.group(1).rsplit('/',1)[-1])
        name=re.sub(r'^(sap|saa|soa|dva)[_-]','',name,flags=re.I)
        return f'\n![Image: {re.sub(r"[_-]+"," ",name)}]({m.group(1)})\n'
    h=re.sub(r'(<img[^>]*src="[^"]+"[^>]*>)(\s*</?p>\s*)*\1',r'\1',h)
    h=re.sub(r'<img[^>]*src="([^"]+)"[^>]*>',alt,h)
    h=re.sub(r'</?(strong|b)>','**',h)
    h=re.sub(r'</p>|<br\s*/?>|</li>','\n',h); h=re.sub(r'<li>','- ',h)
    t=html.unescape(re.sub(r'<[^>]+>','',h))
    t=re.sub(r'(!\[[^\]]*\]\([^)]+\))(\s*\1)+',r'\1',t)
    return re.sub(r'\n{3,}','\n\n',t).strip()
def letters(q, sel):
    if sel is None: return ''
    ids = sel if isinstance(sel,list) else [sel]
    return ''.join(sorted(L[i] for i,a in enumerate(q['answers']) if a['id'] in ids))
def load(): return json.load(open(JS))
def hidden(qs): return EXAM_MODE and not all(q.get('completed') for q in qs)
def save(qs):
    json.dump(qs, open(JS,'w'), ensure_ascii=False, indent=1)
    out=[f'# {TITLE} [{sum(1 for q in qs if q.get("mySelection"))}/{len(qs)}]\n']
    hide=hidden(qs)
    for q in qs:
        n=q['questionIndex']+1
        icon=(' ✅' if q.get('isCorrect') else ' ❌') if q.get('mySelection') and not hide else ''
        out.append(f'\n---\n\n## {n}{icon}\n')
        if q['multiple']:
            k=len(q['corrects']); w={2:'TWO',3:'THREE',4:'FOUR'}.get(k,str(k))
            out.append(f'*(Select {w}.)*\n')
        out.append(text(q['question'])+'\n')
        mine=q.get('mySelection') or ''
        corr=''.join(L[i] for i,a in enumerate(q['answers']) if a['id'] in q['corrects'])
        for i,a in enumerate(q['answers']):
            box='x' if L[i] in mine else ' '
            mark=''
            if mine and not hide:
                if L[i] in corr: mark='✅ '
                elif L[i] in mine: mark='❌ '
            out.append(f'- [{box}] {mark}**{L[i]}.** {text(a["answer"])}\n')
        if mine and not hide:
            if q.get('officialExplanation'): out.append('\n**Explanation:**\n\n'+text(q['officialExplanation'])+'\n')
            elif q.get('myExplanation'): out.append('\n**Explanation:**\n\n'+q['myExplanation']+'\n')
            if q.get('references'): out.append('\n**References:**\n\n'+'\n'.join('- '+r for r in q['references'])+'\n')

    open(MD,'w').write('\n'.join(out))
cmd=sys.argv[1]
if cmd=='build':   # create the json from the site (first time for a new exam), then the md
    qs=sorted(call('GET')['data']['questions'], key=lambda q:q['questionIndex'])
    for q in qs: q['mySelection']=letters(q, q['selectedAnswer'])
    save(qs); print(len(qs),'questions ->',os.path.basename(MD))
elif cmd=='init':   # pull current selections from site, build md
    remote={q['id']:q for q in call('GET')['data']['questions']}
    qs=load()
    for q in qs:
        r=remote[q['id']]; q['selectedAnswer']=r['selectedAnswer']; q['isCorrect']=r['isCorrect']
        q['mySelection']=letters(q, r['selectedAnswer'])
    save(qs); print('ok')
elif cmd=='submit':
    qs=load(); q=qs[int(sys.argv[2])-1]
    pick=''.join(sorted(sys.argv[3].upper()))
    ids=[q['answers'][L.index(x)]['id'] for x in pick]
    sel=ids if q['multiple'] else ids[0]
    r=call('POST','/submit-answer',{'questionId':q['id'],'selectedAnswer':sel})
    print('submit:', r.get('success'), r.get('message'))
    remote={x['id']:x for x in call('GET')['data']['questions']}[q['id']]
    q['selectedAnswer']=sel; q['mySelection']=pick; q['isCorrect']=remote['isCorrect']
    save(qs)
    if hidden(qs): print('site now has:', letters(q, remote['selectedAnswer']), '(exam mode: result hidden until complete)')
    else:
        print('site now has:', letters(q, remote['selectedAnswer']), 'isCorrect=', remote['isCorrect'])
        print('CORRECT=' + ''.join(L[i] for i,a in enumerate(q['answers']) if a['id'] in q['corrects']))
elif cmd=='pending':   # questions whose ticked boxes differ from what is saved
    md=open(MD).read(); qs=load()
    for part in re.split(r'\n## (?=\d)', md)[1:]:
        n=int(re.match(r'\d+',part).group())
        ticked=''.join(sorted(re.findall(r'^- \[[xX]\] (?:\S+ )?\*\*([A-H])\.', part, re.M)))
        if ticked and ticked!=(qs[n-1].get('mySelection') or ''): print(n, ticked)
elif cmd=='refresh':
    s0=read_session(); ensure_fresh(); print('expires_at', time.ctime(read_session()['expires_at']))
elif cmd=='explain':   # exam.py explain N < text
    qs=load(); qs[int(sys.argv[2])-1]['myExplanation']=sys.stdin.read().strip(); save(qs); print('ok')
elif cmd=='fetch-expl':
    v=json.loads(subprocess.run(['curl','-sS','--max-time','15','https://dccnd.mienphiday.io.vn/version.json'],capture_output=True,text=True).stdout)['version']
    d=json.loads(subprocess.run(['curl','-sS','--max-time','60',f'https://dccnd.mienphiday.io.vn/explanations/exam_{EXAM}.json?v={v}'],capture_output=True,text=True).stdout)['questions']
    qs=load(); n=0
    for q in qs:
        e=d.get(str(q['id']),{}).get('explanation')
        if e: q['officialExplanation']=e; q.pop('myExplanation',None); n+=1
    save(qs); print(n,'explanations')
elif cmd=='status':
    qs=load(); done=[q for q in qs if q.get('mySelection')]
    right='hidden (exam mode)' if hidden(qs) else sum(1 for q in done if q['isCorrect'])
    print(len(done),'answered;', right,'correct; next unanswered:',
          next((q['questionIndex']+1 for q in qs if not q.get('mySelection')),None))
elif cmd=='complete':
    print(call('POST','/complete'))
    qs=load()
    for q in qs: q['completed']=True
    save(qs)
