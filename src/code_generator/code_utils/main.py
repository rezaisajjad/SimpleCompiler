from ..text_utils import TextBuffer
from ..code_utils.statement import generate_initialize_class_code
from ...semantic.MiniJavaSemanticAnalyzer import Type, ClassInfo


def generate_main_method_code(
    class_table: dict[str, ClassInfo], buffer: TextBuffer
) -> TextBuffer:
    buffer.write_line("// Main method (starting point of the program)")
    buffer.write_line("int main(int argc, char const *argv[])")
    buffer.write_line("{")
    buffer.write_line("    Main *mainInstance = (Main *)malloc(sizeof(Main));")
    generate_initialize_class_code(Type("Main"), "mainInstance", class_table, buffer)
    buffer.write_line("    Main_main(mainInstance, (char **)argv);")
    buffer.write_line("    return 0;")
    buffer.write_line("}")
    return buffer
