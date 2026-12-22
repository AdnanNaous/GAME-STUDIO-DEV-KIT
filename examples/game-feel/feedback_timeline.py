"""Engine-neutral teaching/reference harness for deterministic *fictional game* feedback.
No damage logic, input system, asset imports, audio playback, or real-world combat.
An existing engine owns authoritative action/hit state. Only presentation events
are emitted; the adapter binds them to actual authored animation/audio/VFX.
"""
from dataclasses import dataclass
from typing import Callable

CHANNELS = {"animation", "vfx", "audio", "camera", "ui", "haptic", "light"}
STATES = {"anticipation", "active", "recovery"}


@dataclass(frozen=True)
class Cue:
    channel: str
    asset: str
    persistent: bool = False

    def __post_init__(self):
        if self.channel not in CHANNELS or not self.asset.strip():
            raise ValueError("Use a supported presentation channel and nonempty cue ID")


@dataclass(frozen=True)
class ActionSpec:
    name: str
    anticipation: int
    active: int
    recovery: int
    on_start: tuple[Cue, ...] = ()
    on_active: tuple[Cue, ...] = ()
    on_hit: tuple[Cue, ...] = ()
    on_miss: tuple[Cue, ...] = ()
    on_recovery: tuple[Cue, ...] = ()
    on_end: tuple[Cue, ...] = ()

    def __post_init__(self):
        if not self.name.strip() or any(type(n) is not int or n < 1 for n in
                                       (self.anticipation, self.active, self.recovery)):
            raise ValueError("Action needs identifiable name and positive integer phase lengths")
        for cues in (self.on_start, self.on_active, self.on_hit, self.on_miss,
                     self.on_recovery, self.on_end):
            if not isinstance(cues, tuple) or any(not isinstance(c, Cue) for c in cues):
                raise ValueError("Cues must be tuples of Cue values")
        if any(c.persistent for c in self.on_end):
            raise ValueError("End cues must be one-shot; use cleanup for persistent effects")


@dataclass(frozen=True)
class Event:
    action_id: str
    tick: int
    phase: str
    name: str
    cue: Cue | None = None
    contact_id: str | None = None


class FeedbackTimeline:
    """One presentation lane. Use a separate lane per actor, not a global action bus.

    advance(n) receives elapsed *simulation ticks*, never wall time. At each new
    simulation tick advance first, then submit confirmed outcomes from the game,
    in its deterministic event order. The active interval is [A, A+B).
    Every contact_id is accepted once; misses are emitted once only if there
    were no accepted contacts. Explicit interruptions clean up persistent cues.
    It is an illustrative adapter, not an authority for damage/collision.
    """
    def __init__(self, emit: Callable[[Event], None]):
        self.emit = emit
        self.tick = 0
        self.paused = False
        self.state = "idle"
        self.spec: ActionSpec | None = None
        self.action_id: str | None = None
        self.elapsed = 0
        self.contacts = set()
        self.live = set()
        self.used_action_ids = set()

    def _event(self, name, cue=None, contact=None):
        self.emit(Event(self.action_id, self.tick, self.state, name, cue, contact))

    def _cues(self, cues, contact=None):
        for cue in cues:
            if cue.persistent:
                if cue in self.live:
                    continue
                self.live.add(cue)
            self._event("cue.start", cue, contact)

    def _cleanup(self):
        for cue in sorted(self.live, key=lambda c: (c.channel, c.asset)):
            self._event("cue.stop", cue)
        self.live.clear()

    def start(self, action_id: str, spec: ActionSpec) -> bool:
        if self.paused or self.state != "idle" or not action_id or action_id in self.used_action_ids:
            return False
        self.spec, self.action_id, self.elapsed = spec, action_id, 0
        self.used_action_ids.add(action_id)
        self.contacts.clear()
        self.state = "anticipation"
        # Same simulation tick as accepted action; do not wait for anticipation.
        self._event("action.accepted")
        self._cues(spec.on_start)
        return True

    def resolve_contact(self, action_id: str, contact_id: str) -> bool:
        """Call only for a confirmed presentation-worthy gameplay contact."""
        if (self.paused or self.state != "active" or action_id != self.action_id
                or not contact_id or contact_id in self.contacts):
            return False
        self.contacts.add(contact_id)
        self._event("contact.confirmed", contact=contact_id)
        self._cues(self.spec.on_hit, contact_id)
        return True

    def advance(self, ticks: int) -> None:
        if type(ticks) is not int or ticks < 0:
            raise ValueError("Advance only with nonnegative integer simulation ticks")
        if self.paused:
            return
        # Jump to the next transition while preserving each event's exact tick.
        while ticks:
            if self.state == "idle":
                self.tick += ticks
                return
            s = self.spec
            threshold = {"anticipation": s.anticipation,
                         "active": s.anticipation + s.active,
                         "recovery": s.anticipation + s.active + s.recovery}[self.state]
            step = min(ticks, threshold - self.elapsed)
            self.tick += step
            self.elapsed += step
            ticks -= step
            if self.elapsed != threshold:
                continue
            if self.state == "anticipation":
                self._cleanup()
                self.state = "active"
                self._event("phase.active")
                self._cues(s.on_active)
            elif self.state == "active":
                if not self.contacts:
                    self._event("contact.none")
                    self._cues(s.on_miss)
                self._cleanup()
                self.state = "recovery"
                self._event("phase.recovery")
                self._cues(s.on_recovery)
            else:
                self._cleanup()
                self._cues(s.on_end)
                self._event("action.finished")
                self._reset()

    def _reset(self):
        self.state = "idle"
        self.spec = self.action_id = None
        self.elapsed = 0
        self.contacts.clear()

    def interrupt(self, action_id: str, reason: str = "cancelled") -> bool:
        if self.state == "idle" or self.action_id != action_id:
            return False
        self._cleanup()
        self._event("action.interrupted:" + reason)
        self._reset()
        return True

    def set_paused(self, paused: bool):
        self.paused = bool(paused)

    def reset_for_load(self):
        """Presentation state is rebuilt from authoritative saved game state."""
        if self.state != "idle":
            self.interrupt(self.action_id, "load")
        # New session ID space: adapter must reject stale events from old epoch.
        self.used_action_ids.clear()
        self.paused = False
