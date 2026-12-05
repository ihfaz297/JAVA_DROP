import java.lang.reflect.*;
import java.util.Arrays;

public class Q3 {
    public static void main(String[] args) throws Exception {
        if (!Modifier.isPublic(C.class.getModifiers())) {
            IO.println("Error: Class C must be public!");
            return;
        }
        if (!Modifier.isPrivate(C.class.getDeclaredField("w").getModifiers())) {
            IO.println("Error: Field w must be private!");
            return;
        }
        if (!Modifier.isPublic(C.class.getDeclaredMethod("m1").getModifiers())) {
            IO.println("Error: Method m1 must be public!");
            return;
        }
        if (!Modifier.isPublic(C.class.getDeclaredMethod("m2", int.class).getModifiers())) {
            IO.println("Error: Method m2 must be public!");
            return;
        }
        if (!Modifier.isPublic(C.class.getDeclaredMethod("m3", Number[].class).getModifiers())) {
            IO.println("Error: Method m3 must be public!");
            return;
        }
        if (C.class.getDeclaredMethod("m3", Number[].class).getTypeParameters().length == 0) {
            IO.println("Error: Method m3 must be generic!");
            return;
        }
        int[] n = Arrays.stream(IO.readln().split(" ")).mapToInt(Integer::parseInt).toArray();
        C c = new C(n[0]);
        try {
            throw c;
        } catch (C ex) {
            IO.println(ex);
        }
        String s = c.m1().test(n[1]) ? "Even" : "Odd";
        IO.println(s);
        E e = C.m2(n[2]%E.values().length);
        IO.println(e);
        double sum = c.m3(new Integer[]{n[0], n[1], n[2]});
        IO.println(sum);
        Double[] arr = {n[3]*1.0, n[4]*1.0, n[5]*1.0};
        sum = c.m3(arr);
        IO.println(sum);
    }
}
