from ..text_utils import TextBuffer


def generate_include_code(libraries: list[str], buffer: TextBuffer) -> TextBuffer:
    for lib in libraries:
        buffer.write_line(f"#include <{lib}>")
    buffer.write_line()
    return buffer
