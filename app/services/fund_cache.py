from functools import lru_cache
import mstarpy as ms

@lru_cache(maxsize=128)
def get_fund(fund_name: str):
    return ms.Funds(fund_name)