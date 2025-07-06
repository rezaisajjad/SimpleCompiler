// Test 7: Semantic Errors
class Main {
    public static void main(String[] args) {
        System.out.println(1);
    }
}

class SemanticFail {
    int x;

    public int run() {
        boolean b;
        int[] arr;

        // Error: Type mismatch (assigning boolean to int)
        x = true;

        // Error: Undeclared variable 'y'
        y = 10;

        // Error: Incompatible types in operator
        b = x && arr;

        // Error: Method 'nonExistentMethod' not found
        this.nonExistentMethod();

        // Error: Wrong number of arguments for 'calculate'
        this.calculate(5, 10);

        // Error: Wrong argument type for 'calculate'
        this.calculate(true);

        return 0;
    }

    public int calculate(int num) {
        return num + 1;
    }
}

class A extends B {} // Forward reference is ok, but...
class B extends A {} // ...cyclic dependency is not!