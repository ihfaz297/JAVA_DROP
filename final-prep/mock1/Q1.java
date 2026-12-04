// Q1.java  (PROVIDED - DO NOT MODIFY)
import java.util.Scanner;
public class Q1 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), k = sc.nextInt();
        A x = new A(n);
        P p = x;
        System.out.println(p);
        System.out.println(x.score(k) + " " + x.score(k, 3));
        System.out.println(p.id + " " + x.id);
        A y = new A(n, k);
        System.out.println(y);
        System.out.println(P.count + " " + A.made());
        System.out.println(x.next().next());
        System.out.println(P.count + " " + A.made());
    }
}
