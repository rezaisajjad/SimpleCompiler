from antlr4 import InputStream, CommonTokenStream
from .MiniJavaLexer import MiniJavaLexer

def tokenize_code(code, return_stream=False):
    input_stream = InputStream(code)
    lexer = MiniJavaLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    if return_stream:
        return token_stream  # this is what MiniJavaParser expects

    token_stream.fill()
    tokens = []
    for token in token_stream.tokens:
        token_type = lexer.symbolicNames[token.type]
        if token_type is None:
            continue  # Skip invalid types
        line = token.line
        column = token.column + 1  # ANTLR is 0-based
        lexeme = token.text
        tokens.append((token_type, line, column, lexeme))
    return tokens
