// Q3.java  (PROVIDED - DO NOT MODIFY)
import java.util.Scanner;
public class Q3 {
    public static void main(String[] args) {
        int n = new Scanner(System.in).nextInt();
        try (C c1 = new C("x"); C c2 = new C("y")) {
            c2.work(n);
        } catch (E | ArithmeticException e) {
            C.log.append("catch " + e.getMessage() + ";");
        } finally {
            C.log.append("finally;");
        }
        System.out.println(C.log);
        try { C.chain(n); }
        catch (Exception e) { System.out.println(e + " | cause=" + e.getCause()); }
        System.out.println(C.parse(String.valueOf(n)) + " " + C.parse("x1") + " " + C.parse(null));
    }
}
