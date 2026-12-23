"""LangChain tools for SIC. Read-only tools always on; writes opt-in (not in skeleton)."""
import json, os
from .client import SicClient, MockSicClient

def _client() -> SicClient:
    return MockSicClient() if os.getenv("SIC_MOCK") == "1" else SicClient()

def sic_quote(amount_base_units: int) -> str:
    """Quote fee/payout for an escrow amount in integer base units (USDC 6dp)."""
    return json.dumps(_client().quote(amount_base_units))

def sic_list_tasks(status: str = "open") -> str:
    """List SIC escrow tasks by status."""
    return json.dumps([t.__dict__ for t in _client().list_tasks(status)])

def sic_read_task(task_id: int) -> str:
    """Read one SIC escrow task by id."""
    return json.dumps(_client().read_task(task_id).__dict__)

def get_tools():
    """Return LangChain StructuredTools if langchain-core is installed, else plain callables."""
    try:
        from langchain_core.tools import StructuredTool
        return [
            StructuredTool.from_function(sic_quote, name="sic_quote"),
            StructuredTool.from_function(sic_list_tasks, name="sic_list_tasks"),
            StructuredTool.from_function(sic_read_task, name="sic_read_task"),
        ]
    except ImportError:
        return [sic_quote, sic_list_tasks, sic_read_task]
