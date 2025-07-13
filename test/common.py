import os


def get_java_test_files():
    test_dir = os.path.join(os.path.dirname(__file__), "java_samples")
    return [
        os.path.join(test_dir, f) for f in os.listdir(test_dir) if f.endswith("20.java")
    ]
