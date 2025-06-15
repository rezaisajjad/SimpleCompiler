from src.lexer import Tokenizer
from .MiniJavaParser import MiniJavaParser
from antlr4.tree.Trees import Trees

def parse_code(token_stream):
    parser = MiniJavaParser(token_stream)
    tree = parser.program()  
    print(Trees.toStringTree(tree, None, parser))
    return tree
