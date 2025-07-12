from ..text_utils import TextBuffer
from ..convert_utils import get_c_type
from ...semantic.MiniJavaSemanticAnalyzer import ClassInfo


def generate_class_declaration_code(
    class_info: ClassInfo, buffer: TextBuffer
) -> TextBuffer:
    class_name = class_info.name

    buffer.write_line(f"// Class {class_name}")
    buffer.write_line(f"typedef struct {class_name} {class_name};")
    buffer.write_line(f"struct {class_name}")
    buffer.write_line("{")

    # Add fields
    buffer.write_line("    // Fields")

    if class_info.super_class:
        buffer.write_line(f"    struct {class_info.super_class.name} *super;")

    for field_name, field_type in class_info.fields.items():
        c_field_type = get_c_type(field_type)
        buffer.write_line(f"    {c_field_type} {field_name};")

    # Add method signatures
    buffer.write_line("    // Method signatures")
    for method_name, method_sig in class_info.methods.items():
        params = [get_c_type(t) for t in method_sig.param_types]
        params.insert(0, f"{class_name} *")  # Simulate 'this' reference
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
