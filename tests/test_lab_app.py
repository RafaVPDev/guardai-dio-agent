import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from lab import app


class LoginTest(unittest.TestCase):
    def test_login_rejects_sql_injection_and_accepts_valid_credentials(self):
        with tempfile.TemporaryDirectory() as directory:
            db_path = Path(directory) / "lab.db"
            connect = sqlite3.connect
            with connect(db_path) as connection:
                connection.execute("CREATE TABLE users (username TEXT, password TEXT)")
                connection.execute(
                    "INSERT INTO users (username, password) VALUES (?, ?)",
                    ("alice", "correct"),
                )

            with mock.patch.object(app.sqlite3, "connect", side_effect=lambda _: connect(db_path)):
                self.assertTrue(app.login("alice", "correct"))
                self.assertFalse(app.login("alice", "wrong"))
                self.assertFalse(app.login("unknown", "correct"))
                self.assertFalse(app.login("' OR 1=1 -- ", "wrong"))
                self.assertFalse(app.login("alice", "' OR 1=1 -- "))

    def test_connection_is_closed_when_query_fails(self):
        connection = mock.Mock()
        connection.cursor.return_value.execute.side_effect = sqlite3.OperationalError(
            "falha simulada na consulta"
        )

        with mock.patch.object(app.sqlite3, "connect", return_value=connection):
            with self.assertRaises(sqlite3.OperationalError):
                app.login("alice", "correct")

        connection.close.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
