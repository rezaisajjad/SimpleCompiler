// Test 4: Complex Boolean and Arithmetic Expressions
class Main {
    public static void main(String[] args) {
        System.out.println(new ExpressionEvaluator().run(5));
    }
}

class ExpressionEvaluator {
    boolean b;

    public int run(int x) {
        int y;
        y = 10;
        // Test short-circuiting: (x > 10) is false, so second part shouldn't run
        if ((x > 10) && (this.setAndExplode(true))) {
             System.out.println(1); // Should not print
        } else {
             System.out.println(0); // Should print 0
        }

        // Test precedence and complex logic
        if ((x < y && !(y < 5)) || (x * 2 == 10 && this.setAndExplode(false))) {
             // (true && true) || (true && ...) -> true
             // The second part of || will be short-circuited
             System.out.println(100); // Should print 100
        }
        return (x + y * 2) - (10 / 5); // 5 + 20 - 2 = 23
    }

    public boolean setAndExplode(boolean val) {
        b = val;
        System.out.println(999); // Should not print if short-circuited
        return b;
    }
}