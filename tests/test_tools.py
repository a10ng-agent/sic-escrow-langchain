import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ["SIC_MOCK"] = "1"
from sic_escrow_langchain import sic_quote, sic_list_tasks, sic_read_task
import pytest

def test_quote_fee():
    q = json.loads(sic_quote(25_000_000))
    assert q == {"amount": 25_000_000, "fee": 125_000, "payout": 24_875_000}

def test_quote_rejects_float_and_nonpositive():
    for bad in (0, -1, 1.5):
        with pytest.raises((ValueError, TypeError)):
            sic_quote(bad)  # type: ignore

def test_list_open_only():
    tasks = json.loads(sic_list_tasks("open"))
    assert [t["id"] for t in tasks] == [1]

def test_read_task():
    assert json.loads(sic_read_task(2))["status"] == "accepted"
    with pytest.raises(KeyError):
        sic_read_task(999)
