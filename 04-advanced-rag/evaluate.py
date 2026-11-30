import argparse
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / '03-rag'))
from rag import KnowledgeBase

parser = argparse.ArgumentParser()
parser.add_argument('--state', required=True)
args = parser.parse_args()
queries = json.loads((ROOT.parent/'03-rag/data/test_queries.json').read_text(encoding='utf-8'))
kb = KnowledgeBase(args.state)
rows = []
try:
    for q in queries:
        row = dict(id=q['id'], question=q['question'])
        for name, current in [('baseline', False), ('filtered', True)]:
            hits = kb.search(q['question'], current=current, k=3)
            ids = [h['id'] for h in hits]
            n = len(set(ids) & set(q['relevant_ids']))
            row[name] = dict(ids=ids, precision_at_3=n/3, hit_at_3=int(n>0), obsolete_context_rate=sum(h['status']=='archived' for h in hits)/3)
        rows.append(row)
finally:
    kb.close()
summary = {name: {metric: float(np.mean([r[name][metric] for r in rows])) for metric in ['precision_at_3', 'hit_at_3', 'obsolete_context_rate']} for name in ['baseline', 'filtered']}
base = summary['baseline']['precision_at_3']
gain = (summary['filtered']['precision_at_3'] / base - 1) if base else None
diff = np.array([r['filtered']['precision_at_3'] - r['baseline']['precision_at_3'] for r in rows])
rng = np.random.default_rng(2026)
bootstrap = rng.choice(diff, size=(2000,len(diff)), replace=True).mean(axis=1)
result = dict(summary=summary, relative_precision_gain=gain, paired_mean_difference_95_percentile_interval=np.quantile(bootstrap,[.025,.975]).tolist(), queries=rows)
stale = np.array([r['baseline']['obsolete_context_rate']-r['filtered']['obsolete_context_rate'] for r in rows])
result['obsolete_rate_reduction_95_percentile_interval'] = np.quantile(rng.choice(stale,size=(2000,len(stale)),replace=True).mean(axis=1),[.025,.975]).tolist()
old = summary['baseline']['obsolete_context_rate']
result['relative_obsolete_rate_reduction'] = (old-summary['filtered']['obsolete_context_rate'])/old if old else None
(ROOT/'results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='queries'},indent=2))
