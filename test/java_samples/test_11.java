// written by gemini 2.5 Pro
// share link: https://g.co/gemini/share/d993bf6c5e21
// Test 1: Complex Inheritance and Method Overriding
class Main {
    public static void main(String[] args) {
        // This is the main entry point
        System.out.println(new C().run());
    }
}

class A {
    int val;

    public int getVal() {
        return val;
    }

    public int process() {
        val = 10;
        return val;
    }
}

class B extends A {
    int val; // Shadowing field 'val' from class A

    // Overriding process method
    public int process() {
        val = 20;
        super.process(); // This would be a Mini-Java extension, but let's assume we access A's fields directly.
        this.val = 30; // Accessing B's 'val'
        return super.getVal() + this.val; // Should be 10 + 30 = 40
    }
}

class C extends B {
    int extra;

    // Overriding process again
    public int process() {
        val = 50; // Refers to B.val
        super.process(); // Calls B.process()
        return val; // Should be 30 after B.process() is called
    }

    public int run() {
        return this.process();
    }
}