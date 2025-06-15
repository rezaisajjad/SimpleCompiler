from src.lexer import Tokenizer
from .MiniJavaParser import MiniJavaParser

def parse_code(token_stream):
    parser = MiniJavaParser(token_stream)
    tree = parser.program()  
    
    return tree
