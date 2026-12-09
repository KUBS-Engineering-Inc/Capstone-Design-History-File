"""Build the interactive decision log graph from 00_Admin/Decision_Log.md.

Local:  python scripts/build_decision_log_graph.py        -> dist/decision_log_graph.html
CI:     python scripts/build_decision_log_graph.py --all-branches
        -> one graph per remote branch plus dist/index.html (see deploy workflow)
"""

import argparse
import html
import json
import re
import subprocess
from pathlib import Path

MD_PATH = Path("00_Admin/Decision_Log.md")
TEMPLATE_PATH = Path("scripts/decision_log_graph_template.html")
OUT_DIR = Path("dist")
OUT_FILE = OUT_DIR / "decision_log_graph.html"

# Table rows: | ID | Date | Category | Decision | Background | Alternatives | Source | Status |
# The ID cell may open with an <a id="..."></a> anchor that other rows link to.
ROW_RE = re.compile(
    r'^\|\s*(?:<a id="[^"]*"></a>)?\s*(?:DL|PD)-\d+\s*\|.*\|\s*$', re.MULTILINE
)
ROW_COLUMNS = 8
REF_RE = re.compile(r"\b(?:DL|PD)-\d+\b")
ANCHOR_RE = re.compile(r'<a id="[^"]*"></a>')
# In-page links like [DL-010](#dl-010) become plain "DL-010": the graph shows text
LINK_RE = re.compile(r"\[([^\]]*)\]\(#[^)]*\)")


def clean_cell(cell: str) -> str:
    return LINK_RE.sub(r"\1", ANCHOR_RE.sub("", cell)).strip()


def parse_decision_log(text: str) -> dict:
    nodes = []
    edges = []
    seen_edges = set()
    possible_idx = text.find("## Possible Decisions")

    for match in ROW_RE.finditer(text):
        cells = [clean_cell(c) for c in match.group(0).strip().strip("|").split("|")]
        if len(cells) != ROW_COLUMNS:
            print(f"Skipping row with {len(cells)} columns: {cells[0]}")
            continue
        dl_id, date, category, decision, background, alternatives, source, status = cells
        is_possible = possible_idx != -1 and match.start() > possible_idx
        clean_decision = decision.replace("~~", "").strip()
        is_superseded = "superseded" in status.lower() or decision.startswith("~~")

        # kind = lifecycle state; category = topic from the Category column
        kind = (
            "possible"
            if is_possible
            else ("superseded" if is_superseded else "active")
        )

        nodes.append(
            {
                "id": dl_id,
                "date": date,
                "category": category,
                "decision": clean_decision,
                "background": background,
                "alternatives": alternatives,
                "source": source,
                "status": status,
                "kind": kind,
            }
        )

        # 1. Explicit superseding relationships
        if "superseded by" in status.lower():
            for target in REF_RE.findall(status):
                if target != dl_id and (dl_id, target) not in seen_edges:
                    edges.append(
                        {"source": dl_id, "target": target, "type": "supersedes"}
                    )
                    seen_edges.add((dl_id, target))

        # 2. Contextual cross-references across text columns
        combined_text = f"{decision} {background} {alternatives}"
        for target in set(REF_RE.findall(combined_text)):
            if target != dl_id and (dl_id, target) not in seen_edges:
                edges.append(
                    {"source": dl_id, "target": target, "type": "references"}
                )
                seen_edges.add((dl_id, target))

    # Sort chronologically by ISO date, then by DL/PD ID
    nodes.sort(key=lambda n: (n["date"], n["id"]))

    unique_dates = sorted({n["date"] for n in nodes})
    date_to_rank = {d: idx for idx, d in enumerate(unique_dates)}
    for n in nodes:
        n["date_rank"] = date_to_rank[n["date"]]

    node_ids = {n["id"] for n in nodes}
    valid_edges = [e for e in edges if e["target"] in node_ids]

    # Categories in the order the Categories table lists them, then any others
    table_order = re.findall(
        r"^\|\s*([A-Za-z][^|]*?)\s*\|[^|]*\|\s*(?:[A-Z]|—)\s*\|\s*$",
        text[: text.find("## Decisions")],
        re.MULTILINE,
    )
    used = {n["category"] for n in nodes}
    categories = [c for c in table_order if c in used and c != "Category"]
    categories += sorted(used - set(categories))

    return {"nodes": nodes, "edges": valid_edges, "categories": categories}


def render_graph(md_text: str, out_file: Path, label: str = "") -> dict:
    """Parse one decision log and write its graph page. Returns the graph data."""
    graph_data = parse_decision_log(md_text)
    graph_data["label"] = label
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    # "</" escaped so text in the log can't close the <script> block
    data_json = json.dumps(graph_data).replace("</", "<\\/")
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(template.replace("__GRAPH_DATA__", data_json), encoding="utf-8")
    return graph_data


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], check=True, capture_output=True, text=True
    ).stdout


def branch_dir(branch: str) -> str:
    """Branch name as a single safe URL path segment (feat/x -> feat-x)."""
    return re.sub(r"[^A-Za-z0-9._-]", "-", branch)


def build_all_branches(default_branch: str) -> None:
    """Build a graph for every remote branch that has a decision log.

    The default branch goes at the site root, others under branches/<name>/.
    Every branch is rendered with this checkout's parser and template, so only
    each branch's Decision_Log.md is taken from that branch.
    """
    refs = git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin")
    branches = sorted(
        r.removeprefix("origin/")
        for r in refs.split()
        if r.startswith("origin/") and r != "origin/HEAD"
    )

    built = []  # (branch, relative path, node count)
    for branch in branches:
        try:
            md_text = git("show", f"origin/{branch}:{MD_PATH.as_posix()}")
        except subprocess.CalledProcessError:
            continue  # branch has no decision log

        is_default = branch == default_branch
        rel = OUT_FILE.name if is_default else f"branches/{branch_dir(branch)}/{OUT_FILE.name}"
        graph = render_graph(md_text, OUT_DIR / rel, "" if is_default else branch)
        count = len(graph["nodes"])
        if count == 0:
            # Older table format the parser can't read; don't publish an empty page
            (OUT_DIR / rel).unlink()
            print(f"Skipped {branch}: no rows parsed")
            continue
        built.append((branch, rel, count))
        print(f"Built {branch}: {count} nodes -> {OUT_DIR / rel}")

    write_index(built, default_branch)


def write_index(built: list, default_branch: str) -> None:
    def item(branch: str, rel: str, count: int) -> str:
        return (
            f'<li><a href="{html.escape(rel)}">{html.escape(branch)}</a>'
            f" <span>{count} decisions</span></li>"
        )

    main_items = [item(*b) for b in built if b[0] == default_branch]
    other_items = [item(*b) for b in built if b[0] != default_branch]
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>KUBS Decision Log Graph</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
         background: #0f172a; color: #f1f5f9; max-width: 640px; margin: 48px auto; padding: 0 20px; }}
  h1 {{ font-size: 20px; }} h2 {{ font-size: 14px; color: #94a3b8; text-transform: uppercase;
         letter-spacing: .05em; margin-top: 28px; }}
  ul {{ list-style: none; padding: 0; }} li {{ padding: 6px 0; border-bottom: 1px solid #334155; }}
  a {{ color: #38bdf8; text-decoration: none; }} a:hover {{ text-decoration: underline; }}
  span {{ color: #94a3b8; font-size: 13px; margin-left: 8px; }}
</style>
</head>
<body>
<h1>KUBS Decision Log Graph</h1>
<h2>{html.escape(default_branch)}</h2>
<ul>{"".join(main_items) or "<li>Not built</li>"}</ul>
<h2>Other branches</h2>
<ul>{"".join(other_items) or "<li>None</li>"}</ul>
</body>
</html>
"""
    (OUT_DIR / "index.html").write_text(page, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the decision log graph page.")
    parser.add_argument(
        "--all-branches",
        action="store_true",
        help="build every remote branch's decision log (used by CI for GitHub Pages)",
    )
    parser.add_argument("--default-branch", default="main")
    args = parser.parse_args()

    if args.all_branches:
        build_all_branches(args.default_branch)
        return

    # Local build from the working tree
    graph = render_graph(MD_PATH.read_text(encoding="utf-8"), OUT_FILE)
    print(
        f"Built decision log graph with {len(graph['nodes'])} nodes and "
        f"{len(graph['edges'])} edges: {OUT_FILE}"
    )


if __name__ == "__main__":
    main()