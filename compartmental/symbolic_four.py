"""Exact symbolic second branch for the leak-free four-compartment case."""
import json
from screen import sp,ROOT

s=sp.Symbol('s')
a,b,e,c,d,p,q=sp.symbols('a b e c d p q')
S=a+e
D=s**2+(d+p+q)*s+d*q
N=s+q
P=a*D+d*e*N
Q=(s+b+c)*D-d*c*N
assert sp.expand(S*Q-(s+b)*P-(e*s+e*b+c*S)*s*(s+p+q))==0
cc=e*(p+q-b)/S
DD=sp.Poly(sp.cancel((e*Q+cc*P)/(e*s+e*b+cc*S)),s)
J=sp.Poly(sp.cancel(P-a*DD.as_expr()),s)
dd=sp.factor(J.nth(1)/e)
NN=sp.Poly(sp.cancel(J.as_expr()/(dd*e)),s)
qq=sp.factor(NN.nth(0))
pp=sp.factor(DD.nth(1)-dd-qq)
assert sp.cancel(DD.nth(0)-dd*qq)==0
replacement={c:cc,d:dd,p:pp,q:qq}
newD=s**2+(dd+pp+qq)*s+dd*qq
newN=s+qq
# Check polynomial coefficients individually, avoiding huge unreduced rational
# substitutions. These equalities preserve both transfers since a,b,e stay fixed.
for expression in [P-(a*newD+dd*e*newN), Q-((s+b+cc)*newD-dd*cc*newN)]:
    polynomial=sp.Poly(expression,s)
    assert all(sp.cancel(coefficient)==0 for coefficient in polynomial.all_coeffs())
# The two factors exchange: c''=c, and rational reconstruction from P,Q,c
# is unique, hence all four tail rates return as well.
assert sp.cancel(pp+qq-b-c*S/e)==0
point={a:5,b:11,e:19,c:14,d:13,p:16,q:18}
assert all(value.subs(point).is_positive for value in replacement.values())
assert cc.subs(point)!=point[c]
result=dict(date='2026-10-27',symbolic_involution_verified=True,
            same_transfer_pair_verified=True,
            transformed_rates={str(k):str(sp.factor(v)) for k,v in replacement.items()},
            positive_point={str(k):int(v) for k,v in point.items()},
            positive_alternative={str(k):str(v.subs(point)) for k,v in replacement.items()},
            interpretation='generic two complex nondegenerate branches conditional on finite-fiber proof; positive branch count not constant',
            novelty_confirmed=False)
(ROOT/'compartmental/results/symbolic_four.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
