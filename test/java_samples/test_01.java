public class Main {
    public static void main(String[] args) {
        Calculator calc = new Calculator();
        int result = 2 + calc.add(4, calc.multiply(2, 4) / 2) * 4;
        System.out.println(result);
    }
}
class Base {
    public int add(int a, int b) {
        return a + b;
    }
}
class Calculator extends Base {
    int offset; int offset1;
    public int multiply(int a, int b) {
        int offset = 4;
        this.set_offset(7);
        int z = a * b + this.offset;
        return 0;
    }
    public int set_offset(int z){
        offset=3;
        return 0;
    }
}
