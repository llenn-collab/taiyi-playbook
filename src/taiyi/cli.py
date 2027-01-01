"""Command-line interface for the Tai-Yi calculator. The only module that prints."""

import argparse
import json
import re
import sys
from datetime import datetime
from typing import NoReturn

from .chart import cast
from .meanings import meanings
from .port import (
    DEFAULT_PROFILE,
    annual_request,
    birth_request,
    daily_request,
    hourly_request,
    monthly_request,
    named_sui_request,
)

NAMED_YEAR = re.compile(r"-?\d{1,4}\Z")


class _Parser(argparse.ArgumentParser):
    # Usage errors join every other error in main(); subparsers inherit this class.
    def error(self, message: str) -> NoReturn:
        raise ValueError(message)


def _parser() -> argparse.ArgumentParser:
    parser = _Parser(prog="taiyi", description="Tai-Yi chart calculator.", allow_abbrev=False)
    commands = parser.add_subparsers(
        dest="command", metavar="{annual,monthly,daily,hourly,birth}", required=True
    )
    instant = "an ISO 8601 instant with UTC offset"
    for name, help_, when in (
        ("annual", "cast an annual chart", "a named year or " + instant),
        ("monthly", "cast a month chart (tongzong_dade)", instant),
        ("daily", "cast a day chart", instant),
        ("hourly", "cast an hourly chart", instant),
        ("birth", "cast a birth chart, 命法 (tongzong_dade)", "the moment of birth, " + instant),
    ):
        sub = commands.add_parser(name, help=help_, description=help_, allow_abbrev=False)
        sub.add_argument("when", metavar="WHEN", help=when)
        if name not in ("monthly", "birth"):
            sub.add_argument(
                "--profile", choices=("tongzong_dade", "jinjing_kaiyuan"), default=DEFAULT_PROFILE
            )
        if name == "annual":
            sub.add_argument("--rollover", choices=("dong_zhi", "li_chun", "lunar_new_year"))
        elif name == "monthly":
            sub.add_argument("--rollover", choices=("shuo", "jie_qi"), default="shuo")
        elif name == "daily":
            sub.add_argument("--rollover", choices=("zi_zheng", "zi_chu"), default="zi_zheng")
            sub.add_argument(
                "--dun", choices=("yang_only", "ping_qi", "ding_qi"), default="yang_only"
            )
            sub.add_argument(
                "--count",
                choices=("modern_29277",),
                help="count days as present-day tutorials do, from 29277 + year; no book gives this count",
            )
        elif name == "birth":
            sub.add_argument("--sex", choices=("nan", "nv"), required=True, help="nan 男, nv 女")
            sub.add_argument("--sui", type=int, help="also place the limits and 卦 in this year of life, 1 at birth")
            sub.add_argument("--method", choices=("xing_pan", "ming_shu"), default="xing_pan")
            sub.add_argument("--pillars", choices=("jie_qi", "shuo"), default="jie_qi")
        else:
            sub.add_argument("--basis", choices=("ping_qi", "ding_qi"), default="ping_qi")
        if name in ("hourly", "birth"):
            sub.add_argument(
                "--longitude",
                type=float,
                help="degrees east; read the double-hour on local apparent solar time",
            )
        sub.add_argument("--trace", action="store_true", help="include the derivation trace")
        sub.add_argument("--meanings", action="store_true", help="include what the books say the results mean, quoted")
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
        elif args.command == "monthly":
            request = monthly_request(datetime.fromisoformat(args.when), args.rollover)
        elif args.command == "daily":
            request = daily_request(
                datetime.fromisoformat(args.when), args.profile, args.rollover, args.dun, args.count
            )
        elif args.command == "birth":
            request = birth_request(
                datetime.fromisoformat(args.when), args.sex, args.sui, args.method, args.pillars, args.longitude
            )
        else:
            request = hourly_request(
                datetime.fromisoformat(args.when), args.profile, args.basis, args.longitude
            )
        chart = cast(request)
        payload = chart.state
        if args.trace or args.meanings:
            payload = {"chart_state": chart.state}
            if args.trace:
                payload["derivation_trace"] = chart.trace
            if args.meanings:
                payload["meanings"] = meanings(chart.state)
    except ValueError as exc:
        print("taiyi:", " ".join(str(exc).split()), file=sys.stderr)
        return 2
    print(json.dumps(payload, indent=2))
    return 0
