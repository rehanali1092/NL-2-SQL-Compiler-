from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, auto
from typing import TYPE_CHECKING
import json
import os

from lexer.synonyms import SYNONYMS
from utils.errors import LexicalError


class TokenType(Enum):
    ACTION_SELECT = auto()
    ACTION_INSERT = auto()
    ACTION_UPDATE = auto()
    ACTION_DELETE = auto()
    ACTION_CREATE = auto()
    ACTION_ALTER_ADD = auto()
    ACTION_ALTER_DROP = auto()
    ACTION_ALTER_RENAME = auto()
    ACTION_DROP = auto()
    ACTION_TRUNC = auto()
    ENTITY = auto()
    ATTRIBUTE = auto()
    OPERATOR = auto()
    VALUE_NUM = auto()
    VALUE_STR = auto()
    LOGICAL = auto()
    WHERE_KW = auto()
    AGG_FUNC = auto()
    GROUP_KW = auto()
    SORT_KW = auto()
    DIRECTION = auto()
    BY_KW = auto()
    NAMED_KW = auto()
    WITH_KW = auto()
    TO_KW = auto()
    SET_KW = auto()
    COL_TYPE = auto()
    TABLE_KW = auto()
    FILLER = auto()
    UNKNOWN = auto()
    EOF = auto()


@dataclass
class Token:
    type: TokenType
    value: str
    raw: str
    position: int


class Tokenizer:
    def __init__(self) -> None:
        schema_path = os.path.join(os.path.dirname(__file__), '..', 'schema.json')
        with open(schema_path) as f:
            self._schema = json.load(f)
        self._tables = set(self._schema['tables'].keys())
        self._columns: set[str] = set()
        for tbl in self._schema['tables'].values():
            self._columns.update(tbl['columns'].keys())

    def tokenize(self, input_str: str) -> list[Token]:
        cleaned = input_str.strip()
        if not cleaned:
            raise LexicalError("Input cannot be empty.")

        raw_words = cleaned.split()
        words = [w.lower() for w in raw_words]
        tokens: list[Token] = []
        i = 0
        while i < len(words):
            phrase = None
            canonical = None
            phrase_length = 0

            for length in range(4, 0, -1):
                if i + length <= len(words):
                    candidate = " ".join(words[i:i+length])
                    if candidate in SYNONYMS:
                        phrase = candidate
                        canonical = SYNONYMS[candidate]
                        phrase_length = length
                        break

            if phrase is not None:
                if canonical is None:
                    i += phrase_length
                    continue
                token_type = self._canonical_to_type(canonical)
                raw_phrase = " ".join(raw_words[i:i+phrase_length])
                tokens.append(Token(type=token_type, value=canonical, raw=raw_phrase, position=i))
                i += phrase_length
                continue

            word = words[i]
            raw_word = raw_words[i]
            if word in self._tables:
                tokens.append(Token(type=TokenType.ENTITY, value=word, raw=raw_word, position=i))
            elif word in self._columns:
                tokens.append(Token(type=TokenType.ATTRIBUTE, value=word, raw=raw_word, position=i))
            elif self._is_numeric(word):
                tokens.append(Token(type=TokenType.VALUE_NUM, value=word, raw=raw_word, position=i))
            else:
                tokens.append(Token(type=TokenType.VALUE_STR, value=raw_word, raw=raw_word, position=i))
            i += 1

        tokens.append(Token(type=TokenType.EOF, value="EOF", raw="", position=len(words)))
        return tokens

    def _is_numeric(self, word: str) -> bool:
        try:
            float(word)
            return True
        except ValueError:
            return False

    def _canonical_to_type(self, canonical: str) -> TokenType:
        mapping = {
            "SHOW": TokenType.ACTION_SELECT,
            "INSERT": TokenType.ACTION_INSERT,
            "UPDATE": TokenType.ACTION_UPDATE,
            "DELETE": TokenType.ACTION_DELETE,
            "CREATE_TABLE": TokenType.ACTION_CREATE,
            "ALTER_ADD": TokenType.ACTION_ALTER_ADD,
            "ALTER_DROP": TokenType.ACTION_ALTER_DROP,
            "ALTER_RENAME": TokenType.ACTION_ALTER_RENAME,
            "DROP_TABLE": TokenType.ACTION_DROP,
            "TRUNCATE_TABLE": TokenType.ACTION_TRUNC,
            "GT": TokenType.OPERATOR,
            "LT": TokenType.OPERATOR,
            "EQ": TokenType.OPERATOR,
            "GTE": TokenType.OPERATOR,
            "LTE": TokenType.OPERATOR,
            "NEQ": TokenType.OPERATOR,
            "AND": TokenType.LOGICAL,
            "OR": TokenType.LOGICAL,
            "WHERE_KW": TokenType.WHERE_KW,
            "SORT_KW": TokenType.SORT_KW,
            "BY_KW": TokenType.BY_KW,
            "ASC": TokenType.DIRECTION,
            "DESC": TokenType.DIRECTION,
            "NAMED_KW": TokenType.NAMED_KW,
            "WITH_KW": TokenType.WITH_KW,
            "TO_KW": TokenType.TO_KW,
            "SET_KW": TokenType.SET_KW,
            "COUNT": TokenType.AGG_FUNC,
            "SUM": TokenType.AGG_FUNC,
            "AVG": TokenType.AGG_FUNC,
            "MAX": TokenType.AGG_FUNC,
            "MIN": TokenType.AGG_FUNC,
            "GROUP_BY": TokenType.GROUP_KW,
            "INT": TokenType.COL_TYPE,
            "VARCHAR": TokenType.COL_TYPE,
            "FLOAT": TokenType.COL_TYPE,
            "AGE": TokenType.ATTRIBUTE,
            "TABLE_KW": TokenType.TABLE_KW,
        }
        if canonical not in mapping:
            raise LexicalError(f"Unknown canonical token: '{canonical}'")
        return mapping[canonical]
