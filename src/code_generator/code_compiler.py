from ..semantic.MiniJavaSemanticAnalyzer import MiniJavaSemanticAnalyzer
from ..semantic.MiniJavaSemanticAnalyzer import Type, ClassInfo, MethodSignature
from io import StringIO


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


def generate_include_code(libraries: list[str], buffer: TextBuffer) -> TextBuffer:
    for lib in libraries:
        buffer.write_line(f"#include <{lib}>")
    buffer.write_line()
    return buffer


def get_c_type(type: Type) -> str:
    return C_TYPES.get(type.name)


def get_method_name(class_name: str, method_name: str) -> str:
    return f"{class_name}_{method_name}"


def generate_class_declaration(class_info: ClassInfo, buffer: TextBuffer) -> TextBuffer:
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
        params = [
            f"{get_c_type(t)} param{i}" for i, t in enumerate(method_sig.param_types)
        ]
        params.insert(0, f"{class_name}* this")  # Simulate 'this' reference
        return_type_c = get_c_type(method_sig.return_type)
        buffer.write_line(f"    {return_type_c} (*{method_name})({', '.join(params)});")

    buffer.write_line("};\n")
    return buffer


def generate_class_declarations(
    class_table: dict[str, ClassInfo], buffer: TextBuffer
) -> TextBuffer:
    for class_info in class_table.values():
        generate_class_declaration(class_info, buffer)
    return buffer

def compile(analyzer: MiniJavaSemanticAnalyzer) -> str:
    buffer = TextBuffer()
    generate_include_code(C_LIBRARIES, buffer)
    generate_class_declarations(analyzer.class_table, buffer)
    return buffer.getvalue()
