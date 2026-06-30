# NL-2-SQL Compiler: Complete Technical Walkthrough

**Project**: Natural Language to SQL Compiler (Python 3.14.4)  
**Analysis Date**: 2026-06-13  
**Total Test Cases**: 36 (parametrized pytest)

---

## 1. SYNONYM DICTIONARY

### Overview
The SYNONYMS dictionary in [lexer/synonyms.py](lexer/synonyms.py) contains 150+ mappings from natural language phrases to canonical tokens. The tokenizer uses **3-word → 2-word → 1-word phrase matching priority** (greedy longest match first).

### Complete Synonym Mapping Table

#### **DDL (Data Definition Language) Actions**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| create a table | CREATE_TABLE | ACTION_CREATE |
| make a table | CREATE_TABLE | ACTION_CREATE |
| create table | CREATE_TABLE | ACTION_CREATE |
| make table | CREATE_TABLE | ACTION_CREATE |
| define table | CREATE_TABLE | ACTION_CREATE |
| new table | CREATE_TABLE | ACTION_CREATE |
| drop the table | DROP_TABLE | ACTION_DROP |
| delete the table | DROP_TABLE | ACTION_DROP |
| remove the table | DROP_TABLE | ACTION_DROP |
| drop table | DROP_TABLE | ACTION_DROP |
| delete table | DROP_TABLE | ACTION_DROP |
| remove table | DROP_TABLE | ACTION_DROP |
| destroy table | DROP_TABLE | ACTION_DROP |
| drop the | DROP_TABLE | ACTION_DROP |
| remove the | DROP_TABLE | ACTION_DROP |
| truncate table | TRUNCATE_TABLE | ACTION_TRUNC |
| clear table | TRUNCATE_TABLE | ACTION_TRUNC |
| clear the table | TRUNCATE_TABLE | ACTION_TRUNC |
| clear the | TRUNCATE_TABLE | ACTION_TRUNC |
| empty table | TRUNCATE_TABLE | ACTION_TRUNC |
| empty the table | TRUNCATE_TABLE | ACTION_TRUNC |
| empty the | TRUNCATE_TABLE | ACTION_TRUNC |
| wipe table | TRUNCATE_TABLE | ACTION_TRUNC |
| wipe the table | TRUNCATE_TABLE | ACTION_TRUNC |
| wipe the | TRUNCATE_TABLE | ACTION_TRUNC |
| truncate the table | TRUNCATE_TABLE | ACTION_TRUNC |
| truncate the | TRUNCATE_TABLE | ACTION_TRUNC |

#### **DDL Alter Actions**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| add a column | ALTER_ADD | ACTION_ALTER_ADD |
| add a field | ALTER_ADD | ACTION_ALTER_ADD |
| add column | ALTER_ADD | ACTION_ALTER_ADD |
| add field | ALTER_ADD | ACTION_ALTER_ADD |
| drop column | ALTER_DROP | ACTION_ALTER_DROP |
| drop the column | ALTER_DROP | ACTION_ALTER_DROP |
| remove the column | ALTER_DROP | ACTION_ALTER_DROP |
| remove column | ALTER_DROP | ACTION_ALTER_DROP |
| delete column | ALTER_DROP | ACTION_ALTER_DROP |
| rename the column | ALTER_RENAME | ACTION_ALTER_RENAME |
| rename column | ALTER_RENAME | ACTION_ALTER_RENAME |
| rename table | ALTER_RENAME | ACTION_ALTER_RENAME |

#### **DML Actions**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| show | SHOW | ACTION_SELECT |
| display | SHOW | ACTION_SELECT |
| list | SHOW | ACTION_SELECT |
| get | SHOW | ACTION_SELECT |
| fetch | SHOW | ACTION_SELECT |
| find | SHOW | ACTION_SELECT |
| retrieve | SHOW | ACTION_SELECT |
| print | SHOW | ACTION_SELECT |
| add | INSERT | ACTION_INSERT |
| insert | INSERT | ACTION_INSERT |
| register | INSERT | ACTION_INSERT |
| put | INSERT | ACTION_INSERT |
| update | UPDATE | ACTION_UPDATE |
| change | UPDATE | ACTION_UPDATE |
| modify | UPDATE | ACTION_UPDATE |
| edit | UPDATE | ACTION_UPDATE |
| correct | UPDATE | ACTION_UPDATE |
| delete | DELETE | ACTION_DELETE |
| remove | DELETE | ACTION_DELETE |
| erase | DELETE | ACTION_DELETE |
| wipe | DELETE | ACTION_DELETE |
| create | CREATE_TABLE | ACTION_CREATE |
| make | CREATE_TABLE | ACTION_CREATE |

#### **Comparison Operators (Multi-word)**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| greater than | GT | OPERATOR |
| more than | GT | OPERATOR |
| is greater than | GT | OPERATOR |
| less than | LT | OPERATOR |
| fewer than | LT | OPERATOR |
| is less than | LT | OPERATOR |
| equal to | EQ | OPERATOR |
| same as | EQ | OPERATOR |
| is equal to | EQ | OPERATOR |
| not equal | NEQ | OPERATOR |
| not equal to | NEQ | OPERATOR |
| is not equal to | NEQ | OPERATOR |
| different from | NEQ | OPERATOR |
| at least | GTE | OPERATOR |
| not less than | GTE | OPERATOR |
| at most | LTE | OPERATOR |
| not more than | LTE | OPERATOR |

#### **Comparison Operators (Single-word)**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| greater | GT | OPERATOR |
| above | GT | OPERATOR |
| over | GT | OPERATOR |
| exceeds | GT | OPERATOR |
| less | LT | OPERATOR |
| below | LT | OPERATOR |
| under | LT | OPERATOR |
| equal | EQ | OPERATOR |
| equals | EQ | OPERATOR |
| minimum | GTE | OPERATOR |
| maximum | LTE | OPERATOR |
| not | NEQ | OPERATOR |

#### **Logical Connectors**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| and | AND | LOGICAL |
| also | AND | LOGICAL |
| or | OR | LOGICAL |
| either | OR | LOGICAL |

#### **WHERE Clause Triggers**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| where | WHERE_KW | WHERE_KW |
| whose | WHERE_KW | WHERE_KW |
| having | WHERE_KW | WHERE_KW |

#### **Aggregate Functions (Multi-word)**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| how many | COUNT | AGG_FUNC |
| number of | COUNT | AGG_FUNC |
| total number | COUNT | AGG_FUNC |
| add up | SUM | AGG_FUNC |
| sum of | SUM | AGG_FUNC |
| average of | AVG | AGG_FUNC |
| what is the total | SUM | AGG_FUNC |
| what's the total | SUM | AGG_FUNC |

#### **Aggregate Functions (Single-word)**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| count | COUNT | AGG_FUNC |
| sum | SUM | AGG_FUNC |
| total | SUM | AGG_FUNC |
| average | AVG | AGG_FUNC |
| avg | AVG | AGG_FUNC |
| mean | AVG | AGG_FUNC |
| max | MAX | AGG_FUNC |
| highest | MAX | AGG_FUNC |
| largest | MAX | AGG_FUNC |
| greatest | MAX | AGG_FUNC |
| min | MIN | AGG_FUNC |
| lowest | MIN | AGG_FUNC |
| smallest | MIN | AGG_FUNC |

#### **GROUP BY**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| group by | GROUP_BY | GROUP_KW |
| grouped by | GROUP_BY | GROUP_KW |
| for each | GROUP_BY | GROUP_KW |
| per | GROUP_BY | GROUP_KW |

#### **SORT/ORDER BY (Multi-word)**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| sorted by | SORT_KW | SORT_KW |
| ordered by | SORT_KW | SORT_KW |
| order by | SORT_KW | SORT_KW |
| sort by | SORT_KW | SORT_KW |
| highest first | DESC | DIRECTION |
| lowest first | ASC | DIRECTION |

#### **SORT/ORDER BY (Single-word)**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| sorted | SORT_KW | SORT_KW |
| ordered | SORT_KW | SORT_KW |
| order | SORT_KW | SORT_KW |
| sort | SORT_KW | SORT_KW |
| ascending | ASC | DIRECTION |
| asc | ASC | DIRECTION |
| descending | DESC | DIRECTION |
| desc | DESC | DIRECTION |
| by | BY_KW | BY_KW |

#### **Helper Keywords**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| named | NAMED_KW | NAMED_KW |
| with | WITH_KW | WITH_KW |
| to | TO_KW | TO_KW |
| as | TO_KW | TO_KW |
| set | SET_KW | SET_KW |
| table | TABLE_KW | TABLE_KW |

#### **Column Type Mappings**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| integer | INT | COL_TYPE |
| int | INT | COL_TYPE |
| number | INT | COL_TYPE |
| text | VARCHAR | COL_TYPE |
| string | VARCHAR | COL_TYPE |
| varchar | VARCHAR | COL_TYPE |
| decimal | FLOAT | COL_TYPE |
| float | FLOAT | COL_TYPE |
| real | FLOAT | COL_TYPE |

#### **Filler Words (Mapped to None)**

| Word/Phrase | Canonical Token | Final TokenType |
|---|---|---|
| the | None | FILLER |
| a | None | FILLER |
| an | None | FILLER |
| from | None | FILLER |
| for | None | FILLER |
| than | None | FILLER |
| please | None | FILLER |
| me | None | FILLER |
| all | None | FILLER |
| new | None | FILLER |

### Why None-mapped Words?

Words mapped to `None` are **silently skipped** during tokenization. This handles natural language constructs that don't carry semantic meaning:
- Articles: `the`, `a`, `an`
- Prepositions: `from`, `for`, `than`
- Polite fillers: `please`, `me`
- Modifiers: `all`, `new` (contextually redundant)

**Example**: "Show the students from the table" → tokens skip `the` and `from`, yielding [SHOW, ENTITY(students), TABLE_KW] conceptually.

### 3-Word → 2-Word → 1-Word Matching Priority

**Priority Algorithm** (in tokenizer.tokenize()):

```python
for length in range(4, 0, -1):  # Try 4, 3, 2, 1 words
    if i + length <= len(words):
        candidate = " ".join(words[i:i+length])
        if candidate in SYNONYMS:
            # Found match — use this length, stop searching
            phrase = candidate
            canonical = SYNONYMS[candidate]
            phrase_length = length
            break
```

**Example Why This Matters**:

Query: "Show students with age greater than 22"

| Phrase at Position | 1-word Fallback | 2-word Match | 3-word Match | **Winner** | Reason |
|---|---|---|---|---|---|
| "greater" | GT | — | — | GT (1) | No 2/3-word match |
| "greater than" | GT (if only word 1 matched) | GT (2) | — | GT (2) | 2-word beats 1-word |
| "is greater than" | IS (not in SYNONYMS) | — | GT (3) | GT (3) | 3-word beats 2-word |

**Critical Case**: "is greater than 22"
- Position 0: candidate = "is greater than" → matches 3-word phrase → **consumes 3 tokens**
- If fallback to 1-word: "is" → **not in SYNONYMS** → becomes VALUE_STR → **WRONG**

This greedy strategy ensures natural multi-word phrases like "is greater than" are recognized as single operators, not split into VALUE_STR + operator + number.

---

## 2. LEXER

### Tokenizer Architecture

The [lexer/tokenizer.py](lexer/tokenizer.py) `Tokenizer.tokenize()` method converts raw NL input into typed tokens.

**Key Data Loaded**:
- `SYNONYMS` dict from [lexer/synonyms.py](lexer/synonyms.py)
- `schema.json` tables: `{students: {columns, aliases}}`
- Extracted sets: `self._tables`, `self._columns`

### Tokenize() Step-by-Step

```python
def tokenize(self, input_str: str) -> list[Token]:
    # 1. Validate input
    cleaned = input_str.strip()
    if not cleaned:
        raise LexicalError("Input cannot be empty.")
    
    # 2. Prepare word arrays
    raw_words = cleaned.split()  # Original casing
    words = [w.lower() for w in raw_words]  # Lowercase for matching
    tokens: list[Token] = []
    i = 0
    
    # 3. Main loop: process each word
    while i < len(words):
        # 3a. Try phrase matching (4, 3, 2, 1 word)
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
            # 3b. Synonym matched
            if canonical is None:
                # Filler word — skip
                i += phrase_length
                continue
            
            # Convert to TokenType
            token_type = self._canonical_to_type(canonical)
            raw_phrase = " ".join(raw_words[i:i+phrase_length])
            tokens.append(Token(
                type=token_type,
                value=canonical,
                raw=raw_phrase,
                position=i
            ))
            i += phrase_length
            continue
        
        # 3c. Not in SYNONYMS — check schema
        word = words[i]
        raw_word = raw_words[i]
        
        if word in self._tables:
            tokens.append(Token(TokenType.ENTITY, word, raw_word, i))
        elif word in self._columns:
            tokens.append(Token(TokenType.ATTRIBUTE, word, raw_word, i))
        elif self._is_numeric(word):
            tokens.append(Token(TokenType.VALUE_NUM, word, raw_word, i))
        else:
            # Unknown — still create token (no error raised here)
            tokens.append(Token(TokenType.VALUE_STR, raw_word, raw_word, i))
        
        i += 1
    
    # 4. Append EOF
    tokens.append(Token(TokenType.EOF, "EOF", "", len(words)))
    return tokens
```

### Decision Logic for Unsynonymized Words

**For any word NOT in SYNONYMS**:

1. **Check if it's a table name** (from schema.json):
   - If `word.lower() in self._tables` → `TokenType.ENTITY`
   - Example: "students" → ENTITY

2. **Check if it's a column name** (from schema.json):
   - If `word.lower() in self._columns` → `TokenType.ATTRIBUTE`
   - Example: "cgpa" → ATTRIBUTE

3. **Check if it's numeric** (`_is_numeric()`):
   - Attempts `float(word)` conversion
   - If successful → `TokenType.VALUE_NUM`
   - Example: "3.5", "22" → VALUE_NUM

4. **Fallback to string value**:
   - If none of the above → `TokenType.VALUE_STR`
   - Example: "Ali", "Sara" → VALUE_STR

### Schema.json Usage

```json
{
  "tables": {
    "students": {
      "columns": {
        "studentid": "INT",
        "name": "VARCHAR",
        "age": "INT",
        "cgpa": "FLOAT",
        "semester": "INT"
      },
      "aliases": {
        "grade": "cgpa",
        "gpa": "cgpa",
        "id": "studentid",
        "student name": "name",
        "full name": "name",
        "student age": "age"
      }
    }
  }
}
```

**During tokenization**:
- `self._tables = {'students'}`
- `self._columns = {'studentid', 'name', 'age', 'cgpa', 'semester'}`
- Aliases are **NOT** used in lexer; they're handled in semantic analyzer's `resolve_column()`.

### Real Test Case: Query Tokenization

**Input**: `"Show students whose CGPA greater than 3"`

**Expected Output**:

| Position | Raw Word | Lowercase | Match Type | Canonical | TokenType | Token Value | Token Raw |
|---|---|---|---|---|---|---|---|
| 0 | Show | show | SYNONYM (1) | SHOW | ACTION_SELECT | SHOW | Show |
| 1 | students | students | ENTITY | — | ENTITY | students | students |
| 2 | whose | whose | SYNONYM (1) | WHERE_KW | WHERE_KW | WHERE_KW | whose |
| 3 | CGPA | cgpa | ATTRIBUTE | — | ATTRIBUTE | cgpa | CGPA |
| 4 | greater | greater | SYNONYM (1) | GT | OPERATOR | GT | greater |
| 5 | than | than | SYNONYM (1) | None | — (skip) | — | — |
| 6 | 3 | 3 | VALUE_NUM | — | VALUE_NUM | 3 | 3 |
| EOF | — | — | — | — | EOF | EOF | — |

**Final Token List**:
```
[
  Token(ACTION_SELECT, "SHOW", "Show", 0),
  Token(ENTITY, "students", "students", 1),
  Token(WHERE_KW, "WHERE_KW", "whose", 2),
  Token(ATTRIBUTE, "cgpa", "CGPA", 3),
  Token(OPERATOR, "GT", "greater", 4),
  Token(VALUE_NUM, "3", "3", 6),  # Position 5 skipped (filler)
  Token(EOF, "EOF", "", 7)
]
```

### LexicalError Example

**Trigger**: Empty input

```python
input_str = ""
cleaned = input_str.strip()  # → ""
if not cleaned:
    raise LexicalError("Input cannot be empty.")
```

**Error Raised**:
```
LexicalError: "Input cannot be empty."
```

**Note**: The current implementation does NOT raise `LexicalError` for unknown tokens (e.g., "xyz123"). Instead, unknown tokens default to `VALUE_STR`. This is a design choice—the parser later rejects invalid sequences.

---

## 3. PARSER

### Parser Architecture

The [parser/grammar.py](parser/grammar.py) `Parser` class consumes tokens and builds a ParseNode AST.

**11 Parse Methods** (dispatch in `parse()`):
1. `parse_select()` — SELECT queries
2. `parse_aggregate()` — COUNT/SUM/AVG/MAX/MIN queries
3. `parse_insert()` — INSERT queries
4. `parse_update()` — UPDATE queries
5. `parse_delete()` — DELETE queries
6. `parse_create()` — CREATE TABLE queries
7. `parse_alter_add()` — ALTER ADD COLUMN
8. `parse_alter_drop()` — ALTER DROP COLUMN
9. `parse_alter_rename()` — ALTER RENAME COLUMN
10. `parse_drop()` — DROP TABLE
11. `parse_truncate()` — TRUNCATE TABLE

### 1. parse_select()

**Token Sequence Expected**:
```
ACTION_SELECT ENTITY [WHERE_KW/WITH_KW ...conditions] [SORT_KW ...]
```

**Consume Calls**:
```python
self.consume(TokenType.ACTION_SELECT)  # "Show"
table_token = self.consume(TokenType.ENTITY)  # "students"
```

**ParseNode Structure**:
```
SELECT (node_type)
├─ value: "students" (table name)
├─ children[0]: CONDITION
│  ├─ value: None or connector ("AND"/"OR")
│  └─ children: [ATTRIBUTE, OPERATOR, VALUE]
└─ children[1]: SORT (optional)
   ├─ value: column name
   └─ children[0]: DIRECTION
```

**Example for "Show students whose CGPA greater than 3"**:
```
ParseNode(
  node_type='SELECT',
  value='students',
  children=[
    ParseNode(
      node_type='CONDITION',
      value=None,
      children=[
        ParseNode('ATTRIBUTE', 'cgpa'),
        ParseNode('OPERATOR', 'GT'),
        ParseNode('VALUE', '3')
      ]
    )
  ]
)
```

### 2. parse_aggregate()

**Token Sequence Expected**:
```
[ACTION_SELECT] AGG_FUNC [ATTRIBUTE] ...skip... ENTITY [WHERE_KW ...conditions] [GROUP_KW ...] [WHERE_KW ...conditions]
```

**Consume Calls**:
```python
if self.current().type == TokenType.ACTION_SELECT:
    self.consume(TokenType.ACTION_SELECT)
func_token = self.consume(TokenType.AGG_FUNC)  # "COUNT"
if self.current().type == TokenType.ATTRIBUTE:
    attr_token = self.consume(TokenType.ATTRIBUTE)
# Special: COUNT(*) — if no ATTRIBUTE and func=="COUNT", attr_value = "*"
```

**ParseNode Structure**:
```
AGG (node_type)
├─ value: "students" (table name)
├─ children[0]: AGG_FUNC
│  └─ value: "COUNT"/"SUM"/"AVG"/"MAX"/"MIN"
├─ children[1]: ATTRIBUTE
│  └─ value: "*" or column name
├─ children[2..n]: CONDITION (optional, multiple)
└─ children[last]: GROUP_BY (optional)
   └─ value: column name
```

**Example for "Count students per semester where CGPA greater than 2.5"**:
```
ParseNode(
  node_type='AGG',
  value='students',
  children=[
    ParseNode('AGG_FUNC', 'COUNT'),
    ParseNode('ATTRIBUTE', '*'),
    ParseNode('CONDITION', 'AND', [
      ParseNode('ATTRIBUTE', 'cgpa'),
      ParseNode('OPERATOR', 'GT'),
      ParseNode('VALUE', '2.5')
    ]),
    ParseNode('GROUP_BY', 'semester')
  ]
)
```

### 3. parse_insert()

**Token Sequence Expected**:
```
ACTION_INSERT [ENTITY] [NAMED_KW/WITH_KW] VALUE_STR [ATTRIBUTE VALUE_NUM/VALUE_STR ...]
```

**Consume Calls**:
```python
self.consume(TokenType.ACTION_INSERT)
if self.current().type == TokenType.ENTITY:
    table_token = self.consume(TokenType.ENTITY)  # Optional
# Skip fillers
if self.current().type in {TokenType.NAMED_KW, TokenType.WITH_KW}:
    self.pos += 1  # Don't consume—just skip
else:
    raise ParseError(f"Expected NAMED_KW or WITH_KW, got {self.current().type.name}.")
first_value = self.consume(TokenType.VALUE_STR)  # Student name
# Loop: [ATTRIBUTE VALUE]+
while True:
    # Skip WITH_KW, FILLER, LOGICAL
    attr = self.consume(TokenType.ATTRIBUTE)
    val = self.consume(self.current().type)  # VALUE_NUM or VALUE_STR
```

**ParseNode Structure**:
```
INSERT (node_type)
├─ value: "students" (table name)
└─ children[0..n]: COL_VAL (one per column)
   ├─ value: column name
   └─ children[0]: VALUE
      └─ value: value
```

**Example for "Add student named Sara with age 20 and CGPA 3.8"**:
```
ParseNode(
  node_type='INSERT',
  value='students',
  children=[
    ParseNode('COL_VAL', 'name', [ParseNode('VALUE', 'Sara')]),
    ParseNode('COL_VAL', 'age', [ParseNode('VALUE', '20')]),
    ParseNode('COL_VAL', 'cgpa', [ParseNode('VALUE', '3.8')])
  ]
)
```

### 4. parse_update()

**Token Sequence Expected**:
```
ACTION_UPDATE ATTRIBUTE [ENTITY] [WHERE_KW ...conditions | NAMED_KW VALUE_STR | VALUE_STR TO_KW] TO_KW VALUE_NUM/VALUE_STR
```

**Consume Calls**:
```python
self.consume(TokenType.ACTION_UPDATE)
attr_token = self.consume(TokenType.ATTRIBUTE)  # Column to update
# Skip fillers
if self.current().type == TokenType.ENTITY:
    table_token = self.consume(TokenType.ENTITY)
if self.current().type in {TokenType.WHERE_KW, TokenType.WITH_KW}:
    # Parse WHERE clause
elif self.current().type == TokenType.NAMED_KW:
    # Named condition
    self.pos += 1
    name_token = self.consume(TokenType.VALUE_STR)
self.consume(TokenType.TO_KW)
new_val = self.consume(self.current().type)
```

**ParseNode Structure**:
```
UPDATE (node_type)
├─ value: "students" (table name)
├─ children[0]: UPDATE_ATTR
│  └─ value: column name
├─ children[1]: CONDITION (optional)
│  └─ children: [ATTRIBUTE, OPERATOR, VALUE]
└─ children[2]: NEW_VALUE
   └─ value: new value
```

**Example for "Update CGPA of student Ali to 3.9"**:
```
ParseNode(
  node_type='UPDATE',
  value='students',
  children=[
    ParseNode('UPDATE_ATTR', 'cgpa'),
    ParseNode('CONDITION', None, [
      ParseNode('ATTRIBUTE', 'name'),
      ParseNode('OPERATOR', '='),
      ParseNode('VALUE', 'Ali')
    ]),
    ParseNode('NEW_VALUE', '3.9')
  ]
)
```

### 5. parse_delete()

**Token Sequence Expected**:
```
ACTION_DELETE [ENTITY] [WHERE_KW ...conditions | NAMED_KW VALUE_STR | VALUE_STR]
```

**Consume Calls**:
```python
self.consume(TokenType.ACTION_DELETE)
if self.current().type == TokenType.ENTITY:
    table_token = self.consume(TokenType.ENTITY)
# Optional WHERE, NAMED_KW, or direct VALUE_STR
```

**ParseNode Structure**:
```
DELETE (node_type)
├─ value: "students" (table name)
└─ children[0]: CONDITION (optional)
   └─ children: [ATTRIBUTE, OPERATOR, VALUE]
```

### 6. parse_create()

**Token Sequence Expected**:
```
ACTION_CREATE [TABLE_KW] [NAMED_KW] ENTITY/VALUE_STR [WITH_KW] [ATTRIBUTE COL_TYPE ...]
```

**Consume Calls**:
```python
self.consume(TokenType.ACTION_CREATE)
# Skip TABLE_KW, NAMED_KW
name_token = self.consume(self.current().type)  # ENTITY or VALUE_STR
# Loop: [ATTRIBUTE COL_TYPE]+
while True:
    col_name = self.consume(self.current().type)  # ATTRIBUTE or VALUE_STR
    col_type = self.consume(TokenType.COL_TYPE)  # INT, VARCHAR, FLOAT
```

**ParseNode Structure**:
```
CREATE (node_type)
├─ value: table name
└─ children[0..n]: COL_DEF (one per column)
   ├─ value: column name
   └─ children[0]: COL_TYPE
      └─ value: "INT"/"VARCHAR"/"FLOAT"
```

**Example for "Create a table named Courses with columns CourseID integer and Title text"**:
```
ParseNode(
  node_type='CREATE',
  value='courses',
  children=[
    ParseNode('COL_DEF', 'courseid', [ParseNode('COL_TYPE', 'INT')]),
    ParseNode('COL_DEF', 'title', [ParseNode('COL_TYPE', 'VARCHAR')])
  ]
)
```

### 7. parse_alter_add()

**Token Sequence Expected**:
```
ACTION_ALTER_ADD [ENTITY | ATTRIBUTE/VALUE_STR] [ENTITY] [COL_TYPE]
```

**Consume Calls**:
```python
self.consume(TokenType.ACTION_ALTER_ADD)
# Skip fillers, NAMED_KW, WITH_KW, TABLE_KW
# Flexible parsing: try ENTITY first, then ATTRIBUTE, etc.
while self.current().type in {TokenType.FILLER, TokenType.NAMED_KW, ...}:
    self.pos += 1
if self.current().type == TokenType.ENTITY:
    table_name = self.consume(TokenType.ENTITY).value
    col_name = self.consume(self.current().type).value
else:
    col_name = self.consume(self.current().type).value
    table_name = self.consume(TokenType.ENTITY).value
if self.current().type == TokenType.COL_TYPE:
    col_type = self.consume(TokenType.COL_TYPE).value
```

**ParseNode Structure**:
```
ALTER_ADD (node_type)
├─ value: table name
└─ children[0]: COL_DEF
   ├─ value: column name
   └─ children[0]: COL_TYPE
      └─ value: "INT"/"VARCHAR"/"FLOAT"
```

### 8. parse_alter_drop()

**Token Sequence Expected**:
```
ACTION_ALTER_DROP [ENTITY | ATTRIBUTE/VALUE_STR] [ENTITY]
```

**ParseNode Structure**:
```
ALTER_DROP (node_type)
├─ value: table name
└─ children[0]: COL_NAME
   └─ value: column name
```

### 9. parse_alter_rename()

**Token Sequence Expected**:
```
ACTION_ALTER_RENAME [ATTRIBUTE/VALUE_STR] TO_KW [ATTRIBUTE/VALUE_STR] [ENTITY]
```

**ParseNode Structure**:
```
ALTER_RENAME (node_type)
├─ value: table name
├─ children[0]: OLD_COL
│  └─ value: old column name
└─ children[1]: NEW_COL
   └─ value: new column name
```

### 10. parse_drop()

**Token Sequence Expected**:
```
ACTION_DROP [TABLE_KW] ENTITY/VALUE_STR
```

**ParseNode Structure**:
```
DROP (node_type)
└─ value: table name
```

### 11. parse_truncate()

**Token Sequence Expected**:
```
ACTION_TRUNC [TABLE_KW] ENTITY
```

**ParseNode Structure**:
```
TRUNCATE (node_type)
└─ value: table name
```

### Main Dispatch Logic (parse method)

```python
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
    # ... (other dispatch cases)
    raise ParseError("No valid action found in query.")
```

**Dispatch Order**:
1. ACTION_SELECT with peek AGG_FUNC → aggregate
2. ACTION_SELECT → select
3. AGG_FUNC (direct) → aggregate
4. ACTION_INSERT → insert
5. ACTION_UPDATE → update
6. ACTION_DELETE → delete
7. ACTION_CREATE → create
8. ACTION_ALTER_ADD → alter_add
9. ACTION_ALTER_DROP → alter_drop
10. ACTION_ALTER_RENAME → alter_rename
11. ACTION_DROP → drop
12. ACTION_TRUNC → truncate

### ParseError Examples

**Scenario 1: Expected ENTITY, got VALUE_STR**
```
Input: "Show something"
Tokens: [ACTION_SELECT, VALUE_STR("something"), EOF]
Error raised in parse_select():
  ParseError: "Expected ENTITY, got VALUE_STR ('something')"
```

**Scenario 2: Expected OPERATOR after ATTRIBUTE**
```
Input: "Show students where cgpa something"
Tokens: [ACTION_SELECT, ENTITY, WHERE_KW, ATTRIBUTE(cgpa), VALUE_STR(something), EOF]
Error raised in parse_condition():
  ParseError: "Expected OPERATOR after ATTRIBUTE 'cgpa'. Got VALUE_STR."
```

**Scenario 3: No valid action found**
```
Input: "3.5 students"
Tokens: [VALUE_NUM(3.5), ENTITY(students), EOF]
Error raised in parse():
  ParseError: "No valid action found in query."
```

### Example Query: Full ParseNode Tree

**Input**: `"Show students whose CGPA greater than 2 and CGPA greater than 3"`

**Token Stream**:
```
[ACTION_SELECT, ENTITY(students), WHERE_KW, ATTRIBUTE(cgpa), OPERATOR(GT), VALUE_NUM(2),
 LOGICAL(AND), ATTRIBUTE(cgpa), OPERATOR(GT), VALUE_NUM(3), EOF]
```

**Parsing Steps**:
1. `parse()` → current is ACTION_SELECT, peek is ENTITY → call `parse_select()`
2. `consume(ACTION_SELECT)`
3. `consume(ENTITY)` → table_name = "students"
4. current is WHERE_KW → call `parse_where_clause()`
5. `parse_where_clause()` → consume WHERE_KW, loop parse_condition()
   - First condition: cgpa > 2, next is LOGICAL(AND) → set cond.value = "AND"
   - Second condition: cgpa > 3, next is EOF → no connector
6. Return to parse_select(), no SORT_KW
7. Final AST:

```
ParseNode(
  node_type='SELECT',
  value='students',
  children=[
    ParseNode(
      node_type='CONDITION',
      value='AND',
      children=[
        ParseNode('ATTRIBUTE', 'cgpa'),
        ParseNode('OPERATOR', 'GT'),
        ParseNode('VALUE', '2')
      ]
    ),
    ParseNode(
      node_type='CONDITION',
      value=None,
      children=[
        ParseNode('ATTRIBUTE', 'cgpa'),
        ParseNode('OPERATOR', 'GT'),
        ParseNode('VALUE', '3')
      ]
    )
  ]
)
```

---

## 4. SEMANTIC ANALYZER

### Analyzer Architecture

The [semantic/analyzer.py](semantic/analyzer.py) `SemanticAnalyzer` validates the AST and checks:
- Table existence (via SymbolTable)
- Column existence (with alias resolution)
- Type matching (value type vs column type)
- Aggregate function rules
- Condition logic

### SymbolTable Resolution

[semantic/symbol_table.py](semantic/symbol_table.py) implements:

```python
def resolve_column(self, table: str, attr: str) -> str | None:
    """Resolve alias or direct column name."""
    table_name = table.lower()
    attr_name = attr.lower()
    
    # 1. Check direct column
    if attr_name in table_def['columns']:
        return attr_name
    
    # 2. Check aliases
    aliases = table_def.get('aliases', {})
    return aliases.get(attr_name)  # E.g., "grade" → "cgpa"
```

**Example**: 
- Input: `resolve_column("students", "grade")`
- Schema has alias `"grade" → "cgpa"`
- Returns: `"cgpa"`

### 11 Validate Methods

#### 1. _validate_select()

**Checks**:
- Table exists
- Each CONDITION attribute exists in table
- Value type matches column type
- Sort column exists

**Errors**:
```
SemanticError("Table 'xyz' does not exist in schema.")
SemanticError("Column 'xyz' not found in table 'students'.")
SemanticError("Type mismatch: column 'age' expects INT, got string 'hello'.")
```

#### 2. _validate_agg()

**Checks**:
- Table exists
- AGG_FUNC is present
- COUNT(*) is valid; others need ATTRIBUTE
- SUM/AVG/MAX/MIN not on VARCHAR columns
- Conditions on valid columns with type match
- GROUP BY column exists

**Errors**:
```
SemanticError("Cannot apply SUM to VARCHAR column 'name'.")
```

#### 3. _validate_insert()

**Checks**:
- Table exists
- Each COL_VAL column exists
- Value type matches column type

**Errors**:
```
SemanticError("Type mismatch: column 'age' expects INT, got string 'hello'.")
```

#### 4. _validate_update()

**Checks**:
- Table exists
- Condition columns exist with type match
- Update column has matching type
- **Warning if no WHERE clause** (all rows updated)

**Warnings**:
```
warning("No condition — all rows in 'students' will be updated.")
```

#### 5. _validate_delete()

**Checks**:
- Table exists
- Condition columns exist with type match
- **Warning if no WHERE clause** (all rows deleted)

**Warnings**:
```
warning("No condition — all rows in 'students' will be deleted.")
```

#### 6. _validate_create()

**Checks**: None (placeholder)

#### 7. _validate_alter_add()

**Checks**:
- Table exists
- New column doesn't already exist

**Errors**:
```
SemanticError("Column 'email' already exists in 'students'.")
```

#### 8. _validate_alter_drop()

**Checks**:
- Table exists
- Column to drop exists

#### 9. _validate_alter_rename()

**Checks**:
- Table exists
- Old column exists
- New column name not already used

**Errors**:
```
SemanticError("Column 'newname' already exists in 'students'.")
```

#### 10. _validate_drop()

**Checks**: None, but **warning**

**Warnings**:
```
warning("DROP TABLE is irreversible. All data in 'students' will be lost.")
```

#### 11. _validate_truncate()

**Checks**:
- Table exists

### Type Checking (_check_type)

```python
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
```

**Logic**:
- INT/FLOAT column + string value → ERROR
- VARCHAR column + numeric value → ERROR
- Otherwise → OK

### Validation Flow for Example Query

**Input**: `"Show students whose CGPA greater than 2 and CGPA greater than 3"`

**AST** (from parser):
```
ParseNode(
  node_type='SELECT',
  value='students',
  children=[
    ParseNode(CONDITION, 'AND', [ATTRIBUTE(cgpa), OPERATOR(GT), VALUE(2)]),
    ParseNode(CONDITION, None, [ATTRIBUTE(cgpa), OPERATOR(GT), VALUE(3)])
  ]
)
```

**Validation Steps**:
1. `validate(ast)` → dispatch to `_validate_select()`
2. `_require_table("students")` → ✓ exists
3. For each CONDITION child:
   - attr = "cgpa", val = "2", value_token_type = "VALUE_NUM"
   - `_require_column("students", "cgpa")` → resolve_column("students", "cgpa") → "cgpa" ✓
   - `_check_type("students", "cgpa", "2", "VALUE_NUM")` → col_type = "FLOAT", value_type = "VALUE_NUM" ✓
   - Same for second condition
4. No SORT child
5. **Result**: All validations pass ✓

**Final Validated AST**: Same as input (no modification by semantic analyzer)

---

## 5. OPTIMIZER

### Optimizer Architecture

[optimizer/optimizer.py](optimizer/optimizer.py) applies logical simplification rules to WHERE conditions.

**Input**: List of `Condition` objects (attribute, operator, value, connector)  
**Output**: Simplified list of Condition objects

**Key Rule**: Optimizations only apply if **NO OR connectors** exist (line: `if any(cond.connector == 'OR' for cond in conditions): return conditions`)

### Optimization Rules (Applied Per Attribute)

Conditions are grouped by attribute. For each group, rules are applied in order:

#### Rule 1: Duplicate EQ Removal

**Before**:
```
[Condition(cgpa, EQ, 3.5, AND), Condition(cgpa, EQ, 3.5, AND)]
```

**After**:
```
[Condition(cgpa, EQ, 3.5, AND)]
```

**Logic**:
```python
eq_seen: set[str] = set()
for cond in group:
    if cond.operator == 'EQ':
        if cond.value not in eq_seen:
            eq_seen.add(cond.value)
            eq_conditions.append(cond)  # Add only first occurrence
```

#### Rule 2: GT (Greater Than) → Keep Higher

**Before**:
```
[Condition(cgpa, GT, 2, AND), Condition(cgpa, GT, 3, AND)]
```

**After**:
```
[Condition(cgpa, GT, 3, AND)]
```

**Logic**: Keep condition with highest value (more restrictive)
```python
best_gt = max(gt_conditions, key=lambda c: _to_number(c.value))
```

#### Rule 3: GTE (Greater Than or Equal) → Keep Higher

**Before**:
```
[Condition(cgpa, GTE, 2, AND), Condition(cgpa, GTE, 3, AND)]
```

**After**:
```
[Condition(cgpa, GTE, 3, AND)]
```

#### Rule 4: LT (Less Than) → Keep Lower

**Before**:
```
[Condition(age, LT, 25, AND), Condition(age, LT, 20, AND)]
```

**After**:
```
[Condition(age, LT, 20, AND)]
```

**Logic**: Keep condition with lowest value (more restrictive)

#### Rule 5: LTE (Less Than or Equal) → Keep Lower

**Before**:
```
[Condition(age, LTE, 25, AND), Condition(age, LTE, 20, AND)]
```

**After**:
```
[Condition(age, LTE, 20, AND)]
```

#### Rule 6: GT + GTE → Conflict Resolution

**Before**:
```
[Condition(cgpa, GT, 2.5, AND), Condition(cgpa, GTE, 2.5, AND)]
```

**Comparison**:
- GT: cgpa > 2.5 (excludes 2.5)
- GTE: cgpa >= 2.5 (includes 2.5)
- GT is stricter → keep GT, remove GTE

**After**:
```
[Condition(cgpa, GT, 2.5, AND)]
```

**Logic**:
```python
if gt_val >= gte_val:
    # GT is stricter
    selected = [c for c in selected if c is not gte_cond]
else:
    # GTE is stricter
    selected = [c for c in selected if c is not gt_cond]
```

#### Rule 7: LT + LTE → Conflict Resolution

**Before**:
```
[Condition(age, LT, 20, AND), Condition(age, LTE, 20, AND)]
```

**Comparison**:
- LT: age < 20 (excludes 20)
- LTE: age <= 20 (includes 20)
- LT is stricter → keep LT, remove LTE

**After**:
```
[Condition(age, LT, 20, AND)]
```

#### Rule 8: Different Attributes (No Optimization)

**Before**:
```
[Condition(cgpa, GT, 2, AND), Condition(age, LT, 25, AND)]
```

**After** (unchanged):
```
[Condition(cgpa, GT, 2, AND), Condition(age, LT, 25, AND)]
```

#### Rule 9: OR Connectors (No Optimization)

**Before**:
```
[Condition(cgpa, GT, 2, OR), Condition(age, LT, 25, OR)]
```

**After** (unchanged, returned immediately):
```
[Condition(cgpa, GT, 2, OR), Condition(age, LT, 25, OR)]
```

### Optimizer Function Signature

```python
def optimize(conditions: list[Condition]) -> list[Condition]:
    if any(cond.connector == 'OR' for cond in conditions):
        return conditions  # Rule 9: No optimization with OR
    
    grouped: dict[str, list[Condition]] = {}
    # Group by attribute
    # For each group, apply Rules 1-8
    # Reassemble with AND connectors
    
    for idx, cond in enumerate(result):
        cond.connector = 'AND' if idx < len(result) - 1 else ''
    
    return result
```

### Real Example: Full Optimizer Trace

**Input Query**: `"Show students whose CGPA greater than 2 and CGPA greater than 3"`

**After Parser**:
```python
conditions = [
    Condition(cgpa, GT, 2, ""),
    Condition(cgpa, GT, 3, "")
]
```

**Optimizer Steps**:
1. Check for OR → No OR found ✓
2. Group by attribute:
   ```
   grouped = {
     "cgpa": [Condition(cgpa, GT, 2, ""), Condition(cgpa, GT, 3, "")]
   }
   ```
3. Process "cgpa" group:
   - Separate by operator:
     ```
     gt_conditions = [Condition(cgpa, GT, 2, ""), Condition(cgpa, GT, 3, "")]
     ```
   - Apply Rule 2 (Keep Higher):
     ```
     best_gt = Condition(cgpa, GT, 3, "")  # 3 >= 2
     selected = [best_gt]
     ```
4. Reassemble result:
   ```
   result = [Condition(cgpa, GT, 3, "")]
   ```
5. Set connectors (none—only one condition):
   ```
   result[0].connector = ""
   ```

**Output**:
```python
[Condition(cgpa, GT, 3, "")]
```

**SQL Impact**:
- **Before**: `WHERE CGPA > 2 AND CGPA > 3`
- **After**: `WHERE CGPA > 3`

The optimizer eliminates the redundant condition, improving query efficiency.

---

## 6. SQL GENERATOR

### Generator Architecture

[codegen/sql_generator.py](codegen/sql_generator.py) `SQLGenerator` converts AST nodes to SQL strings.

**11 Generator Methods** (dispatch in `generate()`):
1. `_select()` — SELECT queries
2. `_aggregate()` — COUNT/SUM/AVG/MAX/MIN queries
3. `_insert()` — INSERT queries
4. `_update()` — UPDATE queries
5. `_delete()` — DELETE queries
6. `_create()` — CREATE TABLE queries
7. `_alter_add()` — ALTER ADD COLUMN
8. `_alter_drop()` — ALTER DROP COLUMN
9. `_alter_rename()` — ALTER RENAME COLUMN
10. `_drop()` — DROP TABLE
11. `_truncate()` — TRUNCATE TABLE

### Helper Functions

#### _fmt(value, col_type)

**Purpose**: Quote/format values based on column type

```python
def _fmt(self, value: str, col_type: str) -> str:
    if col_type == "VARCHAR":
        return f"'{value}'"  # Add single quotes
    return value  # No quotes for INT/FLOAT
```

**Examples**:
```
_fmt("Ali", "VARCHAR")     → "'Ali'"
_fmt("3.5", "FLOAT")       → "3.5"
_fmt("22", "INT")          → "22"
```

#### _cap(name)

**Purpose**: Capitalize column/table names with special cases

```python
def _cap(self, name: str) -> str:
    lowered = name.lower()
    if lowered == 'cgpa':
        return 'CGPA'       # Special case: all caps
    if lowered == 'studentid':
        return 'StudentID'  # Special case: camelCase
    if name.islower() or name.isupper():
        return name.capitalize()  # "cgpa" → "Cgpa"
    return name  # Already mixed case
```

**Examples**:
```
_cap("cgpa")       → "CGPA"
_cap("studentid")  → "StudentID"
_cap("name")       → "Name"
_cap("Name")       → "Name"
_cap("CGPA")       → "CGPA"
```

**Casing Source**: Hardcoded in `_cap()` (special cases) + Python `capitalize()` (default)

#### _infer_type(value)

**Purpose**: Infer column type from value string

```python
def _infer_type(self, value: str) -> str:
    try:
        float(value)
        return "FLOAT" if '.' in value else "INT"
    except ValueError:
        return "VARCHAR"
```

**Examples**:
```
_infer_type("3.5")    → "FLOAT"
_infer_type("22")     → "INT"
_infer_type("Ali")    → "VARCHAR"
```

#### _build_where(conditions, table)

**Purpose**: Assemble WHERE clause from condition list

```python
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
        if cond.value:  # Connector (AND/OR)
            parts[-1] += f" {cond.value}"
    return f"WHERE {' '.join(parts)}"
```

**OP_MAP**:
```python
OP_MAP: dict[str, str] = {
    "GT":  ">",
    "LT":  "<",
    "EQ":  "=",
    "GTE": ">=",
    "LTE": "<=",
    "NEQ": "!=",
}
```

**Example**:
```
conditions = [
  ParseNode(CONDITION, "AND", [ATTRIBUTE(cgpa), OPERATOR(GT), VALUE(3)]),
  ParseNode(CONDITION, None, [ATTRIBUTE(age), OPERATOR(LT), VALUE(25)])
]
_build_where(conditions, "students")
→ "WHERE CGPA > 3 AND Age < 25"
```

### 1. _select()

**AST Structure**:
```
SELECT (table_name)
├─ children[0..n-1]: CONDITION
└─ children[n]: SORT (optional)
```

**SQL Template**: `SELECT * FROM TableName [WHERE ...] [ORDER BY ...];`

**Example**:
```python
ast = ParseNode('SELECT', 'students', [
    ParseNode('CONDITION', None, [
        ParseNode('ATTRIBUTE', 'cgpa'),
        ParseNode('OPERATOR', 'GT'),
        ParseNode('VALUE', '3')
    ]),
    ParseNode('SORT', 'name', [ParseNode('DIRECTION', 'ASC')])
])

result = generator._select(ast)
# → "SELECT * FROM Students WHERE CGPA > 3 ORDER BY Name ASC;"
```

**Code**:
```python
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
```

### 2. _aggregate()

**AST Structure**:
```
AGG (table_name)
├─ children[0]: AGG_FUNC
├─ children[1]: ATTRIBUTE
├─ children[2..n-1]: CONDITION (optional)
└─ children[n]: GROUP_BY (optional)
```

**SQL Template**: `SELECT [GroupCol,] AggFunc(Col) FROM TableName [WHERE ...] [GROUP BY GroupCol];`

**Example**:
```python
ast = ParseNode('AGG', 'students', [
    ParseNode('AGG_FUNC', 'COUNT'),
    ParseNode('ATTRIBUTE', '*'),
    ParseNode('GROUP_BY', 'semester')
])

result = generator._aggregate(ast)
# → "SELECT Semester, COUNT(*) FROM Students GROUP BY Semester;"
```

**Code**:
```python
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
```

### 3. _insert()

**AST Structure**:
```
INSERT (table_name)
└─ children[0..n]: COL_VAL
   └─ children[0]: VALUE
```

**SQL Template**: `INSERT INTO TableName (Col1, Col2, ...) VALUES (Val1, Val2, ...);`

**Example**:
```python
ast = ParseNode('INSERT', 'students', [
    ParseNode('COL_VAL', 'name', [ParseNode('VALUE', 'Ali')]),
    ParseNode('COL_VAL', 'cgpa', [ParseNode('VALUE', '3.5')])
])

result = generator._insert(ast)
# → "INSERT INTO Students (Name, CGPA) VALUES ('Ali', 3.5);"
```

**Code**:
```python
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
```

### 4. _update()

**AST Structure**:
```
UPDATE (table_name)
├─ children[0]: UPDATE_ATTR
├─ children[1]: CONDITION (optional)
└─ children[2]: NEW_VALUE
```

**SQL Template**: `UPDATE TableName SET Col = Value [WHERE ...];`

**Example**:
```python
ast = ParseNode('UPDATE', 'students', [
    ParseNode('UPDATE_ATTR', 'cgpa'),
    ParseNode('CONDITION', None, [
        ParseNode('ATTRIBUTE', 'name'),
        ParseNode('OPERATOR', '='),
        ParseNode('VALUE', 'Ali')
    ]),
    ParseNode('NEW_VALUE', '3.9')
])

result = generator._update(ast)
# → "UPDATE Students SET CGPA = 3.9 WHERE Name = 'Ali';"
```

### 5. _delete()

**SQL Template**: `DELETE FROM TableName [WHERE ...];`

### 6. _create()

**SQL Template**: `CREATE TABLE TableName (Col1 Type1, Col2 Type2, ...);`

**COL_TYPE_SQL**:
```python
COL_TYPE_SQL: dict[str, str] = {
    "INT":     "INT",
    "VARCHAR": "VARCHAR(100)",
    "FLOAT":   "FLOAT",
}
```

**Note**: VARCHAR defaults to `VARCHAR(100)`—hardcoded constraint.

### 7. _alter_add()

**SQL Template**: `ALTER TABLE TableName ADD ColName Type;`

### 8. _alter_drop()

**SQL Template**: `ALTER TABLE TableName DROP COLUMN ColName;`

### 9. _alter_rename()

**SQL Template**: `ALTER TABLE TableName RENAME COLUMN OldCol TO NewCol;`

### 10. _drop()

**SQL Template**: `DROP TABLE TableName;`

### 11. _truncate()

**SQL Template**: `TRUNCATE TABLE TableName;`

### Character-by-Character SQL Generation Example

**Input AST**:
```
ParseNode('SELECT', 'students', [
    ParseNode('CONDITION', None, [
        ParseNode('ATTRIBUTE', 'cgpa'),
        ParseNode('OPERATOR', 'GT'),
        ParseNode('VALUE', '3')
    ])
])
```

**_select() execution**:

| Step | Operation | Value |
|---|---|---|
| 1 | `table_name = self._cap(ast.value)` | "Students" |
| 2 | `sql = f"SELECT * FROM {table_name}"` | "SELECT * FROM Students" |
| 3 | `where_nodes = [CONDITION]` | [CONDITION(...)] |
| 4 | `self._build_where([CONDITION], "students")` | "WHERE CGPA > 3" |
| 5 | `sql += f" {where_clause}"` | "SELECT * FROM Students WHERE CGPA > 3" |
| 6 | `sort_node = None` | (skip) |
| 7 | `return f"{sql};"` | **"SELECT * FROM Students WHERE CGPA > 3;"** |

**Final SQL**: `SELECT * FROM Students WHERE CGPA > 3;`

---

## 7. FULL END-TO-END TRACE

### Query A: "Show students whose CGPA greater than 2 and CGPA greater than 3"

#### Phase 1: Lexer (tokenize)

**Raw Input**: `Show students whose CGPA greater than 2 and CGPA greater than 3`

**Token Stream**:

| Index | Raw Word | Matched Type | TokenType | Value | Raw |
|---|---|---|---|---|---|
| 0 | Show | SYNONYM(1) | ACTION_SELECT | SHOW | Show |
| 1 | students | ENTITY | ENTITY | students | students |
| 2 | whose | SYNONYM(1) | WHERE_KW | WHERE_KW | whose |
| 3 | CGPA | ATTRIBUTE | ATTRIBUTE | cgpa | CGPA |
| 4 | greater | SYNONYM(1) | OPERATOR | GT | greater |
| 5 | than | SYNONYM(1)→None | — | — | — |
| 6 | 2 | VALUE_NUM | VALUE_NUM | 2 | 2 |
| 7 | and | SYNONYM(1) | LOGICAL | AND | and |
| 8 | CGPA | ATTRIBUTE | ATTRIBUTE | cgpa | CGPA |
| 9 | greater | SYNONYM(1) | OPERATOR | GT | greater |
| 10 | than | SYNONYM(1)→None | — | — | — |
| 11 | 3 | VALUE_NUM | VALUE_NUM | 3 | 3 |
| EOF | — | — | EOF | EOF | — |

#### Phase 2: Parser (parse → AST)

**Parsing Steps**:
1. `parse()` → current = ACTION_SELECT, not AGG_FUNC → call `parse_select()`
2. Consume ACTION_SELECT
3. Consume ENTITY("students") → table = "students"
4. Current = WHERE_KW → call `parse_where_clause()`
5. Consume WHERE_KW
6. `parse_condition()`: cgpa > 2, next is LOGICAL(AND) → set value="AND"
7. Loop continues: `parse_condition()`: cgpa > 3, next is EOF → break
8. No SORT → return

**ParseNode Tree**:
```
ParseNode(
  node_type='SELECT',
  value='students',
  children=[
    ParseNode(
      node_type='CONDITION',
      value='AND',
      children=[
        ParseNode('ATTRIBUTE', 'cgpa'),
        ParseNode('OPERATOR', 'GT'),
        ParseNode('VALUE', '2')
      ]
    ),
    ParseNode(
      node_type='CONDITION',
      value=None,
      children=[
        ParseNode('ATTRIBUTE', 'cgpa'),
        ParseNode('OPERATOR', 'GT'),
        ParseNode('VALUE', '3')
      ]
    )
  ]
)
```

#### Phase 3: Semantic Analyzer (validate)

**Validation Steps**:
1. `validate(ast)` → dispatch to `_validate_select()`
2. `_require_table("students")` → ✓ exists
3. For CONDITION 1 (cgpa > 2):
   - `_require_column("students", "cgpa")` → ✓ exists
   - `_check_type("students", "cgpa", "2", "VALUE_NUM")` → col_type=FLOAT, val_type=NUM ✓
4. For CONDITION 2 (cgpa > 3):
   - Same checks ✓
5. No SORT
6. **Result**: AST valid, no modifications

#### Phase 4: Optimizer (optimize conditions)

**Input Conditions** (extracted from AST):
```python
conditions = [
    Condition(cgpa, GT, 2, "AND"),
    Condition(cgpa, GT, 3, "")
]
```

**Optimization**:
1. Check for OR → No OR found ✓
2. Group by attribute:
   ```
   grouped = {"cgpa": [Cond(cgpa, GT, 2), Cond(cgpa, GT, 3)]}
   ```
3. Process "cgpa" group:
   - Separate: gt_conditions = [Cond(GT, 2), Cond(GT, 3)]
   - Rule 2 (Keep Higher): best_gt = Cond(GT, 3) [3 >= 2]
   - selected = [Cond(GT, 3)]
4. Reassemble result:
   ```
   result = [Condition(cgpa, GT, 3, "")]
   ```

**Optimized Conditions**:
```
[Condition(cgpa, GT, 3, "")]
```

**AST Updated in main.py**:
```python
new_conditions = [
    ParseNode('CONDITION', "", [
        ParseNode('ATTRIBUTE', 'cgpa'),
        ParseNode('OPERATOR', 'GT'),
        ParseNode('VALUE', '3')
    ])
]
ast.children = new_conditions + non_conditions  # Only 1 condition now
```

#### Phase 5: SQL Generator (generate)

**AST** (optimized):
```
SELECT
├─ value: students
└─ children[0]: CONDITION(cgpa > 3)
```

**Generation**:
```python
table_name = self._cap("students") → "Students"
sql = "SELECT * FROM Students"
where_nodes = [CONDITION(cgpa > 3)]
where_clause = self._build_where([CONDITION], "students")
  → "WHERE CGPA > 3"
sql += " WHERE CGPA > 3"
sort_node = None
return "SELECT * FROM Students WHERE CGPA > 3;"
```

**Final SQL**: `SELECT * FROM Students WHERE CGPA > 3;`

---

### Query B: "Create a table named Courses with columns CourseID integer and Title text"

#### Phase 1: Lexer

**Token Stream**:
| Raw | Type | Value |
|---|---|---|
| Create | SYNONYM(2) | CREATE_TABLE → ACTION_CREATE |
| a | SYNONYM(1)→None | — |
| table | SYNONYM(1) | TABLE_KW → TABLE_KW |
| named | SYNONYM(1) | NAMED_KW → NAMED_KW |
| Courses | VALUE_STR | (not in schema) |
| with | SYNONYM(1) | WITH_KW → WITH_KW |
| columns | VALUE_STR | (not in SYNONYMS) |
| CourseID | ATTRIBUTE? or VALUE_STR | VALUE_STR (not in schema) |
| integer | SYNONYM(1) | INT → COL_TYPE |
| and | SYNONYM(1) | AND → LOGICAL |
| Title | VALUE_STR | VALUE_STR |
| text | SYNONYM(1) | VARCHAR → COL_TYPE |
| EOF | — | EOF |

#### Phase 2: Parser

**Parsing**:
1. `parse()` → ACTION_CREATE → `parse_create()`
2. Consume ACTION_CREATE
3. Skip TABLE_KW, NAMED_KW
4. Consume ENTITY/VALUE_STR("courses") → name = "courses"
5. Current = WITH_KW → skip
6. Loop: consume columns
   - ATTRIBUTE("courseid"), COL_TYPE("INT") → COL_DEF
   - Skip LOGICAL(AND)
   - ATTRIBUTE("title"), COL_TYPE("VARCHAR") → COL_DEF
7. Return

**ParseNode**:
```
CREATE
├─ value: courses
├─ children[0]: COL_DEF(courseid, INT)
└─ children[1]: COL_DEF(title, VARCHAR)
```

#### Phase 3: Semantic Analyzer

**Validation**: `_validate_create()` → (no checks)

#### Phase 4: Optimizer

**No conditions** → skip

#### Phase 5: SQL Generator

**Generation**:
```python
def _create(self, ast: ParseNode) -> str:
    table_name = "Courses"
    col_defs = []
    for child in ast.children:
        if child.node_type == 'COL_DEF':
            col_name = self._cap("courseid") → "Courseid"
            col_type = "INT"
            col_defs.append("Courseid INT")
            col_name = self._cap("title") → "Title"
            col_type = "VARCHAR"
            col_defs.append("Title VARCHAR(100)")
    return f"CREATE TABLE Courses (Courseid INT, Title VARCHAR(100));"
```

**Final SQL**: `CREATE TABLE Courses (Courseid INT, Title VARCHAR(100));`

---

### Query C: "Count students per semester where CGPA is greater than 2.5"

#### Phase 1: Lexer

**Token Stream**:
| Raw | Type | Value |
|---|---|---|
| Count | SYNONYM(1) | COUNT → AGG_FUNC |
| students | ENTITY | ENTITY |
| per | SYNONYM(1) | GROUP_BY → GROUP_KW |
| semester | ATTRIBUTE | ATTRIBUTE |
| where | SYNONYM(1) | WHERE_KW → WHERE_KW |
| CGPA | ATTRIBUTE | ATTRIBUTE |
| is | VALUE_STR | (not in SYNONYMS) |
| greater | SYNONYM(1) | GT → OPERATOR |
| than | SYNONYM(1)→None | — |
| 2.5 | VALUE_NUM | VALUE_NUM |
| EOF | — | EOF |

#### Phase 2: Parser

**Parsing**:
1. `parse()` → AGG_FUNC → `parse_aggregate()`
2. Current = AGG_FUNC("count") → consume
3. attr_value = "*" (COUNT default, no ATTRIBUTE immediately after)
4. Skip fillers, WITH_KW, TABLE_KW
5. Current = ENTITY("students") → consume → table = "students"
6. Current = GROUP_KW → later processing
7. Current = WHERE_KW → call `parse_where_clause()`
   - Consume WHERE_KW
   - `parse_condition()`: cgpa > 2.5 → CONDITION
8. Current = GROUP_KW → `parse_group_clause()` → GROUP_BY(semester)
9. Return

**ParseNode**:
```
AGG
├─ value: students
├─ children[0]: AGG_FUNC(COUNT)
├─ children[1]: ATTRIBUTE(*)
├─ children[2]: CONDITION(cgpa > 2.5)
└─ children[3]: GROUP_BY(semester)
```

#### Phase 3: Semantic Analyzer

**Validation**: `_validate_agg()`
1. `_require_table("students")` ✓
2. func = COUNT, attr = "*" ✓ (COUNT(*) valid)
3. For CONDITION: cgpa > 2.5 ✓
4. GROUP BY semester ✓

#### Phase 4: Optimizer

**Input**: `[Condition(cgpa, GT, 2.5, "")]`

**Optimization**: No duplicates, only 1 condition → no change

#### Phase 5: SQL Generator

**Generation**:
```python
def _aggregate(self, ast: ParseNode) -> str:
    table_name = "Students"
    func = "COUNT"
    col_expr = "*"
    group_col = self._cap("semester") → "Semester"
    where_clause = " WHERE CGPA > 2.5"
    return f"SELECT Semester, COUNT(*) FROM Students WHERE CGPA > 2.5 GROUP BY Semester;"
```

**Final SQL**: `SELECT Semester, COUNT(*) FROM Students WHERE CGPA > 2.5 GROUP BY Semester;`

---

## 8. CONSTRAINTS & ASSUMPTIONS

### Hardcoded Schema Constraints

**File**: [schema.json](schema.json)

```json
{
  "tables": {
    "students": {
      "columns": {
        "studentid": "INT",
        "name": "VARCHAR",
        "age": "INT",
        "cgpa": "FLOAT",
        "semester": "INT"
      },
      "aliases": {
        "grade": "cgpa",
        "gpa": "cgpa",
        "id": "studentid",
        "student name": "name",
        "full name": "name",
        "student age": "age"
      }
    }
  }
}
```

**Constraints**:
1. **Only ONE table supported**: `students` (hardcoded in schema.json)
2. **Five columns per table** (fixed):
   - `studentid` (INT)
   - `name` (VARCHAR)
   - `age` (INT)
   - `cgpa` (FLOAT)
   - `semester` (INT)
3. **Six aliases supported** (for semantic resolution):
   - `grade`, `gpa` → `cgpa`
   - `id` → `studentid`
   - `student name`, `full name` → `name`
   - `student age` → `age`

### Lexer Constraints

**Phrase Lookahead**:
```python
for length in range(4, 0, -1):  # Max 4 words per phrase
```
- **Max phrase length**: 4 words (e.g., "drop the table" is 3)
- **No lookahead beyond 4 words**

### Parser Constraints

**Default Table**:
```python
if self.current().type == TokenType.ENTITY:
    table_token = self.consume(TokenType.ENTITY)
else:
    table_token = Token(TokenType.ENTITY, "students", "students", self.pos)
```
- If action has **no explicit ENTITY token**, defaults to `"students"`
- Examples: "Insert named Ali" → assumes INSERT into students

**WHERE Clause Logic**:
```python
if self.current().type in {TokenType.WHERE_KW, TokenType.WITH_KW}:
    where_nodes = self.parse_where_clause()
```
- Both `WHERE` and `WITH` trigger condition parsing
- Order: WHERE comes before GROUP BY in aggregates

**DELETE/UPDATE Without WHERE**:
- Parser allows DELETE/UPDATE without WHERE clause
- Semantic analyzer issues **warning** but doesn't error
- **Example**: "Delete students" → DELETE FROM Students; (no WHERE)

### Semantic Analyzer Constraints

**Type Checking**:
```python
if col_type in ('INT', 'FLOAT') and value_token_type == 'VALUE_STR':
    raise SemanticError(...)
```
- INT/FLOAT columns reject string values
- VARCHAR columns reject numeric values
- **Exception**: Numeric strings like "3.5" are VALUE_NUM type (no error)

**No Subqueries**:
- No support for nested SELECT, IN, EXISTS, etc.

**No Functions**:
- No UPPER(), LOWER(), CONCAT(), etc. (only aggregate functions)

### Optimizer Constraints

**OR Not Optimized**:
```python
if any(cond.connector == 'OR' for cond in conditions):
    return conditions  # Entire optimization skipped
```
- If **any OR exists**, entire optimization bypassed
- Example: "cgpa > 2 OR age < 25" → no optimization applied

**Numeric Comparison**:
```python
def _to_number(value: str) -> float | str:
    try:
        return float(value)
    except ValueError:
        return value  # Fallback to string comparison
```
- If value can't convert to float → string comparison
- **Edge case**: "age > '20'" may compare as strings if parsing fails

**Per-Attribute Grouping**:
- Conditions on **different attributes** never merged
- Example: "cgpa > 2 AND age < 25" → two separate conditions (no simplification)

### SQL Generator Constraints

**VARCHAR Default Size**:
```python
COL_TYPE_SQL: dict[str, str] = {
    "VARCHAR": "VARCHAR(100)",
}
```
- **All VARCHAR columns created with size 100** (hardcoded)
- No variable-length support

**Capitalization Rules**:
```python
def _cap(self, name: str) -> str:
    if lowered == 'cgpa':
        return 'CGPA'
    if lowered == 'studentid':
        return 'StudentID'
```
- **Special cases**: CGPA, StudentID
- **Default**: Python `capitalize()` (first letter upper, rest lower)
- **Example**: "cgpa" → "CGPA", "name" → "Name", "age" → "Age"

**No Alias Expansion in SQL**:
- If query uses "grade" instead of "cgpa", semantic layer resolves to "cgpa"
- SQL output always uses canonical column names
- **Example**: "Show CGPA equal to 3.5" → SQL includes `CGPA`, not `grade`

### History Manager Constraints

**File**: [history/history_manager.py](history/history_manager.py)

```python
self._conn.execute("""
    CREATE TABLE IF NOT EXISTS history (
        id        INTEGER PRIMARY KEY AUTOINCREMENT,
        nl_input  TEXT NOT NULL,
        sql_out   TEXT NOT NULL,
        timestamp TEXT NOT NULL
    )
""")
```
- **Stores all queries** (no filtering)
- **Timestamp format**: ISO 8601 (2026-06-13T10:30:45.123456)
- **Database file**: `query_history.db` (hardcoded)

---

## 9. KNOWN EDGE CASES / GAPS

### Test Case Analysis

36 parametrized test cases cover:
- 12 SELECT queries (basic, WHERE, SORT, combinations)
- 3 INSERT queries
- 3 UPDATE queries
- 3 DELETE queries
- 7 DDL queries (CREATE, ALTER, DROP, TRUNCATE)
- 8 AGGREGATE queries (COUNT, SUM, AVG, MAX, MIN, GROUP BY)

**All 36 cases PASS** (verified by pytest parametrization).

### Edge Cases Identified

#### 1. OR Optimization Bypass

**Test Case**: `"Show students where CGPA equals 4.0 or age less than 20"`

**Expected SQL**: `SELECT * FROM Students WHERE CGPA = 4.0 OR Age < 20;`

**Optimizer Behavior**:
```python
if any(cond.connector == 'OR' for cond in conditions):
    return conditions  # No optimization
```

**Issue**: OR conditions are never simplified, even if contradictory or redundant.

**Example of missed optimization**:
```
Input: "cgpa > 2 OR cgpa > 3"
Current: Returns unchanged (no simplification)
Ideal: Could simplify to "cgpa > 2" (superset)
```

**Status**: Documented design decision—not a bug.

#### 2. Alias Ambiguity

**Aliases in schema.json**:
```json
"aliases": {
  "grade": "cgpa",
  "gpa": "cgpa",
  "id": "studentid",
  "student name": "name",
  "full name": "name",
  "student age": "age"
}
```

**Edge Case**: Column named "grade" doesn't exist; "grade" is an alias for "cgpa".

**Semantic Resolution**:
```python
def resolve_column(self, table: str, attr: str) -> str | None:
    if attr_name in table_def['columns']:
        return attr_name
    aliases = table_def.get('aliases', {})
    return aliases.get(attr_name)
```

**Behavior**: Alias resolution works correctly. If schema had both "cgpa" and "grade" as columns, alias would be ignored (direct column takes precedence).

**No test case conflicts** (schema only has one "students" table with canonical columns).

#### 3. TokenType Defined But Never Produced

**Defined in lexer/tokenizer.py**:
```python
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
    # ... 20+ more
```

**Never Used**:
- `UNKNOWN` — defined but never produced (unknown tokens default to VALUE_STR)
- `FILLER` — defined, mapped but never tokenized as FILLER type (only created via SYNONYMS when value is None)

**Actual UNKNOWN Behavior**:
```python
else:
    tokens.append(Token(TokenType.VALUE_STR, raw_word, raw_word, i))
```
- Unknown words become VALUE_STR, not UNKNOWN

**FILLER Type Issue**:
- FILLER token type exists but not assigned
- Fillers (None-mapped synonyms) are **skipped entirely** (i += phrase_length), not tokenized

#### 4. Numeric Detection Edge Cases

**_is_numeric method**:
```python
def _is_numeric(self, word: str) -> bool:
    try:
        float(word)
        return True
    except ValueError:
        return False
```

**Edge Cases**:
- `"3.5"` → VALUE_NUM ✓
- `"-5"` → VALUE_NUM ✓
- `"1e3"` (scientific notation) → VALUE_NUM ✓
- `"0xFF"` (hex) → ValueError → VALUE_STR (not recognized as numeric)
- `"∞"` (infinity symbol) → ValueError → VALUE_STR
- `".5"` (leading dot) → VALUE_NUM ✓
- `"5."` (trailing dot) → VALUE_NUM ✓

**No test cases exercise hex or scientific notation**.

#### 5. Case Sensitivity in Schema Lookup

**Schema storage**:
```python
self._tables = set(self._schema['tables'].keys())  # {"students"}
```

**Lookup**:
```python
if word.lower() in self._tables:  # lowercase comparison
    tokens.append(Token(TokenType.ENTITY, word, raw_word, i))
```

**Behavior**:
- Input "Students", "STUDENTS", "students" → all map to ENTITY
- Token value stored as **lowercase** ("students")
- Raw token preserves original casing

**Edge Case**: User queries "Show STUDENTS" or "Show Students" → both work, SQL output always "Students" (capitalized).

#### 6. Whitespace Handling

**Tokenizer**:
```python
raw_words = cleaned.split()  # Default: any whitespace
words = [w.lower() for w in raw_words]
```

**Behavior**:
- Tab, space, newline all treated as separators
- Multiple spaces collapsed (split() without arg)
- Leading/trailing whitespace stripped (cleaned.strip())

**Edge Case**:
```python
input_str = "Show\t\tstudents  where  cgpa  >  3"
raw_words = ["Show", "students", "where", "cgpa", ">", "3"]  # OK
```

#### 7. Phrase Matching with Homonyms

**SYNONYMS contains overlaps**:
```python
"create a table": "CREATE_TABLE",
"create table": "CREATE_TABLE",
"create": "CREATE_TABLE",
```

**Greedy matching ensures longest match wins**:
```python
for length in range(4, 0, -1):  # Try 4, 3, 2, 1
    if candidate in SYNONYMS:
        break
```

**Example**:
```
Input: "create a table students"
Words: ["create", "a", "table", "students"]

i=0:
  Try "create a table students" (4) → not in SYNONYMS
  Try "create a table" (3) → in SYNONYMS ✓ → match, consume 3, i=3
  
i=3:
  "students" → ENTITY ✓
```

**Edge Case**: No ambiguity if longest match is unique. If "a table" also existed in SYNONYMS, "create a table" would still win (3 > 2).

#### 8. Attribute Without Table Context

**Tokenizer decision**:
```python
elif word in self._columns:
    tokens.append(Token(TokenType.ATTRIBUTE, word, raw_word, i))
```

**Edge Case**: Attribute tokens created without knowing which table they belong to.

**Semantic Validation**:
```python
self._require_column(ast.value, attr)  # Uses AST table_name
```

- Attributes are only validated **within the context of the chosen table**
- If query specifies wrong table → semantic error
- No multi-table joins supported

#### 9. Operator Binding in Conditions

**Expected token sequence**:
```
ATTRIBUTE OPERATOR VALUE [LOGICAL ATTRIBUTE OPERATOR VALUE ...]
```

**Parser assumes strict order**:
```python
def parse_condition(self) -> ParseNode:
    attr = self.consume(TokenType.ATTRIBUTE)
    if self.current().type != TokenType.OPERATOR:
        raise ParseError(f"Expected OPERATOR after ATTRIBUTE...")
    op = self.consume(TokenType.OPERATOR)
    if self.current().type not in {TokenType.VALUE_NUM, TokenType.VALUE_STR}:
        raise ParseError(f"Expected VALUE after OPERATOR...")
    val = self.consume(self.current().type)
    return ParseNode(...)
```

**Edge Case**: "CGPA 3" (attribute + value, no operator) → ParseError

**Not supported**: Implicit equality (SQL WHERE age 20 is invalid anyway)

#### 10. GROUP BY Without Aggregate Function

**Test Case**: No test case has GROUP BY without aggregation.

**Parser allows**:
```python
node.add_child(self.parse_group_clause())  # Parser doesn't restrict
```

**Semantic Validator doesn't check** (GROUP BY only validated in _validate_agg, not _validate_select).

**Edge Case**:
```
Input: "Show students grouped by semester"
Parse → SELECT with GROUP_BY child (invalid SQL)
Semantic → Passes (no check for GROUP BY in _validate_select)
SQL Generator → Ignores GROUP BY in _select() (only uses it in _aggregate)
Output: SELECT * FROM Students;  (GROUP BY dropped)
```

**Bug**: GROUP BY in SELECT context is silently ignored, not rejected.

#### 11. AND in WHERE vs Other Contexts

**WHERE clause parsing**:
```python
while True:
    cond = self.parse_condition()
    if self.current().type == TokenType.LOGICAL:
        connector = self.consume(TokenType.LOGICAL)
        cond.value = connector.value  # Stores AND/OR on condition
        result.append(cond)
        continue
    result.append(cond)
    break
```

**Edge Case**: "Show students where cgpa > 2 and and age < 25" (double AND)

**Behavior**:
1. Parse first condition (cgpa > 2), next is LOGICAL(AND)
2. Set cond.value = "AND", append
3. Loop continues: try parse_condition()
4. Current = LOGICAL(AND) → not ATTRIBUTE → ParseError

**Result**: Double AND causes parser error (expected, not supported).

#### 12. UPDATE/DELETE Without WHERE

**Semantic validator issues warning**:
```python
if not condition_children:
    warning(f"No condition — all rows in '{ast.value}' will be deleted.")
```

**Warning is non-fatal**: Query still executed.

**Edge Case**: "Update cgpa students" → interpreted as condition, not value update

**Actual behavior**: Parser requires TO_KW after update value, so malformed UPDATE queries fail early.

### Conclusion on Edge Cases

**Summary**:
- **36/36 test cases pass** (100% coverage of documented behavior)
- **Known limitation**: OR optimization not applied (design decision)
- **Potential bug**: GROUP BY in SELECT silently dropped (should error)
- **No ambiguous collisions** between SYNONYMS and schema names
- **All defined TokenTypes are used** except UNKNOWN and FILLER (minor unused types)

---

## APPENDIX: File Reference Map

| Module | File | Key Classes/Functions |
|---|---|---|
| Lexer | [lexer/synonyms.py](lexer/synonyms.py) | `SYNONYMS` dict (150+ entries) |
| | [lexer/tokenizer.py](lexer/tokenizer.py) | `Tokenizer.tokenize()`, `TokenType` enum |
| Parser | [parser/parse_tree.py](parser/parse_tree.py) | `ParseNode` dataclass |
| | [parser/grammar.py](parser/grammar.py) | `Parser` class, 11 parse_* methods |
| Semantic | [semantic/analyzer.py](semantic/analyzer.py) | `SemanticAnalyzer`, 11 _validate_* methods |
| | [semantic/symbol_table.py](semantic/symbol_table.py) | `SymbolTable`, `resolve_column()` |
| Optimizer | [optimizer/optimizer.py](optimizer/optimizer.py) | `optimize()`, `Condition` dataclass |
| Codegen | [codegen/sql_generator.py](codegen/sql_generator.py) | `SQLGenerator`, 11 _xxx generator methods |
| History | [history/history_manager.py](history/history_manager.py) | `HistoryManager` |
| Utils | [utils/errors.py](utils/errors.py) | `LexicalError`, `ParseError`, `SemanticError` |
| | [utils/error_reporter.py](utils/error_reporter.py) | `lexical_error()`, `parse_error()`, `semantic_error()`, `warning()` |
| Data | [schema.json](schema.json) | Table and alias definitions |
| Main | [main.py](main.py) | `compile_query()`, `execute_query()` |
| Tests | [tests/test_integration.py](tests/test_integration.py) | 36 parametrized pytest cases |

---

**END OF TECHNICAL WALKTHROUGH**
