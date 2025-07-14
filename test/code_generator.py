from .common import get_java_test_files, save_code_to_c_file
from src.lexer import Tokenizer
from src.parser import Parser
from src.semantic import Semantic
from src.code_generator import code_compiler


def test_code_generator(code):
    tokens = Tokenizer.tokenize_code(code, return_stream=True)
    parse_tree, parser = Parser.parse_code(tokens)
    analyzer = Semantic.analyze_semantics(parse_tree)
    code = code_compiler.compile(analyzer)
    return code


def run_all_tests():
    java_test_files = get_java_test_files()
    for java_file in java_test_files:
        with open(java_file, "r") as file:
            code = file.read()
            print("------------------------------------------------")
            print(f"Testing {java_file} ...")
            try:
                save_code_to_c_file(
                    java_file.split('\\')[-1][: -(len(".java"))], test_code_generator(code)
                )
                print("✅ success")
            except Exception as ex:
                # print(f"Unexpected error for {java_file}: {ex}")
                raise ex
