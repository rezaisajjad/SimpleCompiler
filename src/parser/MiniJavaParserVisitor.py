# Generated from ./src/parser/MiniJavaParser.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MiniJavaParser import MiniJavaParser
else:
    from MiniJavaParser import MiniJavaParser

# This class defines a complete generic visitor for a parse tree produced by MiniJavaParser.

class MiniJavaParserVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MiniJavaParser#program.
    def visitProgram(self, ctx:MiniJavaParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#mainClass.
    def visitMainClass(self, ctx:MiniJavaParser.MainClassContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#classDeclaration.
    def visitClassDeclaration(self, ctx:MiniJavaParser.ClassDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#mainMethodVarDeclaration.
    def visitMainMethodVarDeclaration(self, ctx:MiniJavaParser.MainMethodVarDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#varDeclaration.
    def visitVarDeclaration(self, ctx:MiniJavaParser.VarDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#methodDeclaration.
    def visitMethodDeclaration(self, ctx:MiniJavaParser.MethodDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#miniType.
    def visitMiniType(self, ctx:MiniJavaParser.MiniTypeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#statement.
    def visitStatement(self, ctx:MiniJavaParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#expression.
    def visitExpression(self, ctx:MiniJavaParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#additiveExpression.
    def visitAdditiveExpression(self, ctx:MiniJavaParser.AdditiveExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#multiplicativeExpression.
    def visitMultiplicativeExpression(self, ctx:MiniJavaParser.MultiplicativeExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#unaryExpression.
    def visitUnaryExpression(self, ctx:MiniJavaParser.UnaryExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#primaryExpression.
    def visitPrimaryExpression(self, ctx:MiniJavaParser.PrimaryExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#baseExpression.
    def visitBaseExpression(self, ctx:MiniJavaParser.BaseExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#postfix.
    def visitPostfix(self, ctx:MiniJavaParser.PostfixContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MiniJavaParser#identifier.
    def visitIdentifier(self, ctx:MiniJavaParser.IdentifierContext):
        return self.visitChildren(ctx)



del MiniJavaParser