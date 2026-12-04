// I.java  (PROVIDED - DO NOT MODIFY)
interface I {
    String id();
    default String hello() { return "I am " + id(); }
    static I of(String s) { return () -> s; }
}
