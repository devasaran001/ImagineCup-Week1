def analyze(records):
    if not records: raise ValueError("Enter at least one student")
    results = []
    for name, marks in records:
        if len(marks) != 3 or any(not 0 <= m <= 100 for m in marks): raise ValueError("Three marks from 0 to 100 required")
        avg = sum(marks)/3
        grade = next((g for cutoff,g in [(90,"A+"),(80,"A"),(70,"B"),(60,"C"),(50,"D")] if avg >= cutoff), "F")
        results.append(dict(name=name,total=sum(marks),average=avg,grade=grade,result="PASS" if min(marks)>=35 else "FAIL"))
    ranked = sorted(results,key=lambda r:r["total"],reverse=True)
    passed = sum(r["result"]=="PASS" for r in ranked)
    return dict(ranking=ranked,topper=ranked[0],class_average=sum(r["average"] for r in ranked)/len(ranked),passed=passed,failed=len(ranked)-passed)
if __name__ == "__main__":
    print(analyze([("Sample A",[90,80,85]),("Sample B",[70,60,75])]))
