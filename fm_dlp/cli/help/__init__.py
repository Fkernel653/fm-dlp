"""Help rendering for the fm-dlp CLI."""

from ._style import align_rows, build_usage, cyan, flag_row, green, usage

GLOBAL_DESTS = ("help", "version", "no_color")


class Help:
    def __init__(self, cli):
        self.cli = cli

    def render(self) -> str:
        c = self.cli
        lines = [c.description, ""] if c.description else []
        lines += [usage(c.prog, build_usage(c)), ""]

        if c._subparsers:
            self._section(lines, "Commands:", self._commands(), indent="    ")

        positionals = [
            flag_row(s) for s in c._args if not s["flags"][0].startswith("-")
        ]
        if positionals:
            self._section(lines, "Arguments:", positionals)

        local, global_ = self._options()
        if local:
            self._section(lines, "Options:", local)
        if global_:
            self._section(lines, "Global Options:", global_)

        return "\n".join(lines)

    @staticmethod
    def _section(
        lines: list[str],
        title: str,
        rows: list[tuple[str, str]],
        indent: str = "  ",
    ) -> None:
        lines.append(green(title))
        lines.extend(align_rows(rows, indent=indent))
        lines.append("")

    def _commands(self) -> list[tuple[str, str]]:
        return [
            (cyan(name), (sub.description or "").strip())
            for name, sub in self.cli._subparsers.items()
        ]

    def _options(self) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
        flags = [s for s in self.cli._args if s["flags"][0].startswith("-")]
        local = [flag_row(s) for s in flags if s["dest"] not in GLOBAL_DESTS]
        global_ = [flag_row(s) for s in flags if s["dest"] in GLOBAL_DESTS]
        return local, global_
