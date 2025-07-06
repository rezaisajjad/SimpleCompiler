// Test 8: Cyclic Inheritance Dependency
class Main {
    public static void main(String[] args) {
        // This program should not compile
        System.out.println(0);
    }
}

// Error: Cyclic inheritance involving A and B
class A extends B {
    int a_field;
}

class B extends A {
    int b_field;
}