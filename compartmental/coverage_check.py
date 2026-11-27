"""Check five leak-free seeds and enumerate the valid theorem lift.

Uses Gross et al. (2019), Theorem 4.3 and Proposition 4.1; no novelty claim.
"""
import json
from pathlib import Path
from screen import inspect, ROOT


def main():
    seeds=[]
    for n in [3,4]:
        edges=[e for i in range(n-1) for e in [(i,i+1),(i+1,i)]]+[(0,2)]
        for output in range(1,n):
            record=inspect(n,edges,[],[0,output])
            assert record['classification']=='generic_local_identifiability_certified'
            seeds.append(record)
    original=json.loads((ROOT/'compartmental/results/screen.json').read_text())
    local=[]
    negative=[]
    for row in original['models']:
        if len(row['outputs'])==1:
            assert row['parameter_count']>row['coefficient_count']
            negative.append(dict(n=row['n'],leaks=row['leaks'],outputs=row['outputs'],
                                 reason='coefficient dimension obstruction, not a new graph classification'))
        else:
            extra=min(set(row['outputs'])-{1})
            seed=next(s for s in seeds if s['n']==row['n'] and s['outputs']==[1,extra])
            assert seed['full_rank_certificate'] is not None
            assert len(row['leaks'])==1
            local.append(dict(n=row['n'],leaks=row['leaks'],outputs=row['outputs'],
                              seed_outputs=seed['outputs'],
                              lift=['2019 Theorem 4.3: add one leak']+
                                   (['2019 Proposition 4.1: add remaining outputs'] if len(row['outputs'])>2 else [])))
    assert len(local)==37 and len(negative)==7
    result=dict(date='2026-10-27',leak_free_seeds=seeds,locally_identifiable_lifts=local,
                coefficient_count_obstructions=negative,
                global_identifiability_degree_claim=False,
                general_n_theorem_claim=False,
                priority='prove leak-free family with outputs {1,j} before global fiber enumeration')
    destination=ROOT/'compartmental/results/theorem_coverage.json'
    destination.write_text(json.dumps(result,indent=2))
    print('5 leak-free seed certificates verified; 37 existing positive cases lifted; 7 dimension obstructions checked')


if __name__=='__main__':
    main()
