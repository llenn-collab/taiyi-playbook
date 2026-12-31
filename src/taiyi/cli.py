"""Command-line interface for the Tai-Yi calculator. The only module that prints."""

import argparse
import json
import re
import sys
from datetime import datetime
from typing import NoReturn

from .chart import cast
from .port import annual_request, hourly_request, named_sui_request

NAMED_YEAR = re.compile(r"-?\d{1,4}\Z")


class _Parser(argparse.ArgumentParser):
    # Usage errors join every other error in main(); subparsers inherit this class.
    def error(self, message: str) -> NoReturn:
        raise ValueError(message)


def _parser() -> argparse.ArgumentParser:
    parser = _Parser(prog="taiyi", description="Tai-Yi chart calculator.", allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", metavar="{annual,hourly}", required=True)
    for name, help_, when in (
        ("annual", "cast an annual chart", "a named year or an ISO 8601 instant with UTC offset"),
        ("hourly", "cast an hourly chart", "an ISO 8601 instant with UTC offset"),
    ):
        sub = commands.add_parser(name, help=help_, description=help_, allow_abbrev=False)
        sub.add_argument("when", metavar="WHEN", help=when)
        sub.add_argument(
            "--profile", choices=("jinjing_kaiyuan", "tongzong_dade"), default="jinjing_kaiyuan"
        )
        if name == "annual":
            sub.add_argument("--rollover", choices=("dong_zhi", "li_chun", "lunar_new_year"))
        else:
            sub.add_argument("--basis", choices=("ping_qi", "ding_qi"), default="ping_qi")
        sub.add_argument("--trace", action="store_true", help="include the derivation trace")
    return parser


def main(argv: list[str] | None = None) -> int:
    try:
        args = _parser().parse_args(argv)
        if args.command == "annual":
            if NAMED_YEAR.fullmatch(args.when):
                if args.rollover is not None:
                    raise ValueError("--rollover: not valid for a named year")
                request = named_sui_request(int(args.when), args.profile)
            else:
                request = annual_request(
                    datetime.fromisoformat(args.when), args.profile, args.rollover or "dong_zhi"
                )
        else:
            request = hourly_request(datetime.fromisoformat(args.when), args.profile, args.basis)
        chart = cast(request)
        payload = (
            {"chart_state": chart.state, "derivation_trace": chart.trace}
            if args.trace
            else chart.state
        )
    except ValueError as exc:
        print("taiyi:", " ".join(str(exc).split()), file=sys.stderr)
        return 2
    print(json.dumps(payload, indent=2))
    return 0
