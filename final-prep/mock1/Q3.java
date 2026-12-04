// Q3.java  (PROVIDED - DO NOT MODIFY)
import java.util.Scanner;
public class Q3 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a = sc.nextInt(), b = sc.nextInt(), v = sc.nextInt();
        System.out.println("Start");
        try { System.out.println(C.safeDiv(a, b)); }
        catch (ArithmeticException e) { System.out.println("Caught " + e.getMessage()); }
        try { System.out.println(C.check(v)); }
        catch (E e) { System.out.println(e + (e instanceof F ? " [F]" : " [E]")); }
        try { C.wrap(v); System.out.println("wrap ok"); }
        catch (RuntimeException e) { System.out.println(e.getMessage() + " <- " + e.getCause()); }
        System.out.println(C.tricky(a) + " " + C.tricky(b) + " " + C.calls);
        System.out.println("End");
    }
}
