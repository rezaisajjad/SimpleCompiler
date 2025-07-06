// Test 10: Comprehensive Stress Test
class Main {
    public static void main(String[] args) {
        System.out.println(new MegaTester().run());
    }
}

class Factorial {
    public int compute(int num) {
        int result;
        if (num < 1) {
            result = 1;
        } else {
            result = num * this.compute(num - 1);
        }
        return result;
    }
}

class Sorter {
    public int[] sort(int[] arr) {
        int i;
        int j;
        int temp;
        i = 0;
        while (i < arr.length) {
            j = i + 1;
            while (j < arr.length) {
                if (arr[j] < arr[i]) {
                    temp = arr[i];
                    arr[i] = arr[j];
                    arr[j] = temp;
                } else {
                    // Do nothing
                }
                j = j + 1;
            }
            i = i + 1;
        }
        return arr;
    }
}

class MegaTester extends Factorial {
    int[] data;

    // Override compute from Factorial
    public int compute(int num) {
        // A less efficient, but different, implementation
        int i;
        int res;
        i = 1;
        res = 1;
        while (i < num + 1) {
            res = res * i;
            i = i + 1;
        }
        return res;
    }

    public int run() {
        int[] a;
        int[] sorted_a;
        Sorter s;
        int fac_val;

        a = new int[5];
        a[0] = 4;
        a[1] = 1;
        a[2] = 3;
        a[3] = 5;
        a[4] = 2;

        s = new Sorter();
        sorted_a = s.sort(a);

        fac_val = this.compute(sorted_a[2]); // Factorial of the middle element (3)
        // 3! = 6
        System.out.println(fac_val);

        return fac_val;
    }
}