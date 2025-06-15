from src.parser import Parser
from .common import get_java_test_files
from src.lexer import Tokenizer
from antlr4.tree.Trees import Trees

def test_parser(code):
    # Tokenize the code using your custom lexer
    tokens = Tokenizer.tokenize_code(code,return_stream=True)
    # Parse the tokens
    parse_tree, parser = Parser.parse_code(tokens)

    # Basic sanity check on the parser output
    assert parse_tree is not None, "Parse tree should not be None"

    # Optional: check if parse_tree is of expected type
    # Example: isinstance(parse_tree, ASTNode) or dict, etc., depending on your implementation
    print(Trees.toStringTree(parse_tree, None, parser))
    
    print("Parsing successful.")


def run_all_tests():
    java_test_files = get_java_test_files()
    for java_file in java_test_files:
        with open(java_file, "r") as file:
            code = file.read()
            print("------------------------------------------------")
            print(f"Testing {java_file} ...")
            try:
                test_parser(code)
            except AssertionError as e:
                print(f"Test failed for {java_file}: {e}")
            except Exception as ex:
                print(f"Unexpected error for {java_file}: {ex}")
