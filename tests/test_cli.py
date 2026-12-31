import json

from taiyi.cli import main


def parse(stdout):
    return json.loads(stdout)


def test_named_year(capsys):
    assert main(["annual", "724"]) == 0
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
