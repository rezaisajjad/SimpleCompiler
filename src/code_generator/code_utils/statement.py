from ..text_utils import TextBuffer
from ...parser.MiniJavaParser import MiniJavaParser
from .expression import generate_expression_code
from ..convert_utils import get_c_type
from ...semantic.MiniJavaSemanticAnalyzer import Type
from antlr4.tree.Trees import Trees

def visitStatement(ctx: MiniJavaParser.StatementContext, buffer: TextBuffer):
    # print(f"Statement type: {type(ctx)}")
    # print(f"Generating code for Statement: {ctx.getText()}")
    # print(Trees.toStringTree(ctx, None, MiniJavaParser))
    # print()
    
    # Block statement: { ... }
    if ctx.LBRACE():
        buffer.write_line("{")
        for stmt in ctx.statement():
            visitStatement(stmt, buffer)
        buffer.write_line("}")

    # If statement
    elif ctx.IF():
        cond = generate_expression_code(ctx.expression(0))
        buffer.write_line(f"if ({cond})")
        buffer.write_line("{")
        visitStatement(ctx.statement(0), buffer)
        buffer.write_line("}")
        if ctx.ELSE():
            buffer.write("else ")
            visitStatement(ctx.statement(1), buffer) if ctx.ELSE() else ""

    # While loop
    elif ctx.WHILE():
        cond = generate_expression_code(ctx.expression(0))
        buffer.write_line(f"while ({cond})")
        buffer.write_line("{")
        visitStatement(ctx.statement(0), buffer)
        buffer.write_line("}")

    # For loop
    elif ctx.FOR():
        init = (
            generate_expression_code(ctx.identifier(0))
            + " = "
            + generate_expression_code(ctx.expression(0))
            if ctx.identifier(0)
            else ""
        )
        cond = generate_expression_code(ctx.expression(0)) if ctx.expression(0) else ""
        incr = (
            generate_expression_code(ctx.identifier(1))
            + " = "
            + generate_expression_code(ctx.expression(1))
            if ctx.identifier(1)
            else ""
        )
        buffer.write(f"for ({init}; {cond}; {incr})")
        visitStatement(ctx.statement(0), buffer)

    # Do-while loop
    elif ctx.DO():
        buffer.write("do ")
        buffer.write("{")
        visitStatement(ctx.statement(0))
        buffer.write("}")
        cond = generate_expression_code(ctx.expression(0))
        buffer.write(f"while ({cond});")

    # Println statement
    elif ctx.PRINTLN():
        exp = generate_expression_code(ctx.expression(0))
        buffer.write_line(f'    printf("%d\\n", {exp});')

    # Assignment: pe = expr;
    elif ctx.primaryExpression():
        var = generate_expression_code(ctx.primaryExpression())
        expr = generate_expression_code(ctx.expression(0))
        buffer.write_line(f"{var} = {expr};")

    # Assignment: id = expr;
    elif ctx.identifier() and ctx.expression():
        id = generate_expression_code(ctx.identifier(0))
        expr0 = generate_expression_code(ctx.expression(0))
        expr1 = generate_expression_code(ctx.expression(1))
        if ctx.miniType():
            mini_type = Type(ctx.miniType().getText())
            c_mini_type = get_c_type(mini_type)
            buffer.write_line(f"{c_mini_type} {id} = {expr0};")
        elif ctx.LBRACK():
            buffer.write_line(f"{id}[{expr0}] = {expr1};")
        else:
            buffer.write_line(f"{id} = {expr0};")

    # Break
    elif ctx.BREAK():
        buffer.write_line("break;")

    # Continue
    elif ctx.CONTINUE():
        buffer.write_line("continue;")

    # Expression-only statement
    elif ctx.expression():
        buffer.write_line(generate_expression_code(ctx.expression(0)) + ";")

    # var decelaration
    elif ctx.varDeclaration():
        ctx: MiniJavaParser.VarDeclarationContext = ctx.varDeclaration()
        mini_type = Type(ctx.miniType().getText())
        c_mini_type = get_c_type(mini_type)
        id = generate_expression_code(ctx.identifier())
        buffer.write_line(f"{c_mini_type} {id};")

    return buffer


def generate_method_body_statements_code(
    statements: list[MiniJavaParser.StatementContext],
    buffer: TextBuffer,
) -> TextBuffer:
    for statement in statements:
        visitStatement(statement, buffer)
        # generate_statement_code(statement, buffer)
