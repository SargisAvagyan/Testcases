import pytest

BASE_URL = "https://dog.ceo/api"

@pytest.fixture(scope="session", autouse=True)
def setup_base_url():
    """Automatically sets BASE_URL for all tests"""
    pytest.BASE_URL = BASE_URL
