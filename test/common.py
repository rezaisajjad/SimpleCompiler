import os


def get_java_test_files():
    test_dir = os.path.join(os.path.dirname(__file__), "java_samples")
    return [
        os.path.join(test_dir, f) for f in os.listdir(test_dir) if f.endswith("20.java")
    ]


def save_code_to_c_file(name: str, code: str):
    """
    Saves the given code string into a .c file with the specified name
    inside the test/generated_codes directory.
    """
    gen_dir = os.path.join(os.path.dirname(__file__), "generated_codes")
    os.makedirs(gen_dir, exist_ok=True)
    file_path = os.path.join(gen_dir, f"{name}.c")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(code)