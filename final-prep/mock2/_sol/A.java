// Name: ___  Reg: ___
class A extends P {
    static { log.append("As "); }   // runs once, AFTER P's static block, when A is first used
    { log.append("Ai "); }           // runs after super() returns, before A's ctor body
    int v = 50;                      // hides P.v ; assigned AFTER P's constructor finishes
    int w = 7;

    A() { log.append("Ac "); }
    A(int w) {
        this();                      // full A() chain runs first (Pi Pc ... Ai Ac)
        this.w = w;
        log.append("Aw ");
    }
    int hook() { return v + w; }     // called from P() while v,w are still 0  ->  h=0
    static int sum(int... xs) { int t = 0; for (int x : xs) t += x; return t; }
}
