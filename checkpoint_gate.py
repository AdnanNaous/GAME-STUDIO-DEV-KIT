#!/usr/bin/env python3
"""Read-only checkpoint progression check: declared scope/approval, not proof of art or runtime quality."""
import argparse
import json
import sys
from pathlib import Path


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def decide(state, requested):
    if not isinstance(state, dict) or state.get("schema") != 1:
        raise ValueError("Unsupported checkpoint state schema")
    plan = state.get("plan")
    if (not isinstance(plan, list) or not plan or len(plan) > 500
            or not all(nonempty(x) for x in plan) or len(set(plan)) != len(plan)):
        raise ValueError("Plan must contain unique ordered checkpoint IDs")
    current = state.get("current")
    status = state.get("status")
    mode = state.get("mode")
    if current not in plan or status not in (
        "active", "blocked", "awaiting_owner_review", "accepted", "complete"
    ) or mode not in ("owner_review", "continuous"):
        raise ValueError("Invalid current checkpoint, status or mode")
    if not nonempty(state.get("kit_revision")):
        raise ValueError("Record the pinned kit revision")
    idx = plan.index(current)
    next_cp = plan[idx+1] if idx+1 < len(plan) else None

    def result(allowed, action, reason):
        return dict(allowed=allowed, action=action, current=current,
                    requested=requested, next_checkpoint=next_cp, reason=reason)

    if requested not in plan:
        return result(False, "stop", "Requested checkpoint is not in the plan")
    if mode == "continuous":
        end = state.get("authorized_end")
        if end not in plan or plan.index(end) < idx or not nonempty(state.get("scope_authorization")):
            raise ValueError("Continuous mode requires recorded owner authorization and endpoint")
    if status == "complete":
        return result(False, "stop", "Completion reached; confirm a new scope")
    if requested == current and status in ("active", "blocked"):
        return result(True, "continue-current", "Finish or resolve the authorized current checkpoint")
    if status in ("active", "blocked"):
        return result(False, "stop", "Finish current checkpoint, do not start another")
    if not nonempty(state.get("review_revision")) or not nonempty(state.get("review_packet")):
        raise ValueError("Record the reviewed revision and evidence packet before advancing")
    if requested == current:
        return result(False, "stop", "Review boundary; explicitly reopen current checkpoint for corrections")
    if requested != next_cp:
        return result(False, "stop", "No skipped or repeated checkpoints")
    if mode == "continuous":
        if idx >= plan.index(state["authorized_end"]):
            return result(False, "stop", "Authorized endpoint reached")
        return result(True, "start-next", "Next checkpoint is inside explicit continuous scope")
    approval = state.get("approval")
    if (status != "accepted" or not isinstance(approval, dict)
            or approval.get("checkpoint") != current
            or approval.get("revision") != state["review_revision"]
            or approval.get("next") != requested
            or not nonempty(approval.get("owner_decision"))):
        return result(False, "stop", "Await the owner's approval of this exact revision and next checkpoint")
    return result(True, "start-next", "Recorded owner approval matches reviewed revision and next checkpoint")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("state", type=Path)
    parser.add_argument("--request", required=True)
    args = parser.parse_args()
    try:
        outcome = decide(json.loads(args.state.read_text(encoding="utf-8")), args.request)
    except (ValueError, OSError, TypeError) as exc:
        outcome = {"allowed": False, "action": "invalid", "reason": str(exc)}
    print(json.dumps(outcome, indent=2, ensure_ascii=False))
    return 0 if outcome["allowed"] else 2


if __name__ == "__main__":
    sys.exit(main())
