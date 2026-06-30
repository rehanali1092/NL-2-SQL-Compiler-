from __future__ import annotations

from parser.parse_tree import ParseNode

OP_MAP: dict[str, str] = {
    "GT":  ">",
    "LT":  "<",
    "EQ":  "=",
    "GTE": ">=",
    "LTE": "<=",
    "NEQ": "!=",
}

COL_TYPE_SQL: dict[str, str] = {
    "INT":     "INT",
    "VARCHAR": "VARCHAR(100)",
    "FLOAT":   "FLOAT",
}


class SQLGenerator:
    def __init__(self) -> None:
        import json, os
        schema_path = os.path.join(os.path.dirname(__file__), '..', 'schema.json')
        with open(schema_path) as f:
            self._schema = json.load(f)

    def generate(self, ast: ParseNode) -> str:
        dispatch = {
            'SELECT':       self._select,
            'AGG':          self._aggregate,
            'INSERT':       self._insert,
            'UPDATE':       self._update,
            'DELETE':       self._delete,
            'CREATE':       self._create,
            'ALTER_ADD':    self._alter_add,
            'ALTER_DROP':   self._alter_drop,
            'ALTER_RENAME': self._alter_rename,
            'DROP':         self._drop,
            'TRUNCATE':     self._truncate,
        }
        return dispatch[ast.node_type](ast)

    def _fmt(self, value: str, col_type: str) -> str:
        if col_type == "VARCHAR":
            return f"'{value}'"
        return value

    def _cap(self, name: str) -> str:
        lowered = name.lower()
        if lowered == 'cgpa':
            return 'CGPA'
        if lowered == 'studentid':
            return 'StudentID'
        if name.islower() or name.isupper():
            return name.capitalize()
        return name

    def _infer_type(self, value: str) -> str:
        try:
            float(value)
            return "FLOAT" if '.' in value else "INT"
        except ValueError:
            return "VARCHAR"

    def _build_where(self, conditions: list[ParseNode], table: str) -> str:
        if not conditions:
            return ""
        parts: list[str] = []
        for cond in conditions:
            attr = self._cap(cond.children[0].value)
            op = OP_MAP.get(cond.children[1].value, cond.children[1].value)
            val = cond.children[2].value
            col_type = "VARCHAR"
            if table.lower() in self._schema.get('tables', {}):
                table_def = self._schema['tables'][table.lower()]
                col_type = table_def['columns'].get(cond.children[0].value.lower(), col_type)
            parts.append(f"{attr} {op} {self._fmt(str(val), col_type)}")
            if cond.value:
                parts[-1] += f" {cond.value}"
        return f"WHERE {' '.join(parts)}"

    def _select(self, ast: ParseNode) -> str:
        table_name = self._cap(ast.value)
        where_nodes = [c for c in ast.children if c.node_type == 'CONDITION']
        sort_node = next((c for c in ast.children if c.node_type == 'SORT'), None)
        sql = f"SELECT * FROM {table_name}"
        if where_nodes:
            sql += f" {self._build_where(where_nodes, ast.value)}"
        if sort_node:
            direction = sort_node.children[0].value if sort_node.children else 'ASC'
            sql += f" ORDER BY {self._cap(sort_node.value)} {direction}"
        return f"{sql};"

    def _aggregate(self, ast: ParseNode) -> str:
        table_name = self._cap(ast.value)
        func_node = next((c for c in ast.children if c.node_type == 'AGG_FUNC'), None)
        attr_node = next((c for c in ast.children if c.node_type == 'ATTRIBUTE'), None)
        group_node = next((c for c in ast.children if c.node_type == 'GROUP_BY'), None)
        func = func_node.value if func_node else 'COUNT'
        attr = attr_node.value if attr_node else '*'
        col_expr = '*' if func == 'COUNT' else self._cap(attr)
        where_nodes = [c for c in ast.children if c.node_type == 'CONDITION']
        where_clause = f" {self._build_where(where_nodes, ast.value)}" if where_nodes else ''
        if group_node:
            group_col = self._cap(group_node.value)
            return f"SELECT {group_col}, {func}({col_expr}) FROM {table_name}{where_clause} GROUP BY {group_col};"
        return f"SELECT {func}({col_expr}) FROM {table_name}{where_clause};"

    def _insert(self, ast: ParseNode) -> str:
        table_name = self._cap(ast.value)
        cols: list[str] = []
        vals: list[str] = []
        for child in ast.children:
            if child.node_type == 'COL_VAL':
                col_name = self._cap(child.value)
                value = child.children[0].value
                col_type = self._infer_type(str(value))
                cols.append(col_name)
                vals.append(self._fmt(str(value), col_type))
        cols_list = ', '.join(cols)
        vals_list = ', '.join(vals)
        return f"INSERT INTO {table_name} ({cols_list}) VALUES ({vals_list});"

    def _update(self, ast: ParseNode) -> str:
        table_name = self._cap(ast.value)
        condition_nodes = [c for c in ast.children if c.node_type == 'CONDITION']
        update_attr = next((c for c in ast.children if c.node_type == 'UPDATE_ATTR'), None)
        new_value_node = next((c for c in ast.children if c.node_type == 'NEW_VALUE'), None)
        update_col = update_attr.value if update_attr else None
        if update_col is None and condition_nodes:
            update_col = condition_nodes[0].children[0].value
        if new_value_node is None:
            raise ValueError("Missing NEW_VALUE in UPDATE AST")
        new_value = new_value_node.value
        update_col = self._cap(update_col)
        col_type = self._infer_type(str(new_value))
        where_clause = f" {self._build_where(condition_nodes, ast.value)}" if condition_nodes else ''
        return f"UPDATE {table_name} SET {update_col} = {self._fmt(str(new_value), col_type)}{where_clause};"

    def _delete(self, ast: ParseNode) -> str:
        table_name = self._cap(ast.value)
        where_nodes = [c for c in ast.children if c.node_type == 'CONDITION']
        if where_nodes:
            return f"DELETE FROM {table_name} {self._build_where(where_nodes, ast.value)};"
        return f"DELETE FROM {table_name};"

    def _create(self, ast: ParseNode) -> str:
        table_name = self._cap(ast.value)
        col_defs: list[str] = []
        for child in ast.children:
            if child.node_type == 'COL_DEF':
                col_name = self._cap(child.value)
                col_type = child.children[0].value
                col_defs.append(f"{col_name} {COL_TYPE_SQL[col_type]}")
        return f"CREATE TABLE {table_name} ({', '.join(col_defs)});"

    def _alter_add(self, ast: ParseNode) -> str:
        table_name = self._cap(ast.value)
        col_def = ast.children[0]
        col_name = self._cap(col_def.value)
        col_type = col_def.children[0].value
        return f"ALTER TABLE {table_name} ADD {col_name} {COL_TYPE_SQL[col_type]};"

    def _alter_drop(self, ast: ParseNode) -> str:
        table_name = self._cap(ast.value)
        col_name = self._cap(ast.children[0].value)
        return f"ALTER TABLE {table_name} DROP COLUMN {col_name};"

    def _alter_rename(self, ast: ParseNode) -> str:
        table_name = self._cap(ast.value)
        old_col = self._cap(ast.children[0].value)
        new_col = self._cap(ast.children[1].value)
        return f"ALTER TABLE {table_name} RENAME COLUMN {old_col} TO {new_col};"

    def _drop(self, ast: ParseNode) -> str:
        table_name = self._cap(ast.value)
        return f"DROP TABLE {table_name};"

    def _truncate(self, ast: ParseNode) -> str:
        table_name = self._cap(ast.value)
        return f"TRUNCATE TABLE {table_name};"
