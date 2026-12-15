"""Check the conventions documented in docs/Guide.md for this sample vault."""
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
import re
import sys

import yaml


def prose(body):
    fence = None
    for line in body.splitlines():
        if fence:
            if re.fullmatch(re.escape(fence[0]) + "{" + str(len(fence)) + ",}", line.strip()):
                fence = None
            continue
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening[1]
        else:
            yield re.sub(r"(`+).+?\1", "", line)


def check(root):
    errors, notes, ids, names = [], {}, {}, {}
    for path in sorted(root.rglob("*.md")):
        if path.relative_to(root).parts[0] == "Templates":
            continue
        name = path.stem
        if name.casefold() in names:
            errors.append(f"{path}: duplicate filename with {names[name.casefold()]}")
        names[name.casefold()] = path
        match = re.match(r"---\n(.*?)\n---\n(.*)", path.read_text(encoding="utf-8"), re.S)
        if not match:
            errors.append(f"{path}: missing frontmatter")
            continue
        try:
            meta = yaml.safe_load(match[1])
        except yaml.YAMLError as exc:
            errors.append(f"{path}: {exc}")
            continue
        if not isinstance(meta, dict):
            errors.append(f"{path}: expected YAML mapping")
            continue
        key = meta.get("id")
        if not isinstance(key, str) or not re.fullmatch(r"[a-z][a-z0-9.-]*", key):
            errors.append(f"{path}: invalid id")
        elif key in ids:
            errors.append(f"{path}: duplicate id {key} with {ids[key]}")
        else:
            ids[key] = path
        if not meta.get("title") or (path != root / "index.md" and meta.get("title") != name):
            errors.append(f"{path}: title must match filename")
        if meta.get("kind") not in ("concept", "result", "example", "source", "map"):
            errors.append(f"{path}: unknown kind")
        if meta.get("status") not in ("planned", "draft", "reviewed"):
            errors.append(f"{path}: unknown status")
        if meta.get("status") == "reviewed" and not meta.get("reviewed_by"):
            errors.append(f"{path}: missing reviewed_by")
        body = "\n".join(prose(match[2]))
        if not body.strip():
            errors.append(f"{path}: empty note")
        headings = set(re.findall(r"^#{1,6} +(.+?) *$", body, re.M))
        notes[name] = meta, body, headings

    graph = {}
    for name, (meta, body, _) in notes.items():
        graph[name] = []
        req = meta.get("requires")
        if not isinstance(req, list):
            errors.append(f"{name}: requires must be a list")
            req = []
        for entry in req:
            link = re.fullmatch(r"\[\[([^#|\[\]]+)\]\]", str(entry))
            if not link or link[1] not in notes:
                errors.append(f"{name}: invalid prerequisite {entry}")
                continue
            if notes[link[1]][0].get("status") == "planned":
                errors.append(f"{name}: planned prerequisite {entry}")
            graph[name].append(link[1])
        for raw in re.findall(r"\[\[([^\]\n]+)\]\]", body):
            target, sep, heading = raw.split("|")[0].removesuffix("\\").partition("#")
            target = target or name
            if target not in notes:
                errors.append(f"{name}: missing target {target}")
            elif sep and heading not in notes[target][2]:
                errors.append(f"{name}: missing heading {target}#{heading}")
    try:
        TopologicalSorter(graph).prepare()
    except CycleError as exc:
        errors.append("prerequisite cycle: " + " -> ".join(exc.args[1]))
    if not notes:
        errors.append("no notes found")
    return errors


if __name__ == "__main__":
    issues = check(Path("wiki"))
    if issues:
        sys.exit("\n".join(issues))
    print("Vault checks passed.")
