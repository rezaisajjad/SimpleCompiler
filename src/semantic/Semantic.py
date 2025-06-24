from .MiniJavaSemanticAnalyzer import MiniJavaSemanticAnalyzer

def analyze_semantics(tree):
    analyzer = MiniJavaSemanticAnalyzer()
    try:
        analyzer.visit(tree)
        
        print("✅ Semantic analysis completed successfully!")
    except Exception as e:
        print(f"❌ Semantic error: {e}")
    analyzer.print_symbol_table()
