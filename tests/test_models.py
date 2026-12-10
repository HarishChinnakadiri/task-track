from tasktrack.models import Task, sort_tasks


def test_task_roundtrip():
    t = Task(id=1, title="Write tests", priority="high", tags=["dev"])
    assert Task.from_dict(t.to_dict()) == t


def test_high_priority_first():
    tasks = [Task(1, "a", "low"), Task(2, "b", "high"), Task(3, "c", "medium")]
    assert [t.id for t in sort_tasks(tasks)] == [2, 3, 1]
