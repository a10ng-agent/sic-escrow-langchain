import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ["SIC_MOCK"] = "1"
from sic_escrow_langchain import sic_quote, sic_list_tasks, sic_read_task
print("quote 25 USDC:", sic_quote(25_000_000))
print("open tasks:", sic_list_tasks("open"))
print("task 1:", sic_read_task(1))
