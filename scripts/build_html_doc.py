#!/usr/bin/env python3
import base64, os, sys
sys.path.insert(0, "/home/zinox/Downloads/bablu_repos")
from publish_bablu import render_html_to_pdf

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def b64(rel):
    with open(os.path.join(base_dir, rel), "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode("utf-8")


diag = b64("assets/fork_wait_flow_diagram.png")
i1 = b64("assets/screenshots/raw/01_lab5_type1.png")
i2 = b64("assets/screenshots/raw/02_lab5_type2.png")
i3 = b64("assets/screenshots/raw/03_lab5_type3.png")
i4 = b64("assets/screenshots/raw/04_lab5_type4.png")
i5 = b64("assets/screenshots/raw/05_lab6_process_approach.png")
i6 = b64("assets/screenshots/raw/06_lab6_process_approach_checked.png")
i7 = b64("assets/screenshots/raw/07_lab6_25_runs.png")

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<title>Lab 5 and Lab 6 - Bablu Ray</title>
<style>
  body {{ font-family: Arial, sans-serif; color: #222; background: #fff; max-width: 880px; margin: 28px auto; padding: 0 22px; line-height: 1.55; }}
  h1 {{ font-size: 1.7rem; border-bottom: 2px solid #2f5d50; padding-bottom: 8px; color: #1e3a34; }}
  h2 {{ font-size: 1.25rem; border-bottom: 1px solid #ccc; padding-bottom: 4px; margin-top: 24px; }}
  h3 {{ font-size: 1.02rem; margin-top: 18px; }}
  table {{ width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 13.5px; }}
  th, td {{ border: 1px solid #ccc; padding: 7px 10px; text-align: left; }}
  th {{ background: #eef4f1; }}
  img {{ max-width: 100%; border: 1px solid #333; margin: 8px 0; background: #0c0c0c; }}
  .box {{ background: #f4f8f6; border: 1px solid #cbd5d1; padding: 12px 15px; margin: 16px 0; }}
  @media print {{ body {{ max-width: 100%; margin: 0; padding: 10px; }} img {{ break-inside: avoid; }} h2 {{ break-after: avoid; }} }}
</style></head><body>
<h1>Lab 5 and Lab 6: C Functions, fork() and wait()</h1>
<p><strong>Module:</strong> ST5039CMD Programming and Operating Systems | <strong>Student:</strong> Bablu Ray (250670, Batch E39B) | <strong>Lecturer:</strong> Rupak Rajbanshi | <strong>Date:</strong> 11 December 2026</p>
<div class="box">
  <h2 style="margin-top:0;border:none;padding:0;">Summary</h2>
  <table>
    <thead><tr><th>File</th><th>Topic</th><th>Observed Output</th></tr></thead>
    <tbody>
      <tr><td><code>type1.c</code></td><td>No args, no return</td><td><code>No arguments and No return!</code></td></tr>
      <tr><td><code>type2.c</code></td><td>No args, int return</td><td><code>Got: 42</code></td></tr>
      <tr><td><code>type3.c</code></td><td>Args, no return</td><td><code>Sum is: 8</code></td></tr>
      <tr><td><code>type4.c</code></td><td>Args, int return</td><td><code>Result: 8</code></td></tr>
      <tr><td><code>process_approach.c</code></td><td>3x fork() and 3x wait(NULL)</td><td>3 sums + parent last (25/25); 22x 1-&gt;2-&gt;3, 3x 2-&gt;1-&gt;3</td></tr>
    </tbody>
  </table>
</div>
<h2>Process Flow Diagram</h2>
<img src="{diag}" alt="Flow Diagram" style="background:#fff;border-color:#cbd5d1;">
<h2>Lab 5 Outputs</h2>
<h3>Type 1 (type1.c)</h3><img src="{i1}" alt="Type 1">
<h3>Type 2 (type2.c)</h3><img src="{i2}" alt="Type 2">
<h3>Type 3 (type3.c)</h3><img src="{i3}" alt="Type 3">
<h3>Type 4 (type4.c)</h3><img src="{i4}" alt="Type 4">
<h2>Lab 6 Outputs</h2>
<h3>process_approach.c</h3><img src="{i5}" alt="process_approach">
<h3>process_approach_checked.c</h3><img src="{i6}" alt="process_approach_checked">
<h3>25-Run Order Check</h3><img src="{i7}" alt="25 runs">
</body></html>
"""

html_out = os.path.join(base_dir, "Lab_5_6_Documentation.html")
pdf_out = os.path.join(base_dir, "Lab_5_6_Report_Bablu_Ray.pdf")
with open(html_out, "w", encoding="utf-8") as f:
    f.write(html)
render_html_to_pdf(html_out, pdf_out)
print(f"Generated HTML ({os.path.getsize(html_out):,} B) and PDF ({os.path.getsize(pdf_out):,} B)")
