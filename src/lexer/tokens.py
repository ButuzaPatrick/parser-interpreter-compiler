from dataclasses import dataclass
from enum import auto, IntEnum

class TokenKind(IntEnum):
    # literals
    INT_LITERAL = auto() # 12
    BOOL_LITERAL = auto() # true/false

    # identifiers
    IDENTIFIER = auto() # x, Point, someVar
    STRING = auto()
    NUMBER = auto()

    # primatives
    TYPE_INT = auto() # int
    TYPE_BOOl = auto() # bool

    # keywords
    KW_FN = auto() # fn
    KW_STRUCT = auto() # struct
    KW_RETURN = auto() # return
    KW_IF = auto() # if
    KW_ELSE = auto() # else
    KW_WHILE = auto() # while

    # arithmetic
    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()
    PLUS_PLUS = auto() # ++
    MINUS_MINUS = auto() # --
    MOD = auto() # %

    # logic
    AND = auto() # &&
    OR = auto() # ||
    NOT = auto() # !

    # comparison
    EQ_EQ = auto() # ==
    NOT_EQ = auto() # !=
    LT = auto() # <
    LT_EQ = auto() # <=
    GT = auto() # >
    GT_EQ = auto() # >=

    # assignment
    EQ = auto()
    PLUS_EQ = auto() # +=
    MINUS_EQ = auto() # -=
    STAR_EQ = auto() # *=
    SLASH_EQ = auto() # /=

    # grammar
    LPAREN = auto() # (
    RPAREN = auto() # )
    LBRACE = auto() # {
    RBRACE = auto() # }
    SEMICOLON = auto()
    COMMA = auto()
    DOT = auto()
    COMMENT = auto() # //

    # special
    EOF = auto() # end of file/line
    UKNOWN = auto() # unrecognised character

@dataclass
class Token:
    Kind: TokenKind
    Value: str

def TokenKindString(kind: TokenKind) -> str:
    match kind:
        # literals
        case TokenKind.INT_LITERAL:
            return "INT_LITERAL"
        case TokenKind.BOOL_LITERAL:
            return "BOOL_LITERAL"
        case TokenKind.STRING:
            return "STRING"
        case TokenKind.NUMBER:
            return "NUMBER"

        # identifiers
        case TokenKind.IDENTIFIER:
            return "IDENTIFIER"

        # primatives
        case TokenKind.TYPE_INT:
            return "int"
        case TokenKind.TYPE_BOOl:
            return "bool"

        # keywords
        case TokenKind.KW_FN:
            return "fn"
        case TokenKind.KW_STRUCT:
            return "struct"
        case TokenKind.KW_RETURN:
            return "return"
        case TokenKind.KW_IF:
            return "if"
        case TokenKind.KW_ELSE:
            return "else"
        case TokenKind.KW_WHILE:
            return "while"

        # arithmetic
        case TokenKind.PLUS:
            return "+"
        case TokenKind.MINUS:
            return "-"
        case TokenKind.STAR:
            return "*"
        case TokenKind.SLASH:
            return "/"
        case TokenKind.PLUS_PLUS:
            return "++"
        case TokenKind.MINUS_MINUS:
            return "--"
        case TokenKind.MOD:
            return "%"

        # logic
        case TokenKind.AND:
            return "&&"
        case TokenKind.OR:
            return "||"
        case TokenKind.NOT:
            return "!"

        # comparison
        case TokenKind.EQ_EQ:
            return "=="
        case TokenKind.NOT_EQ:
            return "!="
        case TokenKind.LT:
            return "<"
        case TokenKind.LT_EQ:
            return "<="
        case TokenKind.GT:
            return ">"
        case TokenKind.GT_EQ:
            return ">="

        # assigment
        case TokenKind.EQ:
            return "="
        case TokenKind.PLUS_EQ:
            return "+="
        case TokenKind.MINUS_EQ:
            return "-="
        case TokenKind.STAR_EQ:
            return "*="
        case TokenKind.SLASH_EQ:
            return "/="

        # grammar
        case TokenKind.LPAREN:
            return "("
        case TokenKind.RPAREN:
            return ")"
        case TokenKind.LBRACE:
            return "{"
        case TokenKind.RBRACE:
            return "}"
        case TokenKind.SEMICOLON:
            return ";"
        case TokenKind.COMMA:
            return ","
        case TokenKind.DOT:
            return "."
        case TokenKind.COMMENT:
            return "//"

        # special
        case TokenKind.EOF:
            return "EOF"
        case TokenKind.UKNOWN:
            return "UNKNOWN"

        case _:
            return f"<TokenKind={kind}>"

def Debug(token: Token) -> str:
    if token.Kind == TokenKind.IDENTIFIER or token.kind == TokenKind.NUMBER or token.kind == TokenKind.STRING:
        print(f"{token.kind} {token.Value}")
    else:
        print(f"{token.kind}")