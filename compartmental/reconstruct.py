"""Constructive finite-fiber candidate proof checks for the leak-free bypass path.

Checks identities and exact reconstructions, not novelty or generic fiber degree.
"""
import json
import random
from pathlib import Path
from screen import sp, model, ROOT

s=sp.Symbol('s')


def transfers(A):
    M=s*sp.eye(A.rows)-A
    D=A.charpoly(s).as_expr()
    return tuple(sp.cancel((-1)**j*M.minor_submatrix(0,j).det(method='domain-ge')/D) for j in [0,1])


def recover_entrance(G1,G2):
    S=sp.limit(1/G1-s,s,sp.oo)
    a=sp.limit(s**2*G2,s,sp.oo)
    b=sp.cancel(((s+S)*G1-1)/G2)
    assert not b.has(s)
    return a,b,S-a


def ratio_data(G1,G2,a,b,e):
    numerator,denominator=sp.fraction(sp.cancel(G2/G1))
    lead=sp.Poly(denominator,s).LC()
    P=sp.Poly(numerator/lead,s)
    Q=sp.Poly(denominator/lead,s)
    T=sp.Poly((a+e)*Q.as_expr()-(s+b)*P.as_expr(),s)
    reduced,remainder=sp.div(T,sp.Poly(s,s))
    assert remainder.is_zero
    return P,Q,reduced


def recover_tail(P,Q,a,b,e,c):
    S=a+e
    m=P.degree()
    if m<1 or Q.degree()!=m+1 or Q.LC()!=1 or P.LC()!=a or e==0 or S==0:
        return None
    D,rem=sp.div(sp.Poly(e*Q.as_expr()+c*P.as_expr(),s),sp.Poly(e*s+e*b+c*S,s))
    if not rem.is_zero or D.degree()!=m or D.LC()!=1:
        return None
    J=sp.Poly(P.as_expr()-a*D.as_expr(),s)
    if J.is_zero or J.degree()!=m-1:
        return None
    d=sp.cancel(J.LC()/e)
    N=sp.Poly(J.as_expr()/(d*e),s)
    alphas=[]
    betas=[]
    while D.degree()>1:
        quotient,remainder=sp.div(D,N)
        if quotient.degree()!=1 or quotient.LC()!=1 or remainder.is_zero:
            return None
        alpha=quotient.nth(0)
        beta=-remainder.LC()
        if remainder.degree()!=N.degree()-1:
            return None
        alphas.append(alpha)
        betas.append(beta)
        D,N=N,sp.Poly(-remainder.as_expr()/beta,s)
    quotient,remainder=sp.div(D,N)
    if not remainder.is_zero or quotient.degree()!=1 or quotient.LC()!=1:
        return None
    alphas.append(quotient.nth(0))
    # alpha_3=d+p_3, alpha_i=q_i+p_i, alpha_n=q_n.
    incoming=d
    tail=[]
    for i,beta in enumerate(betas):
        forward=sp.cancel(alphas[i]-incoming)
        if forward==0:
            return None
        backward=sp.cancel(beta/forward)
        tail.append((forward,backward))
        incoming=backward
    if sp.cancel(alphas[-1]-incoming)!=0:
        return None
    return d,tail


def build_from_rates(n,a,b,e,c,d,tail):
    A=sp.zeros(n)
    entries=[(0,1,a),(1,0,b),(0,2,e),(1,2,c),(2,1,d)]
    for i,(forward,backward) in enumerate(tail,start=2):
        entries += [(i,i+1,forward),(i+1,i,backward)]
    for source,target,value in entries:
        A[target,source]+=value
        A[source,source]-=value
    return A


def main():
    out=ROOT/'compartmental/results'
    records=[]
    ambiguity=[]
    for n in range(3,9):
        for seed in [7,19]:
            rng=random.Random(seed+n*100)
            a,b,e,c,d=[sp.Integer(rng.randrange(2,20)) for _ in range(5)]
            tail=[tuple(sp.Integer(rng.randrange(2,20)) for _ in range(2)) for _ in range(n-3)]
            A=build_from_rates(n,a,b,e,c,d,tail)
            G1,G2=transfers(A)
            aa,bb,ee=recover_entrance(G1,G2)
            assert (aa,bb,ee)==(a,b,e)
            P,Q,U=ratio_data(G1,G2,a,b,e)
            assert P.degree()==n-2 and Q.degree()==n-1 and U.degree()==n-2
            z=-b-c*(a+e)/e
            assert U.eval(z)==0
            recovered=recover_tail(P,Q,a,b,e,c)
            assert recovered==(d,tail)
            closed_tail=A[2:,2:].copy()
            closed_tail[0,0]+=d
            rhs=(e*s+e*b+c*(a+e))*sp.cancel(closed_tail.charpoly(s).as_expr()/s)
            assert sp.cancel(U.as_expr()-rhs)==0
            row=dict(n=n,seed=seed,entrance=[str(a),str(b),str(e)],c=str(c),d=str(d),
                     tail=[[str(x),str(y)] for x,y in tail],
                     candidate_polynomial=str(U.as_expr()),degree=U.degree(),
                     exact_reconstruction=True,tail_factor_identity=True)
            if n in [3,4]:
                candidates=[]
                for root in sp.roots(U,s):
                    cc=sp.cancel(-e*(root+b)/(a+e))
                    recovered2=recover_tail(P,Q,a,b,e,cc)
                    if recovered2 is None:
                        continue
                    dd,tt=recovered2
                    values=[a,b,e,cc,dd]+[x for pair in tt for x in pair]
                    positive=all(x.is_positive is True for x in values)
                    alternative=build_from_rates(n,a,b,e,cc,dd,tt)
                    alt_transfers=transfers(alternative)
                    assert all(sp.cancel(x-y)==0 for x,y in zip((G1,G2),alt_transfers))
                    candidates.append(dict(c=str(cc),d=str(dd),tail=[[str(x),str(y)] for x,y in tt],
                                           positive=positive,same_both_transfers=True))
                row['candidates']=candidates
                if sum(x['positive'] for x in candidates)>1:
                    ambiguity.append(row)
            records.append(row)
        print(f'Exact reconstruction n={n} done',flush=True)
    report=dict(date='2026-10-27',exact_cases=len(records),n_range=[3,8],seeds=[7,19],
                candidate_proof_bound='at most n-2 nondegenerate candidates, not equality',
                novelty_confirmed=False,records=records,positive_ambiguities=ambiguity)
    (out/'reconstruction.json').write_text(json.dumps(report,indent=2))
    print(f'Completed {len(records)} exact cases; {len(ambiguity)} cases with multiple positive candidates')


if __name__=='__main__':
    main()
