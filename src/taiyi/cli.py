"""Command-line interface for the Tai-Yi calculator. The only module that prints."""

import json
import re
import sys
from datetime import datetime

from .chart import cast
from .port import annual_request, hourly_request, named_sui_request

NAMED_YEAR = re.compile(r"-?\d{1,4}\Z")
PROFILES = ("jinjing_kaiyuan", "tongzong_dade")
ROLLOVERS = ("dong_zhi", "li_chun", "lunar_new_year")
BASES = ("ping_qi", "ding_qi")


def _parse(args: list[str]) -> tuple[str, str, str | None, str | None, bool, str]:
    if not args or args[0] not in ("annual", "hourly"):
        raise ValueError("usage: taiyi annual <year|instant> | taiyi hourly <instant> [options]")
    command = args[0]
    profile = "jinjing_kaiyuan"
    rollover = None
    basis = None
    trace = False
    positionals: list[str] = []
    i = 1
    while i < len(args):
        arg = args[i]
        if arg == "--trace":
            trace = True
            i += 1
        elif arg in ("--profile", "--rollover", "--basis"):
            if i + 1 >= len(args):
                raise ValueError(f"{arg}: missing value")
            value = args[i + 1]
            if arg == "--profile":
                if value not in PROFILES:
                    raise ValueError(f"--profile: expected one of {', '.join(PROFILES)}")
                profile = value
            elif arg == "--rollover":
                if command != "annual":
                    raise ValueError("--rollover: only valid for annual charts")
                if value not in ROLLOVERS:
                    raise ValueError(f"--rollover: expected one of {', '.join(ROLLOVERS)}")
                rollover = value
            else:
                if command != "hourly":
                    raise ValueError("--basis: only valid for hourly charts")
                if value not in BASES:
                    raise ValueError(f"--basis: expected one of {', '.join(BASES)}")
                basis = value
            i += 2
        elif NAMED_YEAR.fullmatch(arg) or not arg.startswith("-"):
            positionals.append(arg)
            i += 1
        else:
            raise ValueError(f"unknown option: {arg}")
    if len(positionals) != 1:
        raise ValueError("expected exactly one year or instant argument")
    return command, profile, rollover, basis, trace, positionals[0]


def main(argv: list[str] | None = None) -> int:
    try:
        args = list(sys.argv[1:] if argv is None else argv)
        command, profile, rollover, basis, trace, positional = _parse(args)
        if command == "annual":
            if NAMED_YEAR.fullmatch(positional):
                if rollover is not None:
                    raise ValueError("--rollover: not valid for a named year")
                request = named_sui_request(int(positional), profile)
            else:
                request = annual_request(
                    datetime.fromisoformat(positional), profile, rollover or "dong_zhi"
                )
        else:
            request = hourly_request(datetime.fromisoformat(positional), profile, basis or "ping_qi")
        chart = cast(request)
        payload = (
            {"chart_state": chart.state, "derivation_trace": chart.trace}
            if trace
            else chart.state
        )
    except ValueError as exc:
        print(f"taiyi: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(payload, indent=2))
    return 0
