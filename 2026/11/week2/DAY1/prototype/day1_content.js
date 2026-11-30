
/* ═══════════════════ WEEK 2 · DAY 1 — DATA & STATIONS ═══════════════════
   Sources (week2/DAY1/sources):
   · Number System & Divisibility Rules pp 1–7     → Module I
   · H.C.F. and L.C.M. of Numbers pp 16–26         → Module II
   · Silberschatz Ch. 2 E-R Model §2.1–2.3.1       → Module III
   · Linear Algebra study notes (Strang §1.2–5.2)  → Module IV
   Maths in prose is written \( … \) and typeset by MathJax when shown. */
const drill=(title,gen,o)=>W('drill',Object.assign({title,gen},o||{}));
const divcheck=(o)=>W('divcheck',o||{});
const primetest=(o)=>W('primetest',o||{});
const euclid=(o)=>W('euclid',o||{});
const sorter=(title,cats,items,o)=>W('sorter',Object.assign({title,cats,items},o||{}));
const keylab=(title,o)=>W('keylab',Object.assign({title},o));
const elim=(o)=>W('elim',o||{});
const subspaces=(o)=>W('subspaces',o||{});
const spaced=(title,topics,o)=>W('spaced',Object.assign({title,topics},o||{}));
const steps=(t,list)=>`<div class="wex"><div class="wex-h">${t}</div><ol>${list.map(x=>`<li>${x}</li>`).join('')}</ol></div>`;
const rule=(name,txt,eg)=>`<div class="rl"><b>${name}</b><span>${txt}</span>${eg?`<i>${eg}</i>`:''}</div>`;
const tool=h=>`<div class="note tool"><div class="nh">study tool</div>${h}</div>`;

const STATIONS=[];

/* ════════════════ MODULE I · NUMBER SYSTEM & DIVISIBILITY ════════════════ */
STATIONS.push({id:"n1",title:"Number classes, place value and face value",short:"Number classes",est:"~10 min",body:[
  gist("Every number belongs to a nested family: natural ⊂ whole ⊂ integer ⊂ rational ⊂ real; irrationals fill the rest of the reals."),
  tp("Place value and face value"),
  H`<p>The Hindu-Arabic (decimal) system uses ten digits 0–9. From the right: units, tens, hundreds, thousands, ten thousands, lakhs, ten lakhs, crores, ten crores.</p>
  <p>In <b>30,98,72,546</b> (thirty crores ninety-eight lakhs seventy-two thousand five hundred forty-six): the <b>place value</b> of 5 is \(5\times100=500\); the <b>face value</b> of 5 is just 5, wherever it stands.</p>`,
  must("Place value = digit × value of its place. Face value = the digit itself."),
  tp("The number families"),
  `<div class="rlist">`+[
    rule("Natural N","counting numbers 1, 2, 3, …"),
    rule("Whole W","0, 1, 2, 3, … (0 is whole but not natural)"),
    rule("Integers Z (or I)","…, −2, −1, 0, 1, 2, …; 0 is neither positive nor negative"),
    rule("Rational Q",H`\(p/q\) with \(p,q\) integers, \(q\ne0\); decimal form terminates or repeats`,H`\(1/5=0.2,\ 8/44=0.\overline{18}\)`),
    rule("Irrational",H`decimal neither terminates nor repeats`,H`\(\sqrt2,\ \sqrt3,\ \pi\)`),
    rule("Real R","rational and irrational together"),
    rule("Even / odd","divisible by 2 / not divisible by 2"),
    rule("Prime","natural number > 1 with exactly two factors, 1 and itself"),
    rule("Composite","natural number > 1 that is not prime"),
    rule("Co-prime","HCF is 1; neither needs to be prime","16 and 17")
  ].join('')+`</div>`,
  trap(H`\(22/7\) is rational; \(\pi\) is irrational — \(22/7\) and 3.14 are only approximations. A rational plus (or times, for non-zero rational) an irrational is irrational: \(3+\sqrt2\), \(4\sqrt3\).`),
  must("1 is neither prime nor composite. 2 is the only even prime. There are 25 primes below 100: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97."),
  tp("Sort the numbers"),
  sorter("Which family is the most precise name?",["natural","integer (not whole)","rational (not integer)","irrational"],[
    ["17","0"],["−4","1"],[H`\(22/7\)`,"2"],[H`\(\pi\)`,"3"],["0.3333…","2"],[H`\(\sqrt5\)`,"3"],[H`\(4+\sqrt2\)`,"3","rational + irrational is irrational"],["4.1555…","2","repeating decimal"],["−1","1"],["97","0"]
  ].map(x=>[x[0],+x[1],x[2]]),{brief:"Interleaving: decide the family before you look at the rule."}),
  cards("Number families · flashcards",[
    {f:"Is 0 a natural number?",b:"No. 0 is whole (and an integer) but not natural."},
    {f:"Is 1 prime?",b:"No. 1 is neither prime nor composite."},
    {f:"The only even prime",b:"2"},
    {f:"How many primes below 100?",b:"25"},
    {f:"Decimal form of a rational number",b:"terminating, or non-terminating repeating"},
    {f:"Are co-primes always primes?",b:"No: 16 and 17 are co-prime, 16 is not prime."},
    {f:"Place value of 4 in 309872546",b:"4 × 10 = 40"}
  ])
].join('')});

STATIONS.push({id:"n2",title:"Fast multiplication, squares and the distributive law",short:"Fast arithmetic",est:"~15 min",body:[
  gist("Turn awkward multipliers into a power of 10 plus or minus something, then add or subtract."),
  tp("Multiplier short-cuts"),
  `<div class="rlist">`+[
    rule("× 9, 99, 999 (10ⁿ − 1)","put n zeros after the number, subtract the number","3893 × 99 = 389300 − 3893 = 385407"),
    rule("× 11, 101, 1001 (10ⁿ + 1)","put n zeros after the number, add the number","9836 × 101 = 983600 + 9836 = 993436"),
    rule("× 15, 25, 35 …","double the multiplier, multiply, halve","7054 × 15 = ½(7054 × 30) = 105810"),
    rule("× 5, 25, 125, 625 (5ⁿ)","put n zeros, divide by 2ⁿ","4863 × 625 = 48630000 ÷ 16 = 3039375"),
    rule("Distributive law","a×b + a×c = a×(b + c); a×b − a×c = a×(b − c)","674×832 − 674×632 = 674×200 = 134800")
  ].join('')+`</div>`,
  tp("Squares"),
  `<div class="rlist">`+[
    rule("Ending in 5",H`\((A5)^2=A(A+1)\,|\,25\)`,"85² → 8×9 = 72 | 25 → 7225"),
    rule("All ones","count up to the number of digits, then back down","1111² = 1234321; 222² = 4 × 12321 = 49284"),
    rule("Near a power of 10",H`\(x^2=(x+y)(x-y)+y^2\)`,"994² = 1000 × 988 + 36 = 988036")
  ].join('')+`</div>`,
  trap("Illustration 6 in the source has a misprint: 438 × 637 + 438 × 367 = 438 × (637 + 367) = 438 × 1004 = 439752, not “430 × 1000 = 438000”. Always re-add the bracket yourself."),
  tool("Speed drill below: one minute, endless random questions from these exact short-cuts. Do it once now and once at each review. Your best score is saved."),
  drill("Short-cut multiplication and squares","mult",{secs:60}),
  fill("Complete the short-cuts",H`4782 × 11 = 47820 + [[4782]] = [[52602]]<br>3982 × 5 = 39820 ÷ [[2]] = [[19910]]<br>45² = [[20]] | 25 = [[2025]]<br>97² = 100 × [[94]] + 9 = [[9409]]`),
  cards("Short-cuts · flashcards",[
    {f:"× 999",b:"add 3 zeros, subtract the number"},
    {f:"× 1001",b:"add 3 zeros, add the number"},
    {f:"× 125",b:"add 3 zeros, divide by 8"},
    {f:"× 25",b:"add 2 zeros, divide by 4"},
    {f:"(A5)²",b:"A(A+1) followed by 25"},
    {f:"x² near 10ⁿ",b:"(x + y)(x − y) + y²"},
    {f:"11111²",b:"123454321"}
  ])
].join('')});

STATIONS.push({id:"n3",title:"Division and the tests of divisibility",short:"Divisibility tests",est:"~20 min",body:[
  gist("Dividend = Divisor × Quotient + Remainder. Each divisibility test looks at the last digits, the digit sum, or an alternating sum."),
  tp("The division identity"),
  H`<p>\(\text{Dividend}=\text{Divisor}\times\text{Quotient}+\text{Remainder}\), so \(\text{Divisor}=\dfrac{\text{Dividend}-\text{Remainder}}{\text{Quotient}}\).</p>`,
  steps("Worked examples (Illustrations 11–15)",[
    "7865321 ÷ ? gives quotient 33612, remainder 113 → divisor = (7865321 − 113) ÷ 33612 = 234.",
    "Divided by 315, quotient 7, remainder 46 → number = 315 × 7 + 46 = 2251.",
    "Least 5-digit number divisible by 632: 10000 = 632 × 15 + 520, so add 632 − 520 = 112 → 10112.",
    "Greatest 5-digit number divisible by 463: 99999 leaves 454, so 99999 − 454 = 99545.",
    "Nearest to 13700 divisible by 235: remainder 70 < 235/2, so subtract → 13630."
  ]),
  trap("For the least n-digit multiple, add (divisor − remainder), not the remainder. The source line “10000 + (632 + 520)” is a misprint for 10000 + (632 − 520) = 10112."),
  tp("The 15 tests"),
  `<div class="rlist">`+[
    rule("2","unit digit 0 or even"),rule("3","digit sum divisible by 3","3792: 21"),
    rule("4","last two digits divisible by 4 (or 00)","2616: 16"),rule("5","unit digit 0 or 5"),
    rule("6","even and divisible by 3","4518"),rule("7","double the unit digit, subtract it from the rest; repeat","448: 44 − 16 = 28"),
    rule("8","last three digits divisible by 8","41784: 784"),rule("9","digit sum divisible by 9","19044: 18"),
    rule("10","ends in 0"),rule("11","(sum of odd-place digits) − (sum of even-place digits) is 0 or a multiple of 11","38797: 17 − 17 = 0"),
    rule("12","divisible by 3 and 4"),rule("18","even and divisible by 9"),
    rule("25","last two digits 00, 25, 50, 75","13675"),rule("88","divisible by 8 and 11"),
    rule("125","last three digits divisible by 125","5250: 250")
  ].join('')+`</div>`,
  why("For composite divisors (6, 12, 18, 88) use two co-prime factors. 4 × 6 = 24 does not test 24, because 4 and 6 are not co-prime; use 3 and 8."),
  tool("Divisibility checker: type any number and see every test worked on it. Use it to check your own mental answers, then switch to the drill."),
  divcheck({start:738969}),
  drill("Divisible or not? (yes / no)","divis",{secs:60}),
  match("Match the divisor with its test",[
    ["4","last two digits"],["8","last three digits"],["9","digit sum"],["11","alternating digit sum"],["7","double the unit digit and subtract"],["18","even + digit-sum test of 9"]
  ],{left:"Divisor",right:"Test"}),
  cards("Divisibility tests · flashcards",[
    {f:"Test for 7",b:"double the unit digit, subtract from the rest; the result must be divisible by 7"},
    {f:"Test for 11",b:"odd-place sum − even-place sum = 0 or a multiple of 11"},
    {f:"Test for 12",b:"divisible by 3 and by 4"},
    {f:"Test for 88",b:"divisible by 8 and by 11"},
    {f:"Test for 125",b:"last three digits divisible by 125 (or 000)"},
    {f:"Divisor from the other parts",b:"(Dividend − Remainder) ÷ Quotient"}
  ])
].join('')});

STATIONS.push({id:"n4",title:"Short-cut methods: primes, remainders and counting",short:"Short-cut methods",est:"~15 min",body:[
  gist("Five short-cuts: the √n prime test, the LCM-minus-k rule, successive divisors, counting multiples, and the remainder-sum rule."),
  tp("Is it prime? The √n test"),
  steps("Method",["Find the least k with k² > n.","Test n against every prime below k.","n is prime only if none of them divides it."]),
  H`<p>571: \(23^2=529<571<576=24^2\), so test primes below 24. Note the source says “Since 24 is divisible by 2, 571 is not prime” — that is a misprint. 571 is not divisible by 2, 3, 5, 7, 11, 13, 17, 19 or 23, so <b>571 is prime</b>. Check it in the tool.</p>`,
  primetest({start:571}),
  trap("Illustration 17 in the source calls 923 prime. It is not: 923 = 13 × 71. Type 923 into the tool. Never trust one printed line — test the small primes yourself."),
  tp("Remainder and counting short-cuts"),
  `<div class="rlist">`+[
    rule("Same gap k = dᵢ − rᵢ","least number = LCM(d₁, d₂, d₃) − k","÷ 9, 10, 15 leave 4, 5, 10 → 90 − 5 = 85"),
    rule("Successive divisors d₁ then d₂","remainder on dividing by d₁d₂ = d₁ × r₂ + r₁","10 then 11 leave 5, 7 → 10 × 7 + 5 = 75"),
    rule("How many up to N divisible by d","quotient of N ÷ d","532 ÷ 15 → 35"),
    rule("Divisible by both a and b","count multiples of LCM(a, b)","up to 300 by 5 and 7: 300 ÷ 35 → 8"),
    rule("Remainders r₁, r₂; sum leaves r₃","divisor = r₁ + r₂ − r₃","473 + 298 − 236 = 535")
  ].join('')+`</div>`,
  trap("Illustration 22: the question gives remainders 473 and 298, but the solution uses 437. With the numbers as asked, the divisor is 473 + 298 − 236 = 535. Read the question, not the printed working."),
  drill("Remainders and counting","rem",{secs:90}),
  qa("Short","Why does a number divided by 10 then 11 (remainders 5, 7) leave 75 when divided by 110?",H`<p>Let \(N=10a+5\) and \(a=11b+7\). Then \(N=10(11b+7)+5=110b+75\). So the remainder on division by 110 is \(d_1r_2+r_1=75\).</p>`)
].join('')});

STATIONS.push({id:"n5",title:"Exercise practice: Numbers (Exercise 1 and SSC questions)",short:"Numbers · exam practice",est:"~20 min",body:[
  gist("Do these from memory first. Mark, then read the reason for every miss."),
  tp("Exercise 1 and SSC 2010–2011"),
  omr("Numbers · exam questions",[
    {q:"7372 × 7372 + 7372 × 628 = ?",o:["58976000","58967000","5897600","none of these"],a:0,why:"7372 × (7372 + 628) = 7372 × 8000 = 58976000."},
    {q:"9999 + 8888 + 777 + ? = 19700",o:["36","16","64","26"],a:0,why:"19700 − 19664 = 36."},
    {q:"60?6 × 111 = 666666. The missing digit is",o:["0","2","1","6"],a:0,why:"666666 ÷ 111 = 6006."},
    {q:"3149 × 1?5 = 425115. The missing digit is",o:["3","2","4","6"],a:0,why:"425115 ÷ 3149 = 135."},
    {q:"Dividend 380606; successive remainders 434, 125, 413. The divisor is",o:["451","843","4215","3372"],a:1,why:"843 × 451 = 380193 and 380606 − 380193 = 413."},
    {q:"The largest number that always divides the product of three consecutive even numbers",o:["16","24","48","96"],a:2,why:"2k(2k+2)(2k+4) = 8·k(k+1)(k+2), and k(k+1)(k+2) is a multiple of 6, so 48."},
    {q:"Divisor = 12 × quotient = 5 × remainder; remainder 48. Dividend?",o:["240","576","4800","4848"],a:3,why:"Divisor 240, quotient 20: 240 × 20 + 48 = 4848."},
    {q:"Least number to subtract from 1294 so that ÷ 9, 11, 13 each leave 6",o:["0","1","2","3"],a:1,why:"LCM = 1287; 1287 + 6 = 1293; 1294 − 1293 = 1."},
    {q:"738A6A is divisible by 11. A = ? (SSC 2011)",o:["6","3","9","1"],a:2,why:"(7 + 8 + 6) − (3 + A + A) = 18 − 2A = 0 → A = 9."},
    {q:"Remainder of (67⁶⁷ + 67) ÷ 68 (SSC 2011)",o:["1","63","66","67"],a:2,why:"67 ≡ −1 (mod 68): (−1)⁶⁷ + 67 = 66."},
    {q:"Least number subtracted from 3011 × 3012 to leave a perfect square (SSC 2011)",o:["3009","3010","3011","3012"],a:2,why:"3011 × 3012 = 3011² + 3011."},
    {q:"N ÷ 296 leaves 75. N ÷ 37 leaves (SSC 2010)",o:["1","2","19","31"],a:0,why:"296 = 8 × 37, so the remainder is 75 mod 37 = 1."},
    {q:"Sum 12, product 35. Sum of the reciprocals? (SSC 2010)",o:["1/3","1/5","12/35","35/12"],a:2,why:"1/a + 1/b = (a + b)/ab = 12/35."}
  ]),
  drill("Mixed numbers drill (all types)","mixed",{secs:120,brief:"Interleaved: every question can be a different type."})
].join('')});

/* ════════════════ MODULE II · H.C.F. AND L.C.M. ════════════════ */
STATIONS.push({id:"h1",title:"HCF: prime factors and the division method",short:"Finding the HCF",est:"~15 min",body:[
  gist("HCF (also GCD, GCM) = the greatest number that divides each of the numbers exactly."),
  tp("Method of prime factors"),
  steps("Steps",["Write each number as a product of primes.","Take the common prime factors, each at its lowest power.","Multiply them."]),
  H`<p>\(360=2^3\cdot3^2\cdot5\), \(132=2^2\cdot3\cdot11\) → HCF \(=2^2\cdot3=12\).<br>\(3332=2^2\cdot7^2\cdot17\), \(3724=2^2\cdot7^2\cdot19\), \(4508=2^2\cdot7^2\cdot23\) → HCF \(=196\).</p>`,
  tp("Method of division (Euclid)"),
  steps("Steps",["Divide the greater number by the smaller.","Divide the divisor by the remainder.","Repeat until the remainder is 0. The last divisor is the HCF.","For three numbers: HCF of the first two, then HCF of that with the third."]),
  tool("Step through the division ladder for any numbers. Predict each quotient before you press the button — that is self-explanation."),
  euclid({start:[13915,9499,2553]}),
  H`<p>Illustration 7: the greatest length that measures 7 m, 3 m 85 cm and 12 m 95 cm exactly is HCF(700, 385, 1295) cm = 35 cm.</p>`,
  must("Before HCF or LCM, put every quantity in the same unit."),
  cards("HCF · flashcards",[
    {f:"HCF by prime factors",b:"common primes at their lowest powers"},
    {f:"HCF by division",b:"divide, then divide the divisor by the remainder until 0; last divisor"},
    {f:"HCF of 3 numbers",b:"HCF(HCF(a, b), c)"},
    {f:"Other names for HCF",b:"GCD, GCM"}
  ])
].join('')});

STATIONS.push({id:"h2",title:"LCM, and HCF/LCM of decimals and fractions",short:"LCM, decimals, fractions",est:"~15 min",body:[
  gist("LCM = the least number exactly divisible by each of the numbers: every prime at its highest power."),
  tp("Methods of finding the LCM"),
  H`<p><b>Prime factors:</b> \(32=2^5,\ 48=2^4\cdot3,\ 60=2^2\cdot3\cdot5,\ 320=2^6\cdot5\) → LCM \(=2^6\cdot3\cdot5=960\).</p>
  <p><b>Division:</b> divide the row by a prime that divides at least two of them, carry the rest down, repeat until the row is co-prime, then multiply all divisors and the last row: LCM(12, 15, 20, 54) = 540.</p>`,
  trap(H`The source writes 320 as “\(2^6\times6\)”; it is \(2^6\times5\). The answer 960 is right.`),
  tp("Decimals"),
  steps("Steps",["Give all numbers the same number of decimal places (add zeros).","Find the HCF/LCM without the decimal point.","Put the point back with that many decimal places."]),
  H`<p>LCM(1.2, 0.24, 6) → LCM(120, 24, 600) = 600 → 6.00 = 6. &nbsp; HCF(6.16, 13) → HCF(616, 1300) = 4 → 0.04.</p>`,
  tp("Fractions"),
  H`<p>\[\text{LCM}=\frac{\text{LCM of numerators}}{\text{HCF of denominators}},\qquad \text{HCF}=\frac{\text{HCF of numerators}}{\text{LCM of denominators}}\]
  LCM of \(\tfrac25,\tfrac3{10},\tfrac6{25}\) = \(\tfrac65\). &nbsp; HCF of \(\tfrac49,\tfrac{10}{21},\tfrac{20}{63}\) = \(\tfrac2{63}\).</p>`,
  must("Fractions: LCM → LCM on top, HCF below. HCF → HCF on top, LCM below. Write a whole number as n/1."),
  fill("Fill the fraction rule",H`LCM of fractions = LCM of [[numerators]] ÷ HCF of [[denominators]]<br>HCF of fractions = [[HCF]] of numerators ÷ [[LCM]] of denominators`),
  drill("HCF and LCM, fast","hcf",{secs:90})
].join('')});

STATIONS.push({id:"h3",title:"The product rule HCF × LCM = a × b",short:"HCF × LCM rule",est:"~10 min",body:[
  gist("For two numbers, HCF × LCM = product of the numbers. It does not hold for three numbers."),
  tp("Animated derivation"),
  der("hcflcm"),
  trap("For three numbers, HCF × LCM ≠ product in general: 2, 4, 8 → HCF 2, LCM 8, product 64 ≠ 16."),
  qa("Short","HCF of two numbers is 12 and their difference is 12. Which pair is it: 66, 78 / 70, 82 / 94, 106 / 84, 96?",
     "<p>Both numbers must be multiples of 12. Only 84 = 12 × 7 and 96 = 12 × 8 qualify, and 7, 8 are co-prime. Answer: 84, 96.</p>"),
  qa("Short","The sum of two numbers is 216 and their HCF is 27. Find the numbers.",
     "<p>Write them 27p and 27q with p, q co-prime: 27(p + q) = 216, so p + q = 8. Co-prime pairs: (1, 7), (3, 5). The options give 27 and 189.</p>")
].join('')});

STATIONS.push({id:"h4",title:"The problem types: which formula?",short:"Problem types",est:"~20 min",body:[
  gist("Most HCF/LCM questions are one of a few types. Name the type first; the formula follows."),
  tp("The types (short-cuts 04–11)"),
  `<div class="rlist">`+[
    rule("Greatest number dividing x, y, z exactly","HCF(x, y, z)","200, 320 → 40"),
    rule("Greatest number dividing x, y, z leaving a, b, c","HCF(x − a, y − b, z − c)","148, 246, 623 leave 4, 6, 11 → 12"),
    rule("Least number divisible by x, y, z","LCM(x, y, z)","36, 45, 63, 80 → 5040"),
    rule("Least number leaving a, b, c with x − a = y − b = z − c = k","LCM − k","36, 48, 64 leave 25, 37, 53 → 565"),
    rule("Least number leaving the same remainder r","LCM + r","12, 16, 18 leave 5 → 149"),
    rule("Greatest number leaving the same remainder r (given)","HCF(x − r, y − r, z − r)","772, 2778 leave 5 → 59"),
    rule("Greatest number leaving equal remainders (r not given)","HCF(|x − y|, |y − z|, |z − x|)","152, 277, 427 → 25"),
    rule("Greatest n-digit number divisible by x, y, z","L = LCM; (largest n-digit) − R; add K for remainder K","12, 18, 21, 28 rem 3 → 9831"),
    rule("Least n-digit number divisible by x, y, z","(smallest n-digit) + (L − R); add K for remainder K","12, 18, 21, 28 rem 3 → 1011")
  ].join('')+`</div>`,
  trap("Illustration 22 in the source prints (9999 − 171) + 3 = 9931. The subtraction is wrong: 9999 − 171 = 9828, so the answer is 9828 + 3 = 9831 (check: 9831 = 252 × 39 + 3)."),
  tp("Animated derivation: why LCM − k"),
  der("remk"),
  tp("Sort by type (interleaved practice)"),
  tool("Mixed types train the hardest step: recognising which method a problem needs (Dunlosky et al. rate interleaving moderately useful, most of all in maths)."),
  sorter("HCF or LCM?",["HCF","LCM","LCM − k","LCM + r"],[
    ["Largest tile that fits a 7 m × 3.85 m floor exactly",0],
    ["When do bells tolling every 5, 6, 8, 12, 20 s next toll together?",1],
    ["Least number leaving 4 when divided by 16, 18, 20, 25",3],
    ["Greatest number dividing 2112 and 2792 leaving 4 each",0,"HCF(2108, 2788) = 68"],
    ["Least number leaving 25, 37, 53 when divided by 36, 48, 64",2],
    ["Fewest equal casks for 435 L, 493 L, 551 L of milk",0,"cask size = HCF = 29 L; 15 + 17 + 19 = 51 casks"],
    ["Least number exactly divisible by 36, 45, 63, 80",1],
    ["Greatest number leaving the same remainder with 25, 73, 97",0,"HCF(48, 24, 72) = 24"]
  ]),
  drill("Word problems: remainders with HCF/LCM","hcfword",{secs:120})
].join('')});

STATIONS.push({id:"h5",title:"Exercise practice: HCF and LCM",short:"HCF/LCM · exam practice",est:"~20 min",body:[
  gist("Exercise 1 of Chapter 2. Attempt all, then retry only the mistakes tomorrow."),
  tp("Exercise 1"),
  omr("HCF and LCM · exercise",[
    {q:"HCF of 27, 18 and 36",o:["7","11","9","none of these"],a:2,why:"27 = 3³, 18 = 2·3², 36 = 2²·3² → 3² = 9."},
    {q:"LCM of 25, 30, 35 and 40",o:["3800","4200","4400","none of these"],a:1,why:"2³ · 3 · 5² · 7 = 4200."},
    {q:"Greatest number dividing 852, 1065 and 1491 exactly",o:["193","183","223","213"],a:3,why:"852 = 4·213, 1065 = 5·213, 1491 = 7·213."},
    {q:"Least number leaving 4 when divided by 16, 18, 20, 25, and divisible by 7",o:["8004","13004","18004","18014"],a:2,why:"LCM 3600; 3600k + 4 divisible by 7 → k = 5 → 18004."},
    {q:"Greatest number dividing 2112 and 2792 leaving 4 each",o:["78","68","65","63"],a:1,why:"HCF(2108, 2788) = 68."},
    {q:"HCF 12, difference 12. The numbers are",o:["66, 78","70, 82","94, 106","84, 96"],a:3,why:"Both must be multiples of 12."},
    {q:"Least number of equal casks for 435 L, 493 L and 551 L",o:["51","61","47","45"],a:0,why:"HCF = 29 L; 15 + 17 + 19 = 51."},
    {q:"Greatest number that leaves the same remainder with 25, 73 and 97",o:["12","18","24","32"],a:2,why:"HCF(48, 24, 72) = 24."},
    {q:"Sum 216, HCF 27. The numbers are",o:["54, 162","108, 118","27, 189","none of these"],a:2,why:"27(p + q) = 216 with p, q co-prime."},
    {q:"Bells at 5, 6, 8, 12, 20 s start together. How often do they toll together in one hour?",o:["29","30","31","120"],a:2,why:"LCM 120 s → 3600/120 = 30 times after the start, 31 counting the start."},
    {q:"Greatest number dividing 964, 1238, 1400 leaving 41, 31, 51",o:["71","69","61","73"],a:0,why:"HCF(923, 1207, 1349) = 71."},
    {q:"LCM of 2/5, 3/10, 6/25",o:["6/5","11/5","6/25","none of these"],a:0,why:"LCM(2, 3, 6)/HCF(5, 10, 25) = 6/5."}
  ])
].join('')});

/* ════════════════ MODULE III · ER MODEL (DATABASES) ════════════════ */
STATIONS.push({id:"e1",title:"Entities, entity sets and attributes",short:"Entities & attributes",est:"~15 min",body:[
  gist("The E-R model sees the world as entities (things) and relationships (links). It is a semantic model: it records what the data means."),
  tp("Entity, entity set, extension"),
  `<div class="rlist">`+[
    rule("Entity","a real-world thing distinct from every other; concrete (a person) or abstract (a loan)"),
    rule("Entity set","entities of the same type with the same attributes","customer, loan"),
    rule("Extension","the actual entities in the set at a time"),
    rule("Not disjoint","a person can be an employee, a customer, both or neither")
  ].join('')+`</div>`,
  tp("Attributes and domains"),
  H`<p>An <b>attribute</b> is a descriptive property of every member of an entity set. Formally, it is a <b>function</b> from the entity set into a <b>domain</b> (the set of permitted values). Each entity is a set of (attribute, value) pairs: {(customer-id, 677-89-9011), (customer-name, Hayes), (customer-street, Main), (customer-city, Harrison)}.</p>`,
  `<div class="rlist">`+[
    rule("Simple / composite","cannot be divided / has sub-parts (can form a hierarchy)","name → first-name, middle-initial, last-name"),
    rule("Single-valued / multivalued","one value / a set of values, with optional bounds","phone-number (0 to 2 values)"),
    rule("Derived","computed from other attributes, not stored","age from date-of-birth; loans-held"),
    rule("Null","not applicable, or unknown (missing: it exists; not known: may not exist)")
  ].join('')+`</div>`,
  tp("Diagram notation"),
  `<div class="ernote"><svg viewBox="0 0 390 230" role="img" aria-label="E-R notation: rectangle entity set, diamond relationship set, ellipse attribute, underlined key, double ellipse multivalued, dashed ellipse derived">
    <g fill="none" stroke="currentColor" stroke-width="1.6" font-size="13" font-family="inherit">
      <rect x="20" y="22" width="90" height="40"/><text x="65" y="47" text-anchor="middle" fill="currentColor" stroke="none">customer</text>
      <polygon points="195,17 245,42 195,67 145,42"/><text x="195" y="47" text-anchor="middle" fill="currentColor" stroke="none">borrower</text>
      <ellipse cx="325" cy="42" rx="50" ry="22"/><text x="325" y="47" text-anchor="middle" fill="currentColor" stroke="none">amount</text>
      <ellipse cx="65" cy="150" rx="58" ry="22"/><text x="65" y="155" text-anchor="middle" fill="currentColor" stroke="none" text-decoration="underline">loan-number</text>
      <ellipse cx="195" cy="150" rx="55" ry="22"/><ellipse cx="195" cy="150" rx="49" ry="17"/><text x="195" y="155" text-anchor="middle" fill="currentColor" stroke="none">phone</text>
      <ellipse cx="325" cy="150" rx="45" ry="22" stroke-dasharray="5 4"/><text x="325" y="155" text-anchor="middle" fill="currentColor" stroke="none">age</text>
    </g>
    <g font-size="11.5" fill="currentColor" opacity=".75" text-anchor="middle">
      <text x="65" y="90">entity set</text><text x="195" y="90">relationship set</text><text x="325" y="90">attribute</text>
      <text x="65" y="195">key (underlined)</text><text x="195" y="195">multivalued</text><text x="325" y="195">derived</text></g>
  </svg></div>`,
  match("Match the shape with its meaning",[
    ["rectangle","entity set"],["diamond","relationship set"],["ellipse","attribute"],["underlined attribute","key attribute"],
    ["double ellipse","multivalued attribute"],["dashed ellipse","derived attribute"],["double line","total participation"]
  ],{left:"Symbol",right:"Meaning"}),
  sorter("What type of attribute is it?",["composite","multivalued","derived","simple single-valued"],[
    ["name (first, middle, last)",0],["address (street, city, state, zip)",0],["phone-number of an employee",1],["dependent-name",1],
    ["age",2,"computed from date-of-birth and today"],["loans-held",2,"count of the linked loan entities"],["loan-number",3],["date-of-birth",3,"the base (stored) attribute that age comes from"]
  ]),
  sorter("Which kind of null?",["not applicable","missing (exists, not known)","not known (may not exist)"],[
    ["apartment-number is null: the customer lives in a house",0],
    ["customer-name is null: every customer has a name",1],
    ["apartment-number is null: we do not know whether the address has one",2],
    ["apartment-number is null: the customer has one but we lack it",1]
  ])
].join('')});

STATIONS.push({id:"e2",title:"Relationship sets, roles and degree",short:"Relationship sets",est:"~15 min",body:[
  gist("A relationship links entities; a relationship set is a mathematical relation on n ≥ 2 entity sets."),
  tp("Definition"),
  H`<p>\[R\subseteq\{(e_1,e_2,\dots,e_n)\mid e_1\in E_1,\dots,e_n\in E_n\}\]
  <b>borrower</b> links customer and loan; <b>loan-branch</b> links loan and branch. The entity sets <b>participate</b> in the relationship set; (Hayes, L-15) is a <b>relationship instance</b>.</p>`,
  tp("Roles and recursive sets"),
  H`<p>The <b>role</b> is the function an entity plays in a relationship. Roles matter when the same entity set takes part twice — a <b>recursive</b> relationship set: <b>works-for</b> on employee pairs (worker, manager).</p>`,
  tp("Descriptive attributes and uniqueness"),
  H`<p>A relationship can carry its own attributes: <b>depositor</b> has access-date; <b>registered-for</b> has for-credit. A relationship instance must be identified by its entities alone. To keep every access date, use a multivalued attribute access-dates, not several (customer, account) instances.</p>`,
  trap("Two relationships between the same customer and account cannot be told apart by their descriptive attribute. Use a multivalued attribute instead."),
  tp("Degree"),
  H`<p>Degree = number of participating entity sets. Most are <b>binary</b> (degree 2). <b>works-on</b> among employee, branch, job is <b>ternary</b>: (Jones, Perryridge, manager) and (Jones, Downtown, auditor) are separate relationships.</p>`,
  cards("Relationships · flashcards",[
    {f:"Relationship set (formal)",b:"a subset of E₁ × E₂ × … × Eₙ, n ≥ 2"},
    {f:"Role",b:"the function an entity plays in a relationship"},
    {f:"Recursive relationship set",b:"the same entity set takes part more than once, in different roles (works-for)"},
    {f:"Descriptive attribute",b:"an attribute of the relationship itself (access-date)"},
    {f:"Degree",b:"number of entity sets taking part: binary 2, ternary 3"},
    {f:"Store all access dates",b:"multivalued attribute access-dates"}
  ])
].join('')});

STATIONS.push({id:"e3",title:"Constraints: mapping cardinality and participation",short:"Cardinality & participation",est:"~15 min",body:[
  gist("Cardinality: how many entities one entity can link to. Participation: whether every entity must take part at all."),
  tp("Mapping cardinalities (binary R between A and B)"),
  `<table class="tb"><tr><th>type</th><th>an entity in A links to</th><th>an entity in B links to</th></tr>
   <tr><td>one to one</td><td>at most one in B</td><td>at most one in A</td></tr>
   <tr><td>one to many</td><td>any number in B</td><td>at most one in A</td></tr>
   <tr><td>many to one</td><td>at most one in B</td><td>any number in A</td></tr>
   <tr><td>many to many</td><td>any number in B</td><td>any number in A</td></tr></table>`,
  H`<p>The right type depends on the real-world rules. If a loan belongs to one customer and a customer can have many loans, customer → loan is <b>one to many</b>. If loans can be joint, it is <b>many to many</b> (Figure 2.3).</p>`,
  tp("Participation"),
  H`<p><b>Total</b>: every entity in E takes part in at least one relationship in R (double line). <b>Partial</b>: only some do. In borrower, loan is total (every loan has a borrower); customer is partial.</p>`,
  trap("Do not mix the two ideas: “many” is about the maximum (cardinality); “every” is about the minimum (participation). Read each constraint from both sides."),
  tool("Test a constraint against sample rows: list a row that would break it. If you cannot, the constraint may be wrong for the story."),
  sorter("Cardinality from the story (customer/A → B)",["one to one","one to many","many to one","many to many"],[
    ["A customer may have many loans; each loan belongs to one customer",1],
    ["Loans can be joint; a customer may have many loans",3],
    ["Each employee works in one department; a department has many employees (employee → department)",2],
    ["Each person holds at most one passport; each passport belongs to one person",0],
    ["Students register for many courses; a course has many students",3],
    ["A branch keeps many loans; each loan is kept at one branch (branch → loan)",1]
  ]),
  sorter("Total or partial?",["total","partial"],[
    ["loan in borrower: every loan has at least one borrower",0],
    ["customer in borrower: some customers have no loan",1],
    ["employee in works-in, if every employee must have a department",0],
    ["person in owns-car, when many people own no car",1]
  ])
].join('')});

STATIONS.push({id:"e4",title:"Keys: superkey, candidate key, primary key",short:"Keys",est:"~15 min",body:[
  gist("Superkey ⊇ candidate key (minimal superkey) ⊇ primary key (the candidate the designer picks)."),
  tp("Definitions"),
  `<div class="rlist">`+[
    rule("Superkey","one or more attributes that together identify an entity uniquely; any superset is also a superkey","{customer-id}, {customer-id, customer-name}"),
    rule("Candidate key","a minimal superkey: no proper subset is a superkey","{customer-id}"),
    rule("Primary key","the candidate key chosen by the designer","customer-id")
  ].join('')+`</div>`,
  must("A key is a property of the entity set, not of individual entities or of today's rows. It states a rule of the real world."),
  tp("Key lab: test attribute sets on Figure 2.1"),
  keylab("customer (Figure 2.1)",{cols:["customer-id","customer-name","customer-street","customer-city"],
    rows:[["321-12-3123","Jones","Main","Harrison"],["019-28-3746","Smith","North","Rye"],["677-89-9011","Hayes","Main","Harrison"],["555-55-5555","Jackson","Dupont","Woodside"],
          ["244-66-8800","Curry","North","Rye"],["963-96-3963","Williams","Nassau","Princeton"],["335-57-7991","Adams","Spring","Pittsfield"]],
    extra:["888-12-3456","Hayes","Main","Harrison"],
    extraNote:"A second Hayes on Main Street, Harrison. {customer-name} worked on the seven rows but fails now: names repeat. Only {customer-id} still separates every row — that is why it is the primary key."}),
  qa("Short","Is {customer-id, customer-name} a candidate key?","<p>No. It is a superkey, but not minimal: its proper subset {customer-id} is already a superkey.</p>"),
  qa("Short","Why is a person's name a poor choice of key?","<p>Many people can have the same name. A key must hold for every possible entity in the set, not just the current data.</p>"),
  cards("Keys · flashcards",[
    {f:"Superkey",b:"attributes that together identify each entity uniquely (may include extras)"},
    {f:"Candidate key",b:"minimal superkey"},
    {f:"Primary key",b:"the candidate key chosen by the designer"},
    {f:"Superset of a superkey",b:"also a superkey"},
    {f:"Keys belong to …",b:"the entity set (a real-world constraint), not individual entities"}
  ])
].join('')});

STATIONS.push({id:"e5",title:"ER recap and self-test",short:"ER · self-test",est:"~15 min",body:[
  gist("Explain each recap line aloud without looking, then take the test."),
  tp("One-page recap"),
  `<table class="tb"><tr><th>idea</th><th>in one line</th></tr>
   <tr><td>Entity · entity set</td><td>distinct real-world object · set of same-type entities; sets need not be disjoint</td></tr>
   <tr><td>Attribute · domain</td><td>function from the entity set into a value set</td></tr>
   <tr><td>Attribute types</td><td>simple/composite · single/multivalued · derived</td></tr>
   <tr><td>Null</td><td>not applicable, or unknown (missing / not known)</td></tr>
   <tr><td>Relationship set</td><td>R ⊆ E₁ × … × Eₙ, n ≥ 2; instances identified by entities alone</td></tr>
   <tr><td>Roles · recursive</td><td>role names needed when one entity set appears twice</td></tr>
   <tr><td>Degree</td><td>number of entity sets: binary, ternary</td></tr>
   <tr><td>Cardinality</td><td>1:1, 1:N, N:1, M:N — chosen by the real-world rules</td></tr>
   <tr><td>Participation</td><td>total (double line) or partial</td></tr>
   <tr><td>Keys</td><td>superkey ⊇ candidate ⊇ primary</td></tr></table>`,
  qa("5 marks","Explain attribute types in the E-R model with examples.",
     "<p><b>Simple</b> attributes cannot be divided (loan-number). <b>Composite</b> attributes have sub-parts and can form a hierarchy (name → first-name, middle-initial, last-name; address → street → street-number, street-name, apartment-number). <b>Single-valued</b> attributes hold one value per entity; <b>multivalued</b> attributes hold a set, with optional bounds (phone-number, 0 to 2). <b>Derived</b> attributes are computed from others and not stored (age from date-of-birth; loans-held). An attribute is <b>null</b> when the entity has no value: not applicable, or unknown.</p>"),
  qa("5 marks","Explain mapping cardinalities and participation constraints with the borrower example.",
     "<p>Mapping cardinality gives the number of entities another entity can be linked to: one to one, one to many, many to one, many to many. For borrower, if a loan belongs to one customer and a customer can hold several loans, customer to loan is one to many; with joint loans it is many to many. Participation is total if every entity takes part (every loan has a borrower: double line) and partial if only some do (customers without loans).</p>")
].join('')});

/* ════════════════ MODULE IV · LINEAR ALGEBRA ════════════════ */
STATIONS.push({id:"l1",title:"Dot products, lengths and angles (§1.2–1.3)",short:"Vectors & dot product",est:"~20 min",body:[
  gist("v · w adds the products of components. Length is √(v · v). The cosine of the angle is v · w over the product of lengths."),
  tp("Definitions"),
  H`<p>\(v\cdot w=v_1w_1+v_2w_2+\dots+v_nw_n\), \(\ \|v\|=\sqrt{v\cdot v}\), \(\ u=v/\|v\|\) is a unit vector. \(v\cdot w=0\) means perpendicular: \((4,2)\cdot(-1,2)=0\).</p>`,
  tp("Animated derivation"),
  der("cosine"),
  H`<p>Triangle inequality: \(\|v+w\|\le\|v\|+\|w\|\). For \(v=(3,4)\), \(w=(4,3)\): \(\|v+w\|=7\sqrt2\approx9.9<10\).</p>`,
  tp("Check it in Python"),
  tool("Do the sum by hand first, then run the cell. Change the vectors and predict before you run again."),
  ex("import numpy as np\nv = np.array([3, 4]); w = np.array([4, 3])\nprint('v.w   =', v @ w)\nprint('|v|   =', np.linalg.norm(v))\ncos = v @ w / (np.linalg.norm(v) * np.linalg.norm(w))\nprint('cos   =', cos, '=', 24/25)\nprint('angle =', np.degrees(np.arccos(cos)).round(2), 'degrees')",{title:"Dot product, length, angle"}),
  tp("Matrices as combinations (§1.3)"),
  H`<p>\(Ax\) is a combination of the columns of \(A\). Columns are <b>dependent</b> if a non-zero combination gives the zero vector; then \(A\) is not invertible.</p>`,
  cards("Vectors · flashcards",[
    {f:"v · w = 0 means",b:"v and w are perpendicular"},
    {f:"Length of (1, 1, …, 1) in n dimensions",b:"√n"},
    {f:"Unit vector along v",b:"v / ‖v‖"},
    {f:"Schwarz inequality",b:"|v · w| ≤ ‖v‖ ‖w‖"},
    {f:"v · w < 0 means",b:"the angle is more than 90°"},
    {f:"When does |v · w| = ‖v‖‖w‖?",b:"when w = cv (angle 0° or 180°)"}
  ])
].join('')});

STATIONS.push({id:"l2",title:"Matrix operations and inverses (§2.4–2.5)",short:"Matrix rules & inverses",est:"~20 min",body:[
  gist("(AB)ᵢⱼ = row i of A · column j of B. AB ≠ BA in general. (AB)⁻¹ = B⁻¹A⁻¹."),
  tp("Rules for matrix operations"),
  `<div class="rlist">`+[
    rule("Entry","(i, j) entry of AB = (row i of A) · (column j of B)"),
    rule("Cost","(m × n)(n × p) uses mnp multiplications"),
    rule("Associative","A(BC) = (AB)C; but AB ≠ BA in general"),
    rule("Four pictures","columns of AB = A × columns of B; rows of AB = rows of A × B; AB = Σ (column k of A)(row k of B)"),
    rule("Blocks","block multiplication works when the block shapes match; block elimination gives the Schur complement D − CA⁻¹B")
  ].join('')+`</div>`,
  trap(H`\((A+B)^2=A^2+AB+BA+B^2\), not \(A^2+2AB+B^2\), unless \(AB=BA\).`),
  tp("Inverses"),
  `<div class="rlist">`+[
    rule("Definition","AA⁻¹ = I and A⁻¹A = I"),
    rule("Test","A is invertible ⇔ it has n pivots (row exchanges allowed)"),
    rule("No inverse","if Ax = 0 for some non-zero x"),
    rule("Product","(AB)⁻¹ = B⁻¹A⁻¹; (ABC)⁻¹ = C⁻¹B⁻¹A⁻¹"),
    rule("Gauss–Jordan","row-reduce [A I] to [I A⁻¹]"),
    rule("2 × 2",H`\(\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1}=\dfrac1{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}\)`)
  ].join('')+`</div>`,
  ex("import numpy as np\nA = np.array([[1, 0, 0], [-1, 1, 0], [0, -1, 1]])   # difference matrix\nS = np.linalg.inv(A)\nprint(S)          # sum matrix: lower triangular ones\nprint(A @ S)      # identity",{title:"Worked Example 2.5 A: inverse of a difference matrix"}),
  omr("Quick check",[
    {q:H`If \(A\) is \(3\times4\) and \(B\) is \(4\times2\), how many multiplications does \(AB\) take?`,o:["24","12","48","9"],a:0,why:H`\(mnp=3\cdot4\cdot2=24\).`},
    {q:H`\((ABC)^{-1}=\)`,o:[H`\(C^{-1}B^{-1}A^{-1}\)`,H`\(A^{-1}B^{-1}C^{-1}\)`,H`\(B^{-1}A^{-1}C^{-1}\)`,"does not exist"],a:0,why:"Reverse order: the last matrix applied is undone first."}
  ])
].join('')});

STATIONS.push({id:"l3",title:"A = LU, transposes and permutations (§2.6–2.7)",short:"LU, transposes, permutations",est:"~20 min",body:[
  gist("Elimination without row exchanges factors A = LU: L holds the multipliers, U holds the pivots."),
  tp("Animated derivation"),
  der("lu"),
  `<div class="rlist">`+[
    rule("L","lower triangular, 1s on the diagonal, multipliers ℓᵢⱼ below it"),
    rule("U","upper triangular, pivots on the diagonal"),
    rule("Solve Ax = b","Lc = b (forward), then Ux = c (backward)"),
    rule("Cost","factor: about n³/3; each right side: n²; band width w: nw² and 2nw")
  ].join('')+`</div>`,
  tp("Your own matrix"),
  tool("Elimination stepper with exact fractions. Predict each multiplier, then press Next step."),
  elim({start:[[2,1,0],[1,2,1],[0,1,2]]}),
  tp("Transposes and permutations"),
  `<div class="rlist">`+[
    rule("Transpose","(Aᵀ)ᵢⱼ = Aⱼᵢ; (AB)ᵀ = BᵀAᵀ; (A⁻¹)ᵀ = (Aᵀ)⁻¹"),
    rule("Symmetric","Sᵀ = S; AᵀA and AAᵀ are always symmetric"),
    rule("Permutation P","rows of I in any order; n! of them; P⁻¹ = Pᵀ"),
    rule("Row exchanges","PA = LU")
  ].join('')+`</div>`,
  ex("import numpy as np\nA = np.array([[2., 1, 0], [1, 2, 1], [0, 1, 2]])\nn = len(A); L = np.eye(n); U = A.copy()\nfor k in range(n):\n    for i in range(k + 1, n):\n        L[i, k] = U[i, k] / U[k, k]\n        U[i] -= L[i, k] * U[k]\nprint('L =\\n', L.round(4)); print('U =\\n', U.round(4))\nprint('LU == A:', np.allclose(L @ U, A))\nprint('det = product of pivots =', np.prod(np.diag(U)))",{title:"A = LU in ten lines"})
].join('')});

STATIONS.push({id:"l4",title:"Ax = b, the four subspaces and orthogonality (§3.4, 3.6, 4.1)",short:"Ax = b & four subspaces",est:"~25 min",body:[
  gist("Complete solution x = xₚ + xₙ. Rank r fixes all four dimensions: r, r, n − r, m − r."),
  tp("The complete solution"),
  `<div class="rlist">`+[
    rule("Rank r","number of pivots; R has m − r zero rows"),
    rule("Solvable","Ax = b has a solution ⇔ the last m − r equations reduce to 0 = 0"),
    rule("Particular xₚ","set all free variables to 0, solve for the pivot variables"),
    rule("Complete","x = xₚ + (any combination of the special solutions)"),
    rule("r = n","no free variables: 0 or 1 solution"),
    rule("r = m","always solvable; one solution if m = n, infinitely many if m < n")
  ].join('')+`</div>`,
  qa("Worked 3.4 A","Solve x₁ + 2x₂ + 3x₃ + 5x₄ = b₁, 2x₁ + 4x₂ + 8x₃ + 12x₄ = b₂, 3x₁ + 6x₂ + 7x₃ + 13x₄ = b₃.",
     H`<p>Elimination (multipliers 2, 3, then −1) leaves the last row \(0=b_3+b_2-5b_1\). So \(Ax=b\) is solvable only when \(b_3+b_2-5b_1=0\); the column space is that plane in \(\mathbb R^3\). Rank 2, free variables \(x_2,x_4\). Special solutions \(s_1=(-2,1,0,0)\), \(s_2=(-2,0,-1,1)\). For \(b=(0,6,-6)\): \(x_p=(-9,0,3,0)\), and \(x=x_p+c_1s_1+c_2s_2\).</p>`),
  ex("import numpy as np\nA = np.array([[1, 2, 3, 5], [2, 4, 8, 12], [3, 6, 7, 13]])\nxp = np.array([-9, 0, 3, 0]); s1 = np.array([-2, 1, 0, 0]); s2 = np.array([-2, 0, -1, 1])\nprint('rank   =', np.linalg.matrix_rank(A))\nprint('A xp   =', A @ xp)\nprint('A s1, A s2 =', A @ s1, A @ s2)\nprint('A(xp + 5 s1 - 2 s2) =', A @ (xp + 5*s1 - 2*s2))",{title:"Check the complete solution"}),
  tp("Dimensions of the four subspaces"),
  subspaces({}),
  tp("Orthogonality (§4.1)"),
  `<div class="rlist">`+[
    rule("Orthogonal subspaces","every v in V is perpendicular to every w in W"),
    rule("Complements","N(A) ⊥ C(Aᵀ) in ℝⁿ; N(Aᵀ) ⊥ C(A) in ℝᵐ; dimensions add to n and m"),
    rule("Why","Ax = 0 says every row of A is perpendicular to x"),
    rule("Split","every x = xᵣ (row space) + xₙ (nullspace)")
  ].join('')+`</div>`,
  qa("Worked 4.1 A","S is a 6-dimensional subspace of ℝ⁹. Possible dimensions of subspaces orthogonal to S? Of S⊥? Smallest A with row space S?",
     "<p>Orthogonal subspaces: 0, 1, 2 or 3. S⊥ has dimension 3. The smallest A is 6 × 9 (rows = a basis of S); its nullspace matrix N is 9 × 3.</p>")
].join('')});

STATIONS.push({id:"l5",title:"Projections and determinants (§4.2, 5.1–5.2)",short:"Projections & determinants",est:"~25 min",body:[
  gist("A projection matrix satisfies P² = P = Pᵀ. det A = ± product of pivots, and det A = 0 exactly when A is not invertible."),
  tp("Projections (introduction)"),
  H`<p>For \(b=(2,3,4)\): onto the z axis \(p_1=(0,0,4)\) with \(P_1=\text{diag}(0,0,1)\) (rank 1); onto the xy plane \(p_2=(2,3,0)\) with \(P_2=\text{diag}(1,1,0)\) (rank 2). \(p_1\perp p_2\) and \(p_1+p_2=b\), \(P_1+P_2=I\).</p>`,
  tp("The determinant properties (§5.1)"),
  `<div class="rlist">`+[
    rule("1","det I = 1"),rule("2","a row exchange reverses the sign"),rule("3","linear in each row separately"),
    rule("4","two equal rows → det 0"),rule("5","row − ℓ × another row: det unchanged"),rule("6","a zero row → det 0"),
    rule("7","triangular: det = product of the diagonal"),rule("8","det A = 0 ⇔ A singular"),
    rule("9","det AB = (det A)(det B)"),rule("10","det Aᵀ = det A")
  ].join('')+`</div>`,
  trap(H`\(\det(2A)=2^n\det A\), not \(2\det A\): each of the \(n\) rows is doubled. And \(\det(A+B)\ne\det A+\det B\).`),
  der("det2"),
  tp("Permutations and cofactors (§5.2)"),
  H`<p>The big formula has \(n!\) terms, one entry from each row and column; half have sign \(+\), half \(-\). Cofactor \(C_{ij}=(-1)^{i+j}\det M_{ij}\) (\(M_{ij}\): delete row \(i\), column \(j\)). \(\det A=a_{i1}C_{i1}+\dots+a_{in}C_{in}\) along any row.</p>
  <p>Worked 5.2 A: the Hessenberg matrices satisfy \(|H_n|=|H_{n-1}|+|H_{n-2}|\): \(|H_2|=3,\ |H_3|=5,\ |H_4|=8\) — Fibonacci numbers.</p>`,
  ex("import numpy as np\nH = lambda n: np.tril(np.ones((n, n)), 0) + np.eye(n) + np.diag(np.ones(n-1), 1)\nfor n in range(2, 8):\n    print(n, round(np.linalg.det(H(n))))",{title:"Hessenberg determinants are Fibonacci numbers"}),
  cards("Determinants · flashcards",[
    {f:"det after one row exchange",b:"−det"},
    {f:"det(AB)",b:"det A · det B"},
    {f:"det(Aᵀ)",b:"det A"},
    {f:"det(A⁻¹)",b:"1 / det A"},
    {f:"det(cA), A is n × n",b:"cⁿ det A"},
    {f:"Cofactor Cᵢⱼ",b:"(−1)^(i+j) × det of A without row i and column j"},
    {f:"Projection matrix test",b:"P² = P and Pᵀ = P"}
  ])
].join('')});

/* ════════════════ MODULE V · MIXED REVIEW AND SPACING ════════════════ */
STATIONS.push({id:"r1",title:"How to study today's topics",short:"Study method & plan",est:"~5 min",body:[
  gist("Test yourself, space the reviews, mix the problem types. Re-reading feels good but helps least."),
  tp("The method behind this page"),
  `<table class="tb"><tr><th>technique</th><th>what it means here</th></tr>
   <tr><td><b>Practice testing</b> (high utility)</td><td>every section ends with an OMR test; flashcards before notes</td></tr>
   <tr><td><b>Spacing</b> (high utility)</td><td>review on Day 2, Day 4 and Day 8 with the plan below</td></tr>
   <tr><td><b>Interleaving</b> (moderate; best in maths)</td><td>sorters and the mixed test: decide <i>which method</i> first</td></tr>
   <tr><td><b>Worked examples + self-explanation</b></td><td>derivations stop at “your move”: answer before you see the step</td></tr>
   <tr><td><b>Speed drills</b> (aptitude)</td><td>one-minute rounds; beat your saved best</td></tr>
   <tr><td><b>Test against data</b> (ER)</td><td>key lab and story sorters: find the row that breaks the rule</td></tr></table>`,
  `<p class="mini">Sources: Dunlosky, Rawson, Marsh, Nathan &amp; Willingham (2013), <i>Improving Students' Learning With Effective Learning Techniques</i>, Psychological Science in the Public Interest 14(1); MIT Open Learning, “Worked and faded examples”; studies on novice E-R design errors (cardinality vs participation).</p>`,
  tp("Your spacing plan"),
  spaced("Review after 1, 3 and 7 days",["Numbers & divisibility","HCF & LCM","ER model","Linear algebra"]),
  tp("Order for a 3-hour session"),
  steps("Suggested order",[
    "Aptitude (45 min): Module I and II, one drill each, then the two exercise OMRs.",
    "ER model (40 min): read e1–e4, do every sorter and the key lab, then e5 aloud.",
    "Linear algebra (75 min): derivations with their checkpoints, the elimination stepper, one Python cell per section.",
    "Mixed test (20 min): Module V test. Star every question you missed."
  ])
].join('')});

STATIONS.push({id:"r2",title:"Mixed test: all four topics",short:"Mixed test",est:"~20 min",body:[
  gist("Interleaved: the topics change from question to question. Re-take it at each review."),
  tp("Mixed test"),
  omr("Mixed test · Day 1",[
    {q:"HCF × LCM of two numbers equals",o:["their product","their sum","their difference","their quotient"],a:0,why:"Shown in the HCF × LCM derivation."},
    {q:"A key that has no superkey as a proper subset is a",o:["candidate key","superkey only","foreign key","composite attribute"],a:0,why:"A candidate key is a minimal superkey."},
    {q:H`\(\det\begin{bmatrix}2&1\\1&2\end{bmatrix}=\)`,o:["3","5","4","1"],a:0,why:"ad − bc = 4 − 1."},
    {q:"Is 571 prime?",o:["yes","no, it is divisible by 2","no, it is divisible by 7","no, it is divisible by 11"],a:0,why:"Test primes below 24; none divides 571."},
    {q:"age computed from date-of-birth is a … attribute",o:["derived","multivalued","composite","key"],a:0,why:"Computed, not stored."},
    {q:H`Rank 2, \(A\) is \(3\times4\). Dimension of \(N(A)\)?`,o:["2","1","3","4"],a:0,why:"n − r = 4 − 2."},
    {q:"Least number which divided by 12, 16, 18 leaves 5 each time",o:["149","144","139","293"],a:0,why:"LCM 144 + 5."},
    {q:"Loan has total participation in borrower. This means",o:["every loan has at least one borrower","a loan has exactly one borrower","every customer has a loan","borrower is many to many"],a:0,why:"Total participation = every entity takes part at least once."},
    {q:H`\(v=(1,2)\), \(w=(3,1)\). \(v\cdot w=\)`,o:["5","7","0","−1"],a:0,why:"3 + 2."},
    {q:"The test for divisibility by 8 uses",o:["the last three digits","the digit sum","the last two digits","the alternating sum"],a:0,why:"41784: 784 = 8 × 98."},
    {q:H`In \(A=LU\) without row exchanges, the diagonal of \(L\) holds`,o:["1s","the pivots","the multipliers","zeros"],a:0,why:"L has 1s on its diagonal; U holds the pivots."},
    {q:"works-on among employee, branch and job has degree",o:["3","2","1","4"],a:0,why:"Three entity sets: ternary."},
    {q:"3893 × 99 = ?",o:["385407","389300","384407","385507"],a:0,why:"389300 − 3893."},
    {q:H`For every \(x\) in \(N(A)\) and every row \(r\) of \(A\),`,o:[H`\(r\cdot x=0\)`,H`\(r\cdot x=1\)`,H`\(x=r\)`,"nothing follows"],a:0,why:"Ax = 0 is the dot product of each row with x."}
  ])
].join('')});

/* ═══════════════════ MODULE MAP ═══════════════════ */
const MODULES=[
  {id:'mod-1',cls:'m1',name:'Module I',sub:'General Aptitude · Number System & Divisibility Rules',stations:['n1','n2','n3','n4','n5']},
  {id:'mod-2',cls:'m2',name:'Module II',sub:'General Aptitude · H.C.F. and L.C.M.',stations:['h1','h2','h3','h4','h5']},
  {id:'mod-3',cls:'m3',name:'Module III',sub:'Databases · Entity-Relationship Model (Ch. 2)',stations:['e1','e2','e3','e4','e5']},
  {id:'mod-4',cls:'m4',name:'Module IV',sub:'Linear Algebra · vectors to determinants',stations:['l1','l2','l3','l4','l5']},
  {id:'mod-5',cls:'m5',name:'Review',sub:'Study method, spacing plan and mixed test',stations:['r1','r2']}
];
window.MODULES=MODULES;window.STATIONS=STATIONS;

/* End-of-section self-tests (retrieval practice) */
(function () {
  const Q = {
    n1:[{q:"Which is irrational?",o:["22/7","0.333…",H`\(\sqrt3\)`,"4.1555…"],a:2,why:"Its decimal neither ends nor repeats."},
        {q:"Which statement is true?",o:["1 is prime","2 is the only even prime","0 is natural","every co-prime pair is prime"],a:1,why:"1 is neither; 0 is whole; 16, 17 are co-prime."}],
    n2:[{q:"4327 × 999 = ?",o:["4322673","4327999","4322773","4326673"],a:0,why:"4327000 − 4327."},
        {q:"1005² = ?",o:["1010025","1005025","1010005","1100025"],a:0,why:"1000 × 1010 + 25."}],
    n3:[{q:"448 is divisible by 7 because",o:["44 − 16 = 28","4 + 4 + 8 = 16","48 ÷ 7","448 is even"],a:0,why:"Double 8 is 16; 44 − 16 = 28 = 4 × 7."},
        {q:"Greatest 5-digit number divisible by 463",o:["99545","99999","99454","99536"],a:0,why:"99999 − 454."}],
    n4:[{q:"How many numbers up to 300 are divisible by both 5 and 7?",o:["8","9","60","42"],a:0,why:"300 ÷ 35 → 8."},
        {q:"Divided by 10 then by 11, remainders 5 and 7. Remainder on dividing by 110?",o:["75","57","35","12"],a:0,why:"d₁r₂ + r₁ = 70 + 5."}],
    h1:[{q:"HCF of 70 and 90",o:["10","5","630","20"],a:0,why:"2 × 5."},
        {q:"HCF(3556, 3444) by division",o:["28","112","84","14"],a:0,why:"3556 − 3444 = 112; 3444 = 30·112 + 84; 112 = 84 + 28; 84 = 3·28."}],
    h2:[{q:"HCF of 6.16 and 13",o:["0.04","0.4","4","0.004"],a:0,why:"HCF(616, 1300) = 4 → 0.04."},
        {q:"LCM of 12, 15, 20, 54",o:["540","1080","270","180"],a:0,why:"2² · 3³ · 5."}],
    h3:[{q:"HCF 63, LCM 1260, one number 315; other?",o:["252","126","630","20"],a:0,why:"63 × 1260 ÷ 315."}],
    h4:[{q:"Greatest number dividing 152, 277, 427 with equal remainders",o:["25","5","125","50"],a:0,why:"HCF(125, 150, 275)."},
        {q:"Smallest 4-digit number leaving 3 when divided by 12, 18, 21, 28",o:["1011","1008","1083","1003"],a:0,why:"LCM 252: 1000 + (252 − 244) + 3."}],
    e1:[{q:"Formally, an attribute is",o:["a function from the entity set into a domain","a relationship","a key","an entity"],a:0,why:"Each entity maps to one value in the domain."},
        {q:"phone-number with 0 to 2 values is",o:["multivalued with bounds","derived","composite","a key"],a:0,why:"A set of values per entity."}],
    e2:[{q:"(worker, manager) pairs in works-for show a",o:["recursive relationship set with roles","ternary relationship","derived attribute","weak entity"],a:0,why:"employee appears twice in different roles."},
        {q:"Degree of borrower",o:["2","1","3","depends on rows"],a:0,why:"customer and loan."}],
    e3:[{q:"A double line between an entity set and a relationship set shows",o:["total participation","many-to-many","a key","a derived attribute"],a:0,why:"Every entity takes part."},
        {q:"Joint loans make customer–loan",o:["many to many","one to one","one to many","many to one"],a:0,why:"A loan can have several customers and vice versa."}],
    e4:[{q:"{customer-id, customer-name} is",o:["a superkey but not a candidate key","a candidate key","not a superkey","the primary key"],a:0,why:"Its subset {customer-id} is already a superkey."}],
    l1:[{q:H`\(\|(1,2,3)\|=\)`,o:[H`\(\sqrt{14}\)`,"6","14",H`\(\sqrt6\)`],a:0,why:"1 + 4 + 9 = 14."},
        {q:H`\(\cos\theta\) between \((3,4)\) and \((4,3)\)`,o:["24/25","7/25","1","0"],a:0,why:"24 ÷ 25."}],
    l2:[{q:H`\((AB)^{-1}=\)`,o:[H`\(B^{-1}A^{-1}\)`,H`\(A^{-1}B^{-1}\)`,H`\(AB\)`,H`\(BA\)`],a:0,why:"Reverse order."}],
    l3:[{q:H`\(P^{-1}\) for a permutation matrix`,o:[H`\(P^T\)`,H`\(P\)`,H`\(-P\)`,"does not exist"],a:0,why:"P is orthogonal."},
        {q:"Solving Ax = b with A = LU",o:["Lc = b, then Ux = c","Ux = b, then Lc = x","invert A","Uc = b, then Lx = c"],a:0,why:"Forward, then back substitution."}],
    l4:[{q:H`\(m=3,n=4,r=2\): dimension of \(N(A^T)\)`,o:["1","2","0","3"],a:0,why:"m − r."},
        {q:"Full column rank (r = n) means",o:["0 or 1 solution","always infinitely many","always exactly one","no solution"],a:0,why:"No free variables."}],
    l5:[{q:H`\(\det(2A)\) for a \(3\times3\) \(A\)`,o:[H`\(8\det A\)`,H`\(2\det A\)`,H`\(6\det A\)`,H`\(\det A\)`],a:0,why:"2³."},
        {q:"A row exchange multiplies det by",o:["−1","1","0","2"],a:0,why:"Property 2."}]
  };
  window.PY_QUIZ = Q;
  (window.STATIONS || []).forEach(function (st) {
    const qs = Q[st.id];
    if (!qs || !qs.length) return;
    st.body += omr('Self-test · ' + st.short, qs);
  });
})();
