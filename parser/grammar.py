from __future__ import annotations

from parser.parse_tree import ParseNode
from lexer.tokenizer import Token, TokenType
from utils.errors import ParseError


class Parser:
    def __init__(self, tokens: list[Token]) -> None:
        self.tokens = tokens
        self.pos = 0

    def current(self) -> Token:
        if self.pos >= len(self.tokens):
            return Token(TokenType.EOF, "EOF", "", len(self.tokens))
        return self.tokens[self.pos]

    def peek(self, offset: int = 1) -> Token:
        target = self.pos + offset
        if target >= len(self.tokens):
            return Token(TokenType.EOF, "EOF", "", len(self.tokens))
        return self.tokens[target]

    def consume(self, expected: TokenType) -> Token:
        current = self.current()
        if current.type == expected:
            self.pos += 1
            return current
        raise ParseError(
            f"Expected {expected.name}, got {current.type.name} ('{current.raw}')"
        )

    def parse(self) -> ParseNode:
        current = self.current()
        if current.type == TokenType.ACTION_SELECT:
            if self.peek().type == TokenType.AGG_FUNC:
                return self.parse_aggregate()
            return self.parse_select()
        if current.type == TokenType.AGG_FUNC:
            return self.parse_aggregate()
        if current.type == TokenType.ACTION_INSERT:
            return self.parse_insert()
        if current.type == TokenType.ACTION_UPDATE:
            return self.parse_update()
        if current.type == TokenType.ACTION_DELETE:
            return self.parse_delete()
        if current.type == TokenType.ACTION_CREATE:
            return self.parse_create()
        if current.type == TokenType.ACTION_ALTER_ADD:
            return self.parse_alter_add()
        if current.type == TokenType.ACTION_ALTER_DROP:
            return self.parse_alter_drop()
        if current.type == TokenType.ACTION_ALTER_RENAME:
            return self.parse_alter_rename()
        if current.type == TokenType.ACTION_DROP:
            return self.parse_drop()
        if current.type == TokenType.ACTION_TRUNC:
            return self.parse_truncate()
        raise ParseError("No valid action found in query.")

    def parse_select(self) -> ParseNode:
        self.consume(TokenType.ACTION_SELECT)
        table_token = self.consume(TokenType.ENTITY)
        node = ParseNode("SELECT", table_token.value)
        if self.current().type in {TokenType.WHERE_KW, TokenType.WITH_KW}:
            where_nodes = self.parse_where_clause()
            for child in where_nodes:
                node.add_child(child)
        if self.current().type == TokenType.SORT_KW:
            node.add_child(self.parse_sort_clause())
        return node

    def parse_aggregate(self) -> ParseNode:
        if self.current().type == TokenType.ACTION_SELECT:
            self.consume(TokenType.ACTION_SELECT)
        func_token = self.consume(TokenType.AGG_FUNC)
        if self.current().type == TokenType.ATTRIBUTE:
            attr_token = self.consume(TokenType.ATTRIBUTE)
            attr_value = attr_token.value
        else:
            if func_token.value == "COUNT":
                attr_value = "*"
            else:
                raise ParseError(
                    f"Expected ATTRIBUTE after AGG_FUNC '{func_token.raw}'. Got {self.current().type.name}."
                )
        while self.current().type in {
            TokenType.FILLER,
            TokenType.VALUE_STR,
            TokenType.NAMED_KW,
            TokenType.WITH_KW,
            TokenType.TABLE_KW,
        }:
            self.pos += 1
        if self.current().type == TokenType.ENTITY:
            table_token = self.consume(TokenType.ENTITY)
        else:
            table_token = Token(TokenType.ENTITY, "students", "students", self.pos)
        node = ParseNode("AGG", table_token.value)
        node.add_child(ParseNode("AGG_FUNC", func_token.value))
        node.add_child(ParseNode("ATTRIBUTE", attr_value))
        if self.current().type in {TokenType.WHERE_KW, TokenType.WITH_KW}:
            for child in self.parse_where_clause():
                node.add_child(child)
        if self.current().type == TokenType.GROUP_KW:
            node.add_child(self.parse_group_clause())
        if self.current().type in {TokenType.WHERE_KW, TokenType.WITH_KW}:
            for child in self.parse_where_clause():
                node.add_child(child)
        return node

    def parse_insert(self) -> ParseNode:
        self.consume(TokenType.ACTION_INSERT)
        if self.current().type == TokenType.ENTITY:
            table_token = self.consume(TokenType.ENTITY)
            table_name = table_token.value
        else:
            table_name = "students"
        node = ParseNode("INSERT", table_name)
        while self.current().type == TokenType.FILLER:
            self.pos += 1
        if self.current().type in {TokenType.NAMED_KW, TokenType.WITH_KW}:
            self.pos += 1
        else:
            raise ParseError(
                f"Expected NAMED_KW or WITH_KW, got {self.current().type.name}."
            )
        first_value = self.consume(TokenType.VALUE_STR)
        node.add_child(ParseNode("COL_VAL", "name", [ParseNode("VALUE", first_value.value)]))
        while True:
            while self.current().type in {TokenType.WITH_KW, TokenType.FILLER, TokenType.LOGICAL}:
                self.pos += 1
            if self.current().type != TokenType.ATTRIBUTE:
                break
            attr = self.consume(TokenType.ATTRIBUTE)
            if self.current().type not in {TokenType.VALUE_NUM, TokenType.VALUE_STR}:
                raise ParseError(
                    f"Expected VALUE after ATTRIBUTE '{attr.raw}'. Got {self.current().type.name}."
                )
            val = self.consume(self.current().type)
            node.add_child(ParseNode("COL_VAL", attr.value, [ParseNode("VALUE", val.value)]))
        return node

    def parse_update(self) -> ParseNode:
        self.consume(TokenType.ACTION_UPDATE)
        attr_token = self.consume(TokenType.ATTRIBUTE)
        while self.current().type == TokenType.FILLER:
            self.pos += 1
        if self.current().type == TokenType.ENTITY:
            table_token = self.consume(TokenType.ENTITY)
            table_name = table_token.value
        else:
            table_name = "students"
        node = ParseNode("UPDATE", table_name)
        node.add_child(ParseNode("UPDATE_ATTR", attr_token.value))
        if self.current().type in {TokenType.WHERE_KW, TokenType.WITH_KW}:
            for child in self.parse_where_clause():
                node.add_child(child)
        elif self.current().type == TokenType.NAMED_KW:
            self.pos += 1
            name_token = self.consume(TokenType.VALUE_STR)
            node.add_child(ParseNode("CONDITION", None, [
                ParseNode("ATTRIBUTE", "Name"),
                ParseNode("OPERATOR", "="),
                ParseNode("VALUE", name_token.value),
            ]))
        elif self.current().type == TokenType.VALUE_STR and self.peek().type == TokenType.TO_KW:
            name_token = self.consume(TokenType.VALUE_STR)
            node.add_child(ParseNode("CONDITION", None, [
                ParseNode("ATTRIBUTE", "Name"),
                ParseNode("OPERATOR", "="),
                ParseNode("VALUE", name_token.value),
            ]))
        self.consume(TokenType.TO_KW)
        if self.current().type not in {TokenType.VALUE_NUM, TokenType.VALUE_STR}:
            raise ParseError(
                f"Expected VALUE after TO_KW at position {self.pos}."
            )
        new_val = self.consume(self.current().type)
        node.add_child(ParseNode("NEW_VALUE", new_val.value))
        return node

    def parse_delete(self) -> ParseNode:
        self.consume(TokenType.ACTION_DELETE)
        if self.current().type == TokenType.ENTITY:
            table_token = self.consume(TokenType.ENTITY)
            table_name = table_token.value
        else:
            table_name = "students"
        node = ParseNode("DELETE", table_name)
        if self.current().type in {TokenType.WHERE_KW, TokenType.WITH_KW}:
            for child in self.parse_where_clause():
                node.add_child(child)
        elif self.current().type == TokenType.NAMED_KW:
            self.pos += 1
            name_token = self.consume(TokenType.VALUE_STR)
            node.add_child(ParseNode("CONDITION", None, [
                ParseNode("ATTRIBUTE", "Name"),
                ParseNode("OPERATOR", "="),
                ParseNode("VALUE", name_token.value),
            ]))
        elif self.current().type == TokenType.VALUE_STR:
            name_token = self.consume(TokenType.VALUE_STR)
            node.add_child(ParseNode("CONDITION", None, [
                ParseNode("ATTRIBUTE", "Name"),
                ParseNode("OPERATOR", "="),
                ParseNode("VALUE", name_token.value),
            ]))
        return node

    def parse_create(self) -> ParseNode:
        self.consume(TokenType.ACTION_CREATE)
        if self.current().type == TokenType.TABLE_KW:
            self.pos += 1
        if self.current().type == TokenType.NAMED_KW:
            self.pos += 1
        name_token = self.current()
        if name_token.type in {TokenType.ENTITY, TokenType.VALUE_STR}:
            self.pos += 1
        else:
            raise ParseError(
                f"Expected ENTITY or VALUE_STR for table name. Got {name_token.type.name}."
            )
        node = ParseNode("CREATE", name_token.value)
        if self.current().type == TokenType.WITH_KW:
            self.pos += 1
        while True:
            while self.current().type in {TokenType.FILLER, TokenType.WITH_KW, TokenType.LOGICAL}:
                self.pos += 1
            if self.current().type not in {TokenType.ATTRIBUTE, TokenType.VALUE_STR}:
                break
            col_name = self.consume(self.current().type)
            col_type = self.consume(TokenType.COL_TYPE)
            node.add_child(
                ParseNode("COL_DEF", col_name.value, [ParseNode("COL_TYPE", col_type.value)])
            )
        return node

    def parse_alter_add(self) -> ParseNode:
        self.consume(TokenType.ACTION_ALTER_ADD)
        table_name = None
        col_name = None
        col_type = 'VARCHAR'
        while self.current().type in {TokenType.FILLER, TokenType.NAMED_KW, TokenType.WITH_KW, TokenType.TABLE_KW}:
            self.pos += 1
        if self.current().type == TokenType.ENTITY:
            table_name = self.consume(TokenType.ENTITY).value
            while self.current().type in {TokenType.FILLER, TokenType.NAMED_KW, TokenType.WITH_KW, TokenType.TABLE_KW, TokenType.TO_KW}:
                self.pos += 1
            if self.current().type in {TokenType.ATTRIBUTE, TokenType.VALUE_STR}:
                col_name = self.consume(self.current().type).value
        else:
            if self.current().type in {TokenType.ATTRIBUTE, TokenType.VALUE_STR}:
                col_name = self.consume(self.current().type).value
            while self.current().type in {TokenType.FILLER, TokenType.NAMED_KW, TokenType.WITH_KW, TokenType.TABLE_KW, TokenType.TO_KW}:
                self.pos += 1
            if self.current().type == TokenType.ENTITY:
                table_name = self.consume(TokenType.ENTITY).value
        if self.current().type == TokenType.COL_TYPE:
            col_type = self.consume(TokenType.COL_TYPE).value
        if table_name is None or col_name is None:
            raise ParseError(
                f"Could not parse ALTER ADD statement properly. Got {self.current().type.name}."
            )
        return ParseNode(
            "ALTER_ADD",
            table_name,
            [ParseNode("COL_DEF", col_name, [ParseNode("COL_TYPE", col_type)])],
        )

    def parse_alter_drop(self) -> ParseNode:
        self.consume(TokenType.ACTION_ALTER_DROP)
        table_name = None
        col_name = None
        while self.current().type in {TokenType.FILLER, TokenType.NAMED_KW, TokenType.WITH_KW, TokenType.TABLE_KW, TokenType.TO_KW}:
            self.pos += 1
        if self.current().type == TokenType.ENTITY:
            table_name = self.consume(TokenType.ENTITY).value
            while self.current().type in {TokenType.FILLER, TokenType.NAMED_KW, TokenType.WITH_KW, TokenType.TABLE_KW, TokenType.TO_KW}:
                self.pos += 1
            if self.current().type in {TokenType.ATTRIBUTE, TokenType.VALUE_STR}:
                col_name = self.consume(self.current().type).value
        else:
            if self.current().type in {TokenType.ATTRIBUTE, TokenType.VALUE_STR}:
                col_name = self.consume(self.current().type).value
            while self.current().type in {TokenType.FILLER, TokenType.NAMED_KW, TokenType.WITH_KW, TokenType.TABLE_KW, TokenType.TO_KW}:
                self.pos += 1
            if self.current().type == TokenType.ENTITY:
                table_name = self.consume(TokenType.ENTITY).value
        if table_name is None or col_name is None:
            raise ParseError(
                f"Could not parse ALTER DROP statement properly. Got {self.current().type.name}."
            )
        return ParseNode(
            "ALTER_DROP",
            table_name,
            [ParseNode("COL_NAME", col_name)],
        )

    def parse_alter_rename(self) -> ParseNode:
        self.consume(TokenType.ACTION_ALTER_RENAME)
        old_name = None
        new_name = None
        table_name = None
        while self.current().type in {TokenType.FILLER, TokenType.NAMED_KW, TokenType.WITH_KW, TokenType.TABLE_KW}:
            self.pos += 1
        if self.current().type in {TokenType.ATTRIBUTE, TokenType.VALUE_STR}:
            old_name = self.consume(self.current().type).value
        if self.current().type == TokenType.TO_KW:
            self.pos += 1
        if self.current().type in {TokenType.ATTRIBUTE, TokenType.VALUE_STR}:
            new_name = self.consume(self.current().type).value
        while self.current().type in {TokenType.FILLER, TokenType.NAMED_KW, TokenType.WITH_KW, TokenType.TABLE_KW, TokenType.TO_KW}:
            self.pos += 1
        if self.current().type == TokenType.ENTITY:
            table_name = self.consume(TokenType.ENTITY).value
        if table_name is None or old_name is None or new_name is None:
            raise ParseError(
                f"Could not parse ALTER RENAME statement properly. Got {self.current().type.name}."
            )
        return ParseNode(
            "ALTER_RENAME",
            table_name,
            [ParseNode("OLD_COL", old_name), ParseNode("NEW_COL", new_name)],
        )

    def parse_drop(self) -> ParseNode:
        self.consume(TokenType.ACTION_DROP)
        if self.current().type == TokenType.TABLE_KW:
            self.pos += 1
        if self.current().type in {TokenType.ENTITY, TokenType.VALUE_STR}:
            table_token = self.consume(self.current().type)
        else:
            raise ParseError(
                f"Expected ENTITY or VALUE_STR after ACTION_DROP. Got {self.current().type.name}."
            )
        return ParseNode("DROP", table_token.value)

    def parse_truncate(self) -> ParseNode:
        self.consume(TokenType.ACTION_TRUNC)
        if self.current().type == TokenType.TABLE_KW:
            self.pos += 1
        table_token = self.consume(TokenType.ENTITY)
        return ParseNode("TRUNCATE", table_token.value)

    def parse_where_clause(self) -> list[ParseNode]:
        if self.current().type == TokenType.WITH_KW:
            self.pos += 1
        elif self.current().type == TokenType.WHERE_KW:
            self.pos += 1
        else:
            raise ParseError(
                f"Expected WHERE_KW or WITH_KW, got {self.current().type.name}."
            )
        result: list[ParseNode] = []
        while True:
            cond = self.parse_condition()
            if self.current().type == TokenType.LOGICAL:
                connector = self.consume(TokenType.LOGICAL)
                cond.value = connector.value
                result.append(cond)
                continue
            result.append(cond)
            break
        return result

    def parse_condition(self) -> ParseNode:
        attr = self.consume(TokenType.ATTRIBUTE)
        if self.current().type != TokenType.OPERATOR:
            raise ParseError(
                f"Expected OPERATOR after ATTRIBUTE '{attr.raw}'. Got {self.current().type.name}."
            )
        op = self.consume(TokenType.OPERATOR)
        if self.current().type not in {TokenType.VALUE_NUM, TokenType.VALUE_STR}:
            raise ParseError(
                f"Expected VALUE after OPERATOR at position {self.pos}."
            )
        val = self.consume(self.current().type)
        return ParseNode(
            "CONDITION",
            None,
            [
                ParseNode("ATTRIBUTE", attr.value),
                ParseNode("OPERATOR", op.value),
                ParseNode("VALUE", val.value),
            ],
        )

    def parse_sort_clause(self) -> ParseNode:
        self.consume(TokenType.SORT_KW)
        if self.current().type == TokenType.BY_KW:
            self.pos += 1
        if self.current().type != TokenType.ATTRIBUTE:
            raise ParseError("Expected ATTRIBUTE after SORT_KW.")
        attr = self.consume(TokenType.ATTRIBUTE)
        direction = "ASC"
        if self.current().type == TokenType.DIRECTION:
            direction = self.consume(TokenType.DIRECTION).value
        return ParseNode("SORT", attr.value, [ParseNode("DIRECTION", direction)])

    def parse_group_clause(self) -> ParseNode:
        self.consume(TokenType.GROUP_KW)
        if self.current().type != TokenType.ATTRIBUTE:
            raise ParseError("Expected ATTRIBUTE after GROUP_KW.")
        attr = self.consume(TokenType.ATTRIBUTE)
        return ParseNode("GROUP_BY", attr.value)
