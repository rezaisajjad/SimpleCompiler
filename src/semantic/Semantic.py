from .MiniJavaSemanticAnalyzer import MiniJavaSemanticAnalyzer


def analyze_semantics(tree):
    analyzer = MiniJavaSemanticAnalyzer()
    analyzer.visit(tree)
    return analyzer
