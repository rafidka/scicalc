"""
Unit tests for the parser module.
"""

import pytest
from scicalc.parser import (
    Parser, Lexer, Token, TokenType,
    NumberNode, VariableNode, BinaryOpNode, UnaryOpNode, FunctionCallNode
)


class TestLexer:
    """Test the lexer/tokenizer."""

    def test_single_digit(self):
        lexer = Lexer("5")
        token = lexer.get_next_token()
        assert token.type == TokenType.NUMBER
        assert token.value == 5.0

    def test_multi_digit(self):
        lexer = Lexer("123")
        token = lexer.get_next_token()
        assert token.type == TokenType.NUMBER
        assert token.value == 123.0

    def test_float(self):
        lexer = Lexer("3.14")
        token = lexer.get_next_token()
        assert token.type == TokenType.NUMBER
        assert token.value == 3.14

    def test_scientific_notation(self):
        lexer = Lexer("1.5e10")
        token = lexer.get_next_token()
        assert token.type == TokenType.NUMBER
        assert token.value == 1.5e10

    def test_operators(self):
        lexer = Lexer("+ - * / ** %")
        assert lexer.get_next_token().type == TokenType.PLUS
        assert lexer.get_next_token().type == TokenType.MINUS
        assert lexer.get_next_token().type == TokenType.MULTIPLY
        assert lexer.get_next_token().type == TokenType.DIVIDE
        assert lexer.get_next_token().type == TokenType.POWER
        assert lexer.get_next_token().type == TokenType.MODULO

    def test_parentheses(self):
        lexer = Lexer("()")
        assert lexer.get_next_token().type == TokenType.LPAREN
        assert lexer.get_next_token().type == TokenType.RPAREN

    def test_identifier(self):
        lexer = Lexer("foo")
        token = lexer.get_next_token()
        assert token.type == TokenType.IDENTIFIER
        assert token.value == "foo"

    def test_whitespace_ignored(self):
        lexer = Lexer("  5  +  3  ")
        assert lexer.get_next_token().type == TokenType.NUMBER
        assert lexer.get_next_token().type == TokenType.PLUS
        assert lexer.get_next_token().type == TokenType.NUMBER

    def test_complex_expression(self):
        lexer = Lexer("2 * (3 + 4)")
        tokens = []
        while True:
            token = lexer.get_next_token()
            tokens.append(token.type)
            if token.type == TokenType.EOF:
                break
        expected = [
            TokenType.NUMBER,
            TokenType.MULTIPLY,
            TokenType.LPAREN,
            TokenType.NUMBER,
            TokenType.PLUS,
            TokenType.NUMBER,
            TokenType.RPAREN,
            TokenType.EOF
        ]
        assert tokens == expected


class TestParser:
    """Test the parser."""

    def test_single_number(self):
        parser = Parser("42")
        ast = parser.parse()
        assert isinstance(ast, NumberNode)
        assert ast.value == 42.0

    def test_addition(self):
        parser = Parser("2 + 3")
        ast = parser.parse()
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '+'
        assert isinstance(ast.left, NumberNode)
        assert ast.left.value == 2.0
        assert isinstance(ast.right, NumberNode)
        assert ast.right.value == 3.0

    def test_subtraction(self):
        parser = Parser("5 - 3")
        ast = parser.parse()
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '-'

    def test_multiplication(self):
        parser = Parser("4 * 5")
        ast = parser.parse()
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '*'

    def test_division(self):
        parser = Parser("10 / 2")
        ast = parser.parse()
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '/'

    def test_power(self):
        parser = Parser("2 ** 3")
        ast = parser.parse()
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '**'

    def test_modulo(self):
        parser = Parser("10 % 3")
        ast = parser.parse()
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '%'

    def test_operator_precedence(self):
        # 2 + 3 * 4 should be 2 + (3 * 4)
        parser = Parser("2 + 3 * 4")
        ast = parser.parse()
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '+'
        assert isinstance(ast.left, NumberNode)
        assert ast.left.value == 2.0
        assert isinstance(ast.right, BinaryOpNode)
        assert ast.right.operator == '*'

    def test_parentheses(self):
        # (2 + 3) * 4 should be different from 2 + 3 * 4
        parser = Parser("(2 + 3) * 4")
        ast = parser.parse()
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '*'
        assert isinstance(ast.left, BinaryOpNode)
        assert ast.left.operator == '+'

    def test_nested_parentheses(self):
        parser = Parser("((2 + 3) * 4)")
        ast = parser.parse()
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '*'

    def test_unary_minus(self):
        parser = Parser("-5")
        ast = parser.parse()
        assert isinstance(ast, UnaryOpNode)
        assert ast.operator == '-'
        assert isinstance(ast.operand, NumberNode)
        assert ast.operand.value == 5.0

    def test_unary_plus(self):
        parser = Parser("+5")
        ast = parser.parse()
        assert isinstance(ast, UnaryOpNode)
        assert ast.operator == '+'

    def test_double_unary(self):
        parser = Parser("--5")
        ast = parser.parse()
        assert isinstance(ast, UnaryOpNode)
        assert ast.operator == '-'
        assert isinstance(ast.operand, UnaryOpNode)

    def test_variable(self):
        parser = Parser("x")
        ast = parser.parse()
        assert isinstance(ast, VariableNode)
        assert ast.name == 'x'

    def test_function_call_no_args(self):
        # This should fail as we need at least the check
        # but let's test proper function calls
        pass

    def test_function_call_one_arg(self):
        parser = Parser("sin(0)")
        ast = parser.parse()
        assert isinstance(ast, FunctionCallNode)
        assert ast.name == 'sin'
        assert len(ast.arguments) == 1
        assert isinstance(ast.arguments[0], NumberNode)

    def test_function_call_multiple_args(self):
        parser = Parser("pow(2, 3)")
        ast = parser.parse()
        assert isinstance(ast, FunctionCallNode)
        assert ast.name == 'pow'
        assert len(ast.arguments) == 2

    def test_nested_function_calls(self):
        parser = Parser("sin(cos(0))")
        ast = parser.parse()
        assert isinstance(ast, FunctionCallNode)
        assert ast.name == 'sin'
        assert isinstance(ast.arguments[0], FunctionCallNode)
        assert ast.arguments[0].name == 'cos'

    def test_complex_expression(self):
        parser = Parser("2 * x + sin(pi / 2)")
        ast = parser.parse()
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '+'

    def test_power_associativity(self):
        # 2 ** 3 ** 2 should be 2 ** (3 ** 2) = 2 ** 9 = 512
        parser = Parser("2 ** 3 ** 2")
        ast = parser.parse()
        assert isinstance(ast, BinaryOpNode)
        assert ast.operator == '**'
        assert isinstance(ast.right, BinaryOpNode)
        assert ast.right.operator == '**'

    def test_empty_expression_error(self):
        with pytest.raises(ValueError, match="Empty expression"):
            parser = Parser("")
            parser.parse()

    def test_invalid_syntax_error(self):
        with pytest.raises(ValueError):
            parser = Parser("2 +")
            parser.parse()

    def test_mismatched_parentheses(self):
        with pytest.raises(ValueError):
            parser = Parser("(2 + 3")
            parser.parse()

    def test_unexpected_token_error(self):
        with pytest.raises(ValueError):
            parser = Parser("2 3")
            parser.parse()
