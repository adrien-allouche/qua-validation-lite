import copy
import pytest
from qua_validation.config import config as base_config

@pytest.fixture
def config():
    return copy.deepcopy(base_config)
