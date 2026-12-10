from dataclasses import dataclass, field, asdict

PRIORITIES = {"low": 1, "medium": 2, "high": 3}


@dataclass
class Task:
    id: int
    title: str
    priority: str = "medium"
    done: bool = False
    tags: list = field(default_factory=list)

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


def sort_tasks(tasks):
    """Return tasks with the highest priority first, then by id."""
    return sorted(tasks, key=lambda t: (-PRIORITIES[t.priority], t.id))


def next_id(tasks):
    return max((t.id for t in tasks), default=0) + 1
