// Test 6: Edge Cases in Control Flow
class Main {
    public static void main(String[] args) {
        System.out.println(new ControlFlow().test());
    }
}

class ControlFlow {
    public int test() {
        int i;
        int j;
        int sum;

        i = 0;
        sum = 0;
        while (i < 5) {
            j = 0;
            while (j < 5) {
                if (j == 3) {
                    break; // Should exit the inner loop only
                }
                if (i == 1) {
                    // This will cause the outer loop to increment i
                    // and restart the inner loop
                    sum = sum - 10;
                    j = j + 1; // to avoid an infinite loop for i=1
                    continue;
                }
                sum = sum + 1;
                j = j + 1;
            }
            // After break, j is 3. sum should have 3 added per outer loop (except when i=1)
            // i=0: sum=3. i=1: sum=3-10*3 = -27. i=2: sum=-27+3=-24. i=3: sum=-21. i=4: sum=-18
            System.out.println(sum);
            i = i + 1;
        }
        return sum;
    }
}