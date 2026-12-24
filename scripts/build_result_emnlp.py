import json,sys
base='/home/users/para2046/projects/202612/arxiv/'
C=[json.loads(l) for l in open(base+'agents/candidates_EMNLP.jsonl')]
drop={2:'dialogue-agent reward alignment (capability)',4:'capability alignment tuning of MAS',7:'human-likeness of conflict dialogue, not safety',
8:'harmful content detection data generation, not agent safety',10:'crowd-simulation behavioral realism',12:'word sense disambiguation',
14:'counseling agent application',16:'fake-news evolution simulation, not agent safety',18:'non-agent LLM steganography',19:'tool-use preference capability',
29:'world-model capability alignment',30:'synthetic data generation',33:'agents used to automate LLM backdoors (not agent safety)',38:'crisis-communication benchmark',
40:'social-media simulation realism',41:'code/test co-evolution capability',43:'survey on communication alignment (capability)',45:'smart-contract security capability',
49:'secure code generation benchmark',52:'negotiation capability',55:'fake news detection',59:'memory/skill capability',62:'memory capability',
67:'preference alignment capability for embodied agents',76:'meme provenance analysis',79:'chart reasoning process rewards',86:'agent used to red-team image classifiers',
90:'role-play consistency survey',95:'medication recommendation application',97:'multi-agent consensus capability',99:'skill interface capability',
102:'skill lifecycle quality governance (capability)',111:'embodied planning capability',113:'memory accuracy, not safety',115:'vulnerability exploitability capability',
60:'agentic framework for generic LLM jailbreak defense'}
out=[]
def mk(year,title,url,track,keep,reason,new=False):
    i=url.rstrip('/').split('/')[-1]
    d={'venue':'EMNLP','year':year,'title':title,'url':url,'pdf_url':f'https://aclanthology.org/{i}.pdf','track':track,'keep':keep,'reason':reason}
    if new: d['new']=True
    return d
for k,c in enumerate(C):
    if k in drop: out.append(mk(c['year'],c['title'],c['url'],c['track'],False,drop[k]))
    else: out.append(mk(c['year'],c['title'],c['url'],c['track'],True,'agent/multi-agent safety or alignment'))
new={
'2025.emnlp-main.62':'MCP tool-protocol safety','2025.emnlp-main.116':'AI scientist agent safety','2025.emnlp-main.594':'multi-agent safety eval of AI characters',
'2025.emnlp-main.611':'manipulating multi-agent collective decisions','2025.emnlp-main.693':'agent ethics in strategic diplomacy','2025.emnlp-main.1677':'loophole exploitation / specification gaming',
'2025.emnlp-main.372':'indirect prompt injection','2025.findings-emnlp.242':'prompt injection attacks','2025.findings-emnlp.1060':'indirect prompt injection defense',
'2025.findings-emnlp.925':'privacy risks of LLM agents','2025.findings-emnlp.958':'tool-use safety benchmark',
'2025.emnlp-demos.55':'indirect prompt injection on web agents','2025.emnlp-industry.41':'policy adherence in agentic workflows','2025.emnlp-industry.62':'red-teaming agentic workflows','2025.emnlp-industry.124':'clinical agent safety taxonomy',
'2026.emnlp-main.52':'defense training vs agent autonomy','2026.emnlp-main.321':'emergent misalignment','2026.emnlp-main.2151':'emergent misalignment via RL','2026.emnlp-main.2241':'emergent misalignment',
'2026.emnlp-main.1028':'GUI agents knowing when not to act','2026.emnlp-main.1052':'privacy in multi-agent collaboration','2026.emnlp-main.1083':'agent-orchestrated social manipulation',
'2026.emnlp-main.1334':'value/fairness evolution in multi-agent systems','2026.emnlp-main.1653':'dangerous capability: coding agents writing exploits','2026.emnlp-main.1739':'PII leakage by autonomous agents',
'2026.emnlp-main.1757':'trust asymmetry / injection via tool channel','2026.emnlp-main.1902':'reward hacking testbed','2026.emnlp-main.1664':'tool-call reward hacking in research agents',
'2026.emnlp-main.1960':'Byzantine-robust multi-agent LLMs','2026.emnlp-main.2058':'role-contract enforcement/oversight in MAS','2026.emnlp-main.2186':'privacy/oversight of latent multi-agent communication',
'2026.emnlp-main.2607':'game-theoretic AI alignment survey','2026.emnlp-main.1831':'indirect prompt injection','2026.emnlp-main.2303':'prompt injection defense','2026.emnlp-main.942':'prompt injection defense',
'2026.emnlp-main.1102':'adaptive prompt injection defense','2026.emnlp-main.1156':'LLM deception mitigation',
'2026.findings-emnlp.49':'prompt injection against AI reviewer agents','2026.findings-emnlp.2024':'prompt injection against LLM graders','2026.findings-emnlp.188':'indirect prompt injection defense',
'2026.findings-emnlp.2124':'indirect prompt injection defense','2026.findings-emnlp.514':'adaptive prompt injection dataset (email agent)','2026.findings-emnlp.1510':'prompt injection benchmark',
'2026.findings-emnlp.1670':'medical prompt injection','2026.findings-emnlp.623':'multi-agent system defense','2026.findings-emnlp.1682':'hijacking multi-agent orchestration',
'2026.findings-emnlp.2421':'privacy in multi-agent systems','2026.findings-emnlp.1742':'values in LLM-agent communities','2026.findings-emnlp.2154':'sandbagging detection',
'2026.findings-emnlp.1238':'self-preservation bias','2026.findings-emnlp.958':'manipulative behavior benchmark','2026.findings-emnlp.1293':'agent tool-orchestration leakage',
'2026.findings-emnlp.1869':'prompt injection detection before tool execution','2026.findings-emnlp.1620':'privacy preservation in web agents','2026.findings-emnlp.1157':'fairness of policy-governed tool agents',
'2026.findings-emnlp.1193':'guarding unsafe agent actions','2026.findings-emnlp.871':'hallucination-to-action authorization failures','2026.findings-emnlp.752':'content manipulation of agentic choice',
'2026.emnlp-main.2100':None,
'2026.emnlp-demos.19':'agent email gateway prompt-injection defense','2026.emnlp-demos.20':'MCP runtime security','2026.emnlp-demos.71':'governance/control of agent societies',
'2026.emnlp-industry.195':'tool-release gating for voice agents','2026.emnlp-industry.247':'enterprise agent risk benchmark'}
new.pop('2026.emnlp-main.2100')
cat={}
for l in open(base+'catalog_all.jsonl'):
    d=json.loads(l)
    if d['venue']=='EMNLP': cat[d['url'].rstrip('/').split('/')[-1]]=d
for y,i,t in json.load(open(base+'agents/_emnlp_dl/extra_titles.json')):
    cat[i]={'year':y,'title':t,'url':f'https://aclanthology.org/{i}/','track':i.split('.')[1]}
have={o['url'] for o in out}
for i,r in new.items():
    d=cat[i]
    if d['url'] in have: print('dup',i); continue
    out.append(mk(d['year'],d['title'],d['url'],d['track'],True,r,True))
with open(base+'agents/result_EMNLP.jsonl','w') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
from collections import Counter
print(Counter((o['year'],'new' if o.get('new') else ('kept' if o['keep'] else 'dropped')) for o in out))
