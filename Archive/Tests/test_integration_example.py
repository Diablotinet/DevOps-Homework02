import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from app import app


def test_index_endpoint():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200