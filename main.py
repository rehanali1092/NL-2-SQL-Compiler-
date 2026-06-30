from __future__ import annotations

import sqlite3
from lexer.tokenizer       import Tokenizer
from parser.grammar        import Parser
from semantic.analyzer     import SemanticAnalyzer
from optimizer.optimizer   import optimize, Condition
from codegen.sql_generator import SQLGenerator
from history.history_manager import HistoryManager
from utils.error_reporter  import lexical_error, parse_error, semantic_error
from utils.errors          import LexicalError, ParseError, SemanticError
from rich.console          import Console
from rich.panel            import Panel
from rich.table            import Table

_console = Console()
_db_path = "student_data.db"
_conn = None


def compile_query(nl_input: str) -> str:
    tokens = Tokenizer().tokenize(nl_input)
    ast = Parser(tokens).parse()
    SemanticAnalyzer().validate(ast)

    conditions = [
        Condition(
            attribute = c.children[0].value,
            operator  = c.children[1].value,
            value     = c.children[2].value,
            connector = c.value or ""
        )
        for c in ast.children
        if c.node_type == 'CONDITION'
    ]
    if conditions:
        optimized = optimize(conditions)
        non_conditions = [c for c in ast.children if c.node_type != 'CONDITION']
        from parser.parse_tree import ParseNode
        new_conditions = [
            ParseNode('CONDITION', cond.connector, [
                ParseNode('ATTRIBUTE', cond.attribute),
                ParseNode('OPERATOR',  cond.operator),
                ParseNode('VALUE',     cond.value),
            ])
            for cond in optimized
        ]
        ast.children = new_conditions + non_conditions

    sql = SQLGenerator().generate(ast)
    return sql


def execute_query(sql: str):
    """Execute SQL against the database and return results."""
    global _conn
    if _conn is None:
        raise RuntimeError("Database not connected.")
    
    try:
        cursor = _conn.cursor()
        _console.print(f"[dim]Executing: {sql}[/dim]")
        
        cursor.execute(sql)
        _conn.commit()
        
        if sql.strip().upper().startswith("SELECT"):
            rows = cursor.fetchall()
            cols = [description[0] for description in cursor.description] if cursor.description else []
            return cols, rows
        else:
            affected = cursor.rowcount
            return None, affected
    except sqlite3.Error as e:
        _console.print(f"[red]Database error: {e}[/red]")
        raise RuntimeError(f"Database error: {e}")


def display_results(cols, rows):
    """Display query results in a formatted table."""
    if cols is None:
        _console.print(f"[green]✓ Query executed. Rows affected: {rows}[/green]")
        return
    
    if not rows:
        _console.print("[yellow]No results.[/yellow]")
        return
    
    table = Table(title="Query Results")
    for col in cols:
        table.add_column(col, style="cyan")
    for row in rows:
        table.add_row(*[str(v) for v in row])
    _console.print(table)


def init_db():
    """Initialize the SQLite database."""
    global _conn
    _conn = sqlite3.connect(_db_path)
    _console.print(f"[dim]Database: {_db_path}[/dim]")


def main() -> None:
    init_db()
    history = HistoryManager()
    _console.print(Panel(
        "[bold white]Natural Language → SQL Compiler + Executor[/bold white]\n"
        "[dim]Commands: :history  :quit[/dim]",
        border_style="blue"
    ))

    while True:
        try:
            nl = input("\n[>] ").strip()
        except (EOFError, KeyboardInterrupt):
            _console.print("\n[dim]Goodbye.[/dim]")
            break

        if not nl:
            continue
        if nl == ":quit":
            _console.print("[dim]Goodbye.[/dim]")
            break
        if nl == ":history":
            history.print_all()
            continue

        try:
            sql = compile_query(nl)
            _console.print(f"[bold green]SQL:[/bold green] {sql}")
            
            cols, rows = execute_query(sql)
            display_results(cols, rows)
            
            history.save(nl, sql)
        except LexicalError as e:
            lexical_error(str(e))
        except ParseError as e:
            parse_error(str(e))
        except SemanticError as e:
            semantic_error(str(e))
        except Exception as e:
            _console.print(f"[red]Error:[/red] {e}")

    _conn.close()
    history.close()


if __name__ == "__main__":
    main()
