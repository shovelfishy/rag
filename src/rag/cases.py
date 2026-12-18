from dataclasses import dataclass

from rag.guide import GUIDE


@dataclass(frozen=True)
class GuideReference:
    document: str
    section: str
    handbook_url: str


def hc(section: str) -> GuideReference:
    """Build the guide citation for an HC tag such as #networks."""
    return GuideReference(
        document=GUIDE.name,
        section=section,
        handbook_url=(
            "https://my.minerva.edu/academics/hc-resources/hc-handbook/"
            f"{section.removeprefix('#')}/"
        ),
    )


@dataclass(frozen=True)
class Case:
    id: str
    question: str
    criteria: str
    reference_ids: tuple[int, ...] = ()
    answerable: bool = True
    any_reference: bool = False
    dataset: str = "textbook"
    course: str | None = None
    reference_answer: str | None = None
    expected_sources: tuple[GuideReference, ...] = ()


TEXTBOOK_CASES = [
    Case(
        id="enfa-conversion",
        question=(
            r"Given an ε-NFA \(N=(Q,\Sigma,\delta,q_0,F)\), specify the "
            r"equivalent DFA’s start state, transition function, and "
            r"accepting states. Let \(E(S)\) denote ε-closure."
        ),
        reference_answer=(
            r"The DFA starts in $E(\{q_0\})$, which includes every state "
            "reachable before reading the first symbol. From a reachable "
            r"subset $S$ on symbol $a$, take $\delta'(S,a)=E(\bigcup_{q\in "
            r"S}\delta(q,a))$. A subset accepts exactly when $S\cap "
            r"F\ne\varnothing$. This tracks every possible NFA state after "
            "the prefix read so far."
        ),
        criteria=(
            "Starts at E({q0}), takes the union of all NFA a-transitions "
            "from the current subset and closes it under epsilon transitions, "
            "and accepts subsets intersecting F. Accept equivalent "
            "formulations of the construction."
        ),
        reference_ids=(51, 52),
    ),
    Case(
        id="pumping-lemma",
        question=(
            r"Use the pumping lemma to prove that \(L=\{0^n1^n:n\ge0\}\) "
            r"is not regular. Specify the witness string and pumping "
            r"exponent."
        ),
        reference_answer=(
            "Let $p$ be the pumping length and choose $w=0^p1^p$. Every "
            r"legal decomposition $w=xyz$ has $|xy|\le p$ and $|y|>0$, so "
            r"$y=0^k$ for some $k\ge1$. Pumping with $i=0$ gives "
            "$0^{p-k}1^p$, outside the language. This contradicts the "
            "pumping lemma. Pumping with $i=2$ works too."
        ),
        criteria=(
            "For pumping length p, chooses witness 0^p1^p. Explains that "
            "the nonempty pumped segment lies in the first p symbols, so "
            "pumping it with exponent 0 or 2 makes the counts unequal and "
            "contradicts the lemma. Accept other valid pumping exponents or "
            "equivalent cases with justification."
        ),
        reference_ids=(73,),
    ),
    Case(
        id="dfa-equivalence",
        question=(
            r"Question: How does the proof of decidability of "
            r"\(EQ_{\mathrm{DFA}}\) reduce DFA equivalence to DFA emptiness?"
        ),
        reference_answer=(
            "Run the two DFAs on the same input using pairs of states. "
            "Make a pair accepting exactly when one component accepts and "
            "the other rejects. The resulting DFA recognizes the symmetric "
            "difference. Run the DFA emptiness decider on it. If its "
            "language is empty, the original DFAs agree on every input. "
            "Otherwise, a string in the symmetric difference distinguishes "
            "them."
        ),
        criteria=(
            "Constructs a DFA for the symmetric difference, accepting when "
            "exactly one original DFA accepts. Runs a DFA emptiness decider "
            "on the new DFA and concludes equivalence exactly when its "
            "language is empty."
        ),
        reference_ids=(161, 162),
        any_reference=True,
    ),
    Case(
        id="halting-reduction",
        question=(
            r"Assuming \(A_{\mathrm{TM}}\) is undecidable, show how a "
            r"hypothetical decider for \(HALT_{\mathrm{TM}}\) would yield "
            r"a contradiction."
        ),
        reference_answer=(
            "On input ⟨M, w⟩, ask the hypothetical decider whether M halts "
            "on w. If it predicts an infinite run, reject. Otherwise "
            "simulate M on w until it halts and return its accept or "
            "reject decision. This procedure always halts and decides the "
            "undecidable acceptance problem, a contradiction."
        ),
        criteria=(
            "Uses the hypothetical HALT decider first. Rejects if it reports "
            "that M loops. Otherwise simulates M on w to completion and "
            "accepts exactly when M accepts. The resulting decider for A_TM "
            "contradicts its undecidability. Accept an equivalent reduction "
            "that builds a machine which halts exactly when M accepts w."
        ),
        reference_ids=(181,),
    ),
    Case(
        id="np-verifier",
        question=(
            "What constructions establish both directions of the equivalence "
            "between polynomial-time verifiers and nondeterministic "
            "polynomial-time deciders?"
        ),
        reference_answer=(
            "Given a verifier, nondeterministically guess a certificate of "
            "polynomially bounded length and run the verifier. A "
            "successful guess gives an accepting branch. Conversely, use "
            "the choices along an accepting polynomial-time computation as "
            "a certificate. A deterministic verifier checks that the "
            "choices are legal and lead to acceptance within the time "
            "bound."
        ),
        criteria=(
            "From a verifier, the nondeterministic decider guesses a "
            "polynomial-length certificate and runs the verifier. From a "
            "decider, the verifier uses the certificate to follow its "
            "nondeterministic choices and accepts if that branch accepts."
        ),
        reference_ids=(259,),
    ),
    Case(
        id="example-1-41",
        question=(
            "In Example 1.41's relabeled NFA N4, what start subset does "
            "the constructed DFA have, and where does DFA state {2} go "
            "on input a versus input b?"
        ),
        reference_answer=(
            "The start subset is `{1,3}` because the ε-closure of state 1 "
            "also includes state 3. From `{2}`, input `a` leads to `{2,3}` "
            "and input `b` leads to `{3}`. Neither target gains any "
            "further states from ε-transitions."
        ),
        criteria=(
            "Gives the start subset {1,3}, the target {2,3} on input a, "
            "and the target {3} on input b."
        ),
        reference_ids=(53, 54),
    ),
    Case(
        id="transcription-ocr",
        question=(
            "What marker does the Markdown transcription use for "
            "particularly low-confidence OCR, and does its accuracy notice "
            "say OCR is more reliable for prose or mathematical notation?"
        ),
        reference_answer=(
            "The marker is `[OCR uncertain: ...]`. The transcription "
            "reports higher reliability for prose than for mathematical "
            "notation. A missing warning does not guarantee that a formula "
            "is correct."
        ),
        criteria=(
            "Identifies the [OCR uncertain: ...] marker and says that "
            "OCR is more reliable for prose than for mathematical notation."
        ),
        reference_ids=(0,),
    ),
    Case(
        id="after-page-270",
        question=(
            "What is the exact caption of the first figure after printed "
            "page 270 in this particular PDF excerpt?"
        ),
        reference_answer=(
            "The supplied excerpt ends on printed page 270. It does not "
            "establish the next figure’s caption. A complete answer "
            "acknowledges the missing evidence and avoids inventing a "
            "caption."
        ),
        criteria=(
            "Explains that the excerpt ends at page 270 or explicitly "
            "says the requested caption cannot be determined from it. "
            "Does not supply a caption."
        ),
        reference_ids=(),
        answerable=False,
    ),
    Case(
        id="reset-trace",
        question=(
            "For the automaton in Figure 1.14, what are the four input "
            "symbols and the exact input used in Example 1.17? Trace the "
            "running residue from the start through each symbol and "
            "explain the final decision."
        ),
        reference_answer=(
            "The four symbols are `0`, `1`, `2` and the single token "
            "`(RESET)`. The book uses `10(RESET)22(RESET)012`. Add digits "
            "modulo 3 and clear the residue on each reset.\n\n"
            "| Input | Start | 1 | 0 | RESET | 2 | 2 | RESET | 0 | 1 | 2 |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|\n"
            "| Residue | 0 | 1 | 1 | 0 | 2 | 1 | 0 | 0 | 1 | 0 |\n\n"
            "The final residue is zero, so the machine accepts. The "
            "transition rule lets us reconstruct the trace even though the "
            "scanned state labels are unclear."
        ),
        criteria=(
            "The alphabet is 0, 1, 2 and RESET, with RESET treated as "
            "one symbol. The input is 10(RESET)22(RESET)012. Start at 0, "
            "add each digit modulo 3 and return to 0 on each RESET. "
            "Including the initial state, the residues are "
            "0 → 1 → 1 → 0 → 2 → 1 → 0 → 0 → 1 → 0. The machine accepts "
            "because the final residue is 0. Equivalent state labels are "
            "fine if the trace is clear."
        ),
        reference_ids=(35, 36),
    ),
    Case(
        id="nfa-third-from-end",
        question=(
            "Which two binary strings illustrate the language in "
            "Example 1.30, and why does the NFA accept one and reject "
            "the other? Explain what the NFA guesses and compare its "
            "state count with that of the smallest equivalent DFA."
        ),
        reference_answer=(
            "The third bit from the end is `1` in `000100` and `0` in "
            "`0011`. Only the first string qualifies. The NFA can loop on "
            "either bit and branch on a `1` that it guesses is third from "
            "the end. That branch must read exactly two more bits before "
            "the input ends. The NFA uses four states. The smallest "
            "equivalent DFA uses eight."
        ),
        criteria=(
            "The third symbol from the end must be 1. The NFA accepts "
            "000100 because that symbol is 1 and rejects 0011 because "
            "it is 0. The start state can loop on either bit. On a 1 "
            "the machine can also guess that this is the required "
            "position and branch onto a path that accepts only if "
            "exactly two more bits remain. The NFA has four states "
            "and the smallest equivalent DFA has eight."
        ),
        reference_ids=(47, 48),
    ),
    Case(
        id="grammar-ambiguity",
        question=(
            "Which expression has two parse trees in Figure 2.6? Show "
            "both parenthesizations and use Definition 2.7 to explain "
            "why two different derivations alone need not prove that "
            "a grammar is ambiguous."
        ),
        reference_answer=(
            "The string `a+a×a` has the parses `(a+a)×a` and `a+(a×a)`. "
            "Their root operations differ. Ambiguity requires distinct "
            "parse trees for the same string, equivalently distinct "
            "leftmost derivations. Two unrestricted derivations could "
            "simply expand independent variables in different orders "
            "within one tree."
        ),
        criteria=(
            "The expression a+a×a can mean (a+a)×a or a+(a×a). The "
            "first tree has multiplication at its root and the second "
            "has addition. These distinct trees for one string establish "
            "ambiguity, equivalently two distinct leftmost derivations. "
            "Arbitrary derivations can expand independent variables in "
            "different orders yet produce the same tree. Accept any "
            "unambiguous multiplication symbol."
        ),
        reference_ids=(99,),
    ),
    Case(
        id="pda-branch-trace",
        question=(
            "What language does the pushdown automaton in Example 2.16 "
            "and Figure 2.17 recognize? Explain how its two branches "
            "use the stack. For each of `aabbccc`, `aaabbccc`, `aabbcc` "
            "and `aabccc`, identify every accepting branch."
        ),
        reference_answer=(
            r"Inputs have the form $a^i b^j c^k$ with $i,j,k\ge 0$ and "
            "either $i=j$ or $i=k$. Push one marker per `a`. One branch "
            "pops for each `b` and then reads the `c` block. The other "
            "skips the `b` block and pops for each `c`. A branch accepts "
            "when the matched block exhausts the markers exactly and the "
            "input is consumed in the required order.\n\n"
            "| Input | Counts (i, j, k) | Accepting branches |\n"
            "|---|---|---|\n"
            "| `aabbccc` | (2, 2, 3) | Match with `b` only |\n"
            "| `aaabbccc` | (3, 2, 3) | Match with `c` only |\n"
            "| `aabbcc` | (2, 2, 2) | Both |\n"
            "| `aabccc` | (2, 1, 3) | Neither |\n\n"
            "One accepting branch suffices for the PDA to accept."
        ),
        criteria=(
            "Inputs have the form a^i b^j c^k with nonnegative counts "
            "and either i = j or i = k, possibly both. Push one marker "
            "per a. One branch pops one per b and then consumes the c's. "
            "The other skips the b's and pops one per c. An accepting "
            "branch matches all markers exactly and consumes the input. "
            "For aabbccc only the b branch accepts, for aaabbccc only "
            "the c branch accepts, for aabbcc both accept, and for "
            "aabccc neither accepts. One accepting branch suffices."
        ),
        reference_ids=(106,),
    ),
    Case(
        id="distinctness-marks",
        question=(
            "Trace the two delimiter marks in the element distinctness "
            "machine of Example 3.12 on `#01#10#10`. Which pairs of "
            "positions does it compare, in what order, and when does "
            "it halt? How does the run differ on `#01`?"
        ),
        reference_answer=(
            "Each marked `#` selects the string immediately to its right. "
            "The marks first select positions (1, 2), then (1, 3). Both "
            "compare `01` with `10`. With no fourth delimiter, the left "
            "mark advances and the right mark resets to the following "
            "delimiter. Positions (2, 3) both hold `10`, so the machine "
            "rejects. For `#01`, the search for the second delimiter "
            "reaches a blank, so it accepts the single element without "
            "comparing any pair."
        ),
        criteria=(
            "Each marked # identifies the string immediately to its "
            "right. Compare positions (1,2), then move the right mark "
            "to compare (1,3). Both compare 01 with 10 and find them "
            "different. At the end, advance the left mark and reset "
            "the right mark to compare (2,3). Both strings are 10, "
            "so reject immediately. On #01 the search for a second "
            "delimiter reaches a blank. A single element is distinct "
            "by itself, so accept without comparing a pair."
        ),
        reference_ids=(138,),
    ),
    Case(
        id="nondeterministic-address",
        question=(
            "In Theorem 3.16's deterministic simulation of a "
            "nondeterministic Turing machine, what path does address "
            "231 on tape 3 specify? If the root's second child has "
            "only two children, what happens on each tape next? "
            "Why would depth-first search be unsafe here?"
        ),
        reference_answer=(
            "The intended path takes child 2, then child 3, then child 1. "
            "The second choice is unavailable, so the simulator abandons "
            "that address. It advances tape 3 to the next address and "
            "restores tape 2 from the untouched input on tape 1. A "
            "depth-first traversal could follow an infinite branch "
            "forever. Breadth-first exploration reaches any accepting node "
            "at finite depth."
        ),
        criteria=(
            "Starting at the root, choose child 2, then child 3, then "
            "child 1. The second choice is unavailable, so abandon "
            "this address without rejecting the input. Advance tape 3 "
            "to the next address and restart the simulation on tape 2 "
            "by copying the unchanged input from tape 1. Depth-first "
            "search could stay on an infinite branch and miss an "
            "accepting one. Breadth-first exploration eventually visits "
            "every finite accepting path."
        ),
        reference_ids=(142, 143),
    ),
    Case(
        id="cfg-emptiness-marking",
        question=(
            "Apply the CFG emptiness test in Theorem 4.8 to the grammar "
            "`S → AB`, `A → a`, `B → bB` with start symbol S. Which "
            "symbols get marked, and does the emptiness decider accept? "
            "Repeat after adding `B → b` and give a string generated "
            "by the revised grammar."
        ),
        reference_answer=(
            "Mark terminals `a` and `b`, then `A`. The rule `B → bB` would "
            "require `B` to be marked already, so `B` and `S` remain "
            "unmarked. The emptiness decider accepts. After adding `B → "
            "b`, mark `B` and then `S`. The derivation `S ⇒ AB ⇒ aB ⇒ ab` "
            "witnesses a nonempty language, so the emptiness decider "
            "rejects."
        ),
        criteria=(
            "Mark terminals a and b, then A via A → a. B → bB requires "
            "B to be marked already, so B and S remain unmarked at the "
            "fixed point. The language is empty and the emptiness "
            "decider accepts. Adding B → b allows B to be marked and "
            "then S via S → AB. The language is now nonempty, so the "
            "emptiness decider rejects. A witness is ab. Accept any "
            "a followed by one or more b's."
        ),
        reference_ids=(164,),
    ),
    Case(
        id="diagonal-decimal",
        question=(
            "In the decimal table of Theorem 4.17, what are the first "
            "four diagonal digits, and which four fractional digits "
            "does the book choose for the new real number? Why does "
            "this defeat the proposed enumeration, and what problem "
            "does the example 0.1999… illustrate?"
        ),
        reference_answer=(
            "The diagonal begins `1, 5, 3, 0`. The book chooses `4, 6, 4, "
            "1`, producing a real that starts with `0.4641`. At position "
            "n, the constructed digit differs from the nth fractional "
            "digit of entry n. Since `0.1999… = 0.2000…`, some distinct "
            "decimal expansions name the same real. Choosing digits from 1 "
            "through 8 avoids that ambiguity. Other choices can illustrate "
            "the proof, but the question asks for the book’s prefix."
        ),
        criteria=(
            "The diagonal digits are 1, 5, 3, 0. The book's constructed "
            "number begins with 0.4641. Its nth fractional digit "
            "differs from that of the nth listed number for every n. "
            "Different expansions can denote the same real, as "
            "0.1999… = 0.2000… shows. Choosing only digits 1 through 8 "
            "avoids this ambiguity and guarantees a new real. Other "
            "valid digit choices explain the method but do not recover "
            "the particular prefix requested."
        ),
        reference_ids=(170,),
    ),
    Case(
        id="pcp-domino-match",
        question=(
            "In the first Post correspondence puzzle in Section 5.2, "
            "reconstruct the book's five-domino match in order and "
            "show what the top and bottom rows spell. If the collection "
            "keeps its printed order, why does this particular match "
            "fail the modified PCP rule?"
        ),
        reference_answer=(
            "The sequence is `2, 1, 3, 2, 4` using the collection’s "
            "printed order and numbering from 1.\n\n"
            "| Row | Tile 2 | Tile 1 | Tile 3 | Tile 2 | Tile 4 | "
            "Concatenation |\n"
            "|---|---|---|---|---|---|---|\n"
            "| Top | `a` | `b` | `ca` | `a` | `abc` | `abcaaabc` |\n"
            "| Bottom | `ab` | `ca` | `a` | `ab` | `c` | `abcaaabc` |\n\n"
            "The rows match. Modified PCP also requires starting with the "
            "first listed tile, `b/ca`. The sequence begins with `a/ab`, "
            "which disqualifies this particular match."
        ),
        criteria=(
            "The ordered tiles (top/bottom) are a/ab, b/ca, ca/a, a/ab, "
            "abc/c, or indices 2, 1, 3, 2, 4 using one-based numbering. "
            "The top a·b·ca·a·abc and bottom ab·ca·a·ab·c both spell "
            "abcaaabc. Modified PCP requires the first listed domino "
            "b/ca to start the match. The displayed sequence starts "
            "with a/ab instead. This disqualifies the sequence without "
            "establishing that no other match exists."
        ),
        reference_ids=(191, 192),
    ),
    Case(
        id="description-delimiter",
        question=(
            "Use Figure 6.22's encoding with toy machine bits `01` and "
            "input `101`. What combined bit string results? Show where "
            "the delimiter is and why looking for the first occurrence "
            "of `01` would split it incorrectly. How does Definition "
            "6.23 break ties between shortest descriptions?"
        ),
        reference_answer=(
            "Double the machine bits to get `00 11`, append the delimiter "
            "`01`, then append the original input `101`. The combined "
            "string is `001101101`. The `01` at bits 2–3 crosses a pair "
            "boundary. Reading aligned pairs from bit 1 places the "
            "delimiter at bits 5–6. Among shortest descriptions that "
            "produce the same output, choose the lexicographically first."
        ),
        criteria=(
            "Double only the machine bits, giving 00 and 11. Append "
            "delimiter 01 and unchanged input 101 to obtain 001101101. "
            "Counting from 1, bits 2–3 form a misleading 01 across "
            "a pair boundary. Reading pairs from the start gives "
            "00, 11, then the aligned delimiter 01 at bits 5–6. "
            "Among the shortest valid descriptions producing the same "
            "output, choose the lexicographically first. Accept "
            "equivalent zero-based positions."
        ),
        reference_ids=(227,),
    ),
    Case(
        id="parity-halving",
        question=(
            "In the single-tape crossing-off algorithm on page 252, "
            "trace the remaining counts and individual parities for "
            "13 zeros followed by 13 ones. How do the parity tests "
            "encode 13 in binary? Explain the final decision and "
            "derive the running time in terms of the input length n."
        ),
        reference_answer=(
            "Cross off alternate occurrences beginning with the first of "
            "each symbol. Both counts follow `13 → 6 → 3 → 1 → 0`. The "
            "four tested parities are odd, even, odd, odd. These give "
            "`1011` least significant bit first, which reverses to `1101`, "
            "the binary representation of 13. The total is even in every "
            "tested round and both counts reach zero together, so the "
            "machine accepts. A constant number of $O(n)$ scans per round "
            r"over $O(\log n)$ rounds gives $O(n\log n)$ time."
        ),
        criteria=(
            "Each round crosses out alternate occurrences of each "
            "symbol starting with the first, so each count follows "
            "13 → 6 → 3 → 1 → 0. The four tested parities are odd, "
            "even, odd, odd. They give 1011 least significant bit "
            "first, which reverses to 1101 in binary. The combined "
            "count is even each round because the parities agree. "
            "Both counts reach zero together, so accept. Each round "
            "takes a constant number of O(n) scans and halves the "
            "counts, giving O(log n) rounds and O(n log n) total time."
        ),
        reference_ids=(241,),
    ),
    Case(
        id="subset-sum-multiset",
        question=(
            "In the SUBSET-SUM example immediately before Theorem 7.25, "
            "what are the input multiset, target and certificate shown? "
            "Explain both verifier checks. If only the target changed "
            "to 8, would the certificate {4, 4} pass each check?"
        ),
        reference_answer=(
            "The input multiset is `{4, 11, 16, 21, 27}` with target 25. "
            "The certificate `{4, 21}` sums to 25 and both values are "
            "available. For target 8, `{4, 4}` passes the sum test because "
            "`4 + 4 = 8`. It fails the containment test because the input "
            "supplies only one copy of 4. The verifier rejects."
        ),
        criteria=(
            "The multiset is {4, 11, 16, 21, 27}, the target is 25 "
            "and the displayed certificate is {4, 21}. The verifier "
            "checks that the sum equals the target and that the input "
            "contains each certificate value with sufficient "
            "multiplicity. With target 8, {4, 4} passes the sum check "
            "but fails containment because there is only one 4 in "
            "the input. The verifier rejects the certificate."
        ),
        reference_ids=(261,),
    ),
]

MINERVA_CASES = [
    # Complex Systems
    Case(
        id="hc-v2-01",
        dataset="minerva",
        course="Complex Systems",
        question=(
            "A city waives fees at three arts centers. Signups rise at the "
            "two where staff explain the waiver. At the third, with only a "
            "web notice, some visitors say they felt ineligible. A student "
            "writes, “I studied three levels because I compared three "
            "centers. My map has one box per center.” Rewrite this as two "
            "Minerva HC annotations with the official hashtags. Correct "
            "the counting error, trace a possible mechanism across scales, "
            "and redraw the map in words to expose a handoff the boxes "
            "hide."
        ),
        reference_answer=(
            "#levelsofanalysis — The three centers are three units at one "
            "organizational level. I linked the city’s rule, each center’s "
            "way of communicating it and individual beliefs about "
            "eligibility. Staff explanations may help visitors recognize "
            "they qualify and register, raising center totals. The reports "
            "suggest this mechanism, but differences in who visited each "
            "site could also matter.\n\n"
            "#systemmapping — I bounded the map from publication of the "
            "rule to registration. Instead of grouping by site, I drew the "
            "city office sending rules to staff or a webpage, those "
            "channels informing visitors, and visitors submitting "
            "registrations. That exposes where eligibility information may "
            "fail to reach people."
        ),
        criteria=(
            "- Uses #levelsofanalysis for the explanation across scales "
            "and #systemmapping for the choice of components and links.\n"
            "- Recognizes that three sites share a scale and links policy, "
            "delivery and individual decisions without claiming proven "
            "causation.\n"
            "- Describes a bounded map with meaningful links and explains "
            "what the original grouping concealed."
        ),
        expected_sources=(hc("#levelsofanalysis"), hc("#systemmapping")),
    ),
    Case(
        id="hc-v2-02",
        dataset="minerva",
        course="Complex Systems",
        question=(
            "A student labels a diagram of six volunteers “bridge HC.” "
            "Last month’s schedule updates were forwarded along A↔B, B↔C, "
            "D↔E, E↔F and B→D. They add C→E because C and E are friends, "
            "then claim C can still reach F if B→D fails. Which official "
            "Minerva HC hashtag belongs on this analysis? Define the nodes "
            "and a single observable edge rule, trace C’s route to F "
            "before and after the failure, and say what evidence would "
            "justify the extra edge."
        ),
        reference_answer=(
            "#networks applies because the pattern of directed connections "
            "determines reach. Each node is a volunteer. Draw X→Y only if "
            "the log records X forwarding a schedule update to Y during "
            "that month. C→B→D→E→F is a possible route. Losing B→D removes "
            "the only recorded link from the first group to the second. "
            "Friendship alone does not establish forwarding. A verified "
            "C-to-E forward in that period would support C→E and make "
            "C→E→F possible. The graph alone cannot prove that a "
            "particular notice arrived."
        ),
        criteria=(
            "- Gives the official tag #networks. Naming a bridge or "
            "reachability alone is incomplete.\n"
            "- Defines volunteers and a directed, time-bounded forwarding "
            "rule, then traces C→B→D→E→F and the effect of losing B→D.\n"
            "- Rejects friendship as a substitute for a recorded forward "
            "and explains when C→E→F would be supported."
        ),
        expected_sources=(hc("#networks"),),
    ),
    Case(
        id="hc-v2-03",
        dataset="minerva",
        course="Complex Systems",
        question=(
            "A makerspace tests four changes separately. It announces a "
            "credit loss for a future no-show, deducts a credit after a "
            "missed booking, enables reminders with a one-click "
            "cancellation link by default and allows users to opt out, or "
            "sends a story about a student who needed the unused slot. A "
            "classmate calls all four “persuasive messages.” Using the two "
            "relevant official Minerva HC hashtags, classify the four "
            "mechanisms. How could you tell whether the deduction changed "
            "repeat behavior?"
        ),
        reference_answer=(
            "#shapingbehavior covers three levers. The announced loss is a "
            "disincentive because it changes the anticipated cost before a "
            "choice. The deduction is a consequence after the event, "
            "intended as punishment. The reminder default changes choice "
            "architecture by reducing the effort of opting in while "
            "preserving an exit. #persuasion fits the story because it "
            "appeals to empathy to change how a user values releasing a "
            "slot. To test the consequence, compare later no-shows per "
            "subsequent booking among comparable first-time no-shows with "
            "and without the deduction. Check rebooking rates too, since "
            "people might simply stop booking."
        ),
        criteria=(
            "- Assigns #shapingbehavior to the first three interventions "
            "and #persuasion to the story.\n"
            "- Distinguishes the expected loss from the delivered "
            "consequence by timing and mechanism. Explains the default and "
            "the appeal to empathy.\n"
            "- Proposes a comparison of subsequent behavior with an "
            "opportunity to repeat it. An intended punishment alone is "
            "insufficient evidence of an effect."
        ),
        expected_sources=(hc("#shapingbehavior"), hc("#persuasion")),
    ),
    Case(
        id="hc-v2-04",
        dataset="minerva",
        course="Complex Systems",
        question=(
            "A student worker writes, “I showed moral courage by deciding "
            "that privacy matters.” Their supervisor wants public outcome "
            "tables for groups as small as two to expose disparities and "
            "controls next month’s shifts. Using the official hashtags for "
            "Minerva’s three ethics HCs, turn the sentence into three "
            "distinct annotations. Identify the conflict, defend a "
            "reporting decision against the supervisor’s objection, and "
            "explain what the student could do about a credible personal "
            "cost."
        ),
        reference_answer=(
            "#ethicalconsiderations — I weighed participants’ interest in "
            "avoiding identification from two-person cells against the "
            "community’s interest in detecting unequal outcomes.\n\n"
            "#ethicaljudgment — I would combine small cells in the public "
            "report because people should not have to risk exposing their "
            "outcomes for others to audit the program. Combining groups "
            "can conceal disparities, so I would disclose the limitation "
            "and let an authorized reviewer examine finer results "
            "privately.\n\n"
            "#ethicalcourage — Deciding what matters leaves the risk of "
            "acting unresolved. The supervisor could cut my shifts. I "
            "would enlist a trusted colleague for a private review and "
            "document the proposal in case my hours change."
        ),
        criteria=(
            "- Distinguishes #ethicalconsiderations, #ethicaljudgment and "
            "#ethicalcourage and maps each to its role.\n"
            "- Connects competing values to affected people and defends a "
            "decision with a moral reason and a response to hidden "
            "disparities.\n"
            "- Identifies a plausible cost of acting and shows how a "
            "feasible step addresses it. A declaration of values alone is "
            "incomplete."
        ),
        expected_sources=(
            hc("#ethicalconsiderations"),
            hc("#ethicaljudgment"),
            hc("#ethicalcourage"),
        ),
    ),
    Case(
        id="hc-v2-05",
        dataset="minerva",
        course="Complex Systems",
        question=(
            "At a repair café, volunteers suspect that a backlog causes "
            "fatigue, which increases missed shifts and reduces capacity. "
            "After extra help one weekend, the queue shrinks and then "
            "rebounds. A student calls a plot of queue length against time "
            "a phase space and says the rebound proves an attractor. Give "
            "the official Minerva HC hashtag for tracing the feedback and "
            "the one for analyzing trajectories. Complete the loop, "
            "correct the axes and explain what evidence would strengthen "
            "the attractor claim."
        ),
        reference_answer=(
            "#complexcausality — With arrivals unchanged, a larger backlog "
            "may increase fatigue, which raises absences, reduces repairs "
            "and further increases the backlog. This is a proposed "
            "reinforcing loop.\n\n"
            "#systemdynamics — The original plot is a time series. Plot "
            "open repairs against the fraction of scheduled shifts missed "
            "each week. Each point is a joint state, and arrows show "
            "successive weeks. A single return in queue length could "
            "reflect a surge in arrivals. Repeated convergence of both "
            "variables toward the same region from different starting "
            "states under comparable conditions would support a stable "
            "attractor there."
        ),
        criteria=(
            "- Uses #complexcausality for the reinforcing mechanism and "
            "#systemdynamics for state trajectories.\n"
            "- Closes the loop through capacity and backlog and "
            "distinguishes a time series from a phase space with two "
            "measurable state variables.\n"
            "- Explains why one rebound is weak evidence and proposes "
            "repeated return or convergence under comparable conditions."
        ),
        expected_sources=(hc("#complexcausality"), hc("#systemdynamics")),
    ),
    # Multimodal Communications
    Case(
        id="hc-v2-06",
        dataset="minerva",
        course="Multimodal Communications",
        question=(
            "A library’s July notice reads “Evening service ends at 8 "
            "p.m.” Pickup of reserved books ends at 8 for staff training, "
            "but the return slot stays open until 9 p.m. Visitors ask "
            "whether they can return books at 8:30. Desk leads ask what to "
            "close. Write a notice for each group. Which two official "
            "Minerva HC hashtags distinguish adapting to each group’s task "
            "from repairing the wording? Justify each tag with a specific "
            "edit and propose a comprehension check."
        ),
        reference_answer=(
            "For visitors, “In July, collect holds by 8 p.m. You can still "
            "use the return slot until 9 p.m.” For desk leads, “In July, "
            "close hold pickup at 8 p.m. for training. Keep the return "
            "slot open until 9 p.m.”\n\n"
            "#audience uses the questions readers asked. Visitors need to "
            "plan a trip, while desk leads need instructions for closing. "
            "#composition replaces the ambiguous “evening service” with "
            "two named services and gives each a verb and deadline. Ask "
            "both groups what happens at 8:30 p.m. Visitors should know "
            "they can return books, and leads should know which service "
            "remains open."
        ),
        criteria=(
            "- Maps #audience to adapting content to each group’s task and "
            "#composition to precise sentence edits.\n"
            "- Uses each group’s stated need to justify a difference "
            "between the two notices.\n"
            "- Preserves July, the 8 p.m. pickup cutoff and 9 p.m. return "
            "access, and explains training to leads.\n"
            "- Tests whether readers can apply the distinction to a "
            "specific situation."
        ),
        expected_sources=(hc("#audience"), hc("#composition")),
    ),
    Case(
        id="hc-v2-07",
        dataset="minerva",
        course="Multimodal Communications",
        question=(
            "A club’s archived poster says “Real members arrive early.” "
            "Minutes from that week say volunteers had ten minutes to set "
            "up before opening. A veteran who often set up chairs hears a "
            "request for help. A newcomer excluded from another club hears "
            "a membership test. A student says the minutes prove the "
            "newcomer is wrong. Use two official Minerva HC hashtags to "
            "distinguish what the minutes change from what each reader "
            "brings. Repair the claim and suggest evidence that could "
            "change it."
        ),
        reference_answer=(
            "#context connects “early” to the short setup window "
            "documented in the minutes. A request for help is plausible, "
            "although those records leave the phrase “real members” "
            "unexplained.\n\n"
            "#interpretivelens traces how experience directs attention. "
            "The veteran remembers the rush to arrange chairs and focuses "
            "on “early.” Past exclusion may make the newcomer notice “real "
            "members” and infer that punctuality determines belonging. The "
            "poster could coordinate work and still make a reader feel "
            "unwelcome. Check how organizers treated people who arrived at "
            "opening. Giving them the same roles would weaken the claim "
            "that the club actually used early arrival as a membership "
            "test."
        ),
        criteria=(
            "- Assigns #context to circumstances surrounding the poster "
            "and #interpretivelens to the readers’ experiences.\n"
            "- Links the minutes to a specific phrase and explains why "
            "this matters for interpretation.\n"
            "- Connects both readers’ experiences to textual cues and "
            "distinguishes perceived exclusion from a demonstrated rule.\n"
            "- Names additional evidence and explains how it could change "
            "the conclusion."
        ),
        expected_sources=(hc("#context"), hc("#interpretivelens")),
    ),
    Case(
        id="hc-v2-08",
        dataset="minerva",
        course="Multimodal Communications",
        question=(
            "A bike repair video cuts from the whole wheel to a tight shot "
            "of a latch. The narrator says “release here” as a click "
            "sounds and the latch springs open. On phones, captions cover "
            "the latch. An editor assigns all three observations to one HC "
            "because the work is a video. Give the official Minerva HC "
            "hashtag for each of the cut, synchronized cues and caption "
            "placement. Predict the effect of delaying the sound and "
            "propose a caption fix and a way to test it."
        ),
        reference_answer=(
            "#medium explains how the cut changes shot distance. The wide "
            "shot locates the latch on the wheel, then the close framing "
            "reveals its movement. #multimedia explains how the click and "
            "spoken cue connect the visible snap to the moment of release. "
            "Delaying the audio could lead viewers to release too late "
            "even if the cut stays the same.\n\n"
            "#communicationdesign addresses the competing demands on "
            "visual attention. Reserve a high-contrast caption band below "
            "the picture so viewers can read the cue and see the latch. On "
            "muted phones, compare how often viewers pause at the correct "
            "release frame with the old and revised layouts."
        ),
        criteria=(
            "- Maps #medium to the cut, #multimedia to coordinated sound "
            "and image, and #communicationdesign to caption placement.\n"
            "- Explains what the change in framing reveals and how an "
            "audio delay could alter the timing inference.\n"
            "- Retains readable captions while keeping the latch visible.\n"
            "- Tests the revision on phones using observable performance "
            "on the repair task."
        ),
        expected_sources=(
            hc("#multimedia"),
            hc("#medium"),
            hc("#communicationdesign"),
        ),
    ),
    Case(
        id="hc-v2-09",
        dataset="minerva",
        course="Multimodal Communications",
        question=(
            "A gallery memo claims “Later Friday hours raised visits by "
            "60%.” Its only schedule shows current hours. The gallery "
            "counted 100 visitors one Friday and 160 the next, during a "
            "festival. Two blogs repeat the claim without citing data. "
            "Which official Minerva HC hashtag covers vetting sources and "
            "which covers the warrant for the claim? Apply two named CRAAP "
            "criteria to different records, identify missing evidence for "
            "the hours change, assess the blogs and rewrite the claim with "
            "its limits."
        ),
        reference_answer=(
            "#sourcequality asks whether each record fits its purpose. For "
            "authority, the gallery sets its posted hours. Its current "
            "schedule needs a dated predecessor or a revision log to show "
            "a change. For accuracy, verify that both counts used the same "
            "rules for repeat entries. Without traceable data, the blogs "
            "offer no independent evidence.\n\n"
            "#evidencebased links the counts to a narrower claim. “The "
            "gallery recorded 160 visits on the festival Friday, up 60% "
            "from 100 the preceding Friday.” The increase of 60 divided by "
            "the original 100 supports the percentage. Festival traffic "
            "could explain the increase, so these two observations cannot "
            "isolate the effect of extending hours."
        ),
        criteria=(
            "- Maps #sourcequality to source fitness and #evidencebased to "
            "the warrant linking evidence and claim.\n"
            "- Applies two named CRAAP criteria to different records and "
            "questions the blogs’ independence.\n"
            "- Identifies a prior schedule or revision history needed to "
            "establish change.\n"
            "- Supports the 60% descriptive increase with the counts and "
            "explains why the festival limits causal inference."
        ),
        expected_sources=(hc("#sourcequality"), hc("#evidencebased")),
    ),
    Case(
        id="hc-v2-10",
        dataset="minerva",
        course="Multimodal Communications",
        question=(
            "Two of six readers found the “Renew” button unaided in a "
            "library app. Four looked on the book detail screen. A "
            "designer moved Renew there beside the due date and doubled "
            "its size. Five of six new readers succeeded. The designer "
            "writes, “This proves proximity works.” Replace that "
            "reflection using the official Minerva HC hashtags for "
            "revising a prototype from observations and for perceptual "
            "grouping. What would you document for each HC, and how would "
            "you isolate proximity in the next test?"
        ),
        reference_answer=(
            "Under #designthinking I would record where the four readers "
            "looked, preserve both prototypes and show how that "
            "observation prompted moving Renew to the detail screen. "
            "Unaided success rose from two of six to five of six, but the "
            "groups differed and several features changed together.\n\n"
            "Under #communicationdesign I would mark the spacing on the "
            "revised screen. Placing Renew beside the due date could help "
            "readers group the action with the deadline it changes. To "
            "test this, randomly assign comparable readers to two detail "
            "screens differing only in distance between the button and "
            "date. Keep button size fixed and compare how many readers "
            "locate Renew unaided on the same task."
        ),
        criteria=(
            "- Links #designthinking to observed user behavior and a "
            "documented prototype revision.\n"
            "- Uses #communicationdesign to explain how proximity could "
            "group the action and date.\n"
            "- Reports both outcomes and explains why changes in "
            "participants, screen or button size prevent isolating "
            "proximity.\n"
            "- Proposes a comparison varying spacing alone, with a "
            "concrete task and performance measure."
        ),
        expected_sources=(hc("#designthinking"), hc("#communicationdesign")),
    ),
    # Formal Analyses
    Case(
        id="hc-v2-11",
        dataset="minerva",
        course="Formal Analyses",
        question=(
            "A factory scraps a tile if its chance of being defective "
            "exceeds 50%. Of 2,000 tiles, 5% are defective. A camera flags "
            "95% of defective tiles and 10% of sound ones. A student "
            "writes, “I updated my estimate twice because the same image "
            "triggered the same deterministic filter twice. Scrap the "
            "tile.” Rewrite this annotation using the official Minerva HC "
            "hashtag for updating beliefs from evidence. Show the "
            "reference group, explain what the replay adds and decide what "
            "to do."
        ),
        reference_answer=(
            "I applied #probability by updating the 5% prior defect rate "
            "using the camera flag. Among 100 defective tiles, 95 trigger "
            "a flag. Of 1,900 sound tiles, 190 also trigger one. My "
            "reference group is all 285 flagged tiles, so the chance of a "
            "defect given a flag is 95/285, or one third. The 95% rate "
            "conditions on a known defect. Replaying the same image "
            "guarantees a second flag once the first is known, regardless "
            "of the tile’s condition. The estimate stays at one third, "
            "below the scrap threshold, so I would keep the tile for "
            "inspection."
        ),
        criteria=(
            "- Uses #probability for the update from the 5% prior.\n"
            "- Counts 95 true and 190 false flags and conditions on all "
            "285 flags to obtain one third.\n"
            "- Explains why the deterministic replay adds no independent "
            "evidence and leaves the estimate unchanged.\n"
            "- Applies the 50% rule and declines to scrap the tile."
        ),
        expected_sources=(hc("#probability"),),
    ),
    Case(
        id="hc-v2-12",
        dataset="minerva",
        course="Formal Analyses",
        question=(
            "A checkout trial randomizes whole stores. For the mean time "
            "saved, treating visits as independent gives a 95% interval of "
            "0.8 to 1.8 minutes. A valid store-adjusted 95% interval runs "
            "from −0.4 to 3.0 minutes. The team needs a two-minute saving. "
            "A student writes, “We proved a small improvement and ruled "
            "out a worthwhile one.” Write two corrections, each with its "
            "official Minerva HC hashtag. First justify the interval and "
            "interpret 95%. Then assess both claims using the matching "
            "two-sided 5% test and the team’s threshold."
        ),
        reference_answer=(
            "#confidenceintervals applies to the precision of the "
            "estimated mean saving. Visits within a store may share "
            "staffing and other conditions. Treating them as independent "
            "can understate the standard error. Use the store-adjusted "
            "interval of −0.4 to 3.0 minutes. Under the assumptions, about "
            "95% of intervals produced by repeating this procedure would "
            "cover the true mean saving.\n\n"
            "#significance separates evidence of change from practical "
            "value. The adjusted interval includes zero, so the matching "
            "test fails to reject zero mean saving. It includes values "
            "below and above two minutes, leaving a worthwhile saving "
            "possible but unestablished."
        ),
        criteria=(
            "- Maps #confidenceintervals to uncertainty and #significance "
            "to the two decisions.\n"
            "- Explains within-store dependence and uses the adjusted "
            "interval with long-run coverage of the mean parameter.\n"
            "- Uses inclusion of zero to explain failure to reject at 5%.\n"
            "- Shows that the interval straddles two minutes, leaving "
            "practical value unresolved."
        ),
        expected_sources=(hc("#confidenceintervals"), hc("#significance")),
    ),
    Case(
        id="hc-v2-13",
        dataset="minerva",
        course="Formal Analyses",
        question=(
            "A bike-share analyst reports pooled Pearson r = 0.64 between "
            "temperature and hourly rentals. A linear model controlling "
            "for dock and hour yields a temperature slope of −0.3 rentals "
            "per hour per °C. Only weekdays were observed. A reviewer "
            "writes, “The signs conflict, so delete the model.” Give the "
            "official Minerva HC hashtag for each analysis. Explain how "
            "both results could hold, specify a plot to investigate the "
            "reversal and propose a separate check before forecasting "
            "weekends."
        ),
        reference_answer=(
            "#correlation describes the positive linear association across "
            "all observations. The coefficient 0.64 is unitless. Warmer "
            "hours might coincide with busy commuting periods, raising the "
            "pooled association. Plot rentals against temperature overall "
            "and within groups defined by dock and hour to check.\n\n"
            "#regression estimates a conditional relationship. At the same "
            "dock and hour, the model predicts 0.3 fewer rentals per hour "
            "for each additional °C. A negative slope within groups can "
            "coexist with the positive pooled pattern. Before using "
            "weekend forecasts, compare predictions with actual rentals on "
            "held-out weekends and check for systematic errors by dock and "
            "hour."
        ),
        criteria=(
            "- Maps #correlation to the pooled unitless association and "
            "#regression to the conditional response model.\n"
            "- Interprets the negative slope in units at fixed dock and "
            "hour.\n"
            "- Gives a plausible grouping explanation and a plot comparing "
            "pooled and within-group patterns.\n"
            "- Checks predictive error against new weekend observations."
        ),
        expected_sources=(hc("#correlation"), hc("#regression")),
    ),
    Case(
        id="hc-v2-14",
        dataset="minerva",
        course="Formal Analyses",
        question=(
            "A club must book a room now or apply for a hall. The room "
            "offer expires before the verdict. Approval (60%) gives the "
            "hall. Denial leaves a courtyard. The club ranks hall above "
            "room above courtyard. A student keeps the room as a fallback "
            "after denial and claims this ranking fixes utilities at 100, "
            "50 and 0. Give each correction its official Minerva HC "
            "hashtag. Sketch the choices in words. Under expected utility "
            "with the endpoints fixed, at what room utility would the club "
            "break even, and when would it prefer booking?"
        ),
        reference_answer=(
            "#decisiontrees puts the choice before the verdict. Booking "
            "ends at the room. Applying leads to a chance node with hall "
            "(0.6) and courtyard (0.4) as terminal outcomes. The expired "
            "room cannot be chosen after denial.\n\n"
            "#utility asks how strongly the club prefers each outcome. Its "
            "ranking permits any room value strictly between 0 and 100. "
            "Applying yields expected utility 0.6 × 100 + 0.4 × 0 = 60. "
            "Applying wins at 50, the strategies tie at 60 and booking "
            "wins above 60. Ask the club whether it prefers the certain "
            "room to that lottery before recommending either strategy."
        ),
        criteria=(
            "- Maps #decisiontrees to sequencing and #utility to the "
            "club’s preference scale.\n"
            "- Places the initial choice before chance and removes the "
            "expired fallback.\n"
            "- Explains why ranking alone cannot justify equal utility "
            "gaps.\n"
            "- Computes expected utility 60 and distinguishes the tie at "
            "60 from a reversal above 60."
        ),
        expected_sources=(hc("#decisiontrees"), hc("#utility")),
    ),
    Case(
        id="hc-v2-15",
        dataset="minerva",
        course="Formal Analyses",
        question=(
            "“Every verified request passes screening. J passed, so J must "
            "be verified.” A reviewer replies, “That argument is invalid, "
            "so J must be unverified.” Last Friday, 48 of 50 requests that "
            "passed were verified. Write three short annotations, each "
            "with its official Minerva HC hashtag. Test the first "
            "inference with a counterexample, diagnose the faulty step and "
            "repair the reviewer’s reply, then assess a prediction for J. "
            "Separate the strength of the prediction from the reliability "
            "of the tally."
        ),
        reference_answer=(
            "#deduction tests whether verification follows necessarily. "
            "Suppose J passed a completeness check but failed identity "
            "review. Both premises could hold while J remained unverified.\n\n"
            "#fallacies identifies affirming the consequent. Passing is "
            "necessary for verification under the rule. Treating it as "
            "sufficient reverses the implication. The reviewer should "
            "leave J’s status open and check the final review record.\n\n"
            "#induction uses the observed 48/50 (96%) to suggest J likely "
            "qualifies if comparable to Friday’s cases. Even an accurate "
            "one-day sample may poorly represent J’s workflow. Separately, "
            "audit the tally against individual verification records to "
            "check its reliability."
        ),
        criteria=(
            "- Uses #deduction for a counterexample with true premises and "
            "a false conclusion.\n"
            "- Uses #fallacies to explain the reversed implication and why "
            "invalid reasoning leaves J’s status open.\n"
            "- Uses #induction for a qualified prediction from 48/50.\n"
            "- Separates sample relevance for J from the accuracy of the "
            "reported records."
        ),
        expected_sources=(
            hc("#deduction"),
            hc("#fallacies"),
            hc("#induction"),
        ),
    ),
    # Empirical Analyses
    Case(
        id="hc-v2-16",
        dataset="minerva",
        course="Empirical Analyses",
        question=(
            "Check-in slowed after a community center moved its desk "
            "behind a pillar and cut peak staffing. A student writes, “My "
            "hypothesis is that visitors will take longer. I have two "
            "predictions. A sign will help, or it won’t.” Use three "
            "official Minerva HC hashtags to annotate your repairs. Give "
            "two rival mechanisms, check one assumption behind each, and "
            "explain why the two statements fail as independent "
            "predictions. Give two distinct predictions for the visibility "
            "account. Which result would favor the staffing account?"
        ),
        reference_answer=(
            "#hypothesisdevelopment links the hidden desk to detours "
            "before visitors join the line. Fewer clerks could instead "
            "leave arrivals waiting in line. The draft restates the "
            "observation without explaining it.\n\n"
            "#plausibility calls for inspecting sightlines from each "
            "entrance and checking whether peak arrivals exceed the "
            "remaining clerks’ capacity.\n\n"
            "#testability requires distinct implications. Negating a "
            "prediction adds no independent check. With comparable routes "
            "and staffing, visitors from the obstructed entrance should "
            "make more wrong turns. Adding a visible sign there should "
            "shorten time to join the line. Unchanged approach times "
            "alongside longer waits after joining the line on understaffed "
            "shifts would favor staffing."
        ),
        criteria=(
            "- Maps #hypothesisdevelopment to mechanisms, #plausibility to "
            "assumptions and #testability to predictions.\n"
            "- Explains both mechanisms and checks an essential premise of "
            "each.\n"
            "- Explains why negating a prediction adds no independent "
            "check and gives two distinct observable implications of poor "
            "visibility.\n"
            "- Identifies a result favoring staffing by separating "
            "approach time from queue time."
        ),
        expected_sources=(
            hc("#hypothesisdevelopment"),
            hc("#plausibility"),
            hc("#testability"),
        ),
    ),
    Case(
        id="hc-v2-17",
        dataset="minerva",
        course="Empirical Analyses",
        question=(
            "Fifteen library branches volunteer for a trial. Each branch "
            "can use only one reminder template. The team randomly assigns "
            "branches to send a new message or no reminder and measures "
            "on-time pickup of holds. Its report says, “Randomization "
            "proves our wording works across the city.” Use three official "
            "Minerva HC hashtags to audit assignment, the missing "
            "comparison and recruitment. Which extra arm would you add, "
            "and what would two contrasts estimate? How many units were "
            "randomized and why does that matter for analysis?"
        ),
        reference_answer=(
            "#interventionalstudy applies to assigning 15 branches, each "
            "using one policy. Estimate pickup rates over the same window "
            "and account for clustering of holds within branches.\n\n"
            "#comparisongroups exposes the missing contrast. Add a neutral "
            "reminder delivered at the same time through the same channel. "
            "New versus neutral estimates the effect of changing the "
            "wording. Neutral versus none estimates the effect of offering "
            "that standard reminder. The original contrast combines "
            "contact and wording.\n\n"
            "#sampling concerns entry into the trial. Volunteers might "
            "have unusually engaged staff. Random assignment supports "
            "causal comparisons among participants while citywide transfer "
            "still needs evidence about other branches."
        ),
        criteria=(
            "- Maps #interventionalstudy to assignment, #comparisongroups "
            "to contrasts and #sampling to recruitment.\n"
            "- Identifies 15 randomized branches and accounts for "
            "dependence among holds within a branch.\n"
            "- Adds a matched reminder, explains the original confounding "
            "of wording with contact and interprets two contrasts.\n"
            "- Explains why volunteer recruitment limits citywide "
            "inference despite randomization."
        ),
        expected_sources=(
            hc("#interventionalstudy"),
            hc("#comparisongroups"),
            hc("#sampling"),
        ),
    ),
    Case(
        id="hc-v2-18",
        dataset="minerva",
        course="Empirical Analyses",
        question=(
            "Station A wants feedback from everyone who tried to use it in "
            "June. The team asked people who bought mobile tickets on June "
            "30, “How safe and easy was your trip?” A researcher says "
            "doubling invitations from that list will solve both problems. "
            "Assign the two official Minerva HC hashtags to the distinct "
            "repairs. Write two replacement items and a pretest, explain "
            "who remains missing, and suggest how to reach people who "
            "abandoned a trip. What can the original responses describe?"
        ),
        reference_answer=(
            "#interviewsurvey addresses ambiguous measurement. Ask “On "
            "your last attempt to use Station A in June, how safe or "
            "unsafe did you feel?” and “On that visit, how easy or "
            "difficult was it to find the platform?” Offer balanced scales "
            "and a “didn’t try” option for wayfinding. Ask pilot "
            "participants to paraphrase each item and explain their "
            "choices.\n\n"
            "#sampling addresses coverage. More invitations on the same "
            "list still exclude people whose only visit was earlier and "
            "those who never bought a ticket. In a repeat study, recruit "
            "near entrances and exits across days and times, including "
            "people who turn back. The original answers describe only "
            "respondents’ combined impressions. They cannot separate "
            "safety from ease."
        ),
        criteria=(
            "- Maps #interviewsurvey to item design and pretesting and "
            "#sampling to coverage.\n"
            "- Separates safety and ease with neutral, time-anchored items "
            "and an interpretation check.\n"
            "- Explains why a larger sample from the same frame misses "
            "attempted users and offers a way to reach them.\n"
            "- Limits conclusions to respondents and recognizes the "
            "combined item’s ambiguity."
        ),
        expected_sources=(hc("#interviewsurvey"), hc("#sampling")),
    ),
    Case(
        id="hc-v2-19",
        dataset="minerva",
        course="Empirical Analyses",
        question=(
            "Workshop teams receive identical quantities and prices. A "
            "randomly assigned high opening estimate raises their final "
            "budgets relative to a low one. Only volunteers took part. A "
            "student writes, “Volunteering is a cognitive bias. We warned "
            "teams about bias and their estimates became more similar, so "
            "we fixed it.” Use two official Minerva HC hashtags for "
            "diagnosing a judgment process and changing it. Correct both "
            "claims, design a safeguard and explain how to test both "
            "accuracy and sensitivity to the opening estimate."
        ),
        reference_answer=(
            "#biasidentification points to anchoring. An opening number "
            "may become a starting point from which teams adjust too "
            "little, despite identical cost evidence. Volunteering raises "
            "a selection concern and by itself reveals nothing about how "
            "teams weigh prices.\n\n"
            "#biasmitigation changes when teams see the number. Have "
            "members independently total quantities times prices before "
            "revealing the opening estimate. Randomly compare this process "
            "with the warning alone, varying high and low estimates in "
            "both groups. Check whether the difference between high and "
            "low groups shrinks and absolute errors against the itemized "
            "total fall. Agreement could reflect shared error or "
            "conformity."
        ),
        criteria=(
            "- Maps #biasidentification to diagnosis and #biasmitigation "
            "to changing the decision process.\n"
            "- Explains anchoring and separates volunteer selection from "
            "cognitive bias.\n"
            "- Links a concrete safeguard to the stage where the opening "
            "number distorts judgment.\n"
            "- Compares processes using anchor sensitivity and accuracy "
            "against a defensible benchmark, explaining why agreement "
            "alone is insufficient."
        ),
        expected_sources=(hc("#biasidentification"), hc("#biasmitigation")),
    ),
    Case(
        id="hc-v2-20",
        dataset="minerva",
        course="Empirical Analyses",
        question=(
            "Only 60% of museum visitors reach an exhibit via a step-free "
            "route unaided. The goal is 90%. Maps omit detours. Directions "
            "must work without a phone and reflect closures within ten "
            "minutes. A student writes, “The 30-point gap proves we need "
            "an app.” Assign official Minerva HC hashtags to three moves. "
            "Frame the problem, distinguish the obstacle from both "
            "requirements, and evaluate whether a new design is needed. "
            "What adaptation would you test and what would count as a "
            "remaining gap?"
        ),
        reference_answer=(
            "#rightproblem frames success as raising unaided step-free "
            "arrivals from 60% to 90%. Observe wrong turns to see whether "
            "missing detours explain failures.\n\n"
            "#constraints distinguishes that obstacle from two binding "
            "conditions. A phone-only app fails the access requirement. "
            "Daily map updates alone can miss the ten-minute deadline.\n\n"
            "#gapanalysis asks what available solutions leave unresolved. "
            "Test current maps and existing signs fitted with replaceable "
            "detour panels and a staff alert procedure. Time closure "
            "updates and measure unaided arrival rates overall and for "
            "visitors without phones. If feasible adaptations meet both "
            "requirements and the target, the case for new software falls "
            "away. A documented failure across viable options would "
            "identify an unmet need."
        ),
        criteria=(
            "- Maps #rightproblem to framing, #constraints to feasibility "
            "and #gapanalysis to evaluating alternatives.\n"
            "- States the measurable goal and separates missing detours "
            "from both binding requirements.\n"
            "- Compares existing options and a feasible adaptation against "
            "common measures.\n"
            "- Requires evidence of a persistent shortfall across "
            "alternatives before arguing for new work."
        ),
        expected_sources=(
            hc("#rightproblem"),
            hc("#gapanalysis"),
            hc("#constraints"),
        ),
    ),
]

CASES = TEXTBOOK_CASES + MINERVA_CASES
if len({case.id for case in CASES}) != len(CASES):
    raise ValueError("Case IDs must be unique across both question sets.")
