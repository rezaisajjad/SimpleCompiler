public class Main {
    public static void main(String[] args) {
       boolean x ;
       int z = 3;
       int y = 7;
       y = print_two_numbers(z,y);
       if (z>=0){
        System.out.println(z);
       }
       else System.out.println(1);
    }

    public int printint(int a){
        System.out.println(a);
        return 0;
    }

    public int print_two_numbers(int a, int b){
        System.out.println(a);
        System.out.println(b);
        return 0;
    }
}