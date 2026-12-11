
## file name starts with test
# unittest -> class name starts with test_<...>:
# pytest  ---> function name starts with test_<...>



import pytest
import requests

# Pytest Fixture
@pytest.fixture
def input_data():
    r = requests.get("https://www.google.com", timeout=10)
    return r.status_code

# Test function
def test_get_url(input_data):
    print("URL Response Status Code:", input_data)

    assert input_data == 200, "URL response failed"

    print("Google URL is working successfully!")

    



