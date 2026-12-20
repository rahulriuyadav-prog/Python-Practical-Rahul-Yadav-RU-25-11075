# Name: Rahul Yadav
# Roll Number: RU-25-11075
# Unit: 4
# Question: 4.2

"""Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)"""
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

RECORDS = [
    (1, "Aarav", "CSE", 88, "Pass"), (2, "Diya", "ECE", 72, "Pass"),
    (3, "Kabir", "CSE", 45, "Fail"), (4, "Meera", "ME", 91, "Pass"),
    (5, "Rohan", "ECE", 63, "Pass"), (6, "Sana", "ME", 38, "Fail"),
    (7, "Tara", "CSE", 79, "Pass"), (8, "Uday", "ECE", 55, "Pass"),
    (9, "Veer", "ME", 67, "Pass"), (10, "Zoya", "CSE", 94, "Pass"),
    (11, "Nikhil", "ECE", 41, "Fail"), (12, "Isha", "CSE", 83, "Pass"),
]
THRESHOLD = 60


def create_csv(path="students.csv"):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(RECORDS)


def read_csv(path="students.csv"):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])
    return rows


def summarize(rows):
    scores = [r["Score"] for r in rows]
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    return {
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "count_per_branch": {b: len(v) for b, v in groups.items()},
        "mean_per_branch": {b: round(sum(v) / len(v), 2) for b, v in groups.items()},
    }


def export_json(rows, summary, path="output.json"):
    with open(path, "w") as f:
        json.dump({"summary": summary, "records": rows}, f, indent=4)


def export_xml(rows, path="output.xml"):
    root = ET.Element("students")
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for k in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, k.lower()).text = str(r[k])
    ET.indent(root)
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


def export_html(rows, summary, path="output.html"):
    head = "".join(f"<th>{h}</th>" for h in ("ID", "Name", "Branch", "Score", "Status"))
    body = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
        f"<td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>" for r in rows)
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
 body{{font-family:Arial,sans-serif;margin:30px}}
 table{{border-collapse:collapse;width:70%}}
 th{{background:#2c5282;color:#fff;padding:8px}}
 td{{border:1px solid #ccc;padding:8px;text-align:center}}
 tr:nth-child(even){{background:#edf2f7}}
</style></head><body>
<h2>Students scoring &ge; {THRESHOLD}</h2>
<p>Overall mean: {summary['mean']} | Min: {summary['min']} | Max: {summary['max']}</p>
<table><tr>{head}</tr>{body}</table></body></html>"""
    with open(path, "w") as f:
        f.write(html)


def main():
    create_csv()
    rows = read_csv()
    summary = summarize(rows)
    print("Summary:", json.dumps(summary, indent=2))
    cleaned = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"{len(cleaned)} of {len(rows)} records meet threshold >= {THRESHOLD}")
    export_json(cleaned, summary)
    export_xml(cleaned)
    export_html(cleaned, summary)
    print("Exported: output.json, output.xml, output.html")


if __name__ == "__main__":
    main()
