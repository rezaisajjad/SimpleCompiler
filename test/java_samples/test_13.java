// Test 3: Advanced Array Manipulations
class Main {
    public static void main(String[] args) {
        System.out.println(new ArrayMagic().start());
    }
}

class ArrayMagic {
    public int start() {
        int[] arr;
        int sum;
        arr = new int[10];
        sum = this.fill(arr);
        System.out.println(sum); // Should print 45
        System.out.println(arr[5]); // Should print 5
        return arr.length; // Should return 10
    }

    public int fill(int[] a) {
        int i;
        int total;
        i = 0;
        total = 0;
        while (i < a.length) {
            a[i] = i;
            total = total + a[i];
            i = i + 1;
        }
        return total;
    }
}