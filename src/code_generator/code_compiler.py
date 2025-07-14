from ..semantic.MiniJavaSemanticAnalyzer import MiniJavaSemanticAnalyzer
from .text_utils import TextBuffer
from .convert_utils import C_LIBRARIES
from .code_utils import (
    generate_class_declarations_code,
    generate_include_code,
    generate_main_method_code,
    generate_methods_code,
    generate_int_array_code,
    generate_functions_header_code,
)
from .code_utils import expression,statement


def compile(analyzer: MiniJavaSemanticAnalyzer) -> str:
    buffer = TextBuffer()
    #####
    expression.symbolTable = analyzer.symbolTable
    expression.class_table = analyzer.class_table
    expression.methods = analyzer.methods
    expression.symbol_table = analyzer.symbolTable
    statement.symbolTable = analyzer.symbolTable
    statement.class_table = analyzer.class_table
    statement.methods = analyzer.methods
    #####
    generate_include_code(C_LIBRARIES, buffer)
    generate_int_array_code(buffer)
    generate_class_declarations_code(analyzer.class_table, buffer)
    generate_functions_header_code(analyzer.methods, buffer)
    generate_methods_code(analyzer.methods, analyzer.class_table, buffer)
    generate_main_method_code(analyzer.class_table, buffer)
    return buffer.getvalue()
