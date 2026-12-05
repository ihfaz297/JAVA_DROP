// =====================================================================================
// STEP 2c · Q2 · FROM MEMORY                                       (target: 12 minutes)
// Write the WHOLE class B. Run:  python ../../case_tester.py Q2
// Stuck 5+ min: peek at ../../demo2324/_sol/B.java, close it, retype.
// =====================================================================================
//
// THE EXAM METHOD:  1. GATE (top of Q2.java)  2. CALLS (main)  3. SKELETON + compile  4. FORMULA
//
// Work these out yourself from Q2.java, D.java, I.java:
//   [ ] What does B extend? What does it implement? (look at the provided files)
//   [ ] Which modifiers does the gate demand (class B, field y, m1, m2, class N, field z, m3)?
//   [ ] B's constructor takes 2 ints. Which one belongs to the parent?
//   [ ] m1() must be WRITTEN in B (getDeclaredMethod). D's x is private, so how do you reach it?
//   [ ] b.new N(n[2]): inner or static nested?
//   Samples: "5 10 15" -> 15 / (upper case) / 30      "10 15 45" -> 25 / ... / 70
// -------------------------------------------------------------------------------------
// IHFAZ AHMED ADIB, 2022331008

// write class B here
public class B extends D implements I{
    private int y;

    @Override
    public int m1(){
        return y + super.m1();
    }

    public B(int x, int y){
        super(x);
        this.y = y;
    }

    @Override 
    public String m2(String s){return s.toUpperCase();}

    public class N{
        private int z;
        public N(int z){
            this.z = z;
        }
        public int m3(){
            return z + m1();
        }
    }
}