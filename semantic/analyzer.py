from __future__ import annotations

from parser.parse_tree import ParseNode
from semantic.symbol_table import SymbolTable
from utils.errors import SemanticError
from utils.error_reporter import warning


class SemanticAnalyzer:
    def __init__(self) -> None:
        self._st = SymbolTable()

    def validate(self, ast: ParseNode) -> None:
        dispatch = {
            'SELECT': self._validate_select,
            'AGG': self._validate_agg,
            'INSERT': self._validate_insert,
            'UPDATE': self._validate_update,
            'DELETE': self._validate_delete,
            'CREATE': self._validate_create,
            'ALTER_ADD': self._validate_alter_add,
            'ALTER_DROP': self._validate_alter_drop,
            'ALTER_RENAME': self._validate_alter_rename,
            'DROP': self._validate_drop,
            'TRUNCATE': self._validate_truncate,
        }
        handler = dispatch.get(ast.node_type)
        if handler:
            handler(ast)

    def _require_table(self, name: str) -> None:
        if not self._st.table_exists(name):
            raise SemanticError(f"Table '{name}' does not exist in schema.")

    def _require_column(self, table: str, col: str) -> None:
        if not self._st.column_exists(table, col):
            raise SemanticError(f"Column '{col}' not found in table '{table}'.")

    def _check_type(self, table: str, col: str, value: str, value_token_type: str) -> None:
        col_type = self._st.get_type(table, col)
        if col_type in ('INT', 'FLOAT') and value_token_type == 'VALUE_STR':
            raise SemanticError(
                f"Type mismatch: column '{col}' expects {col_type}, got string '{value}'."
            )
        if col_type == 'VARCHAR' and value_token_type == 'VALUE_NUM':
            raise SemanticError(
                f"Type mismatch: column '{col}' expects VARCHAR, got number '{value}'."
            )

    def _is_numeric(self, value: str) -> bool:
        try:
            float(value)
            return True
        except ValueError:
            return False

    def _validate_select(self, ast: ParseNode) -> None:
        self._require_table(ast.value)
        for child in ast.children:
            if child.node_type == 'CONDITION':
                attr = child.children[0].value
                op = child.children[1].value
                val = child.children[2].value
                value_type = 'VALUE_NUM' if isinstance(val, (int, float)) or self._is_numeric(str(val)) else 'VALUE_STR'
                self._require_column(ast.value, attr)
                self._check_type(ast.value, attr, str(val), value_type)
            elif child.node_type == 'SORT':
                self._require_column(ast.value, child.value)

    def _validate_agg(self, ast: ParseNode) -> None:
        self._require_table(ast.value)
        func_node = next((c for c in ast.children if c.node_type == 'AGG_FUNC'), None)
        attr_node = next((c for c in ast.children if c.node_type == 'ATTRIBUTE'), None)
        func = func_node.value if func_node else None
        attr = attr_node.value if attr_node else None
        if func is None:
            raise SemanticError("Aggregate function missing in AGG node.")
        if func != 'COUNT' and attr is not None:
            self._require_column(ast.value, attr)
        if func in ('SUM', 'AVG', 'MAX', 'MIN') and attr is not None:
            col_type = self._st.get_type(ast.value, attr)
            if col_type == 'VARCHAR':
                raise SemanticError(
                    f"Cannot apply {func} to VARCHAR column '{attr}'."
                )
        for child in ast.children:
            if child.node_type == 'CONDITION':
                attr = child.children[0].value
                val = child.children[2].value
                value_type = 'VALUE_NUM' if isinstance(val, (int, float)) or self._is_numeric(str(val)) else 'VALUE_STR'
                self._require_column(ast.value, attr)
                self._check_type(ast.value, attr, str(val), value_type)
            elif child.node_type == 'GROUP_BY':
                self._require_column(ast.value, child.value)

    def _validate_insert(self, ast: ParseNode) -> None:
        self._require_table(ast.value)
        for child in ast.children:
            if child.node_type == 'COL_VAL':
                col_name = child.value
                val_node = child.children[0]
                value = val_node.value
                value_type = 'VALUE_NUM' if isinstance(value, (int, float)) or self._is_numeric(str(value)) else 'VALUE_STR'
                self._require_column(ast.value, col_name)
                self._check_type(ast.value, col_name, str(value), value_type)

    def _validate_update(self, ast: ParseNode) -> None:
        self._require_table(ast.value)
        condition_children = [c for c in ast.children if c.node_type == 'CONDITION']
        for child in condition_children:
            attr = child.children[0].value
            val = child.children[2].value
            value_type = 'VALUE_NUM' if isinstance(val, (int, float)) or self._is_numeric(str(val)) else 'VALUE_STR'
            self._require_column(ast.value, attr)
            self._check_type(ast.value, attr, str(val), value_type)
        new_value_node = next((c for c in ast.children if c.node_type == 'NEW_VALUE'), None)
        if new_value_node:
            if condition_children:
                update_attr = next((c for c in ast.children if c.node_type == 'UPDATE_ATTR'), None)
                if update_attr:
                    update_col = update_attr.value
                else:
                    update_col = condition_children[0].children[0].value
                value = new_value_node.value
                value_type = 'VALUE_NUM' if isinstance(value, (int, float)) or self._is_numeric(str(value)) else 'VALUE_STR'
                self._check_type(ast.value, update_col, str(value), value_type)
        if not condition_children:
            warning(f"No condition — all rows in '{ast.value}' will be updated.")

    def _validate_delete(self, ast: ParseNode) -> None:
        self._require_table(ast.value)
        condition_children = [c for c in ast.children if c.node_type == 'CONDITION']
        for child in condition_children:
            attr = child.children[0].value
            val = child.children[2].value
            value_type = 'VALUE_NUM' if isinstance(val, (int, float)) or self._is_numeric(str(val)) else 'VALUE_STR'
            self._require_column(ast.value, attr)
            self._check_type(ast.value, attr, str(val), value_type)
        if not condition_children:
            warning(f"No condition — all rows in '{ast.value}' will be deleted.")

    def _validate_create(self, ast: ParseNode) -> None:
        pass


    def _validate_alter_add(self, ast: ParseNode) -> None:
        self._require_table(ast.value)
        col_name = ast.children[0].value
        if self._st.column_exists(ast.value, col_name):
            raise SemanticError(
                f"Column '{col_name}' already exists in '{ast.value}'."
            )

    def _validate_alter_drop(self, ast: ParseNode) -> None:
        self._require_table(ast.value)
        self._require_column(ast.value, ast.children[0].value)

    def _validate_alter_rename(self, ast: ParseNode) -> None:
        self._require_table(ast.value)
        old_col = ast.children[0].value
        new_col = ast.children[1].value
        self._require_column(ast.value, old_col)
        if self._st.column_exists(ast.value, new_col):
            raise SemanticError(
                f"Column '{new_col}' already exists in '{ast.value}'."
            )

    def _validate_drop(self, ast: ParseNode) -> None:
        warning(f"DROP TABLE is irreversible. All data in '{ast.value}' will be lost.")

    def _validate_truncate(self, ast: ParseNode) -> None:
        self._require_table(ast.value)
