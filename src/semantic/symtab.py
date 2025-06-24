class SemanticError(Exception):
    pass

class Type:
    def __init__(self, name):
        self.name = name
    def __eq__(self, other):
        return isinstance(other, Type) and self.name == other.name
    def __str__(self):
        return self.name

INT_TYPE = Type("int")
BOOLEAN_TYPE = Type("boolean")
INT_ARRAY_TYPE = Type("int[]")
VOID_TYPE = Type("void")

class VariableSymbol:
    def __init__(self, name, var_type):
        self.name = name
        self.type = var_type

class MethodSymbol:
    def __init__(self, name, return_type, parameters):
        self.name = name
        self.return_type = return_type
        self.parameters = parameters  # list of VariableSymbols
        self.locals = {}  # local variables

class ClassSymbol:
    def __init__(self, name, super_class=None):
        self.name = name
        self.super_class = super_class
        self.fields = {}  # variables
        self.methods = {}

class SymbolTable:
    def __init__(self):
        self.classes = {}
        self.current_class = None
        self.current_method = None
