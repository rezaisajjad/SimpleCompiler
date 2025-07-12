from io import StringIO


class TextBuffer(StringIO):
    def write_line(self, text: str | None = "") -> None:
        self.write(text + "\n")
