import json
from datetime import datetime

import pytest

from taiyi import annual_request, cast, daily_request, hourly_request, monthly_request, named_sui_request
from taiyi.cli import main


def parse(stdout):
    return json.loads(stdout)


def test_named_year(capsys):
    assert main(["annual", "724", "--profile", "jinjing_kaiyuan"]) == 0
    out = parse(capsys.readouterr().out)
    assert out["ju"] == 49
    assert out["chart_id"] == "sha256:7ac8011125cda850999e3070308222e3ff632f3ebe75bfc52be6ecc27e764200"


def test_bce_year(capsys):
    assert main(["annual", "-208"]) == 0
    assert parse(capsys.readouterr().out)["taisui"] == 28


def test_dated_annual(capsys):
    assert main(["annual", "2027-01-15T12:00+08:00"]) == 0
    assert parse(capsys.readouterr().out)["taisui"] == 43
    assert main(["annual", "2027-01-15T12:00+08:00", "--rollover", "li_chun"]) == 0
    assert parse(capsys.readouterr().out)["taisui"] == 42


def test_hourly(capsys):
    assert main(["hourly", "2026-08-14T04:00+08:00"]) == 0
    out = parse(capsys.readouterr().out)
    assert out["ju"] == 27
    assert out["dun"] == "yin_dun"


def test_month_and_day(capsys):
    assert main(["monthly", "2026-02-17T12:00+08:00"]) == 0
    out = parse(capsys.readouterr().out)
    assert (out["scale"], out["yue_gan_zhi"], out["lineage_profile"]) == ("yue_jia", 26, "tongzong_dade")
    assert main(["daily", "2000-01-01T12:00+08:00", "--profile", "tongzong_dade", "--dun", "ping_qi"]) == 0
    out = parse(capsys.readouterr().out)
    assert (out["scale"], out["ri_gan_zhi"], out["dun"]) == ("ri_jia", 54, "yang_dun")
    day = ["daily", "2027-01-01T12:00+05:30"]
    assert main(day) == 0
    out = parse(capsys.readouterr().out)
    assert (out["lineage_profile"], out["ju"]) == ("tongzong_dade", 17)
    assert main(day + ["--profile", "jinjing_kaiyuan"]) == 0
    assert parse(capsys.readouterr().out)["ju"] == 65
    assert main(day + ["--profile", "jinjing_kaiyuan", "--dun", "ping_qi"]) == 2
    assert "yang_only" in capsys.readouterr().err


def test_tongzong_is_the_default_everywhere(capsys):
    """ADR-0015: the command line and the library agree, and a named profile still wins."""
    noon = "2027-01-15T12:00+08:00"
    when = datetime.fromisoformat(noon)
    library = {"annual": annual_request, "monthly": monthly_request, "daily": daily_request, "hourly": hourly_request}
    for command, request in library.items():
        assert main([command, noon]) == 0
        out = parse(capsys.readouterr().out)
        assert out["lineage_profile"] == "tongzong_dade", command
        assert out == cast(request(when)).state, command
    assert named_sui_request(2027)["lineage_profile"] == "tongzong_dade"
    for command in ("annual", "daily", "hourly"):
        assert main([command, noon, "--profile", "jinjing_kaiyuan"]) == 0
        assert parse(capsys.readouterr().out)["lineage_profile"] == "jinjing_kaiyuan"


def test_birth(capsys):
    """An invented birth."""
    argv = ["birth", "2031-03-03T03:03+08:00", "--sex", "nv"]
    assert main(argv) == 0
    out = parse(capsys.readouterr().out)
    assert (out["scale"], out["boundary_params"]["ming_method"], "liu_nian" in out["ming"]) == ("ming_fa", "xing_pan", False)
    assert main(argv + ["--sui", "7", "--method", "ming_shu", "--pillars", "shuo"]) == 0
    out = parse(capsys.readouterr().out)
    assert (out["ming"]["liu_nian"]["sui"], "tian_pan" in out["ming"]) == (7, False)
    assert main(argv[:2]) == 2
    assert "--sex" in capsys.readouterr().err


def test_modern_count(capsys):
    assert main(["daily", "2004-06-01T12:00+08:00", "--count", "modern_29277"]) == 0
    assert parse(capsys.readouterr().out)["ju"] == 60


def test_longitude(capsys):
    argv = ["hourly", "2026-02-11T13:10+08:00", "--longitude", "116.4"]
    assert main(argv) == 0
    assert parse(capsys.readouterr().out)["boundary_params"]["time_basis"] == "local_apparent"


def test_basis(capsys):
    assert main(["hourly", "2026-06-21T20:00+08:00"]) == 0
    assert parse(capsys.readouterr().out)["dun"] == "yang_dun"
    assert main(["hourly", "2026-06-21T20:00+08:00", "--basis", "ding_qi"]) == 0
    assert parse(capsys.readouterr().out)["dun"] == "yin_dun"


def test_trace(capsys):
    assert main(["annual", "724", "--trace"]) == 0
    out = parse(capsys.readouterr().out)
    assert set(out) == {"chart_state", "derivation_trace"}
    assert out["derivation_trace"]["chart_id"] == out["chart_state"]["chart_id"]


def test_errors(capsys):
    for argv in (
        ["annual", "20270115"],
        ["annual", "2027-01-15"],
        ["annual", "724", "--rollover", "li_chun"],
        ["annual", "soon"],
        ["hourly", "2026-08-14T04:00"],
    ):
        capsys.readouterr()
        assert main(argv) == 2, argv
        captured = capsys.readouterr()
        assert captured.out == "", argv
        lines = captured.err.splitlines()
        assert len(lines) == 1 and lines[0].startswith("taiyi: "), (argv, captured.err)


@pytest.mark.parametrize("argv", [["--help"], ["annual", "--help"], ["hourly", "--help"], ["monthly", "--help"], ["daily", "--help"]])
def test_help(argv, capsys):
    with pytest.raises(SystemExit) as exit_info:
        main(argv)
    assert exit_info.value.code == 0
    captured = capsys.readouterr()
    assert captured.out.startswith("usage: taiyi")
    assert captured.err == ""


def test_equals_option(capsys):
    assert main(["annual", "724", "--profile=tongzong_dade"]) == 0
    assert parse(capsys.readouterr().out)["lineage_profile"] == "tongzong_dade"


@pytest.mark.parametrize(
    "argv",
    [
        ["annual", "--trace", "-208"],
        ["annual", "-208", "--trace"],
        ["annual", "--profile", "jinjing_kaiyuan", "-208"],
        ["annual", "-208", "--profile", "jinjing_kaiyuan"],
    ],
)
def test_bce_year_with_options(argv, capsys):
    assert main(argv) == 0
    out = parse(capsys.readouterr().out)
    assert out.get("chart_state", out)["taisui"] == 28


@pytest.mark.parametrize(
    "argv",
    [
        [],
        ["monthly", "724"],
        ["daily", "724"],
        ["monthly", "2026-02-17T12:00+08:00", "--profile", "jinjing_kaiyuan"],
        ["hourly", "2026-08-14T04:00+08:00", "--longitude", "200"],
        ["hourly", "2026-08-14T04:00+08:00", "--longitude", "east"],
        ["yearly", "724"],
        ["annual"],
        ["hourly"],
        ["annual", "724", "725"],
        ["annual", "724", "--bogus"],
        ["annual", "724", "--bo\ngus"],
        ["annual", "724", "--prof", "tongzong_dade"],
        ["annual", "724", "--profile"],
        ["annual", "724", "--profile", "nope"],
        ["annual", "724", "--basis", "ding_qi"],
        ["hourly", "2026-08-14T04:00+08:00", "--rollover", "li_chun"],
        ["hourly", "2026-08-14T04:00+08:00", "--basis=nope"],
    ],
)
def test_usage_errors(argv, capsys):
    assert main(argv) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    lines = captured.err.splitlines()
    assert len(lines) == 1 and lines[0].startswith("taiyi: "), captured.err
