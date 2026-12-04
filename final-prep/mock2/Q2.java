// Q2.java  (PROVIDED - DO NOT MODIFY)
import java.util.Scanner;
public class Q2 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.next(); int n = sc.nextInt();
        B b = new B(s);
        System.out.println(b.hello());
        System.out.println(I.of(s).hello());
        B.Counter c = b.new Counter();
        c.inc(n); c.inc(n);
        B.Counter c2 = b.new Counter();
        c2.inc(1);
        System.out.println(c.get() + " " + c2.get() + " " + b.total());
        B.Pair p = new B.Pair(n, s.length());
        System.out.println(p.max() + " " + p);
        I anon = b.twin();
        System.out.println(anon.hello());
        System.out.println(b.rev() + " " + s + " " + b.count('a'));
    }
}
