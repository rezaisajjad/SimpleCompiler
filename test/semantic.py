from src.parser import Parser
from .common import get_java_test_files
from src.lexer import Tokenizer
from antlr4.tree.Trees import Trees
from src.semantic import Semantic


def test_parser(code):
    # Tokenize the code using your custom lexer
    tokens = Tokenizer.tokenize_code(code, return_stream=True)
    # Parse the tokens
    parse_tree, parser = Parser.parse_code(tokens)

    # Basic sanity check on the parser output
    assert parse_tree is not None, "Parse tree should not be None"

    try:
        analyzer = Semantic.analyze_semantics(parse_tree)
        print("✅ Semantic analysis completed successfully!")
        analyzer.print_symbol_table()
    except Exception as e:
        print(f"❌ Semantic error: {e}")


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
