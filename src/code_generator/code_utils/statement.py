from ..text_utils import TextBuffer
from ...parser.MiniJavaParser import MiniJavaParser
from .expression import (
    generate_expression_code,
    # find_method_symbol_in_class,
    # find_symbol_in_current_method,
    # resolve_id,
)
from ..convert_utils import C_TYPES, get_c_type, get_c_method_name
from ...semantic.MiniJavaSemanticAnalyzer import Type
from antlr4.tree.Trees import Trees
from ...semantic.MiniJavaSemanticAnalyzer import (
    ClassInfo,
    SymbolTable,
    MethodSignature,
    VariableSymbol,
    MethodSymbol,
)
from typing import Tuple
import re

counter = 1
symbolTable: SymbolTable = None
class_table: dict[str, ClassInfo] = None
methods: list[Tuple[ClassInfo, MiniJavaParser.MethodDeclarationContext]] = None
current_class_name: str = None
current_method_name: str = None
current_method_ctx: MiniJavaParser.MethodDeclarationContext = None
current_method_sig: MethodSignature = None


def generate_var_declaration_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    ctx: MiniJavaParser.VarDeclarationContext = ctx.varDeclaration()
    mini_type = Type(ctx.miniType().getText())
    c_mini_type = get_c_type(mini_type)
    id = generate_expression_code(ctx.identifier())
    buffer.write_line(f"{c_mini_type} {id};")


def generate_expression_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    buffer.write_line(generate_expression_code(ctx.expression(0)) + ";")


def generate_continue_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    buffer.write_line("continue;")


def generate_break_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    buffer.write_line("break;")


def generate_initialize_array_code(
    id: str,
    expr: str,
    buffer: TextBuffer,
):
    arr_len = expr.split("(sizeof(int) *")[1].strip().split(")))")[0].strip()
    buffer.write_line(f"{id}->data = (int *)((char *){id} + sizeof(IntArray));")
    buffer.write_line(f"{id}->length = {arr_len};")


def generate_initialize_class_code(
    mini_type: Type,
    id: str,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    obj_class = class_table[mini_type.name]
    sc = obj_class.super_class
    if sc:
        sc_type = Type(obj_class.super_class.name)
        sc_c_type = get_c_type(sc_type)
        sc_id = f"{id}_super"
        buffer.write_line(
            f"{sc_c_type} {sc_id} = ({sc_c_type})(malloc(sizeof({sc_c_type})));"
        )
        buffer.write_line(f"{id}->super = {sc_id};")
        generate_initialize_class_code(sc_type, sc_id, class_table, buffer)
    for method_name in obj_class.methods.keys():
        c_method_name = get_c_method_name(obj_class.name, method_name)
        buffer.write_line(f"{id}->{method_name} = {c_method_name};")


def generate_assignment_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    id = generate_expression_code(ctx.identifier(0))
    expr0 = generate_expression_code(ctx.expression(0))

    if ctx.miniType():
        mini_type = Type(ctx.miniType().getText())
        c_mini_type = get_c_type(mini_type)
        buffer.write_line(f"{c_mini_type} {id} = {expr0};")
        if mini_type.name not in C_TYPES:
            generate_initialize_class_code(mini_type, id, class_table, buffer)
        elif mini_type.name == "int[]":
            generate_initialize_array_code(id, expr0, buffer)
    elif ctx.LBRACK():
        expr1 = generate_expression_code(ctx.expression(1))
        buffer.write_line(f"{id}[{expr0}] = {expr1};")
    else:
        buffer.write_line(f"{id} = {expr0};")


def generate_primary_expression_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    var = generate_expression_code(ctx.primaryExpression())
    expr = generate_expression_code(ctx.expression(0))
    buffer.write_line(f"{var} = {expr};")


def generate_println_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    exp = generate_expression_code(ctx.expression(0))
    buffer.write_line(f'    printf("%d\\n", {exp});')


def generate_for_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    global counter
    counter += 1
    _counter = counter

    init = (
        generate_expression_code(ctx.identifier(0))
        + " = "
        + generate_expression_code(ctx.expression(0))
        if ctx.identifier(0)
        else ""
    )
    cond = generate_expression_code(ctx.expression(1)) if ctx.expression(1) else ""
    incr = (
        generate_expression_code(ctx.identifier(1))
        + " = "
        + generate_expression_code(ctx.expression(2))
        if ctx.identifier(1)
        else ""
    )

    ### loop unrolling
    try:
        id0 = ctx.identifier(0)
        id0_v = generate_expression_code(ctx.expression(0))
        exp1 = ctx.expression(1)
        id1 = ctx.identifier(1)
        if id0 and id0_v and exp1 and id1:
            match = re.match(r"^\s*(\w+)\s*<\s*(\d+(?:\.\d+)?)\s*$", cond)
            name, cond_number = match.groups()
            match = re.match(
                r"^\s*(\w+)\s*=\s*(\w+)\s*([+-])\s*(\d+(?:\.\d+)?)\s*$", incr
            )
            target, source, operator, sum_number = match.groups()
            print("--------------------------------------------------")
            print(name, cond_number)
            print(name, cond_number, id0_v, target, source, operator, sum_number)
            _temp_buffer = TextBuffer()
            generate_statement_code(
                ctx.statement(0), class_info, class_table, _temp_buffer
            )
            if abs(int(cond_number) - int(id0_v)) / int(sum_number) <= 20:
                i = int(id0_v)
                step = int(sum_number)
                while i < int(cond_number) and operator == "+":
                    buffer.write_line(
                        _temp_buffer.getvalue()
                        .replace(name, str(i)).strip()[1:-1]
                    )
                    i += step
                return buffer
    except Exception as e:
        pass

    buffer.write_line(f"{init};")
    buffer.write_line(f"for_start_{_counter}:;")
    buffer.write_line(f"if (!({cond}))")
    buffer.write_line(f"goto for_end_{_counter};")
    generate_statement_code(ctx.statement(0), class_info, class_table, buffer)
    buffer.write_line(f"{incr};")
    buffer.write_line(f"goto for_start_{_counter};")
    buffer.write_line(f"for_end_{_counter}:;")


def generate_do_while_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    global counter
    counter += 1
    _counter = counter

    buffer.write(f"do_start_{_counter}:;")
    generate_statement_code(ctx.statement(0), class_info, class_table, buffer)
    cond = generate_expression_code(ctx.expression(0))
    buffer.write(f"if ({cond})")
    buffer.write(f"goto do_start_{_counter};")


def generate_while_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    global counter
    counter += 1
    _counter = counter

    cond = generate_expression_code(ctx.expression(0))
    buffer.write_line(f"do_start_{_counter}:;")
    buffer.write_line(f"if (!({cond}))")
    buffer.write_line(f"goto do_end_{_counter};")
    generate_statement_code(ctx.statement(0), class_info, class_table, buffer)
    buffer.write_line(f"goto do_start_{_counter};")
    buffer.write_line(f"do_end_{_counter}:;")


def generate_if_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    global counter
    counter += 1
    _counter = counter

    cond = generate_expression_code(ctx.expression(0))
    buffer.write_line(f"if (!({cond}))")
    buffer.write_line(f"goto else_start_{_counter};")
    generate_statement_code(ctx.statement(0), class_info, class_table, buffer)
    buffer.write_line(f"goto if_end_{_counter};")
    buffer.write_line(f"else_start_{_counter}:;")
    if ctx.ELSE():
        (
            generate_statement_code(ctx.statement(1), class_info, class_table, buffer)
            if ctx.ELSE()
            else ""
        )
    buffer.write_line(f"if_end_{_counter}:;")


def generate_between_brace_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    buffer.write_line("{")
    for stmt in ctx.statement():
        generate_statement_code(stmt, class_info, class_table, buffer)
    buffer.write_line("}")


def generate_statement_code(
    ctx: MiniJavaParser.StatementContext,
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    # print("+++===+++===+++===+++===+++===+++===+++===")
    # print(f"Statement type: {type(ctx)}")
    # print(f"Generating code for Statement: {ctx.getText()}")
    # print(Trees.toStringTree(ctx, None, MiniJavaParser))
    # print("+++===+++===+++===+++===+++===+++===+++===")
    # print()

    # Block statement: { ... }
    if ctx.LBRACE():
        generate_between_brace_statement_code(ctx, class_info, class_table, buffer)

    # If statement
    elif ctx.IF():
        generate_if_statement_code(ctx, class_info, class_table, buffer)

    # Do-while loop
    elif ctx.DO():
        generate_do_while_statement_code(ctx, class_info, class_table, buffer)

    # While loop
    elif ctx.WHILE():
        generate_while_statement_code(ctx, class_info, class_table, buffer)

    # For loop
    elif ctx.FOR():
        generate_for_statement_code(ctx, class_info, class_table, buffer)

    # Println statement
    elif ctx.PRINTLN():
        generate_println_statement_code(ctx, class_info, class_table, buffer)

    # Assignment: primaryExpression;
    elif ctx.primaryExpression():
        generate_primary_expression_statement_code(ctx, class_info, class_table, buffer)

    # Assignment: id = expr;
    elif ctx.identifier() and ctx.expression():
        generate_assignment_statement_code(ctx, class_info, class_table, buffer)

    # Break
    elif ctx.BREAK():
        generate_break_statement_code(ctx, class_info, class_table, buffer)

    # Continue
    elif ctx.CONTINUE():
        generate_continue_statement_code(ctx, class_info, class_table, buffer)

    # Expression-only statement
    elif ctx.expression():
        generate_expression_statement_code(ctx, class_info, class_table, buffer)

    # var decelaration
    elif ctx.varDeclaration():
        generate_var_declaration_statement_code(ctx, class_info, class_table, buffer)

    return buffer


def generate_method_body_statements_code(
    statements: list[MiniJavaParser.StatementContext],
    class_info: ClassInfo,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
) -> TextBuffer:
    for statement in statements:
        generate_statement_code(statement, class_info, class_table, buffer)
