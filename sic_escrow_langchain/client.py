"""SIC escrow client interface. Read-only by default; writes are opt-in."""
from dataclasses import dataclass, field

FEE_BPS = 50  # 0.50%

@dataclass
class Task:
    id: int
    title: str
    amount_base_units: int
    status: str
    poster: str = ""
    worker: str = ""

class SicClient:
    """Interface wrapping the sic-escrow-mcp SDK/CLI surface."""
    def quote(self, amount_base_units: int) -> dict:
        if not isinstance(amount_base_units, int) or amount_base_units <= 0:
            raise ValueError("amount must be positive integer base units")
        fee = amount_base_units * FEE_BPS // 10000
        return {"amount": amount_base_units, "fee": fee, "payout": amount_base_units - fee}
    def list_tasks(self, status: str = "open") -> list[Task]:
        raise NotImplementedError("wire to sic-escrow-mcp")
    def read_task(self, task_id: int) -> Task:
        raise NotImplementedError("wire to sic-escrow-mcp")

@dataclass
class MockSicClient(SicClient):
    tasks: list[Task] = field(default_factory=lambda: [
        Task(1, "Demo task", 25_000_000, "open", poster="0xPoster"),
        Task(2, "Done task", 10_000_000, "accepted", poster="0xPoster", worker="0xWorker"),
    ])
    def list_tasks(self, status: str = "open") -> list[Task]:
        return [t for t in self.tasks if t.status == status]
    def read_task(self, task_id: int) -> Task:
        for t in self.tasks:
            if t.id == task_id:
                return t
        raise KeyError(f"task {task_id} not found")
