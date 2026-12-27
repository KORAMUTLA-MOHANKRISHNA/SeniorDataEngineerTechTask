from unittest.mock import Mock, patch
from etl_pipeline.api_client import fetch_json

@patch("etl_pipeline.api_client.requests.get")
def test_fetch_json_returns_list(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = [{"id": 1, "title": "Test"}]
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    data = fetch_json("/posts")
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["id"] == 1
