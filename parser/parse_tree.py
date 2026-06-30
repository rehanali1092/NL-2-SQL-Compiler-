from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ParseNode:
    node_type: str
    value: Any = None
    children: list[ParseNode] = field(default_factory=list)

    def add_child(self, child: ParseNode) -> None:
        self.children.append(child)

    def __repr__(self) -> str:
        return f"ParseNode({self.node_type!r}, {self.value!r}, {len(self.children)} children)"
