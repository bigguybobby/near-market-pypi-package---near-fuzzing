from __future__ import annotations
import pytest
from .strategies import deterministic_cases

@pytest.fixture(params=list(deterministic_cases()))
def near_case(request):
    return request.param
