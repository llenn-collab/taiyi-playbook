import json

import yaml

from conftest import assert_trace_accounts_for_state, hourly, hourly_request
from taiyi.chart import cast
from taiyi.kernel import _da_jiang
from taiyi.tables import CYCLES, SPIRITS

ROOT = __import__("pathlib").Path(__file__).parents[1]

BOARDS = [(ju, half, cast(hourly(ju - 1, half)).state["board"]) for ju in range(1, 73) for half in ("yang", "yin")]

RING = {row["spirit"]: row["ring_index"] for row in SPIRITS}
PALACE_AT = {row["spirit"]: row["palace"] for row in SPIRITS}
RING_OF_PALACE = {row["palace"]: row["ring_index"] for row in SPIRITS if row["palace"] is not None}
BRANCH_RING_INDEX = CYCLES["branch_ring_index"]
FLAG_RULES = {"K8.2", "K8.3", "K8.4", "K8.6"}
ACTORS = ("tianmu", "shiji", "zhu_da_jiang", "zhu_can_jiang", "ke_da_jiang", "ke_can_jiang")


def test_matches_printed_table():
    """INV-23: the kernel reproduces every row of the printed 局 tables (selected_* readings)."""
    data = yaml.safe_load((ROOT / "tables/ju_lookup_jinjing.yaml").read_text())
    for key, half in (("yang_ju", "yang"), ("yin_ju", "yin")):
        for row in data[key]:
            board = cast(hourly(row["ju"] - 1, half)).state["board"]
            assert board["taiyi_palace"] == row["taiyi_palace"], (half, row["ju"])
            assert board["tianmu"] == row["tianmu"], (half, row["ju"])
            assert board["zhu_suan"] == row.get("selected_zhu_suan", row["zhu_suan"]), (half, row["ju"])
            assert board["shiji"] == row.get("selected_ke_mu", row["ke_mu"]), (half, row["ju"])
            assert board["ke_suan"] == row.get("selected_ke_suan", row["ke_suan"]), (half, row["ju"])
            assert board["jishen"] == row["jishen"], (half, row["ju"])


def test_cycles():
    """INV-01: K2.1/K3.1/K4.1 periodicities."""
    for half in ("yang", "yin"):
        seen = {}
        for ju in range(1, 73):
            board = cast(hourly(ju - 1, half)).state["board"]
            for period, field in ((24, "taiyi_palace"), (18, "tianmu"), (12, "jishen")):
                key = (field, (ju - 1) % period)
                if key in seen:
                    assert board[field] == seen[key], (half, ju, field)
                else:
                    seen[key] = board[field]


def test_shiji_shift():
    """INV-03: shiji is tianmu shifted by ring_index(he_de) - branch_ring_index[jishen]."""
    he_de = RING["he_de"]
    for ju, half, board in BOARDS:
        shift = he_de - BRANCH_RING_INDEX[board["jishen"]]
        want = SPIRITS[(RING[board["tianmu"]] + shift) % 16]["spirit"]
        assert board["shiji"] == want, (half, ju)


def test_counts_and_generals():
    """INV-02, INV-08, INV-09: count ranges and general placement."""
    for c in range(1, 41):
        da = _da_jiang(c)
        u = c % 10
        assert da == (u if u != 0 else c // 10)
        assert 1 <= da <= 9
        assert 1 <= (3 * da) % 10 <= 9
        if c % 10 != 0 and c <= 30:
            assert _da_jiang(c + 10) == da
    for k in range(1, 5):
        assert _da_jiang(10 * k) == k
    for ju, half, board in BOARDS:
        for eye, count in (("tianmu", "zhu_suan"), ("shiji", "ke_suan")):
            c = board[count]
            assert 1 <= c <= 40, (half, ju, count)
            da = _da_jiang(c)
            can = (3 * da) % 10
            assert board["zhu_da_jiang" if eye == "tianmu" else "ke_da_jiang"] == da
            assert board["zhu_can_jiang" if eye == "tianmu" else "ke_can_jiang"] == can


def test_flag_lists():
    """INV-10, INV-11, INV-13: flag invariants."""
    for ju, half, board in BOARDS:
        flags = board["flags"]
        assert set(flags) == set(ACTORS)
        for actor, tokens in flags.items():
            assert tokens == sorted(set(tokens)), (half, ju, actor)
            if actor.endswith("_jiang") and board[actor] == 5:
                assert tokens == [], (half, ju, actor)
        for host in ("zhu_da_jiang", "zhu_can_jiang"):
            for guest in ("ke_da_jiang", "ke_can_jiang"):
                assert ("guan_" + host in flags[guest]) == ("guan_" + guest in flags[host]), (half, ju, host, guest)
        R = RING_OF_PALACE[board["taiyi_palace"]]
        d_tianmu = (RING[board["tianmu"]] - R) % 16
        d_shiji = (RING[board["shiji"]] - R) % 16
        assert ("qiu" in flags["tianmu"]) == (d_tianmu == 0)
        assert ("dui" in flags["tianmu"]) == (d_tianmu == 8)
        assert ("yan" in flags["shiji"]) == (d_shiji == 0)
        for actor, tokens in flags.items():
            for token in tokens:
                if token.startswith("xie_"):
                    side = "zhu" if token.endswith("_zhu") else "ke"
                    is_bi = token.startswith("xie_bi_")
                    if side == "zhu":
                        allowed = {"shiji", "ke_da_jiang", "ke_can_jiang"}
                    else:
                        allowed = {"tianmu", "zhu_da_jiang", "zhu_can_jiang"}
                    assert actor in allowed, (half, ju, actor, token)
                    if actor in ("tianmu", "shiji"):
                        assert is_bi == (RING[board[actor]] % 2 == 1)
                    else:
                        assert not is_bi


def test_si_guo_du_count():
    """INV-18: si_guo_du fires on exactly 36 of the 144 boards."""
    assert sum(board["si_guo_du"] for _, _, board in BOARDS) == 36


def test_hour_steps():
    """INV-19: one double-hour advances ju and ji_shi_360 by 1, repeating every 30 days."""
    pairs = [(d, b) for d in range(60) for b in range(12)]
    for i, (d, b) in enumerate(pairs):
        state = cast(hourly_request(d, b)).state
        d2, b2 = pairs[(i + 1) % len(pairs)]
        nxt = cast(hourly_request(d2, b2)).state
        assert nxt["ju"] == state["ju"] % 72 + 1, (d, b)
        assert nxt["ji_shi_360"] == (state["ji_shi_360"] + 1) % 360, (d, b)
        if d < 30:
            assert cast(hourly_request(d + 30, b)).state["ji_shi_360"] == state["ji_shi_360"]
            assert cast(hourly_request(d + 30, b)).state["ju"] == state["ju"]
            assert cast(hourly_request(d + 30, b)).state["board"] == state["board"]


def test_hour_gates():
    """INV-22: S5.1 gate order, 30 double-hours per gate, 120-hour period."""
    orders = {
        "after_dong_zhi": ["kai_men", "sheng_men", "jing1_men", "xiu_men"],
        "after_xia_zhi": ["du_men", "si_men", "shang_men", "jing3_men"],
    }
    for half, order in orders.items():
        for t in range(360):
            gate = cast(hourly_request(t // 12, t % 12, half)).state["ba_men_shi"]
            assert gate == order[(t % 120) // 30], (half, t)


def test_trace_accounts_for_state():
    for ju in range(1, 73):
        for half in ("yang", "yin"):
            assert_trace_accounts_for_state(cast(hourly(ju - 1, half)))


GENERAL_KEYS = set(ACTORS[2:])
K8_INPUTS = {
    "K8.2": {"taiyi_palace", "shiji", "zhu_da_jiang", "zhu_can_jiang"},
    "K8.3": {"taiyi_palace", "tianmu"},
    "K8.4": {"taiyi_palace"} | GENERAL_KEYS,
    "K8.6": {"taiyi_palace", "tianmu", "shiji"} | GENERAL_KEYS,
    "K8.7": {"taiyi_palace", "tianmu", "shiji"} | GENERAL_KEYS,
    "K8.8": {"taiyi_palace", "tianmu"} | GENERAL_KEYS,
}


def test_k8_inputs_determine_output():
    """Each K8 step records everything its result depends on: equal inputs, equal output."""
    seen = {}
    for ju in range(1, 73):
        for half in ("yang", "yin"):
            for step in cast(hourly(ju - 1, half)).trace["steps"]:
                if step["rule_ref"].startswith("K8."):
                    # some generals follow from the other inputs, so also pin the keys
                    assert set(step["inputs"]) == K8_INPUTS[step["rule_ref"]], step["rule_ref"]
                    key = (step["rule_ref"], json.dumps(step["inputs"], sort_keys=True))
                    assert step["output"] == seen.setdefault(key, step["output"]), (half, ju, key)
    assert {rule for rule, _ in seen} == set(K8_INPUTS)
