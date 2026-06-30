from __future__ import annotations

import json
import os
import sqlite3


class SymbolTable:
    def __init__(self, schema_path: str | None = None, db_path: str | None = None) -> None:
        self._schema: dict = {"tables": {}}
        self._load_schema_file(schema_path)
        self._load_db_schema(db_path)

    def _load_schema_file(self, schema_path: str | None) -> None:
        if schema_path is None:
            schema_path = os.path.join(
                os.path.dirname(__file__), '..', 'schema.json'
            )
        with open(schema_path) as f:
            self._schema = json.load(f)

    def _load_db_schema(self, db_path: str | None) -> None:
        if db_path is None:
            db_path = os.path.join(os.path.dirname(__file__), '..', 'student_data.db')
        if not os.path.exists(db_path):
            return

        try:
            with sqlite3.connect(db_path) as conn:
                cursor = conn.cursor()
                tables = cursor.execute(
                    "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
                ).fetchall()
                for (table_name,) in tables:
                    table_key = table_name.lower()
                    if table_key not in self._schema['tables']:
                        self._schema['tables'][table_key] = {'columns': {}, 'aliases': {}}
                    for row in cursor.execute(f'PRAGMA table_info("{table_name}")').fetchall():
                        column_name = row[1].lower()
                        column_type = self._normalize_type(row[2])
                        self._schema['tables'][table_key]['columns'][column_name] = column_type
        except sqlite3.Error:
            return

    def _normalize_type(self, column_type: str | None) -> str:
        if not column_type:
            return 'VARCHAR'
        normalized = column_type.upper()
        if normalized in {'INTEGER', 'INT'}:
            return 'INT'
        if normalized in {'REAL', 'FLOAT', 'DOUBLE'}:
            return 'FLOAT'
        if normalized.startswith('VARCHAR') or normalized.startswith('CHAR') or normalized in {'TEXT', 'STRING', 'NVARCHAR'}:
            return 'VARCHAR'
        return normalized

    def table_exists(self, name: str) -> bool:
        return name.lower() in self._schema['tables']

    def column_exists(self, table: str, column: str) -> bool:
        table_name = table.lower()
        column_name = column.lower()
        if table_name not in self._schema['tables']:
            return False
        table_def = self._schema['tables'][table_name]
        if column_name in table_def['columns']:
            return True
        aliases = table_def.get('aliases', {})
        return column_name in aliases

    def resolve_column(self, table: str, attr: str) -> str | None:
        table_name = table.lower()
        attr_name = attr.lower()
        if table_name not in self._schema['tables']:
            return None
        table_def = self._schema['tables'][table_name]
        if attr_name in table_def['columns']:
            return attr_name
        aliases = table_def.get('aliases', {})
        return aliases.get(attr_name)

    def get_type(self, table: str, column: str) -> str | None:
        canonical = self.resolve_column(table, column)
        if canonical is None:
            return None
        table_name = table.lower()
        if table_name not in self._schema['tables']:
            return None
        return self._schema['tables'][table_name]['columns'].get(canonical)

    def get_all_tables(self) -> list[str]:
        return list(self._schema['tables'].keys())

    def get_all_columns(self, table: str) -> list[str]:
        if not self.table_exists(table):
            return []
        return list(self._schema['tables'][table.lower()]['columns'].keys())
