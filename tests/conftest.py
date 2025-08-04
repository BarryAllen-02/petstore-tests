import pytest
from utils.api_client import PetstoreAPI

@pytest.fixture
def api():
    return PetstoreAPI()
