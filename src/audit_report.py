"""Validate a fictional audit engagement and generate professional report artifacts."""
import argparse,csv,json
from collections import Counter
from pathlib import Path
from datetime import date,timedelta
def risk(likelihood,impact):
    if type(likelihood) is not int or type(impact) is not int or likelihood not in range(1,6) or impact not in range(1,6):
        raise ValueError("Likelihood and impact must be integers 1–5")
    score=likelihood*impact
    band="Critical" if score>=20 else "High" if score>=12 else "Medium" if score>=6 else "Low"
    return score,band
def validate(eng):
    evidence={}
    for e in eng["evidence"]:
        if e["id"] in evidence:raise ValueError("Duplicate evidence ID")
        evidence[e["id"]]=e
    ids=set();rows=[];report_date=date.fromisoformat(eng["report_date"])
    for f in eng["findings"]:
        if f["id"] in ids:raise ValueError("Duplicate finding ID")
        ids.add(f["id"])
        if f["asset"] not in eng["scope"]:raise ValueError("Out-of-scope asset")
        if not f["evidence_ids"] or not set(f["evidence_ids"])<=evidence.keys():raise ValueError("Missing or unknown evidence")
        if type(f["target_days"]) is not int or f["target_days"]<1:raise ValueError("Invalid target")
        if not f["owner"].strip() or not f["acceptance"].strip():raise ValueError("Missing accountability")
        score,band=risk(f["likelihood"],f["impact"])
        rows.append(dict(f,score=score,band=band,due_date=str(report_date+timedelta(days=f["target_days"]))))
    return sorted(rows,key=lambda x:(-x["score"],x["id"]))
def export_csv(path,rows,fields):
    with path.open("w",newline="",encoding="utf-8") as file:
        w=csv.DictWriter(file,fieldnames=fields);w.writeheader()
        for row in rows:
            w.writerow({k:("'"+str(row[k]) if isinstance(row[k],str) and row[k][:1] in "=+-@" else row[k]) for k in fields})
def generate(eng,out):
    rows=validate(eng);out.mkdir(parents=True,exist_ok=True)
    counts=Counter(r["band"] for r in rows)
    lines=[f"# Security Audit Report — {eng['engagement_id']}","",
           f"**Organization:** {eng['organization']}  ",f"**Report date:** {eng['report_date']}  ",
           "**Prepared by:** Mar Villanueva Herrero  ","**Classification:** Public portfolio case study — fictional, synthetic evidence.",
           "","## 1. Executive summary","",eng["objective"],"",
           f"The case study includes {len(rows)} findings: "+", ".join(f"{counts[b]} {b.lower()}" for b in ["Critical","High","Medium","Low"])+".",
           "",f"Highest-priority action: {rows[0]['title']} (risk {rows[0]['score']}/25).",
           "","Prioritize application authorization, identity hardening, monitoring validation and remediation governance. The conclusions apply only to the illustrative case and do not establish the security or compliance of a real entity.",
           "","## 2. Scope and assurance limitations","","### In scope"]
    lines += [f"- {s}" for s in eng["scope"]]
    lines += ["","### Excluded"]+[f"- {s}" for s in eng["out_of_scope"]]
    lines += ["","## 3. Methodology","","Review fictional records, map observations to in-scope controls, assess likelihood and impact on ordinal 1–5 scales, prioritize remediation, assign ownership and define verification criteria. The scores are a local qualitative model, not CVSS or a compliance verdict.",
              "","| Score | Risk band |","|---:|---|","| 20–25 | Critical |","| 12–19 | High |","| 6–11 | Medium |","| 1–5 | Low |",
              "","## 4. Finding register","","| ID | Finding | Score | Risk | Owner | Target |","|---|---|---:|---|---|---|"]
    for row in rows:lines.append(f"| {row['id']} | {row['title']} | {row['score']} | {row['band']} | {row['owner']} | {row['due_date']} |")
    lines += ["","## 5. Technical findings",""]
    for row in rows:
        lines += [f"### {row['id']} — {row['title']}","",
                  f"Risk: **{row['band']} ({row['score']}/25)** · Likelihood {row['likelihood']}/5 · Impact {row['impact']}/5",
                  "",f"Asset: {row['asset']} · Control: {row['control']}","",f"Observation: {row['observation']}","",
                  f"Evidence: {', '.join(row['evidence_ids'])}","",f"Business impact: {row['business_impact']}","",
                  f"Recommendation: {row['recommendation']}","",f"Accountable owner: {row['owner']}; due {row['due_date']}.","",
                  f"Acceptance criteria: {row['acceptance']}","",f"Status: {row['status']}",""]
    lines += ["## 6. Remediation roadmap","",
              "### Immediate (0–7 days)","- Assign accountable owners, address critical authorization findings, establish controlled retest.",
              "","### Near term (8–30 days)","- Review identity safeguards and monitoring; operationalize due dates and closure evidence.",
              "","### Follow-up (31–90 days)","- Complete account reviews, validate independent evidence, track residual risk and risk acceptance.",
              "","## 7. Evidence register","","| ID | Source | Observation | Classification |","|---|---|---|---|"]
    for e in eng["evidence"]:lines.append(f"| {e['id']} | {e['source']} | {e['observation']} | {e['classification']} |")
    lines += ["","## 8. Retest and closure","All findings remain open in this case study. Record the change ticket, retest date, evidence, verifier and owner approval. If risk is accepted, document rationale, compensating controls and expiry.",
              "","## 9. Conclusion","The fictional control gaps illustrate how technical observations translate into business risk and accountable action. This report must not be used as evidence of a real audit."]
    (out/"security-audit-report.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    (out/"finding-register.json").write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8")
    export_csv(out/"remediation-tracker.csv",rows,["id","title","asset","score","band","owner","due_date","status","acceptance"])
    export_csv(out/"evidence-register.csv",eng["evidence"],["id","source","observation","classification"])
    return rows
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("engagement",type=Path);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    print(f"Generated report for {len(generate(json.loads(a.engagement.read_text()),a.out))} findings")
if __name__=="__main__":main()
