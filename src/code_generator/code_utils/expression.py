import antlr4
from ...parser.MiniJavaParser import MiniJavaParser
from ...semantic.Symtab import (
    MethodSymbol,
    SymbolTable,
    ClassInfo,
    MethodSignature,
    VariableSymbol,
)
from antlr4.tree.Trees import Trees
from typing import Tuple
import re

symbolTable: SymbolTable = None
class_table: dict[str, ClassInfo] = None
methods: list[Tuple[ClassInfo, MiniJavaParser.MethodDeclarationContext]] = None
current_class_name: str = None
current_method_name: str = None
current_method_ctx: MiniJavaParser.MethodDeclarationContext = None
current_method_sig: MethodSignature = None


def generate_expression_context_code(
    expression: MiniJavaParser.ExpressionContext,
) -> str:
    additive_exp = expression.additiveExpression()
    if additive_exp:
        return generate_expression_code(additive_exp)
    else:
        left = generate_expression_code(expression.expression(0))
        right = generate_expression_code(expression.expression(1))
        return f"{left} {expression.op.text} {right}"


def generate_additive_expression_code(
    expression: MiniJavaParser.AdditiveExpressionContext,
) -> str:
    additive_exp = expression.additiveExpression()
    if additive_exp:
        left = generate_expression_code(additive_exp)
        right = generate_expression_code(expression.multiplicativeExpression())
        return f"{left} {expression.op.text} {right}"
    else:
        return generate_expression_code(expression.multiplicativeExpression())


def generate_multiplicative_expression_code(
    expression: MiniJavaParser.MultiplicativeExpressionContext,
) -> str:
    multip_exp = expression.multiplicativeExpression()
    if multip_exp:
        left = generate_expression_code(multip_exp)
        right = generate_expression_code(expression.unaryExpression())
        return f"{left} {expression.op.text} {right}"
    else:
        return generate_expression_code(expression.unaryExpression())


def generate_unary_expression_code(expression: MiniJavaParser.UnaryExpressionContext):
    primary_exp = expression.primaryExpression()
    if primary_exp:
        return generate_expression_code(primary_exp)
    else:
        return f"{expression.NOT().getText()} {generate_expression_code(expression.unaryExpression())}"


def generate_primary_expression_code(
    expression: MiniJavaParser.PrimaryExpressionContext,
):
    exps = [generate_expression_code(p) for p in expression.postfix()]
    exps.insert(0, generate_expression_code(expression.baseExpression()))
    return "".join(exps)


def generate_base_expression_code(expression: MiniJavaParser.BaseExpressionContext):
    id = expression.identifier()
    exps = expression.expression()
    len_exps = len(exps)
    new = expression.NEW()
    lpar = expression.LPAREN()
    if (
        expression.NUMBER()
        or expression.TRUE()
        or expression.FALSE()
        or expression.THIS()
    ):
        return expression.getText()
    elif expression.SUPER():
        return "this->super"
    elif new and id:
        return f"({id.getText()} *)(malloc(sizeof({id.getText()})))"
    elif new and len_exps == 1:
        return f"(IntArray *)(malloc(sizeof(IntArray) + (sizeof(int) * {generate_expression_code(exps[0])})))"
    elif id and lpar:
        exps = [generate_expression_code(exp) for exp in exps]
        exps.insert(0, "this")
        return f"this->{id.getText()}( {','.join(exps)} )"
    elif lpar and len_exps == 1:
        return f"( {generate_expression_code(exps[0])} )"
    elif id:
        return generate_expression_code(id)


def generate_postfix_context_code(expression: MiniJavaParser.PostfixContext):
    lbrack = expression.LBRACK()
    length = expression.LENGTH()
    id = expression.identifier()
    lpar = expression.LPAREN()
    if lbrack:
        return f"->data[{generate_expression_code(expression.expression(0))}]"
    elif length:
        return f"->{length.getText()}"
    elif id and lpar:
        exps: list[MiniJavaParser.ExpressionContext] = expression.expression()
        exps = [generate_expression_code(e) for e in exps]
        exps.insert(0, "this")
        return f"->{id.getText()}({', '.join(exps)})"
    elif id:
        return f"->{id.getText()}"


def generate_identifier_context_code(expression: MiniJavaParser.IdentifierContext):
    return expression.getText()


def generate_expression_code(expression) -> str:
    # print(f"Expression type: {type(expression)}")
    # print(f"Generating code for expression: {expression.getText()}")
    # print(Trees.toStringTree(expression, None, MiniJavaParser))
    # print()
    # print()

    if isinstance(expression, MiniJavaParser.ExpressionContext):
        return generate_expression_context_code(expression)
    elif isinstance(expression, MiniJavaParser.AdditiveExpressionContext):
        return generate_additive_expression_code(expression)
    elif isinstance(expression, MiniJavaParser.MultiplicativeExpressionContext):
        return generate_multiplicative_expression_code(expression)
    elif isinstance(expression, MiniJavaParser.UnaryExpressionContext):
        return generate_unary_expression_code(expression)
    elif isinstance(expression, MiniJavaParser.PrimaryExpressionContext):
        return generate_primary_expression_code(expression)
    elif isinstance(expression, MiniJavaParser.BaseExpressionContext):
        return generate_base_expression_code(expression)
    elif isinstance(expression, MiniJavaParser.PostfixContext):
        return generate_postfix_context_code(expression)
    elif isinstance(expression, MiniJavaParser.IdentifierContext):
        return generate_identifier_context_code(expression)
