from src.lexer import Tokenizer
from .common import get_java_test_files


def test_lexer(code):
    tokens = Tokenizer.tokenize_code(code)
    assert isinstance(tokens, list), "Tokens should be a list"
    assert len(tokens) > 0, "Tokens list should not be empty"
    for token in tokens:
        print(
            f"Token{{Type: {token[0]}, Position: {token[1]}:{token[2]}, Lexeme: '{token[3]}'}}"
        )


def run_all_tests():
    java_test_files = get_java_test_files()
    for java_file in java_test_files:
        with open(java_file, "r") as file:
            code = file.read()
            print("------------------------------------------------")
            print(f"Testing {java_file} ...")
            test_lexer(code)
