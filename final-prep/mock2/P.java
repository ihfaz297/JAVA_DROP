// P.java  (PROVIDED - DO NOT MODIFY)
class P {
    static StringBuilder log = new StringBuilder();
    static { log.append("Ps "); }
    { log.append("Pi "); }
    int v = 5;
    P() { log.append("Pc "); log.append("h=" + hook() + " "); }
    int hook() { return v; }
}
