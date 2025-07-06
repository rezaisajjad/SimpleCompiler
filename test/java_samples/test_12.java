// Test 2: Scope Resolution and Variable Shadowing
class Main {
    public static void main(String[] args) {
        System.out.println(new ScopeTester().testScopes());
    }
}

class ScopeTester {
    int x;
    int y;

    public int init() {
        x = 10;
        y = 20;
        return 0;
    }

    public int testScopes() {
        int x;
        this.init(); // Initializes instance variables this.x and this.y
        x = 5; // Local variable x
        System.out.println(this.x); // Should print 10
        System.out.println(x);      // Should print 5

        if (this.y > 10) {
            int y; // New y, shadows instance y
            y = 30;
            System.out.println(y); // Should print 30
            System.out.println(this.y); // Should print 20

            if (y > 25) {
                int z;
                z = x + y; // local x (5) + inner y (30) = 35
                System.out.println(z);
            }
        }
        System.out.println(this.y); // Should print 20
        return this.x + x; // instance x (10) + local x (5) = 15
    }
}