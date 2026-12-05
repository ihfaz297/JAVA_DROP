import java.lang.reflect.*;
import java.util.Arrays;

public class Q1 {
    public static void main(String[] args) throws Exception {
        if (!Modifier.isPublic(A.class.getModifiers())) {
            IO.println("Error: Class A must be public!");
            return;
        }
        if (!Modifier.isPrivate(A.class.getDeclaredField("i").getModifiers())) {
            IO.println("Error: Field i must be private!");
            return;
        }
        if (!Modifier.isPublic(A.class.getDeclaredMethod("m1", int.class).getModifiers())) {
            IO.println("Error: Method m1 must be public!");
            return;
        }
        if (!Modifier.isPublic(A.class.getDeclaredMethod("m2", String.class).getModifiers())) {
            IO.println("Error: Method m2 must be public!");
            return;
        }
        int[] n = Arrays.stream(IO.readln().split(" ")).mapToInt(Integer::parseInt).toArray();
        String s = IO.readln();
        A a = new A(n[0]);
        int x = a.m1(n[1]);
        IO.println(x);
        String y = A.m2(s);
        IO.println(y);
    }
}
