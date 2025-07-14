from ...semantic.MiniJavaSemanticAnalyzer import (
    Type,
    ClassInfo,
    MethodSignature,
)
from . import expression, statement
from ...parser.MiniJavaParser import MiniJavaParser
from ..text_utils import TextBuffer
from ..convert_utils import get_c_type, get_c_method_name
from .expression import generate_expression_code
from .statement import generate_method_body_statements_code
from typing import Tuple

def generate_method_body_code(
    class_info: ClassInfo,
    class_name: str,
    method_name: str,
    method_sig: MethodSignature,
    method_ctx: MiniJavaParser.MethodDeclarationContext,
    param_names: list[str],
    param_types: list[Type],
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    generate_method_body_statements_code(
        method_ctx.statement(),
        class_info,
        class_table,
        buffer,
    )

    return_exp = method_ctx.expression()
    if return_exp:
        buffer.write_line(f"    return {generate_expression_code(return_exp)};")


def generate_mothod_header_code(
    class_info: ClassInfo,
    class_name: str,
    method_name: str,
    method_sig: MethodSignature,
    method_ctx: MiniJavaParser.MethodDeclarationContext,
    param_names: list[str],
    param_types: list[Type],
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
):
    params = [f"{get_c_type(t)} {n}" for n, t in zip(param_names, param_types)]
    params.insert(0, f"{class_name} *this")  # Simulate 'this' reference
    return_type_c = get_c_type(method_sig.return_type)
    buffer.write_line(
        f"{return_type_c} {get_c_method_name(class_name,method_name)}({', '.join(params)})"
    )


def generate_method_code(
    class_info: ClassInfo,
    method_ctx: MiniJavaParser.MethodDeclarationContext,
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
) -> TextBuffer:
    class_name = class_info.name
    method_name = method_ctx.identifier(0).getText()
    method_sig = class_info.methods[method_name]
    param_names = [param.getText() for param in method_ctx.identifier()[1:]]
    param_types = method_sig.param_types
    params = [
        class_info,
        class_name,
        method_name,
        method_sig,
        method_ctx,
        param_names,
        param_types,
        class_table,
        buffer,
    ]
    expression.current_class_name = class_name
    expression.current_method_ctx = method_ctx
    expression.current_method_name = method_name
    expression.current_method_sig = method_sig
    statement.current_class_name = class_name
    statement.current_method_ctx = method_ctx
    statement.current_method_name = method_name
    statement.current_method_sig = method_sig

    buffer.write_line(f"// Method {method_name} of class {class_info.name}")
    generate_mothod_header_code(*params)
    buffer.write_line("{")
    generate_method_body_code(*params)
    buffer.write_line("}")
    buffer.write_line()  # Add a newline for better readability
    return buffer


def generate_methods_code(
    methods: list[Tuple[ClassInfo, MiniJavaParser.MethodDeclarationContext]],
    class_table: dict[str, ClassInfo],
    buffer: TextBuffer,
) -> TextBuffer:
    for class_info, method_ctx in methods:
        generate_method_code(class_info, method_ctx, class_table, buffer)
