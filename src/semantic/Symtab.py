from typing import Dict


# --- Types ---
class Type:
    def __init__(self, name):
        self.name: str = name

    def __eq__(self, other):
        return isinstance(other, Type) and self.name == other.name

    def __hash__(self):
        return hash(self.name)

    def __repr__(self):
        return self.name


INT = Type("int")
BOOLEAN = Type("boolean")
INT_ARRAY = Type("int[]")
VOID = Type("void")


# --- ClassInfo ---
class MethodSignature:
    def __init__(self, name, return_type, param_types):
        self.name: str = name
        self.return_type: Type = return_type
        self.param_types: list[Type] = param_types

    def __str__(self):
        return f"{self.name}"


class ClassInfo:
    def __init__(self, name, super_class=None):
        self.name: str = name
        self.super_class: ClassInfo | None = super_class
        self.fields: dict[str, Type] = {}
        self.methods: dict[str, MethodSignature] = {}

    def __str__(self):
        return f"{self.name}"


class Kind:
    def __init__(self, name):
        self.name: str = name

    def __eq__(self, other):
        return isinstance(other, Kind) and self.name == other.name

    def __hash__(self):
        return hash(self.name)

    def __repr__(self):
        return self.name


METHOD = Kind("method")
CLASS = Kind("class")
PARAM = Kind("parameter")
VAR = Kind("variable")


class Symbol:
    def __init__(self, name, kind):
        self.name: str = name
        self.kind: Kind = kind

    def __str__(self):
        return ""


class VariableSymbol(Symbol):
    def __init__(self, name, kind, var_type):
        super(VariableSymbol, self).__init__(name, kind)
        self.type = var_type

    def __str__(self):
        return f"name: {self.name} \n kind: {self.kind} \n type: {self.type} \n"


class MethodSymbol(Symbol):
    def __init__(self, name, kind, return_type, parameters):
        super(MethodSymbol, self).__init__(name, kind)
        self.return_type = return_type
        self.parameters = parameters  # list of VariableSymbols

    def __str__(self):
        params = ""
        for param in self.parameters:
            params += f"{param.__str__()}\n"
        return f"name: {self.name} \n kind: {self.kind} \n return_type: {self.return_type} \n parameters: {params} \n"


class ClassSymbol(Symbol):
    def __init__(self, name, kind, super_class=None):
        super(ClassSymbol, self).__init__(name, kind)
        self.super_class = super_class
        self.fields = []  # variables
        self.methods:list[MethodSymbol] = []

    def __str__(self):
        fields = ""
        for field in self.fields:
            fields += f"{field.__str__()}\n"
        methods = ""
        for method in self.methods:
            methods += f"{method.name}, "
        return f"name: {self.name} \n kind: {self.kind} \n super class: {self.super_class.__str__()} \n fields: {fields} \n methods: {methods} \n"


class SymbolTable:
    def __init__(self):
        self.scopes: Dict[str, Scope] = {}  # maps table owner name to its table

    def __str__(self):
        result = "------------------------\n"
        i = 0
        for scope in self.scopes:
            result += f"scope {i}: {self.scopes[scope].__str__()}\n"
            i += 1

        return result


class Scope:
    def __init__(self, owner):
        self.owner: ClassInfo | MethodSignature = owner
        self.symbols: list[VariableSymbol | MethodSymbol | ClassSymbol] = []

    def __str__(self):
        result = f"-- owner: {self.owner.__str__()}\n"
        i = 0
        for symbol in self.symbols:
            result += f"symbol {i}: {symbol.__str__()}\n"
            i += 1

        return result
