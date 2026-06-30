from __future__ import annotations

class LexicalError(Exception):
    def __init__(self, message: str, position: int = -1) -> None:
        self.position = position
        super().__init__(message)

class ParseError(Exception):
    # NOTE: Named ParseError NOT SyntaxError to avoid
    # conflict with Python 3.14 built-in SyntaxError
    def __init__(self, message: str, token=None) -> None:
        self.token = token
        super().__init__(message)

class SemanticError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
