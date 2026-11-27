"""Exact independent coefficient-ideal check; not an external software audit.

Uses full-matrix cofactors rather than reconstruct.py's tail identities to form
the observation equations. Entrance rates are fixed by the analytic inverse.
"""
import json
from itertools import permutations
from reconstruct import sp, s, ROOT, build_from_rates, recover_tail


def cofactors(A):
    M=s*sp.eye(A.rows)-A
    # Cramer's rule, with first column replaced by the known input.
    first=M.copy()
    first[:,0]=sp.eye(A.rows)[:,0]
    second=M.copy()
    second[:,1]=sp.eye(A.rows)[:,0]
    return M.det(),first.det(),second.det()


def main():
    C,Dv,Pv,Qv=sp.symbols('C Dv Pv Qv')
    a,b,e=map(sp.Integer,[5,11,19])
    original=build_from_rates(4,a,b,e,14,13,[(16,18)])
    trial=build_from_rates(4,a,b,e,C,Dv,[(Pv,Qv)])
    source=cofactors(original)
    candidate=cofactors(trial)
    equations=[]
    for fixed,unknown in zip(source,candidate):
        equations.extend(sp.Poly(unknown-fixed,s).all_coeffs())
    basis=sp.groebner(equations,Qv,Pv,Dv,C,order='lex')
    assert basis.is_zero_dimensional
    elimination=[poly.as_expr() for poly in basis.polys
                 if poly.as_expr().free_symbols <= {C}]
    assert len(elimination)==1 and sp.degree(elimination[0],C)==2
    assert sp.rem(elimination[0],(C-14)*(24*C-437),C)==0
    solutions=sp.solve_poly_system([poly.as_expr() for poly in basis.polys],Qv,Pv,Dv,C)
    assert len(solutions)==2
    assert all(all(v.is_positive for v in row) for row in solutions)
    # These certify equality of denominator and both numerator polynomials,
    # not merely equality of the output ratio.
    for row in solutions:
        replacement=dict(zip([Qv,Pv,Dv,C],row))
        assert all(sp.expand(eq.subs(replacement))==0 for eq in equations)

    # Degree-drop case: an artificial second-order D with constant J must
    # be rejected instead of interpreting its leading coefficient as d.
    fakeP=sp.Poly(a*(s**2+2*s+3)+1,s)
    fakeQ=sp.Poly((s+b)*(s**2+2*s+3),s)
    rejected=recover_tail(fakeP,fakeQ,a,b,e,sp.Integer(0)) is None
    assert rejected

    # The labelled graph admits no vertex permutation fixing both outputs,
    # except identity; the observed ambiguity is not a hidden label swap.
    edges={(0,1),(1,0),(0,2),(1,2),(2,1),(2,3),(3,2)}
    automorphisms=[]
    for perm in permutations(range(4)):
        if perm[0]==0 and perm[1]==1 and {(perm[i],perm[j]) for i,j in edges}==edges:
            automorphisms.append(perm)
    assert automorphisms==[(0,1,2,3)]
    result=dict(date='2026-10-27',method='full-matrix coefficient ideal / lex Groebner basis',
                zero_dimensional=True,basis=[str(x.as_expr()) for x in basis.polys],
                elimination_polynomial=str(sp.factor(elimination[0])),
                solutions_q_p_d_c=[[str(v) for v in row] for row in solutions],
                two_positive_complete_transfer_solutions=True,
                malformed_candidate_rejected=rejected,
                output_fixing_automorphisms=[list(x) for x in automorphisms],
                independent_software=False,generic_proof_by_specialization=False,
                novelty_confirmed=False)
    (ROOT/'compartmental/results/proof_audit.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
