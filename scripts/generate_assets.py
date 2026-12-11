#!/usr/bin/env python3
import os, pty, subprocess, sys
sys.path.insert(0, "/home/zinox/Downloads/bablu_repos")
from publish_bablu import render_raw_terminal_png, render_html_to_png

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(BASE_DIR, "src")
RAW_DIR = os.path.join(BASE_DIR, "assets", "screenshots", "raw")
TMP_BIN = "/tmp/bablu_lab56_bins"
os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(TMP_BIN, exist_ok=True)

PROMPT = "bablu@ubuntu:~/os_labs$"


def run_in_pty(bin_path):
    pid, fd = pty.fork()
    if pid == 0:
        os.execv(bin_path, [bin_path])
    chunks = []
    while True:
        try:
            data = os.read(fd, 4096)
            if not data:
                break
            chunks.append(data)
        except OSError:
            break
    os.close(fd)
    os.waitpid(pid, 0)
    return b"".join(chunks).decode("utf-8", errors="replace").replace("\r\n", "\n")


def make_shot(name, out_name):
    src = os.path.join(SRC_DIR, f"{name}.c")
    bin_path = os.path.join(TMP_BIN, name)
    subprocess.run(["gcc", "-Wall", "-Wextra", "-std=c11", src, "-o", bin_path], check=True)
    with open(src, "r", encoding="utf-8") as f:
        code_lines = f.read().rstrip("\n").splitlines()
    out_lines = run_in_pty(bin_path).splitlines()
    lines = [f"{PROMPT} cat {name}.c"]
    lines.extend(code_lines)
    lines.append(f"{PROMPT} gcc {name}.c -o {name}")
    lines.append(f"{PROMPT} ./{name}")
    lines.extend(out_lines)
    lines.append(f"{PROMPT} ")
    out_png = os.path.join(RAW_DIR, out_name)
    render_raw_terminal_png(lines, out_png)
    print(f"Saved {out_png}")
    return out_lines


make_shot("type1", "01_lab5_type1.png")
make_shot("type2", "02_lab5_type2.png")
make_shot("type3", "03_lab5_type3.png")
make_shot("type4", "04_lab5_type4.png")
pa_out = make_shot("process_approach", "05_lab6_process_approach.png")
make_shot("process_approach_checked", "06_lab6_process_approach_checked.png")

# 25-run order test on Linux
bin_pa = os.path.join(TMP_BIN, "process_approach")
lines_25 = [f"{PROMPT} ./scripts/repeat_runs.sh 25"]
counts = {}
parent_last_count = 0
for i in range(1, 26):
    txt = run_in_pty(bin_pa)
    order = []
    for ln in txt.splitlines():
        if "[Child Process " in ln:
            order.append(ln.split("[Child Process ")[1].split("]")[0])
    key = " -> ".join(order)
    counts[key] = counts.get(key, 0) + 1
    nonempty = [ln.strip() for ln in txt.splitlines() if ln.strip()]
    is_last = bool(nonempty and "All children finished" in nonempty[-1])
    if is_last:
        parent_last_count += 1
    if i <= 12:
        lines_25.append(f"Run {i:02d}: [{key}] | parent_last={'yes' if is_last else 'no'}")
lines_25.append("...")
lines_25.append(f"Counts over 25 runs: {counts}")
lines_25.append(f"Parent printed last: {parent_last_count}/25 runs")
lines_25.append(f"{PROMPT} ")
render_raw_terminal_png(lines_25, os.path.join(RAW_DIR, "07_lab6_25_runs.png"))
print("25-run summary:", counts, f"parent_last={parent_last_count}/25")

# Clean original SVG diagram for Bablu Lab 6 (distinct sage/teal palette from Sagar's)
diag_html = os.path.join(BASE_DIR, "assets", "_diag.tmp.html")
with open(diag_html, "w", encoding="utf-8") as f:
    f.write("""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
* { margin:0; padding:0; box-sizing:border-box; }
body { width:1100px; height:600px; background:#f8faf9; font-family: Arial, sans-serif; display:flex; align-items:center; justify-content:center; }
</style></head><body>
<svg width="1060" height="560" viewBox="0 0 1060 560" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="8" width="1044" height="544" rx="10" fill="#ffffff" stroke="#cbd5d1" stroke-width="2"/>
  <text x="530" y="42" text-anchor="middle" font-size="21" font-weight="bold" fill="#1e3a34">Lab 6: Fork and Wait Process Flow (process_approach.c)</text>
  <text x="530" y="64" text-anchor="middle" font-size="13" fill="#4f635e">Bablu Ray | ST5039CMD | 1 parent spawns 3 isolated children and waits at barrier</text>

  <defs><marker id="arr" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#2f5d50"/></marker></defs>

  <rect x="370" y="88" width="320" height="44" rx="6" fill="#e6f2ee" stroke="#2f5d50" stroke-width="2"/>
  <text x="530" y="115" text-anchor="middle" font-size="14" font-weight="bold" fill="#1e3a34">Parent main() starts &amp; prints header</text>

  <line x1="530" y1="132" x2="530" y2="162" stroke="#2f5d50" stroke-width="2" marker-end="url(#arr)"/>

  <rect x="340" y="164" width="380" height="40" rx="6" fill="#f0f5f3" stroke="#2f5d50" stroke-width="2"/>
  <text x="530" y="189" text-anchor="middle" font-size="14" font-weight="bold" fill="#1e3a34">3 Sequential fork() Calls (Copy-on-Write)</text>

  <line x1="530" y1="204" x2="530" y2="226" stroke="#2f5d50" stroke-width="2"/>
  <line x1="150" y1="226" x2="910" y2="226" stroke="#2f5d50" stroke-width="2"/>

  <line x1="150" y1="226" x2="150" y2="254" stroke="#2f5d50" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="400" y1="226" x2="400" y2="254" stroke="#2f5d50" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="650" y1="226" x2="650" y2="254" stroke="#2f5d50" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="910" y1="226" x2="910" y2="254" stroke="#2f5d50" stroke-width="2" marker-end="url(#arr)"/>

  <rect x="45" y="256" width="210" height="106" rx="6" fill="#eef6fb" stroke="#2b6cb0" stroke-width="2"/>
  <text x="150" y="282" text-anchor="middle" font-size="14" font-weight="bold" fill="#1a365d">Child 1 (pid1 == 0)</text>
  <text x="150" y="306" text-anchor="middle" font-size="13" fill="#2d3748">calculate_sum(10, 5, 1)</text>
  <text x="150" y="328" text-anchor="middle" font-size="13" fill="#2d3748">Output: 10 + 5 = 15</text>
  <text x="150" y="349" text-anchor="middle" font-size="12" font-weight="bold" fill="#2b6cb0">return 0 (stops here)</text>

  <rect x="295" y="256" width="210" height="106" rx="6" fill="#eef6fb" stroke="#2b6cb0" stroke-width="2"/>
  <text x="400" y="282" text-anchor="middle" font-size="14" font-weight="bold" fill="#1a365d">Child 2 (pid2 == 0)</text>
  <text x="400" y="306" text-anchor="middle" font-size="13" fill="#2d3748">calculate_sum(50, 25, 2)</text>
  <text x="400" y="328" text-anchor="middle" font-size="13" fill="#2d3748">Output: 50 + 25 = 75</text>
  <text x="400" y="349" text-anchor="middle" font-size="12" font-weight="bold" fill="#2b6cb0">return 0 (stops here)</text>

  <rect x="545" y="256" width="210" height="106" rx="6" fill="#eef6fb" stroke="#2b6cb0" stroke-width="2"/>
  <text x="650" y="282" text-anchor="middle" font-size="14" font-weight="bold" fill="#1a365d">Child 3 (pid3 == 0)</text>
  <text x="650" y="306" text-anchor="middle" font-size="13" fill="#2d3748">calculate_sum(100, 200, 3)</text>
  <text x="650" y="328" text-anchor="middle" font-size="13" fill="#2d3748">Output: 100 + 200 = 300</text>
  <text x="650" y="349" text-anchor="middle" font-size="12" font-weight="bold" fill="#2b6cb0">return 0 (stops here)</text>

  <rect x="805" y="256" width="210" height="106" rx="6" fill="#fef6e7" stroke="#b7791f" stroke-width="2"/>
  <text x="910" y="286" text-anchor="middle" font-size="14" font-weight="bold" fill="#744210">Parent (pid &gt; 0)</text>
  <text x="910" y="314" text-anchor="middle" font-size="13" fill="#4a3728">Continues after all 3</text>
  <text x="910" y="336" text-anchor="middle" font-size="13" fill="#4a3728">fork() calls</text>

  <line x1="150" y1="362" x2="150" y2="394" stroke="#2f5d50" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="400" y1="362" x2="400" y2="394" stroke="#2f5d50" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="650" y1="362" x2="650" y2="394" stroke="#2f5d50" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="910" y1="362" x2="910" y2="394" stroke="#2f5d50" stroke-width="2" marker-end="url(#arr)"/>

  <rect x="65" y="396" width="930" height="44" rx="6" fill="#e6f2ee" stroke="#2f5d50" stroke-width="2"/>
  <text x="530" y="423" text-anchor="middle" font-size="14" font-weight="bold" fill="#1e3a34">wait(NULL) x 3 Barrier: Reaps all 3 children before parent continues</text>

  <line x1="530" y1="440" x2="530" y2="466" stroke="#2f5d50" stroke-width="2" marker-end="url(#arr)"/>

  <rect x="330" y="468" width="400" height="44" rx="6" fill="#f0f5f3" stroke="#2f5d50" stroke-width="2"/>
  <text x="530" y="495" text-anchor="middle" font-size="14" font-weight="bold" fill="#1e3a34">Parent prints "All children finished..." &amp; returns 0</text>
</svg></body></html>""")
render_html_to_png(diag_html, os.path.join(BASE_DIR, "assets", "fork_wait_flow_diagram.png"), width=1100, height=600)
os.remove(diag_html)
print("Saved diagram fork_wait_flow_diagram.png")
