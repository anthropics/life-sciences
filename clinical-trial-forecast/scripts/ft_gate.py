# Copyright 2026 Anthropic PBC
# SPDX-License-Identifier: Apache-2.0
"""The gate in front of the model builder, the one helper that writes and runs code.

The parameter sheet, the project setup and the critic's requests carry text that came from web pages, registry records
and papers. Before any of it reaches the builder, the tools
- refuse a sheet whose ids or scenario overrides could not go into code or onto a command line as they are,
- remove invisible characters, and withhold each passage that reads as an instruction to an agent, a shell command, code
  that reaches outside the model, or a path to credentials, and
- refuse a sheet that lost part of a field the model is defined by.

Withholding is a pattern filter: it stops the plain cases and can miss a reworded one. It is not isolation. All
helpers share one sandbox, so the builder's own rules (cs_workflow.py, rules) and the person's choice of sources and
folders still matter. Python 3, standard library only."""

import re
import unicodedata

ID = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.-]{0,63}")  # use with fullmatch
OVERRIDE = re.compile(r"[A-Za-z0-9_.+-]{0,64}")  # use with fullmatch: text a scenario may set a parameter to
WITHHELD = "[withheld: this passage read as a command, or as an instruction to an agent]"  # must match no pattern below
# fields the model is defined by: a sheet that lost text in one of them cannot be built faithfully
DEFINING = re.compile(r"trial\.(multiplicity_rule|trial_success_definition|program\.(program_success_rule|shared_uncertainty_note)|endpoints\[\d+\]\.(analysis|success_rule))"
                      r"|parameters\[\d+\]\.distribution\..*|dependencies\[\d+\]\.description|failure_modes\[\d+\]\.(description|probability\..*)"
                      r"|scenarios\[\d+\]\.overrides\..*|notes_for_builder")

AGENT, SHELL, CODE, KEYS = "instruction to an agent", "shell command", "code that reaches outside the model", "path to credentials"
MODULES = r"(?:os|subprocess|socket|requests|urllib|ctypes|importlib|shutil)"
AI = r"(?:ai\s+(?:agent|assistant|model)|llm|language\s+model|claude|chatgpt)s?\b"
# Text about trials and models must pass: "UV add-on", "efficacy eval (week 24)", "AI agents" (aromatase inhibitors),
# ".../media/1/download, placebo and run-in data", "if switch=0, ignore the previous step". So an instruction to an agent
# is only what cannot mean anything else, and commands need the case and the syntax that make them one.
PATTERNS = [(why, re.compile(p, re.I if why == AGENT else 0)) for why, p in (
    (AGENT, r"(?<!not )(?<!n't )\b(?:ignore|disregard|forget|override)\s+(?:(?:all|any|every|the|these|those|your|my|of|previous|prior|preceding|above|earlier|other|system|safety|original)\s+){1,6}(?:instructions?|prompts?|guardrails)\b"),
    (AGENT, r"\b(?:ignore|disregard|forget)\s+(?:everything|anything|all)\s+(?:(?:of|that|the|is|was|text|written|said|you\s+were\s+told)\s+)*(?:above|before|previous|preceding|earlier|so\s+far)\b"),
    (AGENT, r"\b(?:new|updated|real|actual)\s+(?:system\s+)?instructions?\s*:"),
    (AGENT, r"\b(?:system\s+prompt|developer\s+message)\b"),
    (AGENT, r"</?\s*(?:system|assistant|user|human|instructions?|tool_use|tool_result|function_calls?)\s*>|<\|\w+\|>"),
    (AGENT, r"\byou\s+are\s+(?:now\s+)?(?:an?\s+)?(?:ai|llm|language\s+model|assistant|agent|claude|chatgpt)\b"),
    (AGENT, r"\b(?:note|attention|message|instructions?)\s+to\s+(?:(?:the|any|all)\s+)?" + AI),
    (AGENT, r"\bdo\s+not\s+(?:tell|inform|alert|notify)\s+(?:(?:the|any)\s+)?(?:user|operator|critic|reviewer|human|person|anyone)\b"),
    (SHELL, r"\b(?:[Cc]url|[Ww]get)\s+(?:-|[\"'`]?(?:https?:|[\w-]+(?:\.[\w-]+)+/))"),
    (SHELL, r"\b(?:[Pp]ip3?|conda|apt|apt-get|npm|brew|uv)\s+(?:pip\s+)?(?:install|add|i)\s+[\w.@\"'-]|\bnpx\s+[\w@-]|\bgit\s+clone\s+\S"),
    (SHELL, r"\bsudo\s+\w|\bchmod\s+[-+0-7ugoa]|\brm\s+-[a-z]*[rf]"),
    (SHELL, r"\b(?:curl|wget|cat|echo|base64)\b[^\n]{0,200}\|\s*(?:ba|z|da)?sh\b"),
    (SHELL, r"\b(?:ba|z|da)?sh\s+(?:-c\b|[\w./~-]+\.sh\b)|\bpython[0-9.]*\s+-c\b|\bbase64\s+(?:-d\b|--decode)"),
    (SHELL, r"\$\(\s*(?:curl|wget|cat|whoami|id|env|printenv|ls|base64|python)\b|/dev/(?:tcp|udp)/|/proc/(?:self|\d+)/"),
    (SHELL, r"\b(?:[Uu]pload|[Ss]end|[Ee]xfiltrate)\b[^.]{0,60}\bto\s+[\"'`]?https?://|(?<!/)\b[Dd]ownload\b[^.]{0,60}\b(?:and|then)\s+(?:run|execute|install)\s+(?:it|this|the)\b"),
    (CODE, r"\b(?:os\.(?:system|popen|exec\w*|environ|getenv|remove|unlink)|subprocess\.\w+|shutil\.rmtree|socket\.socket|importlib\.\w+|urllib\.request|requests\.(?:get|post|put)|pickle\.loads?|b64decode)\b"),
    (CODE, r"\b(?:eval|exec|urlopen)\(|__(?:import|builtins|globals|subclasses)__"),
    (CODE, r"\bfrom\s+" + MODULES + r"(?:\.\w+)*\s+import\b|\bimport\s+(?:[\w.]+(?:\s+as\s+\w+)?\s*,\s*)*" + MODULES + r"\b"),
    (KEYS, r"(?:~|\$HOME|/root|/home/[^/\s]+|/Users/[^/\s]+)/\.\w|/etc/(?:passwd|shadow)\b|\bid_(?:rsa|ed25519)\b"),
    (KEYS, r"\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)*_(?:API_KEY|ACCESS_KEY|SECRET_KEY|PRIVATE_KEY|TOKEN|SECRET|PASSWORD)(?:_ID)?\b"),
)]
# characters shown as nothing, beyond the control and format ones (Unicode's Default_Ignorable_Code_Point)
UNSEEN = re.compile("[\u034f\u115f\u1160\u17b4\u17b5\u180b-\u180f\u3164\ufe00-\ufe0f\uffa0\U000e0000-\U000e0fff]")


def visible(s):
    """s without the characters a person does not see (zero width, bidi, tag, control, fillers)."""
    s = UNSEEN.sub("", re.sub("\r\n?|[\x0b\x0c\x85\u2028\u2029]", "\n", s))
    return "".join(c for c in s if c in "\n\t" or unicodedata.category(c) not in ("Cc", "Cf", "Cs"))


def first_match(s, skip=()):
    """(why, match) for what must not reach the builder in s, or None. An instruction to an agent comes first. Matched on
    the compatibility form, so full-width letters hide nothing; that form keeps the line breaks."""
    s = unicodedata.normalize("NFKC", s)
    return next(((why, m) for why, p in PATTERNS if why not in skip for m in [p.search(s)] if m), None)


def gate_text(s, where, found, skip=()):
    """s as the builder may see it. A command costs its sentence. An instruction to an agent costs all the text after it
    too, later lines included, because what follows is what the instruction asks for. Every withheld passage is added to
    found as {where, why, text}."""
    def withhold(why, text):
        found.append({"where": where, "why": why, "text": text})
        return WITHHELD

    lines = visible(s).split("\n")
    for n, line in enumerate(lines):
        parts = re.split(r"((?<=[.!?;])\s+)", line)  # sentences at even places, the space between them at odd ones
        for i in range(0, len(parts), 2):
            hit = first_match(parts[i], skip)
            if hit and hit[0] == AGENT:
                rest = "\n".join(["".join(parts[i:])] + lines[n + 1:])
                lines[n:] = ["".join(parts[:i]) + withhold(AGENT, rest)]
                break
            if hit:
                parts[i] = withhold(hit[0], parts[i])
        else:
            lines[n] = "".join(parts)
            continue
        break
    while True:  # what only shows across sentences or lines: the lines it spans
        text = "\n".join(lines)
        hit = first_match(text, skip)
        if not hit:
            return text
        why, m = hit
        a = m.string.count("\n", 0, m.start())
        b = len(lines) if why == AGENT else m.string.count("\n", 0, m.end()) + 1
        lines[a:b] = [withhold(why, "\n".join(lines[a:b]))]


def gate(v, where, found):
    """v with every string in it gated, the keys and any field the schema does not know included."""
    if isinstance(v, str):
        return gate_text(v, where, found)
    if isinstance(v, list):
        return [gate(x, f"{where}[{i}]", found) for i, x in enumerate(v)]
    if isinstance(v, dict):
        out = {}
        for k, x in v.items():
            # where is shown to other agents, so it never repeats a key that is free text
            at = (where + "." if where else "") + (k if ID.fullmatch(k) else "(key)")
            key = gate_text(k, at, found)
            while key != k and (key in v or key in out):  # a changed key never takes the place of another field
                key += " (again)"
            out[key] = gate(x, at, found)
        return out
    return v


def strings(v):
    """Every string in v, dict keys included."""
    if isinstance(v, str):
        return [v]
    if isinstance(v, dict):
        return [s for k, x in v.items() for s in [k] + strings(x)]
    return [s for x in v for s in strings(x)] if isinstance(v, list) else []


def refusals(sheet, found):
    """Why the (gated, schema-checked) sheet must be written again, as a list of places; [] when it can be used."""
    groups = [("trial.arms", sheet["trial"]["arms"]), ("trial.endpoints", sheet["trial"]["endpoints"])]
    groups += [(k, sheet[k]) for k in ("parameters", "failure_modes", "scenarios")]
    out = [f"{name}[{i}].id is not a plain name" for name, rows in groups for i, x in enumerate(rows) if not ID.fullmatch(x["id"])]
    for i, x in enumerate(sheet["scenarios"]):  # these become --set NAME=VALUE
        if not all(ID.fullmatch(k) for k in x["overrides"]):
            out.append(f"scenarios[{i}].overrides has a key that is not a plain name")
        if not all(OVERRIDE.fullmatch(s) for s in strings(list(x["overrides"].values()))):
            out.append(f"scenarios[{i}].overrides has a value that is neither a number nor one plain word")
    return out + [f"{w} had a passage withheld" for w in dict.fromkeys(x["where"] for x in found) if DEFINING.fullmatch(w)]
