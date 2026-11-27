"""Exact-coefficient structural identifiability pilot, with explicit proof levels."""
import itertools
import json
import random
import sys
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'.deps'))
import sympy as sp


def rank_rows(matrix, prime=1000003):
    basis={}
    selected=[]
    for idx,row in enumerate(matrix.tolist()):
        row=[int(x)%prime for x in row]
        for col,vector in sorted(basis.items()):
            if row[col]:
                factor=row[col]
                row=[(a-factor*b)%prime for a,b in zip(row,vector)]
        pivot=next((j for j,v in enumerate(row) if v),None)
        if pivot is not None:
            inv=pow(row[pivot],-1,prime)
            basis[pivot]=[v*inv%prime for v in row]
            selected.append(idx)
    return len(basis),selected


def model(n,edges,leaks):
    # k_src_dst is a directed transfer src -> dst; node labels start at 1.
    params=[]
    A=sp.zeros(n)
    for src,dst in edges:
        p=sp.Symbol(f'k{src+1}_{dst+1}')
        params.append(p)
        A[dst,src]+=p
        A[src,src]-=p
    for node in leaks:
        p=sp.Symbol(f'l{node+1}')
        params.append(p)
        A[node,node]-=p
    return A,params


def coefficients(A,outputs):
    n=A.rows
    s=sp.Symbol('s')
    M=s*sp.eye(n)-A
    denominator=sp.Poly(A.charpoly(s).as_expr(),s)
    features=[]
    labels=[]
    seen=set()
    def add(expr,label):
        expr=sp.expand(expr)
        if expr.free_symbols and expr not in seen:
            seen.add(expr)
            features.append(expr)
            labels.append(label)
    for power in range(n):
        add(denominator.nth(power),f'den_s{power}')
    numerators={}
    for out in outputs:
        # adj(M)[out,0] = cofactor(M)[0,out], input at compartment 1.
        numerator=sp.Poly((-1)**out*M.minor_submatrix(0,out).det(method='domain-ge'),s)
        numerators[str(out+1)]=str(numerator.as_expr())
        for power in range(n):
            add(numerator.nth(power),f'num_y{out+1}_s{power}')
    return features,labels,str(denominator.as_expr()),numerators


def inspect(n,edges,leaks,outputs):
    A,params=model(n,edges,leaks)
    features,labels,den,nums=coefficients(A,outputs)
    J=sp.Matrix(features).jacobian(params)
    B=sp.eye(n)[:,0]
    ranks=[]
    certificate=None
    minimal=False
    for seed in [7,19,43]:
        rng=random.Random(seed)
        values={p:rng.randrange(2,30) for p in params}
        numericA=A.subs(values)
        control=sp.Matrix.hstack(*(numericA**j*B for j in range(n)))
        C=sp.zeros(len(outputs),n)
        for i,out in enumerate(outputs):
            C[i,out]=1
        observe=sp.Matrix.vstack(*(C*numericA**j for j in range(n)))
        cr,_=rank_rows(control)
        ob,obs_rows=rank_rows(observe)
        minimal_here=cr==n and ob==n
        minimal |= minimal_here
        numericJ=J.subs(values)
        rank,rows=rank_rows(numericJ)
        ranks.append(dict(seed=seed,point={str(k):int(v) for k,v in values.items()},
                          jacobian_rank_mod_prime=rank,controllability_rank=cr,observability_rank=ob))
        if rank==len(params) and minimal_here and certificate is None:
            minor=numericJ.extract(rows,list(range(len(params))))
            determinant=int(minor.det())
            assert determinant!=0
            certificate=dict(point=ranks[-1]['point'],jacobian_rows=rows,
                integer_minor_determinant=str(determinant),
                controllability_determinant=str(control.det()),
                observability_rows=obs_rows,
                observability_minor_determinant=str(observe.extract(obs_rows,list(range(n))).det()))
    upper=min(len(features),len(params))
    lower=max(r['jacobian_rank_mod_prime'] for r in ranks)
    if certificate:
        status='generic_local_identifiability_certified'
    elif minimal and upper<len(params):
        status='generic_nonidentifiability_by_coefficient_count'
    else:
        status='unresolved_rank_bounds_only'
    global_status=('generic_global_by_full_state_reconstruction' if outputs==list(range(n)) and minimal
                   else 'not_tested')
    return dict(n=n,edges=[[x+1,y+1] for x,y in edges],leaks=[x+1 for x in leaks],
        input=1,outputs=[x+1 for x in outputs],parameters=list(map(str,params)),
        parameter_count=len(params),coefficient_count=len(features),
        coefficient_map=list(map(str,features)),coefficient_labels=labels,
        A=[[str(A[i,j]) for j in range(n)] for i in range(n)],
        denominator=den,numerators=nums,rank_lower_bound=lower,rank_upper_bound=upper,
        minimal_realization_certified=minimal,trials=ranks,full_rank_certificate=certificate,
        classification=status,global_classification=global_status)


def controls():
    results=[]
    for leaks in [(0,),(0,1)]:
        row=inspect(2,[(0,1),(1,0)],leaks,[0])
        row['control']='two_compartment_one_leak' if len(leaks)==1 else 'two_compartment_two_leaks'
        expected='generic_local_identifiability_certified' if len(leaks)==1 else 'generic_nonidentifiability_by_coefficient_count'
        assert row['classification']==expected
        results.append(row)
    # Analytic inverse: G=(s+b)/(s²+(a+b+l)s+bl), b!=0.
    a,b,l=sp.symbols('a b l')
    c1,c0,n0=a+b+l,b*l,b
    assert sp.simplify(c0/n0-l)==0
    assert sp.simplify(c1-n0-c0/n0-a)==0
    results[0]['global_classification']='generic_global_by_explicit_inverse_b_nonzero'
    # Both leaks: alpha=a+l1, beta=b+l2, product=a*b are identifiable;
    # changing a=t, b=product/t and adjusting leaks preserves the transfer.
    A2,p2=model(2,[(0,1),(1,0)],[0,1])
    aa,bb,ll1,ll2=p2
    ss,t=sp.symbols('s t')
    G2=(ss*sp.eye(2)-A2).inv()[0,0]
    family={aa:t,bb:aa*bb/t,ll1:aa+ll1-t,ll2:bb+ll2-aa*bb/t}
    assert sp.cancel(G2-G2.subs(family,simultaneous=True))==0
    results[1]['identifiable_combinations']=['k1_2+l1','k2_1+l2','k1_2*k2_1']
    results[1]['positive_collision']={'first':[2,3,5,7],'second':[3,2,4,8]}
    results[1]['continuous_family']='a=t, b=P/t, l1=alpha-t, l2=beta-P/t; P/beta<t<alpha'
    cycle=[(0,1),(1,2),(2,0)]
    one=inspect(3,cycle,[],[0])
    two=inspect(3,cycle,[],[0,1])
    assert one['classification']==two['classification']=='generic_local_identifiability_certified'
    A,params=model(3,cycle,[])
    x,y,z=params
    symbol=sp.Symbol('s')
    transfer=(symbol*sp.eye(3)-A).inv()[:,0]
    swapped={y:z,z:y}
    assert sp.cancel(transfer[0]-transfer[0].subs(swapped,simultaneous=True))==0
    assert sp.cancel(transfer[1]-transfer[1].subs(swapped,simultaneous=True))!=0
    # With y1,y2, numerator of G2 is x(s+z), so x,z then y are recovered.
    assert sp.cancel(transfer[0]-(symbol+y)*(symbol+z)/((symbol+x)*(symbol+y)*(symbol+z)-x*y*z))==0
    assert sp.cancel(transfer[1]-x*(symbol+z)/((symbol+x)*(symbol+y)*(symbol+z)-x*y*z))==0
    one['control']='directed_cycle_one_output'
    one['global_classification']='not_global_due_to_generic_positive_parameter_swap'
    one['positive_collision']={'first':[2,3,5],'second':[2,5,3]}
    two['control']='directed_cycle_two_outputs'
    two['global_classification']='generic_global_by_explicit_inverse_x_nonzero'
    results += [one,two]
    return results


def main():
    out=ROOT/'compartmental'/'results'
    out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter()
    calibration=controls()
    rows=[]
    for n in [3,4]:
        edges=[e for i in range(n-1) for e in [(i,i+1),(i+1,i)]]+[(0,2)]
        for leak in range(n):
            for mask in range(1<<(n-1)):
                outputs=[0]+[i for i in range(1,n) if mask>>(i-1)&1]
                row=inspect(n,edges,[leak],outputs)
                rows.append(row)
            print(f'Completed n={n}, leak={leak+1}',flush=True)
    summary=dict(date='2026-10-27',sympy=sp.__version__,
        semantics='known zero initial state; known arbitrary informative input at node 1; calibrated state outputs; positive rates; known topology and leak location',
        rank_prime=1000003,trial_seeds=[7,19,43],controls=calibration,configurations=len(rows),
        counts={status:sum(r['classification']==status for r in rows) for status in set(r['classification'] for r in rows)},
        elapsed_s=time.perf_counter()-start,models=rows)
    (out/'screen.json').write_text(json.dumps(summary,indent=2))
    print(json.dumps({k:v for k,v in summary.items() if k not in ['controls','models']},indent=2))


if __name__=='__main__':
    main()
