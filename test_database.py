import os
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as directory:
    os.environ['SMARTDOC_DB'] = str(Path(directory) / 'test.db')
    from database import init_db, register, login, save_history, get_history, delete_history, connect
    init_db()
    register('Alice', 'alice@example.com', 'ExamplePass123')
    register('Bob', 'bob@example.com', 'OtherPass123')
    alice = login('ALICE@example.com', 'ExamplePass123')
    bob = login('bob@example.com', 'OtherPass123')
    assert alice and bob
    assert login('alice@example.com', 'wrong') is None
    with connect() as db:
        row = db.execute('SELECT password_hash, salt FROM users WHERE id=?', (alice['id'],)).fetchone()
        assert row['password_hash'] != 'ExamplePass123'
    try:
        register('Duplicate', 'alice@example.com', 'ExamplePass123')
        raise AssertionError('Duplicate email allowed')
    except ValueError:
        pass
    save_history(alice['id'], 'example.pdf', 'Technical', ['software'], 'Example summary', 'Offline summary')
    records = get_history(alice['id'])
    assert len(records) == 1 and records[0]['summary'] == 'Example summary'
    assert not get_history(bob['id'])
    delete_history(bob['id'], records[0]['id'])
    assert len(get_history(alice['id'])) == 1
    delete_history(alice['id'], records[0]['id'])
    assert not get_history(alice['id'])
    print('PASS: registration, login, password hashing, history and user isolation')
