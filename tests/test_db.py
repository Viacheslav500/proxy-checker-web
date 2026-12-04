import pytest
from unittest.mock import MagicMock, patch
from src.db import (
    insert_user_table,
    insert_proxy_data,
    get_proxy,
    insert_into_users_data,
    get_user_for_check,
    get_nickname_to_check_hash,
    check_hash,
)


@pytest.fixture
def mock_db():
    conn = MagicMock()
    cur = MagicMock()
    conn.cursor.return_value = cur
    with patch('src.db.get_connection', return_value=conn):
        yield conn, cur


def test_insert_user_table(mock_db):
    conn, cur = mock_db
    insert_user_table('http://144.233.12.34:8543', '195.45.56.78')

    cur.execute.assert_called_once()
    params = cur.execute.call_args.args[1]
    assert params == ('http://144.233.12.34:8543', '195.45.56.78')

    conn.commit.assert_called_once()
    conn.close.assert_called_once()


def test_insert_proxy_data(mock_db):
    conn, cur = mock_db
    insert_proxy_data('http://144.233.12.34:8543', 'ok')

    cur.execute.assert_called_once()
    params = cur.execute.call_args.args[1]
    assert params == ('http://144.233.12.34:8543', 'ok')

    conn.commit.assert_called_once()
    conn.close.assert_called_once()


def test_get_proxy(mock_db):
    conn, cur = mock_db
    rows = [{'proxy': 'http://144.233.12.34:8543', 'result': 'ok', 'created_at': 1}]
    cur.fetchall.return_value = rows

    assert get_proxy() == rows

    cur.execute.assert_called_once()
    conn.cursor.assert_called_once_with(dictionary=True)
    conn.close.assert_called_once()


def test_insert_into_users_data(mock_db):
    conn, cur = mock_db
    with patch('src.db.generate_password_hash', return_value='HASH'):
        insert_into_users_data('nick', 'secret', '195.45.56.78')

    cur.execute.assert_called_once()
    params = cur.execute.call_args.args[1]
    assert params == ('nick', 'HASH', '195.45.56.78')

    conn.commit.assert_called_once()
    conn.close.assert_called_once()


def test_get_user_for_check(mock_db):
    conn, cur = mock_db
    cur.fetchone.return_value = ('nick',)

    assert get_user_for_check('nick') == ('nick',)

    cur.execute.assert_called_once()
    params = cur.execute.call_args.args[1]
    assert params == ('nick',)
    conn.close.assert_called_once()


def test_get_user_for_check_not_found(mock_db):
    conn, cur = mock_db
    cur.fetchone.return_value = None
    assert get_user_for_check('nobody') is None


def test_get_nickname_to_check_hash(mock_db):
    conn, cur = mock_db
    row = {'users_id': 1, 'nickname': 'nick', 'password_hash': 'h'}
    cur.fetchone.return_value = row

    assert get_nickname_to_check_hash('nick') == row

    cur.execute.assert_called_once()
    params = cur.execute.call_args.args[1]
    assert params == ('nick',)
    conn.cursor.assert_called_once_with(dictionary=True)
    conn.close.assert_called_once()


def test_check_hash_user_not_found():
    with patch('src.db.get_nickname_to_check_hash', return_value=None):
        assert check_hash('nick', 'pw') is None


def test_check_hash_valid():
    with patch('src.db.get_nickname_to_check_hash', return_value={'password_hash': 'h'}), \
         patch('src.db.check_password_hash', return_value=True):
        assert check_hash('nick', 'pw') is True


def test_check_hash_invalid():
    with patch('src.db.get_nickname_to_check_hash', return_value={'password_hash': 'h'}), \
         patch('src.db.check_password_hash', return_value=False):
        assert check_hash('nick', 'pw') is False
