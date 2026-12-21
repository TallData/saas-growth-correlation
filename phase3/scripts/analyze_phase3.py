#!/usr/bin/env python3
"""Build auditable Phase 3 model cases and independently reproducible snapshots.
Requires numpy and scipy; base-R verification is in ../R/analyze_phase3.R."""
from pathlib import Path
from datetime import date
import csv, math
import numpy as np
from scipy.stats import rankdata,t as student
ROOT=Path(__file__).resolve().parents[2]
P=ROOT/'phase3'; P2=ROOT/'phase2'
def read(p):
    with open(p,newline='',encoding='utf-8') as f:return list(csv.DictReader(f))
def write(p,rows):
    with open(p,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def num(v): return float(v) if v not in ('',None) else np.nan
def clean(v):
    if isinstance(v,(float,np.floating)): return round(float(v),9) if np.isfinite(v) else ''
    return v
def serialize(rows):return [{k:clean(v) for k,v in r.items()} for r in rows]
def make_cases():
    universe={r['ticker']:r for r in read(P2/'data/universe.csv')}
    prev={r['ticker']:r for r in read(P2/'results/efficiency_cases.csv')}
    audit={r['ticker']:r for r in read(P2/'data/retention_scope_audit.csv')}
    q3={r['ticker']:r for r in read(P2/'data/panel.csv') if r['quarter']=='2025Q3'}
    growth={r['ticker']:r for r in read(P/'data/prior_growth_pairs.csv')}
    add=read(P/'data/retention_additions.csv')
    aligned={r['ticker']:r for r in add if r['class'] in ('strict','broad')}
    dated={r['ticker']:r for r in add if r['class']=='dated'}
    unmodeled={r['ticker']:r for r in add if r['class']=='not_modelled'}
    unresolved={
      'ADBE':'Top-customer metric found in 2024 deck, no aligned companywide point resolved',
      'APPF':'No aligned companywide retention resolved; gross profit remains noncomparable',
      'CRM':'Attrition disclosures not equivalent to NRR; no aligned qualifying point resolved',
      'DBX':'No aligned companywide NRR value resolved',
      'DDOG':'Issuer ranges and approximate wording; not a precise comparable point; no conversion',
      'NOW':'Renewal rates are not net retention; no qualifying point resolved',
      'PANW':'Product-specific recurring metrics; no qualifying companywide NRR point resolved',
      'PAYC':'Annual revenue retention is not expansion-inclusive NRR; no qualifying point resolved',
      'PCTY':'Annual retention threshold, not exact net expansion',
      'RBRK':'2025Q3 subscription dollar retention disclosed as over 120%; threshold not a point',
      'RNG':'Monthly retention threshold, not annual net cohort point',
      'SPSC':'No aligned exact net retention resolved',
      'TEAM':'No aligned exact full-company cohort retention resolved',
      'TTAN':'Threshold disclosure; no exact comparable point resolved',
      'VEEV':'No aligned or recent exact comparable point resolved',
      'WDAY':'Gross/net retention thresholds not exact point disclosures',
    }
    regs=[]
    for t in sorted(universe):
        e=prev[t]; a=audit[t]; u=universe[t]
        av=num(e['baseline_nrr_pct']); ac=e['retention_group']
        scope=e['retention_scope']; source=e['baseline_source_url']; defurl=source
        review='Phase 2 source-reviewed value retained; definition-specific limitations remain'
        if t in aligned:
            r=aligned[t]; assert r['retention_end']==e['baseline_end']
            av=float(r['value_pct']);ac=r['class'];scope=r['scope'];source=r['source_url'];defurl=r['definition_url'];review=r['note']
        elif ac=='broad_only': ac='broad'
        elif ac=='excluded': ac='none'; review=unresolved.get(t,'No exact aligned qualifying retention resolved in targeted review')
        if t=='MNDY':
            review='Issuer reports quarterly NRR 111%; definition distinguishes the point-in-time quarterly measure from separate trailing-four-quarter weighted average'
            defurl='https://ir.monday.com/news-and-events/news-releases/news-details/2025/monday-com-Announces-Third-Quarter-2025-Results/default.aspx'
        d=dated.get(t); dv=float(d['value_pct']) if d else np.nan
        days=(date.fromisoformat(e['baseline_end'])-date.fromisoformat(d['retention_end'])).days if d else np.nan
        if d: assert 0<days<=275
        if d and ac=='none': review=d['note']
        if t in unmodeled: review=unmodeled[t]['note']
        g=growth.get(t); prior_growth=np.nan
        if g:
            assert g['baseline_end']==e['baseline_end']==q3[t]['financial_period_end']
            assert 350<=(date.fromisoformat(g['baseline_end'])-date.fromisoformat(g['prior_year_end'])).days<=380
            assert int(g['current_quarter_revenue_reported'])*int(g['statement_multiplier'])==int(q3[t]['revenue_usd'])
            prior_growth=float(g['current_quarter_revenue_reported'])/float(g['prior_quarter_revenue_reported'])-1
        rr=float(e['prior_ltm_revenue_usd']); cr=float(e['current_ltm_revenue_usd']); sm=float(e['current_ltm_sm_usd'])
        regs.append(dict(ticker=t,company=u['company'],cohort=u['cohort'],model_flag=u['model_flag'],
            baseline_end=e['baseline_end'],outcome_end=e['outcome_end'],prior_ltm_revenue_usd=rr,current_ltm_revenue_usd=cr,
            current_ltm_sm_usd=sm,ln_size=math.log(rr/1e9),non_subscription_model=int(u['model_flag']!='subscription'),
            prior_quarter_yoy_growth=prior_growth,prior_growth_source=g['source_url'] if g else '',
            realized_ltm_yoy_growth=(cr-rr)/rr,revenue_efficiency=float(e['revenue_efficiency']),
            gross_profit_efficiency=num(e['gross_profit_efficiency']),prior_spend_efficiency=float(e['revenue_efficiency_prior_spend']),
            sm_intensity=sm/cr,phase2_strict_nrr_pct=num(e['baseline_nrr_pct']) if e['retention_group']=='strict' else np.nan,
            aligned_nrr_pct=av,aligned_class=ac,aligned_scope=scope,aligned_source=source,definition_source=defurl,
            dated_nrr_pct=dv,dated_end=d['retention_end'] if d else '',dated_days_before_baseline=days,
            dated_scope=d['scope'] if d else '',dated_source=d['source_url'] if d else '',
            strict_nrr_pct=av if ac=='strict' else np.nan,
            broad_nrr_pct=av if ac in ('strict','broad') else np.nan,
            dated_comparable_nrr_pct=av if ac=='strict' else dv,
            full_expanded_nrr_pct=av if ac in ('strict','broad') else dv,
            additional_unmodelled_value_pct=float(unmodeled[t]['value_pct']) if t in unmodeled else np.nan,
            additional_unmodelled_source=unmodeled[t]['source_url'] if t in unmodeled else '',
            audit_note=review))
    assert len(regs)==50 and len(set(r['ticker'] for r in regs))==50
    return regs
def fit(X,y):
    # HC3 covariance (one row per firm), t-based interval.
    n,p=X.shape
    b=np.linalg.lstsq(X,y,rcond=None)[0]; inv=np.linalg.inv(X.T@X); resid=y-X@b
    h=np.einsum('ij,jk,ik->i',X,inv,X)
    meat=X.T@np.diag((resid/(1-h))**2)@X
    cov=inv@meat@inv; se=np.sqrt(np.diag(cov)); df=n-p; crit=student.ppf(.975,df)
    r2=1-(resid@resid)/((y-y.mean())@(y-y.mean()))
    mse=resid@resid/df
    cooks=(resid**2/(p*mse))*h/(1-h)**2
    return b,se,b-crit*se,b+crit*se,2*student.sf(np.abs(b/se),df),r2,1-(1-r2)*(n-1)/df,cooks
def partial_rank(nrr,y,controls):
    r=rankdata(nrr); s=rankdata(y)
    if controls.shape[1]:
        z=np.column_stack((np.ones(len(y)),*[rankdata(controls[:,i]) for i in range(controls.shape[1])]))
        r=r-z@np.linalg.lstsq(z,r,rcond=None)[0]; s=s-z@np.linalg.lstsq(z,s,rcond=None)[0]
    return np.corrcoef(r,s)[0,1]
def vif(X):
    v=[]
    for i in range(1,X.shape[1]):
        y=X[:,i]; z=np.delete(X,i,axis=1); resid=y-z@np.linalg.lstsq(z,y,rcond=None)[0]
        v.append(((y-y.mean())@(y-y.mean()))/(resid@resid) if resid@resid>1e-15 else np.inf)
    return max(v)
def analyze(rows):
    predictors={'phase2_original':'phase2_strict_nrr_pct','strict':'strict_nrr_pct','broad_aligned':'broad_nrr_pct','dated_comparable':'dated_comparable_nrr_pct','full_expanded':'full_expanded_nrr_pct'}
    main=['ln_size','non_subscription_model','prior_quarter_yoy_growth']
    tests=[]
    for group in predictors:
        for name,cols in [('unadjusted',[]),('size_model',main[:2]),('full_pre_growth',main)]:
            tests.append((group,name,'revenue_efficiency',cols))
    for group in ['strict','dated_comparable','broad_aligned','full_expanded']:
        tests.extend([(group,'gross_profit','gross_profit_efficiency',main),(group,'prior_spend','prior_spend_efficiency',main),(group,'realized_growth','revenue_efficiency',main+['realized_ltm_yoy_growth']),(group,'conditional_spend_intensity','sm_intensity',main+['realized_ltm_yoy_growth'])])
    summary=[]; loo=[]; coeffs=[]
    for group,name,out,controls in tests:
        nrr=predictors[group]
        sel=[r for r in rows if all(np.isfinite(r[k]) for k in [nrr,out]+controls)]
        y=np.array([r[out] for r in sel]); x=np.array([r[nrr]/10 for r in sel])
        z=np.array([[r[k] for k in controls] for r in sel]); X=np.column_stack([np.ones(len(sel)),x,z])
        n,p=X.shape; nsub=sum(r['non_subscription_model']==0 for r in sel)
        result=dict(sample=group,model=name,outcome=out,controls=';'.join(controls),n=n,subscription=nsub,mixed_or_consumption=n-nsub,df=n-p,
                    nrr_beta_per_10pp=np.nan,hc3_se=np.nan,ci95_low=np.nan,ci95_high=np.nan,p_value=np.nan,raw_spearman=np.nan,partial_spearman=np.nan,r_squared=np.nan,adj_r_squared=np.nan,max_vif=np.nan,max_cooks=np.nan,loo_min=np.nan,loo_max=np.nan,status='not_estimated_gate',tickers=';'.join(r['ticker'] for r in sel))
        if n>=15 and n-p>=10 and np.linalg.matrix_rank(X)==p and (not controls or min(nsub,n-nsub)>=3):
            b,se,lo,hi,pv,r2,adj,cooks=fit(X,y)
            result.update(nrr_beta_per_10pp=b[1],hc3_se=se[1],ci95_low=lo[1],ci95_high=hi[1],p_value=pv[1],raw_spearman=partial_rank(x,y,np.empty((n,0))),partial_spearman=partial_rank(x,y,z),r_squared=r2,adj_r_squared=adj,max_vif=vif(X),max_cooks=max(cooks),status='estimated_exploratory_small_n' if n<25 else 'estimated_exploratory')
            for j,label in enumerate(['intercept','nrr_per_10pp']+controls):
                coeffs.append(dict(sample=group,model=name,term=label,beta=b[j],hc3_se=se[j],ci95_low=lo[j],ci95_high=hi[j],p_value=pv[j]))
            if name=='full_pre_growth':
                vals=[]
                for i,r in enumerate(sel):
                    keep=np.arange(n)!=i; xx=X[keep]; yy=y[keep]
                    if np.linalg.matrix_rank(xx)!=p:continue
                    beta=np.linalg.lstsq(xx,yy,rcond=None)[0][1]
                    vals.append(beta);loo.append(dict(sample=group,omitted_ticker=r['ticker'],n=n-1,beta=beta,cooks_distance=cooks[i]))
                result.update(loo_min=min(vals),loo_max=max(vals))
        summary.append(result)
    return summary,coeffs,loo
if __name__=='__main__':
    rows=make_cases(); results,terms,loo=analyze(rows)
    write(P/'data/model_cases.csv',serialize(rows));write(P/'results/models.csv',serialize(results))
    write(P/'results/coefficients.csv',serialize(terms));write(P/'results/leave_one_out.csv',serialize(loo))
    for r in results:
        if r['model'] in ('full_pre_growth','realized_growth','conditional_spend_intensity'):
            print(r['sample'],r['model'],r['n'],r['status'],'beta',clean(r['nrr_beta_per_10pp']),'CI',clean(r['ci95_low']),clean(r['ci95_high']),'partial',clean(r['partial_spearman']))
