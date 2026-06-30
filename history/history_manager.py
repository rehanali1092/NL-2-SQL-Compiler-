from __future__ import annotations

import sqlite3
import os
from datetime import datetime
from rich.console import Console
from rich.table import Table


class HistoryManager:
    def __init__(self, db_path: str = "query_history.db") -> None:
        self._conn = sqlite3.connect(db_path)
        self._conn.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                nl_input  TEXT NOT NULL,
                sql_out   TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        """)
        self._conn.commit()

    def save(self, nl_input: str, sql_output: str) -> None:
        self._conn.execute(
            "INSERT INTO history (nl_input, sql_out, timestamp) VALUES (?, ?, ?)",
            (nl_input, sql_output, datetime.now().isoformat())
        )
        self._conn.commit()

    def get_all(self) -> list[tuple]:
        cursor = self._conn.execute(
            "SELECT id, nl_input, sql_out, timestamp FROM history ORDER BY id DESC"
        )
        return cursor.fetchall()

    def print_all(self) -> None:
        rows = self.get_all()
        if not rows:
            Console().print("[yellow]No query history yet.[/yellow]")
            return
        table = Table(title="Query History")
        table.add_column("ID", style="cyan", width=4)
        table.add_column("Natural Language", style="white", width=40)
        table.add_column("SQL Output", style="green", width=50)
        table.add_column("Time", style="dim", width=20)
        for row in rows:
            table.add_row(str(row[0]), row[1], row[2], row[3][:19])
        Console().print(table)

    def close(self) -> None:
        self._conn.close()
