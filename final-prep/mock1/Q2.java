// Q2.java  (PROVIDED - DO NOT MODIFY)
import java.util.*;
public class Q2 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt(), b = sc.nextInt();
        B o = new B(a);
        I i = o;
        System.out.println(i.calc(a, b));
        System.out.println(i.show(a, b));
        System.out.println(I.twice(o.calc(1, 1)));
        I.Shape s = o;
        System.out.println(s.name() + " " + String.format("%.2f", s.area()));
        B[] arr = { new B(a), new B(b), new B(a + b) };
        Arrays.sort(arr);
        System.out.println(Arrays.toString(arr));
        I lam = (x, y) -> x - y;
        System.out.println(lam.show(a, b));
        System.out.println(o.equals(new B(a)) + " " + o.equals(new B(b)) + " " + o.equals("x"));
    }
}
