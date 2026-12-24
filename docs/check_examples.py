#!/usr/bin/env python3
"""Compare the tables of the documentation with the source files of the skill.

Standard library only. Reads __init__.py, pyproject.toml and locale/ as text.
Prints what it compared and exits 1 on a difference.
"""
import ast
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL",
           "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]
SOURCE = (ROOT / "__init__.py").read_text(encoding="utf-8")
TREE = ast.parse(SOURCE)
errors = []


def check(ok, what):
    if not ok:
        errors.append(what)


def table(page, name):
    """Body rows of the table that follows `<!-- table: name -->`."""
    text = (ROOT / page).read_text(encoding="utf-8")
    block = text.split(f"<!-- table: {name} -->\n", 1)[1].split("\n\n", 1)[0]
    rows = [[c.strip() for c in line.strip().strip("|").split("|")]
            for line in block.strip().splitlines()]
    return rows[2:]


def lines(path):
    return [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines()
            if ln.strip()]


def fold(text):
    return " ".join(re.sub(r"[.!?]", "", text.lower()).split())


def pattern(template):
    """A regex for one template line: (a|b), [optional] and {slot}."""
    out = ""
    for token in re.split(r"([()\[\]|]|\{\w+\})", fold(template)):
        if token in ("(", "["):
            out += "(?:"
        elif token == ")":
            out += ")"
        elif token == "]":
            out += ")?"
        elif token == "|":
            out += "|"
        elif token.startswith("{"):
            out += ".+"
        else:
            out += re.sub(r"(\\ | )+", " *", re.escape(token))
    return " *" + out + " *"


def says(lang, resource, sentence):
    return any(re.fullmatch(pattern(t), fold(sentence))
               for t in lines(ROOT / "locale" / lang / resource))


def handlers():
    """{intent file: needs context} from the @intent_handler decorators."""
    found = {}
    for node in ast.walk(TREE):
        for dec in getattr(node, "decorator_list", []):
            if isinstance(dec, ast.Call) and dec.func.id == "intent_handler":
                gates = [k.value for k in dec.keywords if k.arg == "requires_context"]
                found[dec.args[0].value] = ast.literal_eval(gates[0])[0] if gates else None
    return found


# intents
rows = table("docs/voice-commands.md", "intents")
documented = {r[0].strip("`"): None if r[2] == "no" else r[2].strip("`") for r in rows}
check(documented == handlers(), f"intents: page {documented} != code {handlers()}")
for r in rows:
    check(says("en-US", r[0].strip("`"), r[1].strip('"')),
          f"intents: {r[1]} does not match {r[0]}")
print(f"intents compared: {len(rows)}")

# README examples and their answers
intent_files = sorted(handlers())
dialogs = sorted(p.name for p in (ROOT / "locale" / "en-US").glob("*.dialog"))
rows = table("README.md", "examples")
for said, _, answer in rows:
    check(any(says("en-US", i, said.strip('"')) for i in intent_files),
          f"examples: {said} matches no en-US intent")
    for quote in re.findall(r'"([^"]+)"', answer):
        check(any(re.fullmatch(pattern(t).replace(".+", "(?:nature|dogs)"), fold(quote))
                  for d in dialogs for t in lines(ROOT / "locale" / "en-US" / d)),
              f"examples: answer {quote!r} is in no en-US dialog file")
print(f"README examples compared: {len(rows)}")

# blacklist
words = [r[0] for r in table("docs/voice-commands.md", "blacklist")]
actual = lines(ROOT / "locale" / "en-US" / "query.blacklist")
check(words == actual, f"blacklist: page {words} != file {actual}")
print(f"blacklist lines compared: {len(actual)}")

# dialog lines
rows = table("docs/voice-commands.md", "dialogs")
check(sorted(r[0].strip("`") for r in rows) == dialogs, "dialogs: file set differs")
for name, quoted, _ in rows:
    quotes = re.findall(r'"([^"]+)"', quoted)
    templates = lines(ROOT / "locale" / "en-US" / name.strip("`"))
    for q in quotes:
        check(any(re.fullmatch(pattern(t).replace(".+", r"\{query\}"), fold(q))
                  for t in templates), f"dialogs: {q!r} is not in {name}")
    for t in templates:
        check(any(re.fullmatch(pattern(t).replace(".+", r"\{query\}"), fold(q))
                  for q in quotes), f"dialogs: line {t!r} of {name} is not on the page")
print(f"dialog files compared: {len(rows)}")

# languages
rows = table("docs/voice-commands.md", "languages")
locales = {p.name for p in (ROOT / "locale").iterdir() if p.is_dir()}
order = LEADERS + sorted(locales - set(LEADERS))
check([r[0] for r in rows] == order, f"languages: row order differs from {order}")
for lang, wallpaper, picture in rows:
    if lang not in locales:
        check(wallpaper == picture == "not supported", f"languages: {lang} has no locale")
        continue
    check(says(lang, "wallpaper_random.intent", wallpaper), f"languages: {lang} {wallpaper!r}")
    check(says(lang, "picture_random.intent", picture), f"languages: {lang} {picture!r}")
print(f"language rows compared: {len(rows)}, locales: {len(locales)}")

# search parameters, limits and folder
rows = table("docs/pictures.md", "search")
params = next(ast.literal_eval(n.value) for n in ast.walk(TREE)
              if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "params")
shown = {r[0].strip("`"): r[1].strip("`") for r in rows if r[0] != "`q`"}
check(shown == params, f"search: page {shown} != code {params}")
page = (ROOT / "docs" / "pictures.md").read_text(encoding="utf-8")
limit = re.search(r"max_pics: int = (\d+)", SOURCE).group(1)
timeout = re.search(r"timeout=(\d+)", SOURCE).group(1)
url = re.search(r'url = "([^"]+)"', SOURCE).group(1)
for text in (f"first {limit} results", f"limit of {timeout} seconds", f"`{url}`",
             "~/.local/share/wallpapers"):
    check(text in page, f"pictures: {text!r} is not on the page")
print("search parameters and limits compared")

# bus topics
project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
skill_id, = project["entry-points"]["opm.skill"]
topics = {m.replace("{self.skill_id}", "<skill_id>") for m in
          re.findall(r'Message\(f?"([^"]+)"|reply\("([^"]+)"', SOURCE)
          for m in m if m}
received = {m.replace("{self.skill_id}", "<skill_id>") for m in
            re.findall(r'add_event\(f"([^"]+)"', SOURCE)}
for name, expected in (("sent", topics), ("received", received)):
    shown = {r[0].strip("`") for r in table("docs/bus-messages.md", name)}
    check(shown == expected, f"{name}: page {shown} != code {expected}")
    print(f"{name} topics compared: {len(expected)}")
for doc in ("README.md", "docs/bus-messages.md"):
    check(f"`{skill_id}`" in (ROOT / doc).read_text(encoding="utf-8"),
          f"{doc}: skill id {skill_id} is not on the page")

for error in errors:
    print("DIFF:", error)
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
