"""The daily run and CI must use the commit in data/horizon.lock, never upstream HEAD."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
HEAD_TRACKING = {"horizon-canary.yml"}
PIN_REF = "ref: ${{ steps.pin.outputs.ref }}"


def lock_fields():
    lines = (ROOT / "data" / "horizon.lock").read_text().splitlines()
    return dict(line.split("=", 1) for line in lines)


def test_lock_names_a_full_commit():
    fields = lock_fields()
    assert set(fields) == {"repository", "ref"}
    assert re.fullmatch(r"[\w.-]+/[\w.-]+", fields["repository"])
    assert re.fullmatch(r"[0-9a-f]{40}", fields["ref"]), (
        "data/horizon.lock must hold a full commit SHA; use scripts/bump_horizon.sh"
    )


def test_horizon_checkouts_use_the_lock():
    for workflow in sorted(WORKFLOWS.glob("*.yml")):
        if workflow.name in HEAD_TRACKING:
            continue
        text = workflow.read_text()
        for block in re.findall(r"uses: actions/checkout@.*\n(?:\s+with:\n(?:\s+.*\n)+?)(?=\n|\s*- name|\Z)", text):
            if "path: horizon" in block:
                assert PIN_REF in block, (
                    f"{workflow.name} checks out Horizon without {PIN_REF!r}; "
                    "read data/horizon.lock in a 'pin' step first"
                )
