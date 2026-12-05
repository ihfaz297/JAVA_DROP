import java.util.function.Predicate;
// =====================================================================================
// STEP 3c · Q3 · FROM MEMORY                                       (target: 15 minutes)
// Write the WHOLE class C. Run:  python ../../case_tester.py Q3
// Stuck 5+ min: peek at ../../demo2324/_sol/C.java, close it, retype.
// =====================================================================================
//
// THE EXAM METHOD:  1. GATE (top of Q3.java)  2. CALLS (main)  3. SKELETON + compile  4. FORMULA
//
// Work these out from Q3.java and E.java:
//   [ ] "throw c" -> what must C extend?
//   [ ] What prints for the exception line? Which method do you override, and is it public?
//   [ ] c.m1().test(...) -> what does m1 return? Even -> true.   (needs an import!)
//   [ ] C.m2(k) returns an E: static? how do you get the k-th constant?
//   [ ] m3 is called with Integer[] AND Double[], the gate wants it GENERIC, the output looks like 9.0
//   Samples: "2 3 4 5 6 7" -> Exception: C: 2 / Odd / EE / 9.0 / 18.0
// -------------------------------------------------------------------------------------
// IHFAZ AHMED ADIB, 2022331008

// write class C here
public class C extends Throwable{
    private int w;
    public C(int w){
        this.w = w;
    }
    public String toString(){
        return "Exception: C: " + w;
    }
    public Predicate<Integer> m1(){
        return v -> v % 2 == 0;
    }
    public static E m2(int x){return E.values()[x];}
    public <T extends Number> double m3(T[] a){
        double sum = 0;
        for(T x: a){
            sum += x.doubleValue();
        }
        return sum;
    }
}