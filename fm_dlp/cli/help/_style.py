"""Cargo-style help rendering helpers."""

import re

from ...core.io import BOLD_CYAN, BOLD_GREEN, styled

CYAN = "\033[36m"
_ANSI = re.compile(r"\x1b\[[0-9;]*m")

cyan = lambda t: styled(t, BOLD_CYAN)
cyan_plain = lambda t: styled(t, CYAN)
green = lambda t: styled(t, BOLD_GREEN)


def usage(prog: str, body: str) -> str:
    return f"{green('Usage:')} {cyan(prog)} {cyan_plain(body)}"


def section(title: str) -> str:
    return green(title)


def flag(short: str, long: str, metavar: str | None = None) -> str:
    text = ", ".join(cyan(x) for x in (short, long) if x)
    return f"{text} {cyan_plain(f'<{metavar}>')}" if metavar else text


def _meta(spec: dict) -> str:
    if spec["metavar"]:
        return spec["metavar"]
    if spec["choices"] is not None:
        return "|".join(map(str, spec["choices"]))
    return "VALUE"


def flag_usage(spec: dict) -> str:
    if not spec["flags"][0].startswith("-"):
        if spec["metavar"]:
            return f"<{spec['metavar']}>"
        if spec["choices"] is not None:
            return "|".join(map(str, spec["choices"]))
        return spec["dest"]

    head = next((f for f in spec["flags"] if not f.startswith("--")), spec["flags"][0])
    return f"[{head} <{_meta(spec)}>]" if spec["takes_value"] else f"[{head}]"


def build_usage(cli) -> str:
    positionals, has_options = [], False
    for s in cli._args:
        if s["dest"] in ("help", "version"):
            continue
        if s["flags"][0].startswith("-"):
            has_options = True
        else:
            positionals.append(f"[{flag_usage(s).upper()}]")

    parts = positionals + (["[OPTIONS]"] if has_options else [])
    if cli._subparsers:
        parts.append("{" + ",".join(cli._subparsers) + "} ...")
    return " ".join(parts)


def flag_row(spec: dict) -> tuple[str, str]:
    if not spec["flags"][0].startswith("-"):
        return flag("", spec["dest"]), spec["help"]
    short = next((f for f in spec["flags"] if not f.startswith("--")), "")
    long = next((f for f in spec["flags"] if f.startswith("--")), "")
    meta = _meta(spec) if spec["takes_value"] else None
    return flag(short, long, meta), spec["help"]


def align_rows(rows: list[tuple[str, str]], indent: str = "  ") -> list[str]:
    pad = max((len(_ANSI.sub("", f)) for f, _ in rows), default=0)
    return [f"{indent}{f}{' ' * (pad - len(_ANSI.sub('', f)) + 4)}{d}" for f, d in rows]
