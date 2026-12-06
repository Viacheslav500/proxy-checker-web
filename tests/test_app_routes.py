import pytest
from src.app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_main_page(client):
    response = client.get('/')
    assert response.status_code == 200


def test_index_page(client):
    response = client.get('/index')
    assert response.status_code == 200


def test_history_page(client, monkeypatch):
    monkeypatch.setattr('src.app.get_proxy', lambda: [])
    response = client.get('/history')
    assert response.status_code == 200


def test_registration(client):
    response = client.get('/registration')
    assert response.status_code == 200


def test_login(client):
    response =client.get('/login')
    assert response.status_code == 200
