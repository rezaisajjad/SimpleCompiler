from ..text_utils import TextBuffer


def generate_int_array_code(buffer: TextBuffer) -> TextBuffer:
    buffer.write_line("typedef struct IntArray IntArray;")
    buffer.write_line("struct IntArray")
    buffer.write_line("{")
    buffer.write_line("    int length;")
    buffer.write_line("    int *data;")
    buffer.write_line("};")
    buffer.write_line()
