from ..text_utils import TextBuffer


def generate_main_method_code(buffer: TextBuffer) -> TextBuffer:
    buffer.write_line("// Main method (starting point of the program)")
    buffer.write_line("int main(int argc, char const *argv[])")
    buffer.write_line("{")
    buffer.write_line("    Main *mainInstance = (Main *)malloc(sizeof(Main));")
    buffer.write_line("    Main_main(mainInstance, (char **)argv);")
    buffer.write_line("    return 0;")
    buffer.write_line("}")
    return buffer
