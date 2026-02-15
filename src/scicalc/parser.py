"""
Expression parser for scicalc.

This module implements a recursive descent parser with operator precedence
for mathematical expressions.
"""

import re
from enum import Enum, auto
from typing import List, Union, Optional
from dataclasses import dataclass


class TokenType(Enum):
    """Token types for the lexer."""
    NUMBER = auto()
    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    POWER = auto()
    MODULO = auto()
    LPAREN = auto()
    RPAREN = auto()
    IDENTIFIER = auto()
    COMMA = auto()
    EOF = auto()


@dataclass
class Token:
    """Represents a token in the expression."""
    type: TokenType
    value: Union[float, str, None]
    position: int


class Lexer:
    """Tokenizes mathematical expressions."""

    def __init__(self, text: str):
        self.text = text
        self.pos = 0
        self.current_char = self.text[0] if text else None

    def error(self, msg: str = "Invalid character"):
        """Raise a lexer error."""
        raise ValueError(f"Lexer error at position {self.pos}: {msg}")

    def advance(self):
        """Move to the next character."""
        self.pos += 1
        if self.pos >= len(self.text):
            self.current_char = None
        else:
            self.current_char = self.text[self.pos]

    def skip_whitespace(self):
        """Skip whitespace characters."""
        while self.current_char is not None and self.current_char.isspace():
            self.advance()

    def read_number(self) -> float:
        """Read a number (integer or float)."""
        num_str = ''
        start_pos = self.pos

        # Handle negative numbers
        if self.current_char == '-':
            num_str += '-'
            self.advance()

        # Read digits and decimal point
        has_decimal = False
        while self.current_char is not None and (
            self.current_char.isdigit() or self.current_char == '.'
        ):
            if self.current_char == '.':
                if has_decimal:
                    self.error("Multiple decimal points in number")
                has_decimal = True
            num_str += self.current_char
            self.advance()

        # Handle scientific notation
        if self.current_char in ('e', 'E'):
            num_str += self.current_char
            self.advance()
            if self.current_char in ('+', '-'):
                num_str += self.current_char
                self.advance()
            while self.current_char is not None and self.current_char.isdigit():
                num_str += self.current_char
                self.advance()

        try:
            return float(num_str)
        except ValueError:
            raise ValueError(f"Invalid number format: {num_str}")

    def read_identifier(self) -> str:
        """Read an identifier (variable or function name)."""
        identifier = ''
        while self.current_char is not None and (
            self.current_char.isalnum() or self.current_char == '_'
        ):
            identifier += self.current_char
            self.advance()
        return identifier

    def get_next_token(self) -> Token:
        """Get the next token from the input."""
        while self.current_char is not None:
            if self.current_char.isspace():
                self.skip_whitespace()
                continue

            pos = self.pos

            if self.current_char.isdigit() or (
                self.current_char == '.' and
                self.pos + 1 < len(self.text) and
                self.text[self.pos + 1].isdigit()
            ):
                return Token(TokenType.NUMBER, self.read_number(), pos)

            if self.current_char.isalpha() or self.current_char == '_':
                identifier = self.read_identifier()
                return Token(TokenType.IDENTIFIER, identifier, pos)

            if self.current_char == '+':
                self.advance()
                return Token(TokenType.PLUS, '+', pos)

            if self.current_char == '-':
                # Check if it's a negative number or subtraction
                next_pos = self.pos + 1
                if next_pos < len(self.text) and (
                    self.text[next_pos].isdigit() or self.text[next_pos] == '.'
                ):
                    # Could be negative number - let read_number handle it
                    return Token(TokenType.NUMBER, self.read_number(), pos)
                self.advance()
                return Token(TokenType.MINUS, '-', pos)

            if self.current_char == '*':
                self.advance()
                if self.current_char == '*':
                    self.advance()
                    return Token(TokenType.POWER, '**', pos)
                return Token(TokenType.MULTIPLY, '*', pos)

            if self.current_char == '/':
                self.advance()
                return Token(TokenType.DIVIDE, '/', pos)

            if self.current_char == '%':
                self.advance()
                return Token(TokenType.MODULO, '%', pos)

            if self.current_char == '(':
                self.advance()
                return Token(TokenType.LPAREN, '(', pos)

            if self.current_char == ')':
                self.advance()
                return Token(TokenType.RPAREN, ')', pos)

            if self.current_char == ',':
                self.advance()
                return Token(TokenType.COMMA, ',', pos)

            self.error(f"Unknown character: '{self.current_char}'")

        return Token(TokenType.EOF, None, self.pos)


class ASTNode:
    """Base class for AST nodes."""
    pass


@dataclass
class NumberNode(ASTNode):
    """Represents a number in the AST."""
    value: float


@dataclass
class VariableNode(ASTNode):
    """Represents a variable reference."""
    name: str


@dataclass
class BinaryOpNode(ASTNode):
    """Represents a binary operation."""
    left: ASTNode
    operator: str
    right: ASTNode


@dataclass
class UnaryOpNode(ASTNode):
    """Represents a unary operation (e.g., -x)."""
    operator: str
    operand: ASTNode


@dataclass
class FunctionCallNode(ASTNode):
    """Represents a function call."""
    name: str
    arguments: List[ASTNode]


class Parser:
    """
    Recursive descent parser for mathematical expressions.

    Grammar:
        expression   : term ((PLUS | MINUS) term)*
        term         : factor ((MULTIPLY | DIVIDE | MODULO) factor)*
        factor       : power
        power        : unary (POWER unary)*
        unary        : (PLUS | MINUS) unary | primary
        primary      : NUMBER | IDENTIFIER | function_call | LPAREN expression RPAREN
        function_call: IDENTIFIER LPAREN (expression (COMMA expression)*)? RPAREN
    """

    def __init__(self, text: str):
        self.lexer = Lexer(text)
        self.current_token = self.lexer.get_next_token()

    def error(self, msg: str = "Invalid syntax"):
        """Raise a parser error."""
        raise ValueError(
            f"Parser error at position {self.current_token.position}: {msg}"
        )

    def eat(self, token_type: TokenType):
        """Consume a token of the expected type."""
        if self.current_token.type == token_type:
            self.current_token = self.lexer.get_next_token()
        else:
            self.error(
                f"Expected {token_type.name}, got {self.current_token.type.name}"
            )

    def parse(self) -> ASTNode:
        """Parse the expression and return the AST."""
        if self.current_token.type == TokenType.EOF:
            self.error("Empty expression")
        node = self.expression()
        if self.current_token.type != TokenType.EOF:
            self.error("Unexpected token after expression")
        return node

    def expression(self) -> ASTNode:
        """Parse an addition/subtraction expression."""
        node = self.term()

        while self.current_token.type in (TokenType.PLUS, TokenType.MINUS):
            token = self.current_token
            if token.type == TokenType.PLUS:
                self.eat(TokenType.PLUS)
            else:
                self.eat(TokenType.MINUS)
            node = BinaryOpNode(left=node, operator=token.value, right=self.term())

        return node

    def term(self) -> ASTNode:
        """Parse a multiplication/division/modulo expression."""
        node = self.factor()

        while self.current_token.type in (
            TokenType.MULTIPLY, TokenType.DIVIDE, TokenType.MODULO
        ):
            token = self.current_token
            if token.type == TokenType.MULTIPLY:
                self.eat(TokenType.MULTIPLY)
            elif token.type == TokenType.DIVIDE:
                self.eat(TokenType.DIVIDE)
            else:
                self.eat(TokenType.MODULO)
            node = BinaryOpNode(left=node, operator=token.value, right=self.factor())

        return node

    def factor(self) -> ASTNode:
        """Parse a factor (delegates to power)."""
        return self.power()

    def power(self) -> ASTNode:
        """Parse a power expression."""
        node = self.unary()

        if self.current_token.type == TokenType.POWER:
            self.eat(TokenType.POWER)
            # Right associative: 2**3**2 = 2**(3**2)
            node = BinaryOpNode(left=node, operator='**', right=self.power())

        return node

    def unary(self) -> ASTNode:
        """Parse a unary expression."""
        token = self.current_token

        if token.type == TokenType.PLUS:
            self.eat(TokenType.PLUS)
            return UnaryOpNode(operator='+', operand=self.unary())
        elif token.type == TokenType.MINUS:
            self.eat(TokenType.MINUS)
            return UnaryOpNode(operator='-', operand=self.unary())

        return self.primary()

    def primary(self) -> ASTNode:
        """Parse a primary expression."""
        token = self.current_token

        if token.type == TokenType.NUMBER:
            self.eat(TokenType.NUMBER)
            return NumberNode(value=token.value)

        elif token.type == TokenType.IDENTIFIER:
            identifier = token.value
            self.eat(TokenType.IDENTIFIER)

            # Check if it's a function call
            if self.current_token.type == TokenType.LPAREN:
                self.eat(TokenType.LPAREN)
                arguments = []

                if self.current_token.type != TokenType.RPAREN:
                    arguments.append(self.expression())

                    while self.current_token.type == TokenType.COMMA:
                        self.eat(TokenType.COMMA)
                        arguments.append(self.expression())

                self.eat(TokenType.RPAREN)
                return FunctionCallNode(name=identifier, arguments=arguments)

            # It's a variable
            return VariableNode(name=identifier)

        elif token.type == TokenType.LPAREN:
            self.eat(TokenType.LPAREN)
            node = self.expression()
            self.eat(TokenType.RPAREN)
            return node

        self.error(f"Unexpected token: {token.type.name}")
