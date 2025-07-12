from ..semantic.MiniJavaSemanticAnalyzer import Type

C_LIBRARIES = [
    "stdio.h",
    "stdlib.h",
    "stdbool.h",
]

C_TYPES = {
    "int": "int",
    "boolean": "bool",
    "int[]": "IntArray *",
    "String[]": "char **",
    "void": "void",
}


def get_c_type(type: Type) -> str:
    return C_TYPES.get(type.name, f"{type.name} *")


def get_c_method_name(class_name: str, method_name: str) -> str:
    return f"{class_name}_{method_name}"
