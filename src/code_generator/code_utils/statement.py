from ..text_utils import TextBuffer
from ...parser.MiniJavaParser import MiniJavaParser
from .expression import generate_expression_code
from ..convert_utils import get_c_type
from ...semantic.MiniJavaSemanticAnalyzer import Type
from antlr4.tree.Trees import Trees


def generate_var_declaration_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
    ctx: MiniJavaParser.VarDeclarationContext = ctx.varDeclaration()
    mini_type = Type(ctx.miniType().getText())
    c_mini_type = get_c_type(mini_type)
    id = generate_expression_code(ctx.identifier())
    buffer.write_line(f"{c_mini_type} {id};")


def generate_expression_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
    buffer.write_line(generate_expression_code(ctx.expression(0)) + ";")


def generate_continue_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
    buffer.write_line("continue;")


def generate_break_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
    buffer.write_line("break;")


def generate_assignment_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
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


def generate_primary_expression_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
    var = generate_expression_code(ctx.primaryExpression())
    expr = generate_expression_code(ctx.expression(0))
    buffer.write_line(f"{var} = {expr};")


def generate_println_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
    exp = generate_expression_code(ctx.expression(0))
    buffer.write_line(f'    printf("%d\\n", {exp});')


def generate_for_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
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
    generate_statement_code(ctx.statement(0), buffer)


def generate_do_while_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
    buffer.write("do ")
    buffer.write("{")
    generate_statement_code(ctx.statement(0))
    buffer.write("}")
    cond = generate_expression_code(ctx.expression(0))
    buffer.write(f"while ({cond});")


def generate_while_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
    cond = generate_expression_code(ctx.expression(0))
    buffer.write_line(f"while ({cond})")
    buffer.write_line("{")
    generate_statement_code(ctx.statement(0), buffer)
    buffer.write_line("}")


def generate_if_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
    cond = generate_expression_code(ctx.expression(0))
    buffer.write_line(f"if ({cond})")
    buffer.write_line("{")
    generate_statement_code(ctx.statement(0), buffer)
    buffer.write_line("}")
    if ctx.ELSE():
        buffer.write("else ")
        generate_statement_code(ctx.statement(1), buffer) if ctx.ELSE() else ""


def generate_between_brace_statement_code(
    ctx: MiniJavaParser.StatementContext, buffer: TextBuffer
):
    buffer.write_line("{")
    for stmt in ctx.statement():
        generate_statement_code(stmt, buffer)
    buffer.write_line("}")


def generate_statement_code(ctx: MiniJavaParser.StatementContext, buffer: TextBuffer):
    # print(f"Statement type: {type(ctx)}")
    # print(f"Generating code for Statement: {ctx.getText()}")
    # print(Trees.toStringTree(ctx, None, MiniJavaParser))
    # print()

    # Block statement: { ... }
    if ctx.LBRACE():
        generate_between_brace_statement_code(ctx, buffer)

    # If statement
    elif ctx.IF():
        generate_if_statement_code(ctx, buffer)

    # Do-while loop
    elif ctx.DO():
        generate_do_while_statement_code(ctx, buffer)

    # While loop
    elif ctx.WHILE():
        generate_while_statement_code(ctx, buffer)

    # For loop
    elif ctx.FOR():
        generate_for_statement_code(ctx, buffer)

    # Println statement
    elif ctx.PRINTLN():
        generate_println_statement_code(ctx, buffer)

    # Assignment: pe = expr;
    elif ctx.primaryExpression():
        generate_primary_expression_statement_code(ctx, buffer)

    # Assignment: id = expr;
    elif ctx.identifier() and ctx.expression():
        generate_assignment_statement_code(ctx, buffer)

    # Break
    elif ctx.BREAK():
        generate_break_statement_code(ctx, buffer)

    # Continue
    elif ctx.CONTINUE():
        generate_continue_statement_code(ctx, buffer)

    # Expression-only statement
    elif ctx.expression():
        generate_expression_statement_code(ctx, buffer)

    # var decelaration
    elif ctx.varDeclaration():
        generate_var_declaration_statement_code(ctx, buffer)

    return buffer


def generate_method_body_statements_code(
    statements: list[MiniJavaParser.StatementContext],
    buffer: TextBuffer,
) -> TextBuffer:
    for statement in statements:
        generate_statement_code(statement, buffer)
        # generate_statement_code(statement, buffer)
