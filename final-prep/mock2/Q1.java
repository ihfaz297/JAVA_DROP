// Q1.java  (PROVIDED - DO NOT MODIFY)
import java.util.Scanner;
public class Q1 {
    public static void main(String[] args) {
        int n = new Scanner(System.in).nextInt();
        P.log.append("main ");
        A a = new A();
        System.out.println(P.log.toString().trim()); P.log.setLength(0);
        A b = new A(n);
        System.out.println(P.log.toString().trim());
        System.out.println(b.hook() + " " + ((P) b).v + " " + b.v + " " + a.hook());
        System.out.println(A.sum() + " " + A.sum(n) + " " + A.sum(n, n, 1));
    }
}
