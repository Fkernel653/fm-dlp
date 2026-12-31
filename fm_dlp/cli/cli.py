"""Minimalist sys.argv-based CLI parser."""

import sys
from typing import Any

from ..core.io import echo, set_colors


class CLI:
    def __init__(self, prog: str, description: str):
        self.prog = prog
        self.description = description
        self._args: list[dict] = []
        self._subparsers: dict[str, CLI] = {}
        self._dest_map: dict[str, str] = {}
        self._result: dict[str, Any] = {}
        self.add_arg("-h", "--help", action=True, dest="help", help="Print help")
        self.add_arg(
            "-V", "--version", action=True, dest="version", help="Print version"
        )
        self.add_arg("--no-color", action=True, help="Disable colors")

    def add_arg(
        self,
        *flags: str,
        action=False,
        type=None,
        choices=None,
        default=None,
        dest=None,
        metavar=None,
        help="",
    ):
        long = next((f for f in flags if f.startswith("--")), flags[0])
        name = dest or long.lstrip("-").replace("-", "_")
        spec = {
            "flags": flags,
            "action": action,
            "type": type,
            "choices": choices,
            "default": default,
            "dest": name,
            "metavar": metavar,
            "help": help,
            "takes_value": any(x is not None for x in (type, choices, metavar)),
        }
        self._args.append(spec)
        self._result.setdefault(name, default)
        self._dest_map.update({f: name for f in flags})
        return spec

    def add_subparser(self, name: str, description: str = "") -> "CLI":
        sub = CLI(f"{self.prog} {name}", description)
        self._subparsers[name] = sub
        return sub

    def _resolve_flag(self, flag: str) -> str | None:
        if flag in self._dest_map:
            return self._dest_map[flag]
        cands = [f for f in self._dest_map if flag.startswith(f)]
        return self._dest_map[max(cands, key=len)] if cands else None

    def parse(self, argv: list[str] | None = None) -> dict[str, Any]:
        argv = sys.argv[1:] if argv is None else argv
        if not argv and self._subparsers:
            self._print_help()

        pos = next(
            (s["dest"] for s in self._args if not s["flags"][0].startswith("-")), None
        )
        i, filled = 0, False

        while i < len(argv):
            tok = argv[i]

            if tok in ("-h", "--help"):
                sub = next(
                    (
                        t
                        for t in argv[i + 1 :]
                        if not t.startswith("-") and t in self._subparsers
                    ),
                    None,
                )
                if sub:
                    self._apply_color_from_argv()
                    self._subparsers[sub]._print_help()
                self._print_help()

            if tok in ("-V", "--version"):
                self._print_version()

            if tok in self._subparsers:
                sub = self._subparsers[tok]
                self._result["command"] = tok
                sr = sub.parse(argv[i + 1 :])
                root_nc, sub_nc = self._result["no_color"], sr["no_color"]
                self._result.update({k: v for k, v in sr.items() if k != "no_color"})
                self._result["no_color"] = bool(root_nc) or bool(sub_nc)
                return self._result

            if tok.startswith("-"):
                flag, inline = tok.partition("=")[::2] if "=" in tok else (tok, None)
                dest = self._resolve_flag(flag)
                if dest is None:
                    raise ValueError(f"Unknown argument: {tok}")
                if inline is None and flag not in self._dest_map:
                    cands = [f for f in self._dest_map if flag.startswith(f)]
                    matched = max(cands, key=len)
                    rem = flag[len(matched) :]
                    if rem:
                        inline, flag = rem, matched
                spec = next(s for s in self._args if s["dest"] == dest)
                if spec["takes_value"]:
                    if inline is not None:
                        self._result[dest] = self._coerce(inline, spec, flag)
                        i += 1
                    else:
                        if i + 1 >= len(argv):
                            raise ValueError(f"Argument {flag}: expected one argument")
                        self._result[dest] = self._coerce(argv[i + 1], spec, flag)
                        i += 2
                else:
                    self._result[dest] = spec["action"]
                    i += 1
                continue

            if pos is None:
                raise ValueError(f"Unrecognized arguments: {tok}")
            spec = next(s for s in self._args if s["dest"] == pos)
            self._result[pos] = self._coerce(tok, spec, pos)
            filled, i = True, i + 1

        if pos and not filled:
            raise ValueError(f"The following arguments are required: {pos}")
        if self._subparsers and "command" not in self._result:
            self._print_help()
        return self._result

    @staticmethod
    def _coerce(raw: str, spec: dict, name: str) -> Any:
        t, choices = spec["type"], spec["choices"]
        val = raw
        if t in (int, float):
            try:
                val = t(raw)
            except ValueError:
                raise ValueError(
                    f"Argument {name}: invalid {t.__name__} value: {raw!r}"
                )
        if choices is not None and val not in choices:
            raise ValueError(
                f"Argument {name}: invalid choice: {val!r} (choose from {', '.join(map(str, choices))})"
            )
        return val

    def _apply_color_from_argv(self):
        if "--no-color" in sys.argv[1:]:
            set_colors(False)

    def _print_help(self):
        from .help import Help

        self._apply_color_from_argv()
        echo(Help(self).render())
        sys.exit(0)

    def _print_version(self):
        from .. import __version__

        self._apply_color_from_argv()
        echo(__version__)
        sys.exit(0)
