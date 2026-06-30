from __future__ import annotations

import json
import os


class SymbolTable:
    def __init__(self, schema_path: str | None = None) -> None:
        if schema_path is None:
            schema_path = os.path.join(
                os.path.dirname(__file__), '..', 'schema.json'
            )
        with open(schema_path) as f:
            self._schema: dict = json.load(f)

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
