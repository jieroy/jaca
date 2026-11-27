"""Export an evidence-traceable writing package; no performance claims.

Run from the repository root after installing requirements-paper.txt into .deps.
All figure data and CSV tables are exported alongside PDF/SVG/PNG figures.
"""
import csv
import hashlib
import json
import platform
import shutil
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'.deps'))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
from reconstruct import sp,build_from_rates,transfers

OUT=ROOT/'compartmental/paper_materials'
BLUE='#0072B2'
ORANGE='#D55E00'
GREEN='#009E73'


def csv_out(name,rows,fields=None):
    rows=list(rows)
    fields=fields or list(rows[0])
    with (OUT/'data'/name).open('w',newline='',encoding='utf-8-sig') as handle:
        writer=csv.DictWriter(handle,fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def save(fig,name):
    for extension in ['pdf','svg','png']:
        fig.savefig(OUT/'figures'/f'{name}.{extension}',dpi=300,bbox_inches='tight')
    plt.close(fig)


def tex_table(name,headers,rows):
    lines=['\\begin{tabular}{'+'l'*len(headers)+'}','\\hline',
           ' & '.join(headers)+r' \\','\\hline']
    lines.extend(' & '.join(map(str,row))+r' \\' for row in rows)
    lines+=['\\hline','\\end{tabular}']
    (OUT/'tables'/name).write_text('\n'.join(lines),encoding='utf-8')


def model_figure():
    fig,ax=plt.subplots(figsize=(7,2.65))
    ax.set(xlim=(-1.1,6.1),ylim=(-1.2,1.45))
    ax.axis('off')
    xs=[0,1.7,3.4,5.1]
    for i,x in enumerate(xs):
        ax.add_patch(Circle((x,0),.22,fc='white',ec=BLUE if i<2 else '#333333',lw=1.6))
        ax.text(x,0,str(i+1),ha='center',va='center')
    for i,(forward,backward) in enumerate([('a','b'),('c','d'),('p','q')]):
        x,y=xs[i],xs[i+1]
        for height,start,end,label in [(.11,x+.23,y-.23,forward),(-.11,y-.23,x+.23,backward)]:
            ax.add_patch(FancyArrowPatch((start,height),(end,height),arrowstyle='-|>',
                                        mutation_scale=10,color='#333333',lw=1.1))
            ax.text((x+y)/2,height+(.12 if height>0 else -.2),f'${label}$',ha='center')
    ax.add_patch(FancyArrowPatch((.1,.23),(3.3,.23),connectionstyle='arc3,rad=-.48',
                                arrowstyle='-|>',mutation_scale=12,lw=1.5,color=ORANGE))
    ax.text(1.7,1.1,'$e$: bypass $1\\to3$',ha='center',color=ORANGE)
    ax.annotate('$u(t)$',xy=(-.25,0),xytext=(-1,0),va='center',arrowprops={'arrowstyle':'->'})
    for i in [0,1]:
        ax.annotate(f'$y_{i+1}=x_{i+1}$',xy=(xs[i],-.24),xytext=(xs[i],-.92),
                    ha='center',color=BLUE,arrowprops={'arrowstyle':'-','color':BLUE})
    ax.text(4.8,-.95,'No leaks; $x(0)=0$',ha='center',fontsize=9)
    save(fig,'fig01_model_n4')


def step_trajectory(A,t):
    # Independent time-domain numerical illustration, not the equality proof.
    values,V=np.linalg.eig(np.asarray(A,dtype=float))
    weights=np.linalg.solve(V,np.eye(A.rows)[:,0])
    H=np.empty((len(t),len(values)),dtype=complex)
    for j,value in enumerate(values):
        H[:,j]=t if abs(value)<1e-10 else np.expm1(value*t)/value
    trajectory=(H*weights)@V.T
    assert np.max(np.abs(trajectory.imag))<1e-10
    return trajectory.real


def main():
    for folder in ['data','figures','tables','raw']:
        (OUT/folder).mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,
                         'axes.spines.top':False,'axes.spines.right':False,
                         'legend.frameon':False,'pdf.fonttype':42,'ps.fonttype':42,
                         'svg.fonttype':'none','axes.grid':True,'grid.alpha':.15})
    source=ROOT/'compartmental/results'
    names=['reconstruction.json','symbolic_four.json','proof_audit.json','screen.json','theorem_coverage.json']
    for name in names:
        shutil.copy2(source/name,OUT/'raw'/name)
    reconstruction=json.loads((source/'reconstruction.json').read_text())
    screening=json.loads((source/'screen.json').read_text())
    four=json.loads((source/'symbolic_four.json').read_text())
    case_rows=[]
    rates=[]
    candidates=[]
    for row in reconstruction['records']:
        case=f"n{row['n']}_seed{row['seed']}"
        enumerated='candidates' in row
        case_rows.append(dict(case_id=case,n=row['n'],seed=row['seed'],
                              candidate_polynomial_degree=row['degree'],
                              true_branch_recovered=row['exact_reconstruction'],
                              factor_identity_exact=row['tail_factor_identity'],
                              complete_candidate_enumeration=enumerated,
                              enumerated_candidates=len(row['candidates']) if enumerated else '',
                              positive_candidates=sum(x['positive'] for x in row['candidates']) if enumerated else ''))
        labels=[('a','1->2'),('b','2->1'),('e','1->3'),('c','2->3'),('d','3->2')]
        vals=row['entrance']+[row['c'],row['d']]
        for (label,edge),value in zip(labels,vals):
            rates.append(dict(case_id=case,parameter=label,edge=edge,exact_value=value))
        for i,(p,q) in enumerate(row['tail'],start=3):
            for label,edge,value in [(f'p{i}',f'{i}->{i+1}',p),(f'q{i+1}',f'{i+1}->{i}',q)]:
                rates.append(dict(case_id=case,parameter=label,edge=edge,exact_value=value))
        for j,candidate in enumerate(row.get('candidates',[]),start=1):
            candidates.append(dict(case_id=case,candidate_id=j,c=candidate['c'],d=candidate['d'],
                                   tail_json=json.dumps(candidate['tail']),strictly_positive=candidate['positive'],
                                   both_transfers_exact=candidate['same_both_transfers']))
    csv_out('table02_exact_validation.csv',case_rows)
    csv_out('table01_model_scope.csv',[
        dict(item='Graph',value='Bidirected path plus directed edge 1->3'),
        dict(item='Rate parameters',value='2n-1; nonzero complex domain, positive real interpretation'),
        dict(item='Leaks',value='None'),
        dict(item='Input',value='Known informative u at compartment 1'),
        dict(item='Outputs',value='Calibrated x1 and x2'),
        dict(item='Initial condition',value='Known zero'),
        dict(item='Observation region',value='a+e nonzero and reduced ratio denominator degree n-1'),
        dict(item='Data provenance',value='Controlled mathematical instances; no patient data')])
    csv_out('all_case_parameters_long.csv',rates)
    csv_out('tableS02_enumerated_candidates.csv',candidates)
    screen_rows=[dict(n=r['n'],leak_nodes=';'.join(map(str,r['leaks'])),
                      output_nodes=';'.join(map(str,r['outputs'])),parameter_count=r['parameter_count'],
                      coefficient_count=r['coefficient_count'],rank_lower_bound=r['rank_lower_bound'],
                      rank_upper_bound=r['rank_upper_bound'],classification=r['classification'],
                      global_classification=r['global_classification'],
                      minimal_realization_certified=r['minimal_realization_certified']) for r in screening['models']]
    csv_out('tableS01_leaky_screening.csv',screen_rows)
    parameter_rows=[]
    original=four['positive_point']
    alternative={**original,**four['positive_alternative']}
    for key in ['a','b','e','c','d','p','q']:
        parameter_rows.append(dict(parameter=key,original_exact=str(original[key]),
                                   alternative_exact=str(alternative[key]),
                                   original_decimal=float(sp.Rational(original[key])),
                                   alternative_decimal=float(sp.Rational(alternative[key]))))
    csv_out('table03_positive_parameter_pair.csv',parameter_rows)
    tex_table('table03_positive_pair.tex',['Rate',r'$\theta$',r'$\theta^{\prime}$'],
              [(r['parameter'],sp.latex(sp.Rational(r['original_exact'])),
                sp.latex(sp.Rational(r['alternative_exact']))) for r in parameter_rows])
    tex_table('table02_validation.tex',['$n$','Cases','Exact recovery','All roots enumerated'],
              [(n,2,'2/2','Yes' if n<=4 else 'No') for n in range(3,9)])
    model_figure()

    a,b,e=[sp.Rational(original[k]) for k in ['a','b','e']]
    A=build_from_rates(4,a,b,e,sp.Rational(original['c']),sp.Rational(original['d']),
                       [(sp.Rational(original['p']),sp.Rational(original['q']))])
    B=build_from_rates(4,a,b,e,sp.Rational(alternative['c']),sp.Rational(alternative['d']),
                       [(sp.Rational(alternative['p']),sp.Rational(alternative['q']))])
    assert all(sp.cancel(x-y)==0 for x,y in zip(transfers(A),transfers(B)))
    t=np.linspace(0,1,401)
    X=step_trajectory(A,t)
    Y=step_trajectory(B,t)
    observed_error=float(np.max(np.abs(X[:,:2]-Y[:,:2])))
    mass_error=float(max(np.max(np.abs(X.sum(axis=1)-t)),np.max(np.abs(Y.sum(axis=1)-t))))
    assert observed_error<1e-10 and mass_error<1e-10
    assert np.max(np.abs(X[:,2:]-Y[:,2:]))>1e-4
    csv_out('fig02_step_response.csv',
            [dict(t=float(tt),**{f'x{j+1}_original':float(X[i,j]) for j in range(4)},
                  **{f'x{j+1}_alternative':float(Y[i,j]) for j in range(4)}) for i,tt in enumerate(t)])
    fig,axes=plt.subplots(2,2,figsize=(7,4.5),sharex=True)
    for j,ax in enumerate(axes.flat):
        ax.plot(t,X[:,j],color=BLUE,label=r'$\theta$')
        ax.plot(t,Y[:,j],color=ORANGE,ls='--',label=r'$\theta^{\prime}$')
        ax.set_title(f'$x_{j+1}$: '+('observed' if j<2 else 'unobserved'))
        ax.set_ylabel('Amount (arbitrary units)')
        if j>=2: ax.set_xlabel('Time (arbitrary units)')
    axes[0,0].legend()
    fig.tight_layout()
    save(fig,'fig02_equal_outputs_hidden_states')

    # A deterministic algebraic slice of the explicit n=4 transformation.
    b_grid=np.linspace(1,40,157)
    p_grid=np.linspace(1,40,157)
    b_mesh,p_mesh=np.meshgrid(b_grid,p_grid)
    cc=19*(p_mesh+18-b_mesh)/24
    dd=13+5*(cc-14)/19
    with np.errstate(divide='ignore',invalid='ignore'):
        qq=13*18/dd
        pp=b_mesh+14*24/19-qq
    valid=(cc>0)&(dd>0)&(qq>0)&(pp>0)&np.isfinite(qq)&np.isfinite(pp)
    csv_out('fig03_positive_branch_slice.csv',
            [dict(b=float(bb),p=float(pv),c_prime=float(cp),d_prime=float(dp),
                  p_prime=float(p2),q_prime=float(q2),transformed_branch_positive=bool(ok))
             for bb,pv,cp,dp,p2,q2,ok in zip(b_mesh.flat,p_mesh.flat,cc.flat,dd.flat,pp.flat,qq.flat,valid.flat)])
    fig,ax=plt.subplots(figsize=(5.3,3.7))
    from matplotlib.colors import ListedColormap
    mesh=ax.pcolormesh(b_mesh,p_mesh,valid.astype(int),shading='nearest',
                       cmap=ListedColormap(['#E6E6E6','#A6D8C9']),vmin=0,vmax=1,rasterized=True)
    ax.plot(b_grid,b_grid+14*24/19-18,color=BLUE,ls=':',label=r'$c^{\prime}=c$ (coincident)')
    ax.scatter([11],[16],c=ORANGE,s=32,zorder=4,label='Exact example')
    ax.set(xlim=(1,40),ylim=(1,40),xlabel='$b$',ylabel='$p$',
           title=r'Fixed $a=5,e=19,c=14,d=13,q=18$')
    ax.legend(loc='upper left',fontsize=8)
    bar=fig.colorbar(mesh,ax=ax,ticks=[0,1],fraction=.05,pad=.03)
    bar.ax.set_yticklabels(['Not strictly positive','Strictly positive'],rotation=90,va='center')
    fig.tight_layout()
    save(fig,'fig03_positive_branch_slice')

    # Compact on-screen overview of all empirical validation cases.
    fig,ax=plt.subplots(figsize=(6,3.4))
    values=np.array([[1,1,1 if r['complete_candidate_enumeration'] else 0] for r in case_rows])
    ax.imshow(values,cmap=ListedColormap(['#E6E6E6','#A6D8C9']),vmin=0,vmax=1,aspect='auto')
    ax.set_xticks(range(3),['True branch\nexactly recovered','Factor identity\nexactly verified','All candidates\nenumerated'])
    ax.set_yticks(range(len(case_rows)),[r['case_id'] for r in case_rows])
    for i in range(len(case_rows)):
        for j in range(3):
            ax.text(j,i,'Pass' if values[i,j] else 'Not run',ha='center',va='center',fontsize=8)
    ax.grid(False)
    save(fig,'figS01_validation_coverage')

    validation=dict(exact_cases=len(case_rows),all_true_branches_pass=True,
                    complete_root_enumeration_n=[3,4],complete_root_enumeration_n_ge_5=False,
                    observed_step_max_abs_difference=observed_error,
                    mass_balance_max_abs_error=mass_error,
                    full_transfer_pair_exactly_equal=True,
                    trajectory_input='unit step u(t)=1, zero initial state',
                    trajectory_units='arbitrary; illustrative controlled model, not physiological calibration',
                    phase_slice='deterministic algebraic illustration, not random sampling or prevalence estimate',
                    novelty_confirmed=False,external_software_validation=False)
    (OUT/'data/figure_validation.json').write_text(json.dumps(validation,indent=2),encoding='utf-8')
    env=dict(python=sys.version,platform=platform.platform(),sympy=sp.__version__,
             numpy=np.__version__,matplotlib=matplotlib.__version__,
             numerical_tolerance=1e-10,source_date=reconstruction['date'])
    (OUT/'environment.json').write_text(json.dumps(env,indent=2),encoding='utf-8')
    hashes={str(path.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(path.read_bytes()).hexdigest()
            for path in [*(source/name for name in names),ROOT/'compartmental/build_paper_materials.py',
                         ROOT/'compartmental/reconstruct.py',ROOT/'compartmental/audit_proof.py',
                         ROOT/'compartmental/screen.py',ROOT/'compartmental/symbolic_four.py']}
    (OUT/'source_sha256.json').write_text(json.dumps(hashes,indent=2),encoding='utf-8')
    print(json.dumps(validation,indent=2))
    print('Materials exported to',OUT)


if __name__=='__main__':
    main()
