from src.parser.MiniJavaParserVisitor import MiniJavaParserVisitor
from src.parser.MiniJavaParser import MiniJavaParser


# --- Types ---
class Type:
    def __init__(self, name):
        self.name = name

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
    def __init__(self, return_type, param_types):
        self.return_type = return_type
        self.param_types = param_types


class ClassInfo:
    def __init__(self, name, super_class=None):
        self.name = name
        self.super_class = super_class
        self.fields = {}
        self.methods = {}


# --- Semantic Analyzer ---
class MiniJavaSemanticAnalyzer(MiniJavaParserVisitor):
    def __init__(self):
        self.class_table = {}
        self.methods=[]
        self.current_class = None
        self.current_method = None
        self.scopes = []
        self.loop_depth = 0

    def push_scope(self):
        self.scopes.append({})

    def pop_scope(self):
        self.scopes.pop()

    def current_scope(self):
        return self.scopes[-1] if self.scopes else {}

    def define_var(self, name, typ):
        if name in self.current_scope():
            raise Exception(f"Variable '{name}' already declared")
        self.current_scope()[name] = typ

    def resolve_var(self, name):
        # Check local scopes first
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        # If not found, check current class fields (including inheritance)
        if self.current_class:
            return self.resolve_field(self.current_class, name)
        raise Exception(f"Variable '{name}' not declared")

    def resolve_field(self, class_info, name):
        if name in class_info.fields:
            return class_info.fields[name]
        elif class_info.super_class:
            return self.resolve_field(class_info.super_class, name)
        raise Exception(f"Field '{name}' not found in class '{class_info.name}'")

    def resolve_method(self, class_info, name):
        if name in class_info.methods:
            return class_info.methods[name]
        elif class_info.super_class:
            return self.resolve_method(class_info.super_class, name)
        raise Exception(f"Method '{name}' not found in class '{class_info.name}'")

    def visitProgram(self, ctx: MiniJavaParser.ProgramContext):
        # --- Pass 1: Register all other classes ---
        for cls in ctx.classDeclaration():
            class_name = cls.identifier(0).getText()
            self.class_table[class_name] = ClassInfo(class_name, None)

        # --- Pass 2: Visit contents ---
        for cls in ctx.classDeclaration(): 
            class_name = cls.identifier(0).getText()
            self.visitClassDeclaration(cls)
            print(f"class {class_name} visited")
            if cls.EXTENDS():
                super_name = cls.identifier(1).getText()
                if super_name not in self.class_table:
                    raise Exception(f"Superclass '{super_name}' not declared")
                super_class_info = self.class_table[super_name]
            else:
                super_class_info = None
            existing_class_info = self.class_table[class_name]
            existing_class_info.super_class = super_class_info
            print(f"class {class_name} updated with super class")
        
        for class_info, method_decl in self.methods:
            # self.methods.append(method_decl)
            self.current_class = class_info
            self.visit(method_decl)
        # --- Handle main class ---
        main_class = ctx.mainClass()
        main_name = main_class.identifier(0).getText()

        # ✅ FIX: register the main class early
        self.class_table[main_name] = ClassInfo(main_name)

        main_class_info = self.class_table[main_name]
        self.current_class = main_class_info

        # Define main method manually
        main_method_sig = MethodSignature(VOID, [Type("String[]")])
        print("before pass 1")
        main_class_info.methods["main"] = main_method_sig
        print("pass 1")
        self.current_method = main_method_sig

        self.push_scope()

        # Define argument (e.g., args) to main(String[] args)
        # You can change this if needed
        arg_name = main_class.identifier(1).getText()
        self.define_var(arg_name, Type("String[]"))

        # Visit varDeclarations inside main method body
        for var_decl in main_class.mainMethodVarDeclaration():
            var_decl = var_decl.varDeclaration()
            self.visit(var_decl)

        # Visit statements inside main method
        for stmt in main_class.statement():
            self.visit(stmt)

        self.pop_scope()
        self.current_method = None

        # --- Handle class-level variables and methods in mainClass ---
        for var_decl in main_class.varDeclaration():  # <== we need to distinguish these
            self.visit(var_decl)

        for method_decl in main_class.methodDeclaration():
            method_name = method_decl.identifier(0).getText()
            return_type = self.visit(method_decl.miniType(0))
            param_types = [
                self.visit(method_decl.miniType(i))
                for i in range(1, len(method_decl.miniType()))
            ]
            if method_name in main_class_info.methods:
                print("pass 2")
                raise Exception(
                    f"Duplicate method '{method_name}' in class '{main_name}'"
                )
            main_class_info.methods[method_name] = MethodSignature(
                return_type, param_types
            )
            print("pass 3")

        for method_decl in main_class.methodDeclaration():
            self.visit(method_decl)

        self.current_class = None

    def visitClassDeclaration(self, ctx: MiniJavaParser.ClassDeclarationContext):
        class_name = ctx.identifier(0).getText()
        class_info = self.class_table[class_name]
        self.current_class = class_info

        for var_decl in ctx.varDeclaration():
            var_type = self.visit(var_decl.miniType())
            var_name = var_decl.identifier().getText()
            if var_name in class_info.fields:
                raise Exception(f"Duplicate field '{var_name}' in class '{class_name}'")
            class_info.fields[var_name] = var_type

        for method_decl in ctx.methodDeclaration():
            method_name = method_decl.identifier(0).getText()
            return_type = self.visit(method_decl.miniType(0))
            param_types = []
            for i in range(1, len(method_decl.miniType())):
                param_types.append(self.visit(method_decl.miniType(i)))
            if method_name in class_info.methods:
                print("pass 4")
                raise Exception(
                    f"Method '{method_name}' already declared in class '{class_name}'"
                )
            class_info.methods[method_name] = MethodSignature(return_type, param_types)
            print("pass 5")
            
            print(f"method {method_name} added")
            

        for method_decl in ctx.methodDeclaration():
            self.methods.append((self.current_class, method_decl))
            print("pass 6")

        self.current_class = None

    def visitMethodDeclaration(self, ctx: MiniJavaParser.MethodDeclarationContext):
        method_name = ctx.identifier(0).getText()
        self.current_method = self.current_class.methods[method_name]
        print("pass 7")
        self.push_scope()

        # Parameters
        for i in range(1, len(ctx.miniType())):
            param_name = ctx.identifier(i).getText()
            param_type = self.visit(ctx.miniType(i))
            self.define_var(param_name, param_type)
        print("params")
        # Local variables
        for var_decl in ctx.varDeclaration():
            self.visitVarDeclaration(var_decl)
        print("vars")
        # Statements
        for stmt in ctx.statement():
            self.visit(stmt)
        print("statements")
        # Return type check
        actual_return_type = self.visit(ctx.expression())
        print("actual type")
        expected_return_type = self.current_method.return_type
        if actual_return_type != expected_return_type:
            raise Exception(f"Return type mismatch in method '{method_name}'")

        self.pop_scope()
        self.current_method = None
        print("end method")

    def visitStatement(self, ctx: MiniJavaParser.StatementContext):
        print(ctx.getText())
        if ctx.BREAK() or ctx.CONTINUE():
            print("start sts1")
            if self.loop_depth == 0:
                raise Exception("break/continue used outside of loop")
            print("sts1")
        elif ctx.IF():
            print("start sts2")
            if ctx.expression(0) is None:
                raise Exception("Condition in if expression is none")
            cond_type = self.visit(ctx.expression(0))
            print("visit 2 sts2")
            if cond_type != BOOLEAN:
                raise Exception("Condition in if must be boolean")
            if ctx.statement(0) is None:
                raise Exception("Condition in if sts 0 is none")
            self.visit(ctx.statement(0))
            print("visit 3 sts2")
            if ctx.statement(1):
                self.visit(ctx.statement(1))
                print("visit 4 sts2")
            print("sts2")
        elif ctx.WHILE():
            cond_type = self.visit(ctx.expression(0))
            if cond_type != BOOLEAN:
                raise Exception("Condition in while must be boolean")
            self.loop_depth += 1
            self.visit(ctx.statement(0))
            self.loop_depth -= 1
            print("sts3")
        elif ctx.FOR():
            self.loop_depth += 1
            for expr in ctx.expression():
                if expr:
                    self.visit(expr)
            self.visit(ctx.statement(0))
            self.loop_depth -= 1
            print("sts4")
        elif ctx.DO():
            self.loop_depth += 1
            self.visit(ctx.statement(0))
            cond_type = self.visit(ctx.expression(0))
            if cond_type != BOOLEAN:
                raise Exception("Condition in do-while must be boolean")
            self.loop_depth -= 1
            print("sts5")
        elif ctx.PRINTLN():
            expr_type = self.visit(ctx.expression(0))
            if expr_type != INT:
                raise Exception("Only integers can be printed")
            print("sts7")
        elif ctx.LBRACE():
            self.push_scope()
            for stmt in ctx.statement():
                self.visit(stmt)
            self.pop_scope()
            print("sts8")
        elif ctx.ASSIGN():
            if hasattr(ctx, "miniType") and ctx.miniType() is not None:
                var_type = self.visit(ctx.miniType())
                var_name = ctx.identifier(0).getText()
                self.define_var(var_name, var_type)
                expr_type = self.visit(ctx.expression(0))
                if var_type != expr_type:
                    raise Exception(f"Type mismatch in declaration of '{var_name}'")
                print("sts9")
            else:
                var_name = ctx.identifier(0).getText()
                var_type = self.resolve_var(var_name)
                expr_type = self.visit(ctx.expression(0))
                if var_type != expr_type:
                    raise Exception(f"Assignment type mismatch for '{var_name}'")
                print("sts10")
            

        elif ctx.LBRACK():
            arr_type = self.resolve_var(ctx.identifier(0).getText())
            if arr_type != INT_ARRAY:
                raise Exception("Only int[] can be indexed")
            if (
                self.visit(ctx.expression(0)) != INT
                or self.visit(ctx.expression(1)) != INT
            ):
                raise Exception("Invalid types in array assignment")
        elif ctx.expression() and ctx.SEMI():
            # Just visit the expression, for method calls or similar
            self.visit(ctx.expression(0))
        else:
            raise Exception(f"Unknown statement: {ctx.getText()}")

    def visitVarDeclaration(self, ctx: MiniJavaParser.VarDeclarationContext):
        var_type = self.visit(ctx.miniType())
        var_name = ctx.identifier().getText()
        # If we're at class scope (not inside a method)
        if self.current_method is None:
            if var_name in self.current_class.fields:
                raise Exception(
                    f"Duplicate field '{var_name}' in class '{self.current_class.name}'"
                )
            self.current_class.fields[var_name] = var_type
        else:
            self.define_var(var_name, var_type)

    def visitMiniType(self, ctx: MiniJavaParser.MiniTypeContext):
        if ctx.INT() and ctx.LBRACK() and ctx.RBRACK():
            return INT_ARRAY
        elif ctx.BOOLEAN():
            return BOOLEAN
        elif ctx.INT():
            return INT
        elif ctx.identifier():
            class_name = ctx.identifier().getText()
            if class_name not in self.class_table:
                raise Exception(f"Type '{class_name}' not declared as a class")
            return Type(class_name)
        else:
            raise Exception(f"Unknown type: {ctx.getText()}")

    def visitExpression(self, ctx):
        # This handles logical operators (AND, OR, etc.) at lowest precedence
        if ctx.op and ctx.op.text in {"&&", "||", "<", ">", "<=", ">=", "==", "!="}:
            left_type = self.visit(ctx.expression(0))
            right_type = self.visit(ctx.expression(1))
            if left_type != right_type:
                raise Exception(f"Operands of '{ctx.op.text}' must have the same type")
            if left_type not in {INT, BOOLEAN}:
                raise Exception(f"Operands of '{ctx.op.text}' must be int or boolean")
            return BOOLEAN
        else:
            # Delegate to additiveExpression
            return self.visit(ctx.additiveExpression())

    def visitAdditiveExpression(self, ctx):
        if ctx.op and ctx.op.text in {"+", "-"}:
            left_type = self.visit(ctx.additiveExpression())
            right_type = self.visit(ctx.multiplicativeExpression())
            if left_type != INT or right_type != INT:
                raise Exception(
                    f"Arithmetic operator '{ctx.op.text}' requires int operands"
                )
            return INT
        else:
            return self.visit(ctx.multiplicativeExpression())

    def visitMultiplicativeExpression(self, ctx):
        if ctx.op and ctx.op.text in {"*", "/", "%"}:
            left_type = self.visit(ctx.multiplicativeExpression())
            right_type = self.visit(ctx.unaryExpression())
            if left_type != INT or right_type != INT:
                raise Exception(
                    f"Arithmetic operator '{ctx.op.text}' requires int operands"
                )
            return INT
        else:
            return self.visit(ctx.unaryExpression())

    def visitUnaryExpression(self, ctx):
        if ctx.NOT():
            operand_type = self.visit(ctx.unaryExpression())
            if operand_type != BOOLEAN:
                raise Exception("Unary '!' operator requires boolean operand")
            return BOOLEAN
        else:
            return self.visit(ctx.primaryExpression())

    def visitPrimaryExpression(self, ctx: MiniJavaParser.PrimaryExpressionContext):
        # Start by evaluating the base expression
        current_type = self.visit(ctx.baseExpression())

        # Apply each postfix step in order
        for postfix in ctx.postfix():
            current_type = self.visitPostfix(postfix, current_type)

        return current_type

    def visitBaseExpression(self, ctx: MiniJavaParser.BaseExpressionContext):
        if ctx.NUMBER():
            return INT
        elif ctx.TRUE() or ctx.FALSE():
            return BOOLEAN

        elif ctx.THIS():
            return Type(self.current_class.name)
        elif ctx.NEW() and ctx.INT():
            size_type = self.visit(ctx.expression())
            if size_type != INT:
                raise Exception("Array size must be int")
            return INT_ARRAY
        elif ctx.NEW() and ctx.identifier():
            class_name = ctx.identifier().getText()
            if class_name not in self.class_table:
                raise Exception(f"Class '{class_name}' not declared")
            return Type(class_name)
        elif ctx.expression():
            return self.visit(ctx.expression())
        elif ctx.identifier():
            name = ctx.identifier().getText()
            return self.resolve_var(name)
        else:
            raise Exception(f"Unknown base expression: {ctx.getText()}")

    def visitPostfix(self, ctx: MiniJavaParser.PostfixContext, current_type):
        if ctx.LBRACK():  # array access
            if current_type != INT_ARRAY:
                raise Exception("Only int[] can be indexed")
            index_type = self.visit(ctx.expression(0))
            if index_type != INT:
                raise Exception("Array index must be int")
            return INT

        elif ctx.LENGTH():
            if current_type != INT_ARRAY:
                raise Exception("Only int[] has .length")
            return INT

        elif ctx.LPAREN():  # method call
            if (
                not isinstance(current_type, Type)
                or current_type.name not in self.class_table
            ):
                raise Exception(f"'{current_type}' is not an object type")

            class_info = self.class_table[current_type.name]
            method_name = ctx.identifier().getText()
            method = self.resolve_method(class_info, method_name)

            args = ctx.expression()
            if len(args) != len(method.param_types):
                raise Exception(f"Argument count mismatch in call to '{method_name}'")

            for i, arg in enumerate(args):
                arg_type = self.visit(arg)
                if arg_type != method.param_types[i]:
                    raise Exception(
                        f"Argument type mismatch for parameter {i + 1} in '{method_name}'"
                    )

            return method.return_type

        elif ctx.identifier():
            field_name = ctx.identifier().getText()
            if (
                not isinstance(current_type, Type)
                or current_type.name not in self.class_table
            ):
                raise Exception(f"'{current_type}' is not an object type")
            class_info = self.class_table[current_type.name]
            return self.resolve_field(class_info, field_name)

        raise Exception(f"Unsupported postfix: {ctx.getText()}")

    def print_symbol_table(self):
        print("=== Symbol Table ===")
        for class_name, class_info in self.class_table.items():
            print(f"Class: {class_name}")
            if class_info.super_class:
                print(f"  Extends: {class_info.super_class.name}")
            else:
                print("  Extends: None")

            print("  Fields:")
            for field_name, field_type in class_info.fields.items():
                print(f"    {field_name} : {field_type}")

            print("  Methods:")
            for method_name, method_sig in class_info.methods.items():
                print("pass 8")
                param_types_str = ", ".join(str(t) for t in method_sig.param_types)
                print(
                    f"    {method_name}({param_types_str}) -> {method_sig.return_type}"
                )

                # If you track local variables per method, for example:
                local_vars = getattr(method_sig, "local_vars", None)
                if local_vars:
                    print("      Local Variables:")
                    for var_name, var_info in local_vars.items():
                        var_type = var_info.get("type", "Unknown")
                        var_value = var_info.get("value", None)
                        if var_value is not None:
                            print(f"        {var_name} : {var_type} = {var_value}")
                        else:
                            print(f"        {var_name} : {var_type}")

            print()
