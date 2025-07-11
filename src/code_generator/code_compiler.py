from ..semantic.MiniJavaSemanticAnalyzer import MiniJavaSemanticAnalyzer
from ..semantic.MiniJavaSemanticAnalyzer import Type, ClassInfo, MethodSignature
from ..parser.MiniJavaParser import MiniJavaParser
from antlr4 import Token
from typing import Tuple
from io import StringIO
from antlr4.tree.Trees import Trees


class TextBuffer(StringIO):
    def write_line(self, text: str | None = "") -> None:
        self.write(text + "\n")


C_LIBRARIES = [
    "stdio.h",
    "stdlib.h",
    "stdbool.h",
]

C_TYPES = {
    "int": "int",
    "boolean": "bool",
    "int[]": "int*",
    "String[]": "char**",
    "void": "void",
}


def get_c_type(type: Type) -> str:
    return C_TYPES.get(type.name)


def get_c_method_name(class_name: str, method_name: str) -> str:
    return f"{class_name}_{method_name}"


def generate_include_code(libraries: list[str], buffer: TextBuffer) -> TextBuffer:
    for lib in libraries:
        buffer.write_line(f"#include <{lib}>")
    buffer.write_line()
    return buffer


def generate_class_declaration_code(
    class_info: ClassInfo, buffer: TextBuffer
) -> TextBuffer:
    class_name = class_info.name

    buffer.write_line(f"// Class {class_name}")
    buffer.write_line(f"typedef struct {class_name} {class_name};")
    buffer.write_line(f"struct {class_name} {{")

    # Add fields
    buffer.write_line("    // Fields")

    if class_info.super_class:
        buffer.write_line(f"    struct {class_info.super_class.name} super;")

    for field_name, field_type in class_info.fields.items():
        c_field_type = get_c_type(field_type)
        buffer.write_line(f"    {c_field_type} {field_name};")

    # Add method signatures
    buffer.write_line("    // Method signatures")
    for method_name, method_sig in class_info.methods.items():
        params = [get_c_type(t) for t in method_sig.param_types]
        params.insert(0, f"{class_name}*")  # Simulate 'this' reference
        return_type_c = get_c_type(method_sig.return_type)
        buffer.write_line(f"    {return_type_c} (*{method_name})({', '.join(params)});")

    buffer.write_line("};\n")
    return buffer


def generate_class_declarations_code(
    class_table: dict[str, ClassInfo], buffer: TextBuffer
) -> TextBuffer:
    for class_info in class_table.values():
        generate_class_declaration_code(class_info, buffer)
    return buffer


def generate_expression_code(expression, buffer: TextBuffer):
    print(f"Generating code for expression: {expression.getText()}")
    print(f"Expression type: {type(expression)}")
    # print(Trees.toStringTree(expression, None, MiniJavaParser))

    if isinstance(expression, MiniJavaParser.ExpressionContext):
        additive_exp = expression.additiveExpression()
        if additive_exp:
            return generate_expression_code(additive_exp, buffer)
        else:
            left = generate_expression_code(expression.expression(0), buffer)
            right = generate_expression_code(expression.expression(1), buffer)
            return f"{left} {expression.op.text} {right}"
    elif isinstance(expression, MiniJavaParser.AdditiveExpressionContext):
        additive_exp = expression.additiveExpression()
        if additive_exp:
            left = generate_expression_code(additive_exp, buffer)
            right = generate_expression_code(
                expression.multiplicativeExpression(), buffer
            )
            return f"{left} {expression.op.text} {right}"
        else:
            return generate_expression_code(
                expression.multiplicativeExpression(), buffer
            )
    elif isinstance(expression, MiniJavaParser.MultiplicativeExpressionContext):
        multip_exp = expression.multiplicativeExpression()
        if multip_exp:
            left = generate_expression_code(multip_exp, buffer)
            right = generate_expression_code(expression.unaryExpression(), buffer)
            return f"{left} {expression.op.text} {right}"
        else:
            return generate_expression_code(expression.unaryExpression(), buffer)
    elif isinstance(expression, MiniJavaParser.UnaryExpressionContext):
        primary_exp = expression.primaryExpression()
        if primary_exp:
            return generate_expression_code(primary_exp, buffer)
        else:
            return f"{expression.NOT().text} {right}"
    elif isinstance(expression, MiniJavaParser.PrimaryExpressionContext):
        exps = [generate_expression_code(p) for p in expression.postfix()]
        exps.insert(0, generate_expression_code(expression.baseExpression(), buffer))
        return " ".join(exps)
    elif isinstance(expression, MiniJavaParser.BaseExpressionContext):
        id = expression.identifier()
        exps = expression.expression()
        if (
            expression.NUMBER()
            or expression.TRUE()
            or expression.FALSE()
            or expression.THIS()
            or expression.SUPER()
        ):
            return expression.getText()
        elif expression.NEW() and id:
            return f"({id}*)(malloc(sizeof({id})))"
        elif expression.NEW() and len(exps) == 1:
            return f"(int*)(malloc(sizeof(int)*{generate_expression_code(exps[0], buffer)}))"
        elif id and expression.LPAREN():
            [generate_expression_code(exp, buffer) for exp in exps]
            return f"this.{expression.identifier().getText()}( {','.join(exps)} )"
        elif expression.LPAREN() and len(exps) == 0:
            return f"( {generate_expression_code(expression.expression(), buffer)} )"
        elif id:
            return generate_expression_code(expression.identifier(), buffer)
    elif isinstance(expression, MiniJavaParser.PostfixContext):
        pass
    elif isinstance(expression, MiniJavaParser.IdentifierContext):
        return expression.getText()


def generate_method_body_statements_code(
    class_info: ClassInfo,
    class_name: str,
    method_name: str,
    method_sig: MethodSignature,
    method_ctx: MiniJavaParser.MethodDeclarationContext,
    param_names: list[str],
    param_types: list[Type],
    buffer: TextBuffer,
) -> TextBuffer:
    return buffer
    for statement in method_ctx.statement():
        generate_expression_code(statement.expression(), buffer)


def generate_method_body_code(
    class_info: ClassInfo,
    class_name: str,
    method_name: str,
    method_sig: MethodSignature,
    method_ctx: MiniJavaParser.MethodDeclarationContext,
    param_names: list[str],
    param_types: list[Type],
    buffer: TextBuffer,
):
    generate_method_body_statements_code(
        class_info,
        class_name,
        method_name,
        method_sig,
        method_ctx,
        param_names,
        param_types,
        buffer,
    )

    return_exp = method_ctx.expression()
    if return_exp:
        buffer.write_line(f"return {generate_expression_code(return_exp, buffer)};")


def generate_method_code(
    class_info: ClassInfo,
    method_ctx: MiniJavaParser.MethodDeclarationContext,
    buffer: TextBuffer,
):
    class_name = class_info.name
    method_name = method_ctx.identifier(0).getText()
    method_sig = class_info.methods[method_name]
    param_names = [param.getText() for param in method_ctx.identifier()[1:]]
    param_types = method_sig.param_types

    buffer.write_line(f"// Method {method_name} of class {class_info.name}")
    # Add method signatures
    params = [f"{get_c_type(t)} {n}" for n, t in zip(param_names, param_types)]
    params.insert(0, f"{class_name}* this")  # Simulate 'this' reference
    return_type_c = get_c_type(method_sig.return_type)
    buffer.write_line(
        f"{return_type_c} {get_c_method_name(class_name,method_name)} ({', '.join(params)})"
    )
    buffer.write_line("{")
    generate_method_body_code(
        class_info,
        class_name,
        method_name,
        method_sig,
        method_ctx,
        param_names,
        param_types,
        buffer,
    )
    buffer.write_line("}")
    buffer.write_line()  # Add a newline for better readability
    return buffer


def generate_methods_code(
    methods: list[Tuple[ClassInfo, MiniJavaParser.MethodDeclarationContext]],
    buffer: TextBuffer,
) -> TextBuffer:
    for class_info, method_ctx in methods:
        generate_method_code(class_info, method_ctx, buffer)


def generate_main_method_code(buffer: TextBuffer) -> TextBuffer:
    buffer.write_line("// Main method (starting point of the program)")
    buffer.write_line("int main(int argc, char const *argv[])")
    buffer.write_line("{")
    buffer.write_line("    Main *mainInstance = (Main*)malloc(sizeof(Main));")
    buffer.write_line("    Main_main(mainInstance, (char**)argv);")
    buffer.write_line("    return 0;")
    buffer.write_line("}")
    return buffer


def compile(analyzer: MiniJavaSemanticAnalyzer) -> str:
    buffer = TextBuffer()
    generate_include_code(C_LIBRARIES, buffer)
    generate_class_declarations_code(analyzer.class_table, buffer)
    generate_methods_code(analyzer.methods, buffer)
    generate_main_method_code(buffer)
    return buffer.getvalue()
