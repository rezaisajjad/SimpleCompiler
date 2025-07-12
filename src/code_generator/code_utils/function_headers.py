from ...semantic.MiniJavaSemanticAnalyzer import (
    Type,
    ClassInfo,
    MethodSignature,
)
from ...parser.MiniJavaParser import MiniJavaParser
from ..text_utils import TextBuffer
from ..convert_utils import get_c_type, get_c_method_name
from .expression import generate_expression_code
from .statement import generate_method_body_statements_code
from typing import Tuple


def generate_header_code(
    class_info: ClassInfo,
    method_ctx: MiniJavaParser.MethodDeclarationContext,
    buffer: TextBuffer,
) -> TextBuffer:
    class_name = class_info.name
    method_name = method_ctx.identifier(0).getText()
    method_sig = class_info.methods[method_name]
    param_names = [param.getText() for param in method_ctx.identifier()[1:]]
    param_types = method_sig.param_types

    buffer.write_line(f"//Header of Method {method_name} of class {class_info.name}")
    ## write headers
    params = [f"{get_c_type(t)} {n}" for n, t in zip(param_names, param_types)]
    params.insert(0, f"{class_name} *this")  # Simulate 'this' reference
    return_type_c = get_c_type(method_sig.return_type)
    buffer.write_line(
        f"{return_type_c} {get_c_method_name(class_name,method_name)}({', '.join(params)});"
    )
    return buffer


def generate_functions_header_code(
    methods: list[Tuple[ClassInfo, MiniJavaParser.MethodDeclarationContext]],
    buffer: TextBuffer,
) -> TextBuffer:
    for class_info, method_ctx in methods:
        generate_header_code(class_info, method_ctx, buffer)
    buffer.write_line()
