"""Help rendering for the fm-dlp CLI."""

from ._style import align_rows, build_usage, cyan, flag_row, section, usage


class Help:
    def __init__(self, cli):
        self.cli = cli

    def render(self) -> str:
        c = self.cli
        lines = [c.description, ""] if c.description else []
        lines += [usage(c.prog, build_usage(c)), ""]

        if c._subparsers:
            lines.append(section("Commands:"))
            lines.extend(self._commands())
            lines.append("")

        positionals = self._positionals()
        if positionals:
            lines.append(section("Arguments:"))
            lines.extend(align_rows(positionals))
            lines.append("")

        lines.append(section("Options:"))
        lines.extend(align_rows(self._options()))
        return "\n".join(lines)

    def _commands(self) -> list[str]:
        cmds = [
            (cyan(n), (s.description or "").strip())
            for n, s in self.cli._subparsers.items()
        ]
        return align_rows(cmds, indent="    ")

    def _positionals(self) -> list[tuple[str, str]]:
        return [
            flag_row(s) for s in self.cli._args if not s["flags"][0].startswith("-")
        ]

    def _options(self) -> list[tuple[str, str]]:
        help_ = [s for s in self.cli._args if s["dest"] in ("help", "version")]
        rest = [
            s
            for s in self.cli._args
            if s["flags"][0].startswith("-") and s["dest"] not in ("help", "version")
        ]
        return [flag_row(s) for s in help_ + rest]
