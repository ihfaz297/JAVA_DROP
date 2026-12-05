import java.lang.reflect.*;
import java.util.Arrays;

public class Q2 {
    public static void main(String[] args) throws Exception {
        if (!Modifier.isPublic(B.class.getModifiers())) {
            IO.println("Error: Class B must be public!");
            return;
        }
        if (!Modifier.isPrivate(B.class.getDeclaredField("y").getModifiers())) {
            IO.println("Error: Field y must be private!");
            return;
        }
        if (!Modifier.isPublic(B.class.getDeclaredMethod("m1").getModifiers())) {
            IO.println("Error: Method m1 must be public!");
            return;
        }
        if (!Modifier.isPublic(B.class.getDeclaredMethod("m2", String.class).getModifiers())) {
            IO.println("Error: Method m2 must be public!");
            return;
        }
        if (!Modifier.isPublic(B.N.class.getModifiers())) {
            IO.println("Error: Class N must be public!");
            return;
        }
        if (!Modifier.isPrivate(B.N.class.getDeclaredField("z").getModifiers())) {
            IO.println("Error: Field z must be private!");
            return;
        }
        if (!Modifier.isPublic(B.N.class.getDeclaredMethod("m3").getModifiers())) {
            IO.println("Error: Method m3 must be public!");
            return;
        }
        int[] n = Arrays.stream(IO.readln().split(" ")).mapToInt(Integer::parseInt).toArray();
        String s = IO.readln();
        B b = new B(n[0], n[1]);
        int x = b.m1();
        IO.println(x);
        String y = b.m2(s);
        IO.println(y);
        B.N bn = b.new N(n[2]);
        int z = bn.m3();
        IO.println(z);
    }
}
