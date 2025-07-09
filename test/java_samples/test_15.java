// Test 5: Forward Declaration and Inter-Class Dependencies
public class Main {
    public static void main(String[] args) {
        System.out.println(new A().start());
    }
}

class A {
    public int start() {
        B b;
        b = new B();
        // Calls a method on class B, which is defined later.
        // B's method in turn creates an instance of C.
        return b.init(10);
    }
}

class C {
    public int getValue(int num) {
        return num * 2;
    }
}

class B {
    public int init(int val) {
        C c;
        c = new C();
        // C is defined after B, but this should be valid.
        return c.getValue(val);
    }
}