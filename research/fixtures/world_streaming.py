"""Original educational model: world clock and residency are separate from camera visibility.
Synthetic units/ticks; no GPU, disk, async IO, real gameplay, or engine integration.
"""
from dataclasses import dataclass, field
import heapq

@dataclass
class World:
    time: int = 0
    events: list = field(default_factory=list)
    done: set = field(default_factory=set)
    actors: dict = field(default_factory=dict)
    log: list = field(default_factory=list)

    def schedule(self, at, event_id, actor, state):
        if at < self.time:
            raise ValueError("cannot schedule into past")
        heapq.heappush(self.events, (at, event_id, actor, state))

    def advance(self, to):
        if to < self.time:
            raise ValueError("world clock is monotonic")
        while self.events and self.events[0][0] <= to:
            at, eid, actor, state = heapq.heappop(self.events)
            if eid in self.done:
                continue
            self.done.add(eid)
            self.actors[actor] = state
            self.log.append((at, eid, actor, state))
        self.time = to

    def visible(self, ids):
        # Observation never starts, resets, or completes any event.
        return {i: self.actors.get(i) for i in ids}

@dataclass
class Cell:
    size: int
    generation: int
    state: str = "loading"
    pinned: bool = False
    desired: bool = True
    cooling_at: int = 0

class Residency:
    """Budget includes both in-flight reservations and ready/active cells."""
    def __init__(self, budget, max_inflight=2, cooldown=5):
        if budget <= 0 or max_inflight <= 0 or cooldown < 0:
            raise ValueError("invalid budget")
        self.budget, self.max_inflight, self.cooldown = budget, max_inflight, cooldown
        self.cells, self.generations, self.loads = {}, {}, 0

    @property
    def used(self):
        return sum(c.size for c in self.cells.values())

    def request(self, cell, size, pinned=False):
        if size <= 0:
            raise ValueError("invalid size")
        if cell in self.cells:
            current = self.cells[cell]
            if current.size != size:
                raise ValueError("cell size changed")
            current.desired = True
            current.pinned |= pinned
            return current.generation
        if self.used + size > self.budget or sum(c.state == "loading" for c in self.cells.values()) >= self.max_inflight:
            return None
        gen = self.generations.get(cell, 0) + 1
        self.generations[cell] = gen
        self.cells[cell] = Cell(size, gen, pinned=pinned)
        self.loads += 1
        return gen

    def complete(self, cell, generation, success=True):
        c = self.cells.get(cell)
        if not c or c.generation != generation or c.state != "loading":
            return False
        if not success:
            del self.cells[cell]
            return False
        c.state = "prepared"
        return True

    def activate(self, limit=1):
        # Bounded activation batches, e.g. game-thread registration.
        if limit < 0:
            raise ValueError("invalid activation limit")
        n = 0
        for c in self.cells.values():
            if c.state == "prepared" and c.desired and n < limit:
                c.state = "active"
                n += 1
        return n

    def undesire(self, cell, now):
        c = self.cells[cell]
        if not c.pinned and c.desired:
            c.desired = False
            c.cooling_at = now

    def unpin(self, cell):
        self.cells[cell].pinned = False

    def collect(self, now):
        for key, c in list(self.cells.items()):
            if not c.pinned and not c.desired and now - c.cooling_at >= self.cooldown:
                del self.cells[key]

    def cancel(self, cell):
        c = self.cells.get(cell)
        if not c or c.pinned or c.state != "loading":
            return False
        del self.cells[cell]
        return True

    def representation(self, cell, visible):
        if not visible:
            return "culled"
        c = self.cells.get(cell)
        return "full" if c and c.state == "active" else "proxy"
