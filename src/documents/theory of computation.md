# Structured transcript of a.pdf

Source: the 270-page PDF supplied with this request. The file begins with Chapter 0 and ends on printed page 270 during Section 7.3. It does not include a title page or the remainder of Chapter 7.

## Transcription conventions

This is a full-document OCR transcription, with source text retained in reading order, simple Markdown headings, and explicit chapter and section boundary markers. It includes the chapter introductions, definitions, theorems, proofs, examples, exercises, problems, footnotes, and selected solutions present in the supplied excerpt. Repeated running headers and purely decorative marks are omitted. Blank source pages are identified.

Image pixels are omitted. Numbered figures retain their number and caption and have a clearly marked [Figure description: ...] in place of the image. Descriptions and other bracketed transcription notes are editorial additions, not quotations from the source. Descriptions explain a figure's meaning; they do not reproduce every small state or edge label. Tables are represented as text or Markdown tables where reconstructed.

Accuracy notice: this source is predominantly scanned. OCR is substantially more reliable for prose than for mathematical notation. Some formulas, subscripts, superscripts, overbars (especially language complements), set symbols, Greek letters, transition labels, and small tables remain uncertain. [OCR uncertain: ...] marks particularly low-confidence text; [Notation check: ...] identifies additional passages requiring comparison with the indicated source page. Absence of a marker is not a guarantee that an expression has been verified. Important definitions and selected formulas have been corrected against the scan, but this is not a fully proofread mathematical edition. Do not treat an uncertain formula as authoritative.

Page references use the one-based PDF page index. The printed numbering follows that index on the numbered pages in this file. A page marker may interrupt a paragraph continued on the next page. The source's historical statements are transcribed as written, without updating their claims.

## Document map

| Chapter | Title | PDF pages |
| --- | --- | --- |
| 0 | Introduction | 1–28 |
| 1 | Regular Languages | 31–98 |
| 2 | Context-Free Languages | 99–134 |
| 3 | The Church-Turing Thesis | 137–164 |
| 4 | Decidability | 165–186 |
| 5 | Reducibility | 187–216 |
| 6 | Advanced Topics in Computability Theory | 217–244 |
| 7 | Time Complexity | 247–270 |

Part One, Automata and Languages, starts on PDF page 29. Part Two, Computability Theory, starts on page 135. Part Three, Complexity Theory, starts on page 245.

## Section map

- Section 0.1: Automata, Computability, and Complexity (PDF page 1)
- Section 0.2: Mathematical Notions and Terminology (PDF page 3)
- Section 0.3: Definitions, Theorems, and Proofs (PDF page 17)
- Section 0.4: Types of Proof (PDF page 21)
- Section 1.1: Finite Automata (PDF page 31)
- Section 1.2: Nondeterminism (PDF page 47)
- Section 1.3: Regular Expressions (PDF page 63)
- Section 1.4: Nonregular Languages (PDF page 77)
- Section 2.1: Context-Free Grammars (PDF page 100)
- Section 2.2: Pushdown Automata (PDF page 109)
- Section 2.3: Non-Context-Free Languages (PDF page 123)
- Section 3.1: Turing Machines (PDF page 137)
- Section 3.2: Variants of Turing Machines (PDF page 148)
- Section 3.3: The Definition of Algorithm (PDF page 154)
- Section 4.1: Decidable Languages (PDF page 166)
- Section 4.2: The Halting Problem (PDF page 173)
- Section 5.1: Undecidable Problems from Language Theory (PDF page 188)
- Section 5.2: A Simple Undecidable Problem (PDF page 199)
- Section 5.3: Mapping Reducibility (PDF page 206)
- Section 6.1: The Recursion Theorem (PDF page 217)
- Section 6.2: Decidability of Logical Theories (PDF page 224)
- Section 6.3: Turing Reducibility (PDF page 232)
- Section 6.4: A Definition of Information (PDF page 233)
- Section 7.1: Measuring Complexity (PDF page 247)
- Section 7.2: The Class P (PDF page 256)
- Section 7.3: The Class NP (PDF page 264)

---

<!-- BEGIN CHAPTER 0 -->

# Chapter 0: Introduction

<!-- PAGE 001 -->

[Source: PDF page 1]

We begin with an overview of those areas in the theory of computation that we present in this course. Following that, you'll have a chance to learn and/or review some mathematical concepts that you will need later.

<!-- BEGIN SECTION 0.1 -->

## Section 0.1: Automata, Computability, and Complexity

This book focuses on three traditionally central areas of the theory of computation: automata, computability, and complexity. They are linked by the question:

What are the fundamental capabilities and limitations of computers?

This question goes back to the 1930s when mathematical logicians first began to explore the meaning of computation. Technological advances since that time have greatly increased our ability to compute and have brought this question out of the realm of theory into the world of practical concern. In each of the three areas—automata, computability, and complexity—this question is interpreted differently, and the answers vary according to the interpretation. Following this introductory chapter, we explore each area in a separate part of this book. Here, we introduce these parts in reverse order because starting from the end you can better understand the reason for the beginning.

<!-- PAGE 002 -->

[Source: PDF page 2]

### Subsection: Complexity Theory

Computer problems come in different varieties; some are easy, and some are hard. For example, the sorting problem is an easy one. Say that you need to arrange a list of numbers in ascending order. Even a small computer can sort a million numbers rather quickly. Compare that to a scheduling problem. Say that you must find a schedule of classes for the entire university to satisfy some reasonable constraints, such as that no two classes take place in the same room at the same time. The scheduling problem seems to be much harder than the sorting problem. If you have just a thousand classes, finding the best schedule may require centuries, even with a supercomputer.

What makes some problems computationally hard and others easy?

This is the central question of complexity theory. Remarkably, we don’t know the answer to it, though it has been intensively researched for the past 35 years. Later, we explore this fascinating question and some of its ramifications.

In one of the important achievements of complexity theory thus far, researchers have discovered an elegant scheme for classifying problems according to their computational difficulty. It is analogous to the periodic table for classifying elements according to their chemical properties. Using this scheme, we can demonstrate a method for giving evidence that certain problems are computationally hard, even if we are unable to prove that they are. You have several options when you confront a problem that appears to be computationally hard. First, by understanding which aspect of the problem is at the root of the difficulty, you may be able to alter it so that the problem is more easily solvable. Second, you may be able to settle for less than a perfect solution to the problem. In certain cases finding solutions that only approximate the perfect one is relatively easy. Third, some problems are hard only in the worst case situation, but easy most of the time. Depending on the application, you may be satisfied with a procedure that occasionally is slow but usually runs quickly. Finally, you may consider alternative types of computation, such as randomized computation, that can speed up certain tasks.

One applied area that has been affected directly by complexity theory is the ancient field of cryptography. In most fields, an easy computational problem is preferable to a hard one because easy ones are cheaper to solve. Cryptography is unusual because it specifically requires computational problems that are hard, rather than easy, because secret codes should be hard to break without the secret key or password. Complexity theory has pointed cryptographers in the direction of computationally hard problems around which they have designed revolutionary new codes.

### Subsection: Computability Theory

During the first half of the twentieth century, mathematicians such as Kurt Gédel, Alan Turing, and Alonzo Church discovered that certain basic problems cannot be solved by computers. One example of this phenomenon is the prob-

<!-- PAGE 003 -->

[Source: PDF page 3]

lem of determining whether a mathematical statement is true or false. This task is the bread and butter of mathematicians. It seems like a natural for solution by computer because it lies strictly within the realm of mathematics. But no computer algorithm can perform this task.

Among the consequences of this profound result was the development of ideas concerning theoretical models of computers that eventually would help lead to the construction of actual computers.

The theories of computability and complexity are closely related. In complexity theory, the objective is to classify problems as easy ones and hard ones, whereas in computability theory the classification of problems is by those that are solvable and those that are not. Computability theory introduces several of the concepts used in complexity theory.

### Subsection: Automata Theory

Automata theory deals with the definitions and properties of mathematical models of computation. These models play a role in several applied areas of computer science. One model, called the finite automaton, is used in text processing, compilers, and hardware design. Another model, called the context-free grammar, is used in programming languages and artificial intelligence.

Automata theory is an excellent place to begin the study of the theory of computation. The theories of computability and complexity require a precise definition of a computer. Automata theory allows practice with formal definitions of computation as it introduces concepts relevant to other nontheoretical areas of computer science.

<!-- END SECTION 0.1 -->

<!-- BEGIN SECTION 0.2 -->

## Section 0.2: Mathematical Notions and Terminology

As in any mathematical subject, we begin with a discussion of the basic mathematical objects, tools, and notation that we expect to use.

### Subsection: Sets

A set is a group of objects represented as a unit. Sets may contain any type of object, including numbers, symbols, and even other sets. The objects in a set are called its elements or members. Sets may be described formally in several ways. One way is by listing a set’s elements inside braces. Thus the set

{7,21, 57}

contains the elements 7, 21, and 57. The symbols € and ¢ denote set membership and nonmembership. We write 7 € {7, 21,57} and 8 ¢ {7, 21,57}. For two sets A and B, we say that A is a subset of B, written A C B, if every member of

<!-- PAGE 004 -->

[Source: PDF page 4]

A also is a member of B. We say that A is a proper subset of B, written A ¢ B, if A is a subset of B and not equal to B.

The order of describing a set doesn’t matter, nor does repetition of its members. We get the same set by writing {57,7,7.7, 21}. If we do want to take the number of occurrences of members into account we call the group a multiset instead of a set. Thus {7} and {7, 7} are different as multisets but identical as sets. An infinite set contains infinitely many elements. We cannot write a list of all the elements of an infinite set, so we sometimes use the “...” notation to mean, “continue the sequence forever.” Thus we write the set of natural numbers N as

{1, 2, 3, …}.

The set of integers Z is written

{…, −2, −1, 0, 1, 2, …}.

The set with 0 members is called the empty set and is written 0. When we want to describe a set containing elements according to some rule, we write {n| rule about n}. Thus {nln = m? for some m € N’} means the set of perfect squares. If we have two sets A and B, the union of A and B, written AUB, is the set we get by combining all the elements in A and B into a single set. The intersection of A and B, written AM B, is the set of elements that are in both A and B. The complement of A, written A, is the set of all elements under consideration that are not in A. As is often the case in mathematics, a picture helps clarify a concept. For sets, we use a type of picture called a Venn diagram. It represents sets as regions enclosed by circular lines. Let the set START-t be the set of all English words that start with the letter “t.” For example, in the following figure the circle represents the set START-t. Several members of this set are represented as points inside the circle.

#### Figure 0.1

Caption: Venn diagram for the set of English words starting with “t”

[Figure description: A circle labeled START-t contains the example words terrific, tundra, and theory. Each word is a member of the set of English words beginning with t.]

Similarly, we represent the set END-z of English words that end with “z” in the following figure.

<!-- PAGE 005 -->

[Source: PDF page 5]

#### Figure 0.2

Caption: Venn diagram for the set of English words ending with “z”

[Figure description: A circle labeled END-z contains quartz, jazz, and razzmatazz, examples of English words ending with z.]

To represent both sets in the same Venn diagram we must draw them so that they overlap, indicating that they share some elements, as shown in the following figure. For example, the word topaz is in both sets. The figure also contains a circle for the set START-j. It doesn't overlap the circle for START-t because no word lies in both sets.

#### Figure 0.3

Caption: Overlapping circles indicate common elements

[Figure description: The circles START-t and END-z overlap, with topaz in their intersection. START-j overlaps END-z, with jazz in that intersection. START-t and START-j are disjoint because a word cannot begin with both t and j.]

The next two Venn diagrams depict the union and intersection of sets A and B.

#### Figure 0.4

Caption: Diagrams for (a) A ∪ B and (b) A ∩ B

[Figure description: Two pairs of overlapping circles represent sets A and B. In (a), both circles are shaded to show the union. In (b), only their overlap is shaded to show the intersection.]

<!-- PAGE 006 -->

[Source: PDF page 6]

### Subsection: Sequences And Tuples

A sequence of objects is a list of these objects in some order. We usually designate a sequence by writing the list within parentheses. For example, the sequence 7, 21,57 would be written

(7.21.57).

In a set the order doesn’t matter, but in a sequence it does. Hence (7, 21,57) is not the same as (57.7, 21). Similarly, repetition does matter in a sequence, but it doesn’t matter in a set. Thus (7,7, 21,57) is different from both of the other sequences, whereas the set {7, 21, 57} is identical to the set {7,7, 21, 57}.

As with sets, sequences may be finite or infinite. Finite sequences often are called tuples. A sequence with k elements is a k-tuple. Thus (7,21,57) is a 3-tuple. A 2-tuple is also called a pair.

Sets and sequences may appear as elements of other sets and sequences. For example, the power set of A is the set of all subsets of A. If A is the set {0, 1}, the power set of A is the set {@, {O}, {1}, {0,1} }. The set of all pairs whose elements are 0s and Is is { (0,0), (0,1), 1,0), (1,1) }.

If A and B are two sets, the Cartesian product or cross product of A and B, written A x B, is the set of all pairs wherein the first element is a member of A and the second element is a member of B.

#### Example 0.5

If A = {1,2} and B = {x,y,z},

A × B = {(1,x), (1,y), (1,z), (2,x), (2,y), (2,z)}.

We can also take the Cartesian product of k sets, 41, Ao, ..., Ax, written A; x Ag x--- x Ag. It is the set consisting of all k-tuples (a1, a2, ..., a) where a; € Aj.

#### Example 0.6

If A and B are as in Example 0.5,

A × B × A = {(1,x,1), (1,x,2), (1,y,1), (1,y,2), (1,z,1), (1,z,2), (2,x,1), (2,x,2), (2,y,1), (2,y,2), (2,z,1), (2,z,2)}.

If we have the Cartesian product of a set with itself, we use the shorthand

A × A × ⋯ × A = A^k (k factors).

<!-- PAGE 007 -->

[Source: PDF page 7]

#### Example 0.7

The set ℕ² equals ℕ × ℕ. It consists of all pairs of natural numbers. We also may write it as {(i,j) | i,j ≥ 1}.

### Subsection: Functions And Relations

Functions are central to mathematics. A function is an object that sets up an input-output relationship. A function takes an input and produces an output. In every function, the same input always produces the same output. If f is a function whose output value is 6 when the input value is a, we write

f(a) = b.

A function also is called a mapping, and, if f(a) = 6, we say that f maps a to b.

For example, the absolute value function abs takes a number z as input and returns x if x is positive and —z if x is negative. Thus abs(2) = abs(—2) = 2. Addition is another example of a function, written add. The input to the addition function is a pair of numbers, and the output is the sum of those numbers.

The set of possible inputs to the function is called its domain. The outputs of a function come from a set called its range. The notation for saying that f is a function with domain D and range R is

f: D → R.

In the case of the function abs, if we are working with integers, the domain and the range are Z, so we write abs: Z—> Z. In the case of the addition function for integers, the domain is the set of pairs of integers Z x Z and the range is Z, so we write add: 2 x Z—+Z. Note that a function may not necessarily use all the elements of the specified range. The function abs never takes on the value —1leven though —1 € Z. A function that does use all the elements of the range is said to be onto the range. We may describe a specific function in several ways. One way is with a procedure for computing an output from a specified input. Another way is with a table that lists all possible inputs and gives the output for each input.

#### Example 0.8

Consider the function f: {0,1, 2,3, 4}— {0, 1, 2, 3, 4}.

| n | f(n) |
| --- | --- |
| 0 | 1 |
| 1 | 2 |
| 2 | 3 |
| 3 | 4 |
| 4 | 0 |

<!-- PAGE 008 -->

[Source: PDF page 8]

This function adds | to its input and then outputs the result modulo 5. A number modulo m. is the remainder after division by m. For example, the minute hand on a clock face counts modulo 60. When we do modular arithmetic we define Zm = {0,1,2,...,m—1}. With this notation, the aforementioned function f has the form f: Z;—> Zs.

#### Example 0.9

Sometimes 2 two-dimensional table is used if the domain of the function is the Cartesian product of two sets. Here is another function, g: Z4 x Z,—+ Z4. The entry at the row labeled i and the column labeled j in the table is the value of g(t, J).

| g | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 2 | 3 |
| 1 | 1 | 2 | 3 | 0 |
| 2 | 2 | 3 | 0 | 1 |
| 3 | 3 | 0 | 1 | 2 |

The function g is the addition function modulo 4.

When the domain of a function f is A, x --- x Ag for some sets Aj, ..., Ag, the input to f is a k-tuple (a), a2, ...,a@_) and we call the a; the arguments to f. A function with k arguments is called a k-ary function, and k is called the arity of the function. Ifk is 1, f has a single argument and f is called a unary function. Ifk is 2, f is a binary function. Certain familiar binary functions are written in a special infix notation, with the symbol for the function placed between its two arguments, rather than in prefix notation, with the symbol preceding. For example, the addition function add usually is written in infix notation with the + symbol between its two arguments as in a + 6 instead of in prefix notation add (a, b). A predicate or property is a function whose range is {TRUE, FALSE}. For example, let even be a property that is TRUE if its input is an even number and FALSE if its input is an odd number. Thus even(4) = TRUE and even(5) = FALSE. A property whose domain is a set of k-tuples A x --- x A is called a relation, a k-ary relation, or a k-ary relation on A. A common case is a 2-ary relation, called a binary relation. When writing an expression involving a binary relation, we customarily use infix notation. For example, “less than” is a relation usually written with the infix operation symbol <. “Equality,” written with the = symbol is another familiar relation. If R is a binary relation, the statement aRb means that aRb = TRUE. Similarly if R is a k-ary relation, the statement Ray, ...,a,%) means that R(ay,...,a,) = TRUE.

<!-- PAGE 009 -->

[Source: PDF page 9]

#### Example 0.10

In a children’s game called Scissors—Paper~Stone, the two players simultaneously select a member of the set {SCISSORS, PAPER, STONE} and indicate their selections with hand signals. If the two selections are the same, the game starts over. If the selections differ, one player wins, according to the relation beats.

| beats | SCISSORS | PAPER | STONE |
| --- | --- | --- | --- |
| SCISSORS | FALSE | TRUE | FALSE |
| PAPER | FALSE | FALSE | TRUE |
| STONE | TRUE | FALSE | FALSE |

From this table we determine that SCISSORS beats PAPER is TRUE and that PAPER beats SCISSORS is FALSE.

Sometimes describing predicates with sets instead of functions is more convenient. The predicate P: D—-> {TRUE, FALSE} may be written (D, 5), where S = {a € D| P(a) = TRUE}, or simply S if the domain D is obvious from the context. Hence the relation beats may be written

{(SCISSORS, PAPER), (PAPER, STONE), (STONE, SCISSORS)}.

A special type of binary relation, called an equivalence relation, captures the notion of two objects being equal in some feature. A binary relation R is an equivalence relation if F satisfies three conditions:

1. R is reflexive if for every x, xRx;
2. R is symmetric if for every x and y, xRy implies yRx; and
3. R is transitive if for every x, y, and z, xRy and yRz implies xRz.

#### Example 0.11

Define an equivalence relation on the natural numbers, written =7. For i,j ¢ NV’ say that i =7 j, ifi—j is a multiple of 7. This is an equivalence relation because it satisfies the three conditions. First, it is reflexive, as i~7i = 0, which is a multiple of 7. Second, it is symmetric, as i — j is a multiple of 7 if 7 — i is a multiple of 7. Third, it is transitive, as whenever i — j is a multiple of 7 and j — k is a multiple of 7, then i — k = (i— j) + (9 — &) is the sum of two multiples of 7 and hence a multiple of 7, too.

<!-- PAGE 010 -->

[Source: PDF page 10]

### Subsection: Graphs

An undirected graph, or simply a graph, is a set of points with lines connecting some of the points. The points are called modes or vertices, and the lines are called edges, as shown in the following figure.

#### Figure 0.12

Caption: Examples of graphs

[Figure description: Two undirected graphs: (a) a five-node cycle, in which every node has degree 2; (b) the complete graph on four nodes, in which every node has degree 3. The formal vertex and edge sets are given in the surrounding text.]

The number of edges at a particular node is the degree of that node. In Figure 0.12(a) all the nodes have degree 2. In Figure 0.12(b) all the nodes have degree 3. No more than one edge is allowed between any two nodes. In a graph G that contains nodes i and j, the pair (i, 7) represents the edge that connects i and j. The order of i and j doesn’t matter in an undirected graph, so the pairs (i, 7) and (j,7) represent the same edge. Sometimes we describe edges with sets, as in {7, 7}, instead of pairs if the order of the nodes is unimportant. If V is the set of nodes of G and EF is the set of edges, we say G = (V, E). We can describe a graph with a diagram or more formally by specifying V and E. For example, a formal description of the graph in Figure 0.12(a) is

({1,2.3,4,5}, {(1,2), (2,3), 8.4), (4.5), (5. D}),

and a formal description of the graph in Figure 0.12(b) is

({1,2,3,4}, {(1,2), (1,3), (1,4), (2,3), (2.4), (3,4)}).

Graphs frequently are used to represent data. Nodes might be cities and edges the connecting highways, or nodes might be electrical components and edges the wires between them. Sometimes, for convenience, we label the nodes and/or edges of a graph, which then is called a Jabeled graph. Figure 0.13 depicts a graph whose nodes are cities and whose edges are labeled with the dollar cost of the cheapest nonstop air fare for travel between those cities if flying nonstop between them is possible.

<!-- PAGE 011 -->

[Source: PDF page 11]

#### Figure 0.13

Caption: Cheapest nonstop air fares between various cities

[Figure description: A weighted graph represents cities as nodes and available nonstop flights as edges. Edge labels give the dollar cost of the cheapest nonstop fare. The diagram illustrates the use of labeled graphs to represent travel data.]

We say that graph G is a subgraph of graph H if the nodes of G are a subset of the nodes of H, and the edges of G are the edges of H on the corresponding nodes. The following figure shows a graph H and a subgraph G.

#### Figure 0.14

Caption: Graph G (shown darker) is a subgraph of H

[Figure description: A larger graph H is drawn with a smaller subgraph G emphasized by darker nodes and edges. The highlighted vertices and their connecting edges belong to H.]

A path in a graph is a sequence of nodes connected by edges. A simple path is a path that doesn’t repeat any nodes. A graph is connected if every two nodes have a path between them. A path is a eyele if it starts and ends in the same node. A simple cycle is one that contains at least three nodes and repeats only the first and last nodes. A graph is a tree if it is connected and has no simple cycles, as shown in Figure 0.15. A tree may contain a specially designated node called the root. The nodes of degree | in a tree, other than the root, are called the leaves of the tree.

<!-- PAGE 012 -->

[Source: PDF page 12]

#### Figure 0.15

Caption: (a) A path in a graph, (b) a cycle in a graph, and (c) a tree

[Figure description: Three graph examples distinguish a path, a cycle returning to its starting node, and a connected graph with no simple cycles (a tree).]

If it has arrows instead of lines, the graph is a directed graph, as shown in the following figure. The number of arrows pointing from a particular node is the outdegree of that node, and the number of arrows pointing to a particular node is the indegree.

#### Figure 0.16

Caption: A directed graph

[Figure description: A six-node graph uses arrows for directed edges. Its vertex set is {1,2,3,4,5,6}; its directed edges are (1,2), (1,5), (2,1), (2,4), (5,4), (5,6), (6,1), and (6,3).]

In a directed graph we represent an edge from i to j as a pair (i,7). The formal description of a directed graph G is (V, E’) where V is the set of nodes and F is the set of edges. The formal description of the graph in Figure 0.16 is

({1,2,3,4,5,6}. {(1,2), (1,5). (2,1), (2,4), (5,4), (5,6), (6,1), (6,3) }).

A path in which al] the arrows point in the same direction as its steps is called a directed path. A directed graph is strongly connected if a directed path connects every two nodes.

<!-- PAGE 013 -->

[Source: PDF page 13]

#### Example 0.17

The directed graph shown here represents the relation given in Example 0.10.

#### Figure 0.18

Caption: The graph of the relation beats

[Figure description: Three nodes labeled SCISSORS, PAPER, and STONE form a directed cycle: SCISSORS → PAPER, PAPER → STONE, and STONE → SCISSORS. An arrow means that its source beats its destination.]

Directed graphs are a handy way of depicting binary relations. If R is a binary relation whose domain is D x D, a labeled graph G = (D,E) represents R, where F = {(x,y)| Ry}. Figure 0.18 illustrates this representation.

If V is the set of nodes and F is the set of edges, the notation for a graph G consisting of these nodes and edges is G = (V, E).

### Subsection: Strings And Languages

Strings of characters are fundamental building blocks in computer science. The alphabet over which the strings are defined may vary with the application. For our purposes, we define an alphabet to be any nonempty finite set. The members of the alphabet are the symbols of the alphabet. We generally use capital Greek letters Σ and I to designate alphabets and a typewriter font for symbols from an alphabet. The following are a few examples of alphabets.

Di = {0,1};

[OCR uncertain: veg = {a,b,c,d,e,f,g,h,i, j,k,1,m,n,0,p,q,r,s,t,u,v,w, x,y,z}:]

T = {0,1,x,y,z}.

A string over an alphabet is a finite sequence of symbols from that alphabet, usually written next to one another and not separated by commas. If Σ, = {0,1}, then 01001 is a string over Σ). If M2 = {a,b,c, ...,z}, then abracadabra is a string over Xe. If w is a string over Σ, the length of w, written |w|, is the number of symbols that it contains. The string of length zero is called the empty string and is written e. The empty string plays the role of 0 in a number system. If w

<!-- PAGE 014 -->

[Source: PDF page 14]

has length n, we can write w = wi we---w, where each w; € LU. The reverse of w, written w™, is the string obtained by writing w in the opposite order (i.e., WnWn_1++:W1). String z is a substring of w if z appears consecutively within w. For example, cad is a substring of abracadabra.

If we have string x of length m and string y of length n, the concatenation of x and y, written ry, is the string obtained by appending y to the end of z, as in %1-++@mYi-++-+ Yn. To concatenate a string with itself many times we use the superscript notation

xx⋯x = x^k (k copies).

The lexicographic ordering of strings is the same as the familiar dictionary ordering, except that shorter strings precede longer strings. Thus the lexicographic ordering of all strings over the alphabet {0,1} is

[OCR uncertain: (€,0, 1,00, 01,10, 11,000,...).]

A language is a set of strings.

### Subsection: Boolean Logic

Boolean logic is a mathematical system built around the two values TRUE and FALSE. Though originally conceived of as pure mathematics, this system is now considered to be the foundation of digital electronics and computer design. The values TRUE and FALSE are called the Boolean values and are often represented by the values 1 and 0. We use Boolean values in situations with two possibilities, such as a wire that may have a high or a low voltage, a proposition that may be true or false, or a question that may be answered yes or no. We can manipulate Boolean values with specially designed operations, called the Boolean operations. The simplest such operation is the negation or NOT operation, designated with the symbol ~. The negation of a Boolean value is the opposite value. Thus ~0 = 1 and -1 = 0. The conjunction, or AND, operation is designated with the symbol A. The conjunction of two Boolean values is 1 if both of those values are 1. The disjunction, or OR, operation is designated with the symbol V. The disjunction of two Boolean values is 1 if either of those values is 1. We summarize this information as follows.

| Inputs | AND (∧) | OR (∨) |
| --- | --- | --- |
| 0, 0 | 0 | 0 |
| 0, 1 | 0 | 1 |
| 1, 0 | 0 | 1 |
| 1, 1 | 1 | 1 |

NOT (¬): ¬0 = 1; ¬1 = 0.

We use Boolean operations for combining simple statements into more complex Boolean expressions, just as we use the arithmetic operations + and x to construct complex arithmetic expressions. For example, if P is the Boolean value

<!-- PAGE 015 -->

[Source: PDF page 15]

representing the truth of the statement “the sun is shining” and @ represents the truth of the statement “today is Monday”, we may write P A Q to represent the truth value of the statement “the sun is shining and today is Monday” and similarly for P V Q with and replaced by or. The values P and Q are called the operands of the operation.

Several other Boolean operations occasionally appear. The exclusive or, or XOR, operation is designated by the & symbol and is 1 if either but not both of its two operands are 1. The eguality operation, written with the symbol +, is 1 if both of its operands have the same value. Finally, the izplication operation is designated by the symbol — and is 0 if its first operand is 1 and its second operand is 0; otherwise — is 1. We summarize this information as follows.

| Inputs | XOR (⊕) | Equality (↔) | Implication (→) |
| --- | --- | --- | --- |
| 0, 0 | 0 | 1 | 1 |
| 0, 1 | 1 | 0 | 1 |
| 1, 0 | 1 | 0 | 0 |
| 1, 1 | 0 | 1 | 1 |

We can establish various relationships among these operations. In fact, we can express al] Boolean operations in terms of the AND and NOT operations, as the following identities show. The two expressions in each row are equivalent. Each row expresses the operation in the left-hand column in terms of operations above it and AND and NOT.

| Expression | Equivalent expression |
| --- | --- |
| P ∨ Q | ¬(¬P ∧ ¬Q) |
| P → Q | ¬P ∨ Q |
| P ↔ Q | (P → Q) ∧ (Q → P) |
| P ⊕ Q | ¬(P ↔ Q) |

The distributive law for AND and OR comes in handy in manipulating Boolean expressions. It is similar to the distributive law for addition and multiplication, which states that a x (b+ c) = (a x b) + (a x c). The Boolean version comes in two forms:

- P ∧ (Q ∨ R) equals (P ∧ Q) ∨ (P ∧ R), and its dual
- P ∨ (Q ∧ R) equals (P ∨ Q) ∧ (P ∨ R).

Note that the dual of the distributive law for addition and multiplication does not hold in general.

<!-- PAGE 016 -->

[Source: PDF page 16]

### Subsection: Summary of Mathematical Terms

| Term | Meaning |
| --- | --- |
| Alphabet | A finite set of objects called symbols |
| Argument | An input to a function |
| Binary relation | A relation whose domain is a set of pairs |
| Boolean operation | An operation on Boolean values |
| Boolean value | The values TRUE or FALSE, often represented by 1 or 0 |
| Cartesian product | An operation on sets forming a set of all tuples of elements from respective sets |
| Complement | An operation on a set, forming the set of all elements not present |
| Concatenation | An operation that sticks strings from one set together with strings from another set |
| Conjunction | Boolean AND operation |
| Connected graph | A graph with paths connecting every two nodes |
| Cycle | A path that starts and ends in the same node |
| Directed graph | A collection of points and arrows connecting some pairs of points |
| Disjunction | Boolean OR operation |
| Domain | The set of possible inputs to a function |
| Edge | A line in a graph |
| Element | An object in a set |
| Empty set | The set with no members |
| Empty string | The string of length zero |
| Equivalence relation | A binary relation that is reflexive, symmetric, and transitive |
| Function | An operation that translates inputs into outputs |
| Graph | A collection of points and lines connecting some pairs of points |
| Intersection | An operation on sets forming the set of common elements |
| k-tuple | A list of k objects |
| Language | A set of strings |
| Member | An object in a set |
| Node | A point in a graph |
| Pair | A list of two elements, also called a 2-tuple |
| Path | A sequence of nodes in a graph connected by edges |
| Predicate | A function whose range is {TRUE, FALSE} |
| Property | A predicate |
| Range | The set from which outputs of a function are drawn |
| Relation | A predicate, most typically when the domain is a set of k-tuples |
| Sequence | A list of objects |
| Set | A group of objects |
| Simple path | A path without repetition |
| String | A finite list of symbols from an alphabet |
| Symbol | A member of an alphabet |
| Tree | A connected graph without simple cycles |
| Union | An operation on sets combining all elements into a single set |
| Vertex | A point in a graph |

<!-- PAGE 017 -->

[Source: PDF page 17]

<!-- END SECTION 0.2 -->

<!-- BEGIN SECTION 0.3 -->

## Section 0.3: Definitions, Theorems, and Proofs

Theorems and proofs are the heart and soul of mathematics and definitions are its spirit. These three entities are central to every mathematical subject, including ours.

Definitions describe the objects and notions that we use. A definition may be simple, as in the definition of set given earlier in this chapter, or complex as in the definition of security in a cryptographic system. Precision is essential to any mathematical definition. When defining some object we must make clear what constitutes that object and what does not. After we have defined various objects and notions, we usually make mathematical statements about them. Typically a statement expresses that some object has a certain property. The statement may or may not be true, but like a definition, it must be precise. There must not be any ambiguity about its meaning. A proof is a convincing logical argument that a statement is true. In mathematics an argument must be airtight, that is, convincing in an absolute sense. In everyday life or in the law, the standard of proofis lower. A murder trial demands

proof “beyond any reasonable doubt.” The weight of evidence may compel the jury to accept the innocence or guilt of the suspect. However, evidence plays no role in a mathematical proof. A mathematician demands proof beyond any doubt. A theorem is a mathematical statement proved true. Generally we reserve the use of that word for statements of special interest. Occasionally we prove statements that are interesting only because they assist in the proof of another, more significant statement. Such statements are called lemmas. Occasionally a theorem or its proof may allow us to conclude easily that other, related statements are true. These statements are called corollaries of the theorem.

### Subsection: Finding Proofs

The only way to determine the truth or falsity of a mathematical statement is with a mathematical proof. Unfortunately, finding proofs isn’t always easy. It can’t be reduced to a simple set of rules or processes. During this course, you will be asked to present proofs of various statements. Don’t despair at the prospect! Even though no one has a recipe for producing proofs, some helpful general strategies are available. First, carefully read the statement you want to prove. Do you understand all the notation? Rewrite the statement in your own words. Break it down and consider each part separately.

Sometimes the parts of a multipart statement are not immediately evident. One frequently occurring type of multipart statement has the form “P if and

<!-- PAGE 018 -->

[Source: PDF page 18]

only if Q”, often written “P iff Q”, where both P and Q are mathematical statements. This notation is shorthand for a two-part statement. The first part is “P only if Q,” which means: If P is true, then Q is true, written P > Q. The second is “P if Q,” which means: If @ is true, then P is true, written P <= Q. The first of these parts is the forward direction of the original statement and the second is the reverse direction. We write “P if and only if Q” as P <> Q. To prove a statement of this form you must prove each of the two directions. Often, one of these directions is easier to prove than the other. Another type of multipart statement states that two sets A and B are equal. The first part states that A is a subset of B, and the second part states that B is a subset of A. Thus one common way to prove that A = B is to prove that every member of A also is a member of B and that every member of B also is a member of A. Next, when you want to prove a statement or part thereof, try to get an intuitive, “gut” feeling of why it should be true. Experimenting with examples is especially helpful. Thus, if the statement says that all objects of a certain type have a particular property, pick a few objects of that type and observe that they actually do have that property. After doing so, try to find an object that fails to have the property, called a counterexample. If the statement actually is true, you will not be able to find a counterexample. Seeing where you run into difficulty when you attempt to find a counterexample can help you understand why the statement is true.

#### Example 0.19

Suppose that you want to prove the statement for every graph G, the sum of the degrees of all the nodes in G is an even number. First, pick a few graphs and observe this statement in action. Here are two examples.

[Figure description — examples in Example 0.19: Two graphs illustrate the sum of vertex degrees. The first sum is 2 + 2 + 2 = 6. The second is 2 + 3 + 4 + 3 + 2 = 14. Both sums are even.]

Next, try to find a counterexample, that is, a graph in which the sum is an odd number.

<!-- PAGE 019 -->

[Source: PDF page 19]

[Figure description — continuation of Example 0.19: Adding an edge joins two vertices and increases the total degree by 2. Visible label: “Every time an edge is added, the sum increases by 2.”]

Can you now begin to see why the statement is true and how to prove it?

Ifyou are still stuck trying to prove a statement, try something easier. Attempt to prove a special case of the statement. For example, if you are trying to prove that some property is true for every k > 0, first try to prove it for k = 1. If you succeed, try it for & = 2, and so on until you can understand the more general case. If a special case is hard to prove, try a different special case or perhaps a special case of the special case. Finally, when you believe that you have found the proof, you must write it up properly. A well-written proof is a sequence of statements, wherein each one follows by simple reasoning from previous statements in the sequence. Carefully writing a proof is important, both to enable a reader to understand it and for you to be sure that it is free from errors.

The following are a few tips for producing a proof.

* Be patient. Finding proofs takes time. If you don’t see how to do it right away, don’t worry. Researchers sometimes work for weeks or even years to find a single proof.

* Come back to it. Look over the statement you want to prove, think about it a bit, leave it, and then return a few minutes or hours later. Let the unconscious, intuitive part of your mind have a chance to work.

* Be neat. When you are building your intuition for the statement you are trying to prove, use simple, clear pictures and/or text. You are trying to develop your insight into the statement, and sloppiness gets in the way of insight. Furthermore, when you are writing a solution for another person to read, neatness will help that person understand it.

* Be concise. Brevity helps you express high-level ideas without getting lost in details. Good mathematical notation is useful for expressing ideas concisely. But be sure to include enough of your reasoning when writing up a proof so that the reader can easily understand what you are trying to say.

<!-- PAGE 020 -->

[Source: PDF page 20]

For practice, let’s prove one of DeMorgan’s laws.

#### Theorem 0.20

For any two sets A and B, AUB = ANB.

First, is the meaning of this theorem clear? If you don’t understand the meaning of the symbols U or / or the overbar, review the discussion on page 4.

To prove this theorem we must show that the two sets AU B and AN B are equal. Recall that we may prove that two sets are equal by showing that every member of one set also is a member of the other and vice versa. Before looking at the following proof, consider a few examples and then try to prove it yourself.

PROOF This theorem states that two sets, AU B and AN B, are equal. We prove this assertion by showing that every element of one also is an element of the other and vice versa.

Suppose that z is an element of AU B. Then «x is not in AU B from the definition of the complement of a set. Therefore « is not in A and z is not in B, from the definition of the union of two sets. In other words, z is in A and z is in B. Hence the definition of the intersection of two sets shows that z isin AN B.

For the other direction, suppose that x is in ANB. Then « is in both A and B. Therefore «x is not in A and x is not in B, and thus not in the union of these two sets. Hence z is in the complement of the union of these sets; in other words, x is in AU B which completes the proof of the theorem.

Let’s now prove the statement in Example 0.19.

#### Theorem 0.21

For every graph G, the sum of the degrees of all the nodes in G is an even number.

PROOF Every edge in G is connected to two nodes. Each edge contributes 1 to the degree of each node to which it is connected. Therefore each edge contributes 2 to the sum of the degrees of all the nodes. Hence, if G contains e edges, then the sum of the degrees of all the nodes of G is 2e, which is an even number.

<!-- PAGE 021 -->

[Source: PDF page 21]

<!-- END SECTION 0.3 -->

<!-- BEGIN SECTION 0.4 -->

## Section 0.4: Types of Proof

Several types of arguments arise frequently in mathematical proofs. Here, we describe a few that often occur in the theory of computation. Note that a proof may contain more than one type of argument because the proof may contain within it several different subproofs.

### Subsection: Proof By Construction

Many theorems state that a particular type of object exists. One way to prove such a theorem is by demonstrating how to construct the object. This technique is a proof by construction.

Let’s use a proof by construction to prove the following theorem. We define a graph to be k-regular if every node in the graph has degree k.

#### Theorem 0.22

For each even number n greater than 2, there exists a 3-regular graph with n nodes.

PROOF Letnbeaneven number greater than 2. Construct graph G = (V, E£) with n nodes as follows. The set of nodes of G is V = {0,1, ...,n — 1}, and the set of edges of G is the set

[OCR uncertain: E={{i,i+1}| forO<i<n—-—2}U{{n—-1, 0}}]

U {{i,i+n/2}| for0 <i <n/2—1}.

Picture the nodes of this graph written consecutively around the circumference of a circle. In that case the edges described in the top line of E go between adjacent pairs around the circle. The edges described in the bottom line of E go between nodes on opposite sides of the circle. This mental picture clearly shows that every node in G has degree 3.

### Subsection: Proof By Contradiction

In one common form of argument for proving a theorem, we assume that the theorem is false and then show that this assumption leads to an obviously false consequence, called a contradiction. We use this type of reasoning frequently in everyday life, as in the following example.

<!-- PAGE 022 -->

[Source: PDF page 22]

#### Example 0.23

Jack sees Jill, who has just come in from outdoors. On observing that she is completely dry, he knows that it is not raining. His “proof” that it is not raining is that, if it were raining (the assumption that the statement is false), Jill would be wet (the obviously false consequence). Therefore it must not be raining.

Next, let’s prove by contradiction that the square root of 2 is an irrational number. A number is rational if it is a fraction m/n where m and n are integers; in other words, a rational number is the ratio of integers m and n. For example, 2/3 obviously is a rational number. A number is irrational if it is not rational.

#### Theorem 0.24

\/2 is irrational.

PROOF First, we assume for the purposes of later obtaining a contradiction that 2 is rational. Thus

mM,

[OCR uncertain: V2 ~,]

[OCR uncertain: 2=—,]

where both m and n are integers. If both m and n are divisible by the same integer greater than 1, divide both by that integer. Doing so doesn’t change the value of the fraction. Now, at least one of m and n must be an odd number. We multiply both sides of the equation by n and obtain

[OCR uncertain: nvV2 =m.]

We square both sides and obtain

Qn? = m?.

Because m? is 2 times the integer n?, we know that m? is even. Therefore m, too, is even, as the square of an odd number always is odd. So we can write

m. = 2k for some integer k. Then, substituting 2k for m, we get

2n? = (2k)?

= 4k?.

Dividing both sides by 2 we obtain

n? = 2k?.

But this result shows that n? is even and hence that n is even. Thus we have established that both m and n are even. But we had earlier reduced m and n so that they were zot both even, a contradiction.

### Subsection: Proof By Induction

Proof by induction is an advanced method used to show that all elements of an infinite set have a specified property. For example, we may use a proof by induction to show that an arithmetic expression computes a desired quantity for

<!-- PAGE 023 -->

[Source: PDF page 23]

every assignment to its variables or that a program works correctly at all steps or for all inputs.

To illustrate how proof by induction works, let’s take the infinite set to be the natural numbers, VV = {1, 2,3, ...}, and say that the property is called P. Our goal is to prove that P(x) is true for each natural number &. In other words, we want to prove that P(1) is true, as well as P(2), P(3), P(4), and so on.

Every proof by induction consists of two parts, the induction step and the

basis. Each part is an individual proof on its own. The induction step proves that for each i > 1, if P(2) is true, then so is P(i +1). The basis proves that P(1) is true.

When we have proven both of these parts, the desired result follows—namely, that P(2) is true for each i. Why? First, we know that P(1) is true because the

basis alone proves it. Second, we know that (2) is true because the induction step proves that, if P(1) is true then P(2) is true, and we already know that P(1) is true. Third, we know that P(3) is true because the induction step proves that, if P(2) is true then P(3) is true, and we already know that P(2) is true. This process continues for all natural numbers, showing that P(4) is true, P(5) is true, and so on.

Once you understand the preceding paragraph, you can easily understand variations and generalizations of the same idea. For example, the basis doesn’t necessarily need to start with 1; it may start with any value b. In that case the induction proof shows that P(k) is true for every & that is at least b.

In the induction step the assumption that P(i) is true is called the induction hypothesis. Sometimes having the stronger induction hypothesis that P(j) is true for every 7 < iis useful. The induction proof still works because, when we want to prove that P(i + 1) is true we have already proved that P(j) is true for every J <1. The format for writing down a proof by induction is as follows.

Basis: Prove that P(1) is true.

Induction step: For each i > 1, assume that P (7) is true and use this assumption to show that P(i + 1) is true.

Now, let’s prove by induction the correctness of the formula used to calculate the size of monthly payments of home mortgages. When buying a home, many people borrow some of the money needed for the purchase and repay this loan over a certain number of years. Typically, the terms of such repayments stipulate that a fixed amount of money is paid each month to cover the interest, as well as part of the original sum, so that the total is repaid in 30 years. The formula for calculating the size of the monthly payments is shrouded in mystery, but actually is quite simple. It touches many people’s lives, so you should find it interesting. We use induction to prove that it works, making it a good illustration of that technique.

<!-- PAGE 024 -->

[Source: PDF page 24]

First, we set up the names and meanings of several variables. Let P be the principal, the amount of the original loan. Let J > 0 be the yearly interest rate of the loan, where J = 0.06 indicates a 6% rate of interest. Let Y be the monthly payment. For convenience we define another variable Mf from I, for the monthly multiplier. It is the rate at which the loan changes each month because of the interest on it. Following standard banking practice we assume monthly compounding, so Af = 14 //12.

‘Iwo things happen each month. First, the amount of the loan tends to increase because of the monthly multiplier. Second, the amount tends to decrease because of the monthly payment. Let P; be the amount of the loan outstanding after the tth month. Then Po = P is the amount of the original loan, P, = MP, — Y is the amount of the loan after one month, P2 = MP, — Y is the amount of the loan after two months, and so on. Now we are ready to state and prove a theorem by induction on ¢ that gives a formula for the value of FP.

#### Theorem 0.25

For each t > 0,

P_t = PM^t − Y((M^t − 1)/(M − 1)).

PROOF

Basis: Prove that the formula is true for t = 0. If t = 0, then the formula states that

fo _

[OCR uncertain: P= Pay (F ‘).]

[OCR uncertain: M-—-1]

We can simplify the right-hand side by observing that f° = 1. Thus we get

PR =P,

which holds because we have defined Py to be P. Therefore we have proved that the basis of the induction is true.

Induction step: For each k > 0 assume that the formula is true for t = & and show that it is true for f = k + 1. The induction hypothesis states that

[OCR uncertain: M*-1]

‘ ( M-1 )

[OCR uncertain: P, =PM®-~Y]

Our objective is to prove that

[OCR uncertain: Peay = PM**1 — — *)]

M-1

We do so with the following steps. First, from the definition of P,,1 from

<!-- PAGE 025 -->

[Source: PDF page 25]

P,, we know that

[OCR uncertain: Press = Py M —Y.]

Therefore, using the induction hypothesis to calculate P,,

MF—1

[OCR uncertain: Pry = [part r( )| M-Y.]

[OCR uncertain: M-1]

Multiplying through by M and rewriting Y yields

[OCR uncertain: M*tl1_M M-1]

[OCR uncertain: Puy = PM*t_y Y]

[OCR uncertain: key = ES M1 M1]

[OCR uncertain: = PM**!_y Met! _ *)]

[OCR uncertain: ; M—i]

‘Thus the formula is correct for t = k + 1, which proves the theorem.

Problem 0.14 asks you to use the preceding formula to calculate actual mortgage payments.

<!-- END SECTION 0.4 -->

## Exercises

### Exercise 0.1

Examine the following formal descriptions of sets so that you understand which

members they contain. Write a short informal English description of each set.

a. {1,3,5,7,...}

b. {...,-4,-2,0,2,4,...}

c. {nln = 2m for some m in N}

d. {nln = 2m for some m in N, and n = 3k for some k in N}}

e. {w| w is a string of 0s and 1s and w equals the reverse of w}

f. {n| mis an integer and n = n + 1}

### Exercise 0.2

Write formal descriptions of the following sets

a. The set containing the numbers 1, 10, and 100

b. he set containing all integers that are greater than 5

c. he set containing all natural numbers that are less than §

d. The set containing the string aba

e. he set containing the empty string

f. he set containing nothing at all

<!-- PAGE 026 -->

[Source: PDF page 26]

### Exercise 0.3

Let A be the set {x, y,z} and B be the set {x, y}.

[OCR uncertain: 8 a Is A a subset of B?]

Is B a subset of A?

9 ma What is AU BP

What is AN B?

e. Whatis A x B?

f. What is the power set of B?

### Exercise 0.4

If A has a elements and B has b elements, how many elements are in A x B?

Explain your answer.

### Exercise 0.5

IfC is a set with c elements, how many elements are in the power set of C? Explain

your answer.

### Exercise 0.6

Let X be the set {1, 2,3, 4,5} and Y be the set {6, 7,8, 9, 10}. The unary function

f: X—yY and the binary function g: X x Y—+Y are described in the following tables.

n | f(n) g| 6 7 8 9 10

1 6 1/10 10 10 10 = 10

2 7 2/7 8 9 10 6

3 6 3/7 7 8 8 9

4 7 4);9 8 7 6 10

5) 6 5] 6 6 6 6 6

a. What is the value of f(2)?

b. What are the range and domain of f?

c. What is the value of g(2, 10)?

d. What are the range and domain of g?

e. What is the value of g(4, f(4))?

### Exercise 0.7

For each part, give a relation that satisfies the condition.

a. Reflexive and symmetric but not transitive

b. Reflexive and transitive but not symmetric

c. Symmetric and transitive but not reflexive

### Exercise 0.8

Consider the undirected graph G=(V, E) where V, the set of nodes, is {1, 2,3, 4}

and E, the set of edges, is {{1,2}, {2,3}, {1,3}, {2,4}, {1,4}}. Draw the graph G. What is the degree of node 1? of node 3? Indicate a path from node 3 to node 4 on your drawing of G.

<!-- PAGE 027 -->

[Source: PDF page 27]

### Exercise 0.9

Write a formal description of the following graph.

[Figure description — Exercise 0.9: Vertices 1,2,3 appear in the left column and 4,5,6 in the right. Every left-column vertex is joined to every right-column vertex, and there are no edges within either column. This is the complete bipartite graph K₃,₃.]

## Problems

### Problem 0.10

Find the error in the following proof that 2 = 1. Consider the equation a = 6. Multiply both sides by a to obtain a? = ab. Subtract b? from both sides to get a? — b? = ab — b?. Now factor each side, (a +b) (a — 6) = b(a — b), and divide each side by (a — b), to geta +b = b. Finally, let a and b equal 1, which shows that 2 = 1.

### Problem 0.11

Find the error in the following proof that all horses are the same color. CLAIM: In any set of h horses, all horses are the same color.

PROOF: By induction on h.

Basis: For h = 1. In any set containing just one horse, all horses clearly are the same color.

Induction step: For k > 1 assume that the claim is true for h = k and prove that it is true for h = k +1. Take any set H of k +1 horses. We show that all the horses in this set are the same color. Remove one horse from this set to obtain the set Hi with just k horses. By the induction hypothesis, all the horses in Hi are the same color. Now replace the removed horse and remove a different one to obtain the set He. By the same argument, all the horses in H2 are the same color. Therefore all the horses in H must be the same color, and the proof is complete.

### Problem 0.12

Show that every graph with 2 or more nodes contains two nodes that have equal degrees.

A*0,13 Ramsey’s theorem. Let G be a graph. A clique in G is a subgraph in which every two nodes are connected by an edge. An anti-clique, also called an independent set, is a subgraph in which every two nodes are not connected by an edge. Show that every graph with 7 nodes contains either a clique or an anti-clique with at least 3 logy n nodes.

<!-- PAGE 028 -->

[Source: PDF page 28]

### Problem 0.14

Use Theorem 0.25 to derive a formula for calculating the size of the monthly payment for a mortgage in terms of the principal P, interest rate 7, and the number of payments ¢. Assume that, after f payments have been made, the loan amount is reduced to 0. Use the formula to calculate the dollar amount of each monthly payment for a 30-year mortgage with 360 monthly payments on an initial loan amount of $100,000 with a 5% annual interest rate.

## Selected Solutions

### Solution 0.13

Make space for two piles of nodes, A and B. Then, starting with the entire graph, repeatedly add each remaining node x to A if its degree is greater than one half the number of remaining nodes and to B otherwise, and discard all nodes to which x isn’t (is) connected if it was added to A (8). Continue until no nodes are left. At most half of the nodes are discarded at each of these steps, so at least logy n steps will occur before the process terminates. Each step adds a node to one of the piles, so one of the piles ends up with at least $ logy n nodes. The A pile contains the nodes of a clique and the B pile contains the nodes of an anti-clique.

### Solution 0.14

We let P, = 0 and solve for Y to get the formula: Y = PM'(M —1)/(M‘ — 1). For P = $100, 000, / = 0.05, and t = 360 we have M = 1 + (0.05)/12. We use a calculator to find that Y = $536.82 is the monthly payment.

<!-- END CHAPTER 0 -->

---

# Part One: Automata and Languages

<!-- PAGE 029 -->

[Source: PDF page 29. Part divider.]

---

<!-- PAGE 030 -->

[Source: PDF page 30]

[Blank page: no printed text.]

<!-- BEGIN CHAPTER 1 -->

# Chapter 1: Regular Languages

<!-- PAGE 031 -->

[Source: PDF page 31]

The theory of computation begins with a question: What is a computer? It is perhaps a silly question, as everyone knows that this thing I type on is a computer. But these real computers are quite complicated—too much so to allow us to set up a manageable mathematical theory of them directly. Instead we use an idealized computer called a computational model. As with any model in science, a computational model may be accurate in some ways but perhaps not in others. Thus we will use several different computational models, depending on the features we want to focus on. We begin with the simplest model, called the finite state machine or finite automaton.

<!-- BEGIN SECTION 1.1 -->

## Section 1.1: Finite Automata

Finite automata are good models for computers with an extremely limited amount of memory. What can a computer do with such a small memory? Many useful things! In fact, we interact with such computers all the time, as they lie at the heart of various electromechanical devices. The controller for an automatic door is one example of such a device. Often found at supermarket entrances and exits, automatic doors swing open when sensing that a person is approaching. An automatic door has a pad in front to

31

<!-- PAGE 032 -->

[Source: PDF page 32]

detect the presence of a person about to walk through the doorway. Another pad is located to the rear of the doorway so that the controller can hold the door open long enough for the person to pass all the way through and also so that the door does not strike someone standing behind it as it opens. This configuration is shown in the following figure.

#### Figure 1.1

Caption: Top view of an automatic door

[Figure description: A door separates a front pressure pad from a rear pressure pad. The controller senses which pads are occupied to decide whether to open or close the door.]

The controller is in either of two states: “OPEN” or “CLOSED,” representing the corresponding condition of the door. As shown in the following figures, there are four possible input conditions: “FRONT” (meaning that a person is standing on the pad in front of the doorway), “REAR” (meaning that a person is standing on the pad to the rear of the doorway), “BOTH” (meaning that people are standing on both pads), and “NEITHER” (meaning that no one is standing on either pad).

#### Figure 1.2

Caption: State diagram for automatic door controller

[Figure description: The controller has states CLOSED and OPEN. From CLOSED, FRONT leads to OPEN, while REAR, BOTH, and NEITHER keep the door CLOSED. From OPEN, NEITHER leads to CLOSED; FRONT, REAR, and BOTH keep the door OPEN.]

<!-- PAGE 033 -->

[Source: PDF page 33]

#### Figure 1.3

Caption: State transition table for automatic door controller

[Figure description: The table has input columns NEITHER, FRONT, REAR, and BOTH. Row CLOSED gives CLOSED, OPEN, CLOSED, CLOSED. Row OPEN gives CLOSED, OPEN, OPEN, OPEN.]

The controller moves from state to state, depending on the input it receives. When in the CLOSED state and receiving input NEITHER or REAR, it remains in the CLOSED state. In addition, if the input BOTH is received, it stays CLOSED because opening the door risks knocking someone over on the rear pad. But if the input FRONT arrives, it moves to the OPEN state. In the OPEN state, if input FRONT, REAR, or BOTH is received, it remains in OPEN. If input NEITHER arrives, it returns to CLOSED. For example, a controller might start in state CLOSED and receive the series of input signals FRONT, REAR, NEITHER, FRONT, BOTH, NEITHER, REAR, and NEITHER. It then would go through the series of states CLOSED (starting), OPEN, OPEN, CLOSED, OPEN, OPEN, CLOSED, CLOSED, and CLOSED. Thinking of an automatic door controller as a finite automaton is useful because that suggests standard ways of representation as in Figures 1.2 and 1.3. This controller is a computer that has just a single bit of memory, capable of recording which of the two states the controller is in. Other common devices have controllers with somewhat larger memories. In an elevator controller a state may represent the floor the elevator is on and the inputs might be the signals received from the buttons. This computer might need several bits to keep track of this information. Controllers for various household appliances such as dishwashers and electronic thermostats, as well as parts of digital watches and calculators, are additional examples of computers with limited memories. The design of such devices requires keeping the methodology and terminology of finite automata in mind. Finite automata and their probabilistic counterpart Markov chains are useful tools when we are attempting to recognize patterns in data. These devices are used in speech processing and in optical character recognition. Markov chains have even been used to model and predict price changes in financial markets. We will now take a closer look at finite automata from a mathematical perspective. We will develop a precise definition of a finite automaton, terminology for describing and manipulating finite automata, and theoretical results that describe their power and limitations. Besides giving you a clearer understanding of what finite automata are and what they can and cannot do, this theoretical development will allow you to practice and become more comfortable with mathematical definitions, theorems, and proofs in a relatively simple setting.

<!-- PAGE 034 -->

[Source: PDF page 34]

In beginning to describe the mathematical theory of finite automata, we do so in the abstract, without reference to any particular application. The following figure depicts a finite automaton called MJ).

#### Figure 1.4

Caption: A finite automaton called M₁ that has three states

[Figure description: A three-state automaton has start state q₁ and accepting state q₂. On 0: q₁ → q₁, q₂ → q₃, q₃ → q₂. On 1: q₁ → q₂, q₂ → q₂, q₃ → q₂. It recognizes strings containing at least one 1 and an even number of 0s after the last 1.]

Figure 1.4 is called the state diagram of M,. It has three states, labeled q1, qo, and q3. The start state, q, is indicated by the arrow pointing at it from nowhere. The accept state, q2, is the one with a double circle. The arrows going from one state to another are called transitions.

When this automaton receives an input string such as 1101, it processes that string and produces an output. The output is either accept or reject. We will consider only this yes/no type of output for now to keep things simple. The processing begins in A4;’s start state. The automaton receives the symbols from the input string one by one from left to right. After reading each symbol, M, moves from one state to another along the transition that has that symbol as its label. When it reads the last symbol, M@, produces its output. The output is accept if My is now in an accept state and reject if it is not.

For example, when we feed the input string 1101 to the machine MM, in Figure 1.4, the processing proceeds as follows.

[OCR uncertain: fp = An wWnN Accept because M, is in an accept state ga at the end of the input.]

. Start in state qy. . Read 1, follow transition from qj to go. . Read 1, follow transition from gz to qe. . Read 0, follow transition from gz to q3. . Read 1, follow transition from q3 to qo.

Experimenting with this machine on a variety of input strings reveals that it accepts the strings 1, 01, 11, and 0101010101. In fact, Mj accepts any string that ends with a 1, as it goes to its accept state gz whenever it reads the symbol 1. In addition, it accepts strings 100, 0100, 110000, and 0101000000, and any string that ends with an even number of 0s following the last 1. It rejects other strings, such as 0, 10, 101000. Can you describe the language consisting of all strings that M/; accepts? We will do so shortly.

<!-- PAGE 035 -->

[Source: PDF page 35]

### Subsection: Formal Definition Of A Finite Automaton

In the preceding section we used state diagrams to introduce finite automata. Now we define finite automata formally. Although state diagrams are easier to grasp intuitively, we need the formal definition, too, for two specific reasons.

First, a formal definition is precise. It resolves any uncertainties about what is allowed in a finite automaton. If you were uncertain about whether finite automata were allowed to have 0 accept states or whether they must have exactly one transition exiting every state for each possible input symbol, you could consult the formal definition and verify that the answer is yes in both cases. Second, a forma] definition provides notation. Good notation helps you think and express your thoughts clearly.

The language of a formal definition is somewhat arcane, having some similarity to the language of a legal document. Both need to be precise, and every detail must be spelled out.

A finite automaton has several parts. It has a set of states and rules for going from one state to another, depending on the input symbol. It has an input alphabet that indicates the allowed input symbols. It has a start state and a set of accept states. The formal definition says that a finite automaton is a list of those five objects: set of states, input alphabet, rules for moving, start state, and accept states. In mathematical language a list of five elements is often called a 5-tuple. Hence we define a finite automaton to be a 5-tuple consisting of these five parts.

We use something called a transition function, frequently denoted 4, to define the rules for moving. If the finite automaton has an arrow from a state x to a state y labeled with the input symbol 1, that means that, if the automaton is in state z when it reads a 1, it then moves to state . We can indicate the same thing with the transition function by saying that d(7,1) = y. This notation is a kind of mathematical shorthand. Putting it all together we arrive at the formal definition of finite automata.

#### Definition 1.5

A finite automaton is a 5-tuple (Q, Σ, δ, q₀, F), where

1. Q is a finite set called the states,
2. Σ is a finite set called the alphabet,
3. δ: Q × Σ → Q is the transition function,¹
4. q₀ ∈ Q is the start state, and
5. F ⊆ Q is the set of accept states.²

Footnote 1: Refer back to page 7 if you are uncertain about the meaning of δ: Q × Σ → Q.

Footnote 2: Accept states sometimes are called final states.

<!-- PAGE 036 -->

[Source: PDF page 36]

The formal definition precisely describes what we mean by a finite automaton. For example, returning to the earlier question of whether 0 accept states is allowable, you can see that setting F’ to be the empty set yields 0 accept states, which is allowable. Furthermore, the transition function 6 specifies exactly one next state for each possible combination of a state and an input symbol. That answers our other question affirmatively, showing that exactly one transition arrow exits every state for each possible input symbol.

We can use the notation of the formal definition to describe individual finite automata by specifying each of the five parts listed in Definition 1.5. For example, let’s return to the finite automaton Σ, we discussed earlier, redrawn here for convenience.

#### Figure 1.6

Caption: The finite automaton M₁

[Figure description: The three-state automaton from Figure 1.4 is redrawn for its formal description. The start state is q₁ and the accepting-state set is {q₂}; the input alphabet is {0,1}.]

We can describe M, formally by writing M, = (Q,Σ,6,q, F), where

1. Q = {0,492,493},

2.4 = {0,1},

3. 4 is described as

Oo 1

[OCR uncertain: a | qe]

[OCR uncertain: q2) 93 2]

q3 | 42 42

4. q; is the start state, and 5.F= {qa}.

If A is the set of all strings that machine M accepts, we say that A is the language of machine M and write L(M) = A. We say that M recognizes A or that M accepts A. Because the term accept has different meanings when we refer to machines accepting strings and machines accepting languages, we prefer the term recognize for languages in order to avoid confusion. A machine may accept several strings, but it always recognizes only one language. If the machine accepts no strings, it still recognizes one language— namely, the empty language @).

<!-- PAGE 037 -->

[Source: PDF page 37]

In our example, let

A = {w| w contains at least one 1 and

an even number of 0s follow the last 1}.

Then L(Af,) = A, or equivalently, AZ, recognizes A.

### Subsection: Examples Of Finite Automata

#### Example 1.7

Here is the state diagram of finite automaton M2.

#### Figure 1.8

Caption: State diagram of the two-state finite automaton M₂

[Figure description: States q₁ and q₂ record whether the most recently read symbol is 0 or 1. The start state is q₁; only q₂ is accepting. Reading 0 leads to q₁ and reading 1 leads to q₂ from either state. The machine accepts exactly the binary strings ending in 1.]

In the formal description My = ({a, go}, {0,1},6,q1, {q2}). The transition function 6 is

| δ | 0 | 1 |
| --- | --- | --- |
| q₁ | q₁ | q₂ |
| q₂ | q₁ | q₂ |

contain the same information, only in different form. You can always go from one to the other if necessary. A good way to begin understanding any machine is to try it on some sample input strings. When you do these “experiments” to see how the machine is working, its method of functioning often becomes apparent. On the sample string 1101 the machine Mp starts in its start state gq, and proceeds first to state qa after reading the first 1, and then to states go, qi, and qe after reading 1, 0, and 1. The string is accepted because q2 is an accept state. But string 110 leaves Mg in state qi, so it is rejected. After trying a few more examples, you would see that M2 accepts all strings that end ina 1. Thus £(Mz2) = {w]| w ends ina 1}.

<!-- PAGE 038 -->

[Source: PDF page 38]

#### Example 1.9

Consider the finite automaton Af3.

#### Figure 1.10

Caption: State diagram of the two-state finite automaton M₃

[Figure description: This automaton has the same transitions as M₂, but q₁ is both the start and the accepting state. It accepts the empty string and strings ending in 0.]

Machine Mz is similar to M2 except for the location of the accept state. As usual, the machine accepts all strings that leave it in an accept state when it has finished reading. Note that, because the start state is also an accept state, M3 accepts the empty string €. As soon as a machine begins reading the empty string it is at the end, so if the start state is an accept state, € is accepted. In addition to the empty string, this machine accepts any string ending with a 0. Here,

L(M3) = {w| w is the empty string € or ends in a 0}.

#### Example 1.11

The following figure shows a five-state machine My,

#### Figure 1.12

Caption: Finite automaton M₄

[Figure description: A five-state automaton branches according to the first input symbol, a or b, and then tracks the last symbol. It accepts nonempty strings whose first and last symbols agree.]

<!-- PAGE 039 -->

[Source: PDF page 39]

Machine M, has two accept states, g, and 7), and operates over the alphabet % = {a,b}. Some experimentation shows that it accepts strings a, b, aa, bb, and bab, but not strings ab, ba, or bbba. This machine begins in state s, and after it reads the first symbol in the input, it goes either left into the q states or right into the r states. In both cases it can never return to the start state (in contrast to the previous examples), as it has no way to get from any other state back to s. If the first symbol in the input string is a, then it goes left and accepts when the string ends with an a. Similarly, if the first symbol is a b, the machine goes right and accepts when the string ends in b. So My accepts all strings that start and end with a or that start and end with b. In other words, AZ, accepts strings that start and end with the same symbol.

#### Example 1.13

Figure 1.14 shows machine Ms, which has a four-symbol input alphabet, Σ = {(RESET), 0, 1,2}. We treat (RESET) as a single symbol.

#### Figure 1.14

Caption: Finite automaton M₅

[Figure description: Three states record the sum of numerical input symbols modulo 3. Reading 0 leaves the state unchanged; 1 and 2 update the residue. A RESET symbol returns to the state representing residue 0, which is the accepting state.]

Machine .Ms keeps a running count of the sum of the numerical input symbols it reads, modulo 3. Every time it receives the (RESET) symbol it resets the count to 0. It accepts if the sum is 0, modulo 3, or in other words, if the sum is a multiple of 3.

Describing a finite automaton by state diagram is not possible in some cases. That may occur when the diagram would be too big to draw or if, as in this example, the description depends on some unspecified parameter. In these cases we resort to a formal description to specify the machine.

<!-- PAGE 040 -->

[Source: PDF page 40]

#### Example 1.15

Consider a generalization of Example 1.13, using the same four-symbol alphabet Σ. For each i > 1 let A; be the language of all strings where the sum of the numbers is a multiple of i, except that the sum is reset to 0 whenever the symbol (RESET) appears. For each A; we give a finite automaton B;, recognizing A;. We describe the machine B; formally as follows: B; = (Q:,™Σ,4;, qo, {go}), where Q; is the set of 7 states {go, 91,92, ---»4i-1}, and we design the transition function 6; so that for each J, if B; is in q;, the running sum is 7, modulo i. For each q; let

[OCR uncertain: di(qj,0) = 95;]

6i(qj,1) = ax, where k = 7 + 1 modulo i,

5i(qj,2) = qk. where k = j + 2 modulo i, and

[OCR uncertain: 6, (qj. (RESET) = qo.]

### Subsection: Formal Definition Of Computation

So far we have described finite automata informally, using state diagrams, and with a formal definition, as a 5-tuple. The informal description is easier to grasp at first, but the formal definition is useful for making the notion precise, resolving any ambiguities that may have occurred in the informal description. Next we do the same for a finite automaton’s computation. We already have an informal idea of the way it computes, and we now formalize it mathematically.

Let Af = (Q,%,46,qo, F) be a finite automaton and let w = wiwe--- Wn be a string where each w; is a member of the alphabet Σ. Then M accepts w if a sequence of states ’o,71, -.-,n In Q exists with three conditions:

1. ro = q,

[OCR uncertain: 2. O(ri,Witi) =Ti41, fori =0,...,n-—1, and 3.7T, € F.]

Condition 1 says that the machine starts in the start state. Condition 2 says that the machine goes from state to state according to the transition function. Condition 3 says that the machine accepts its input if it ends up in an accept state. We say that M recognizes language A if A = {w| M accepts w}.

#### Definition 1.16

A language is called a regular language if some finite automaton recognizes it.

<!-- PAGE 041 -->

[Source: PDF page 41]

#### Example 1.17

‘Take machine Af; from Example 1.13. Let w be the string

10(RESET)22(RESET)012

Then Ms accepts w according to the formal definition of computation because the sequence of states it enters when computing on w is

[OCR uncertain: Go: 41541; 40; 92; 41; 90; Go: 915 Go.]

which satisfies the three conditions. The language of Ms is

L(Ms) = {w the sum of the symbols in w is 0 modulo 3,

except that (RESET) resets the count to 0}.

As Ms recognizes this language, it is a regular language.

### Subsection: Designing Finite Automata

Whether it be of automaton or artwork, design is a creative process. As such it cannot be reduced to a simple recipe or formula. However, you might find a particular approach helpful when designing various types of automata. That is, put yourself in the place of the machine you are trying to design and then see how you would go about performing the machine’s task. Pretending that you are the machine is a psychological trick that helps engage your whole mind in the design process. Let’s design a finite automaton using the “reader as automaton” method just described. Suppose that you are given some language and want to design a finite automaton that recognizes it. Pretending to be the automaton, you receive an input string and must determine whether it is a member of the language the automaton is supposed to recognize. You get to see the symbols in the string one by one. After each symbol you must decide whether the string seen so far is in the language. The reason is that you, like the machine, don’t know when the end of the string is coming, so you must always be ready with the answer. First, in order to make these decisions, you have to figure out what you need to remember about the string as you are reading it. Why not simply remember all you have seen? Bear in mind that you are pretending to be a finite automaton and that this type of machine has only a finite number of states, which means a finite memory. Imagine that the input is extremely long—say, from here to the moon—so that you could not possibly remember the entire thing. You have a finite memory—say, a single sheet of paper—which has a limited storage capacity. Fortunately, for many languages you don’t need to remember the entire input. You need to remember only certain crucial information. Exactly which information is crucial depends on the particular language considered. For example, suppose that the alphabet is {0,1} and that the language consists of all strings with an odd number of 1s. You want to construct a finite automaton E, to recognize this language. Pretending to be the automaton, you start getting

<!-- PAGE 042 -->

[Source: PDF page 42]

an input string of Os and 1s symbol by symbol. Do you need to remember the entire string seen so far in order to determine whether the number of 1s is odd? Of course not. Simply remember whether the number of 1s seen so far is even or odd and keep track of this information as you read new symbols. If you read a 1, flip the answer, but if you read a 0, leave the answer as is.

But how does this help you design E£)? Once you have determined the necessary information to remember about the string as it is being read, you represent this information as a finite list of possibilities. In this instance, the possibilities would be

1. even so far, and

2. odd so far.

‘Then you assign a state to each of the possibilities. These are the states of E), as shown here.

#### Figure 1.18

Caption: The two states q_even and q_odd

[Figure description: Two states represent the possibilities “an even number of 1s seen so far” and “an odd number of 1s seen so far.” No transitions or start and accepting markers have yet been added.]

Next, you assign the transitions by seeing how to go from one possibility to another upon reading a symbol. So, if state geven represents the even possibility and state q,aq represents the odd possibility, you would set the transitions to flip state on a 1 and stay put on a 0, as shown here.

#### Figure 1.19

Caption: Transitions telling how the possibilities rearrange

[Figure description: The even and odd states each have a loop labeled 0. Transitions labeled 1 switch between the two states because reading a 1 changes parity.]

Next, you set the start state to be the state corresponding to the possibility associated with having seen 0 symbols so far (the empty string ¢). In this case the start state corresponds to state geven because () is an even number. Last, set the accept states to be those corresponding to possibilities where you want to accept the input string. Set g,gq to be an accept state because you want to accept when

<!-- PAGE 043 -->

[Source: PDF page 43]

you have seen an odd number of 1s. These additions are shown in the following figure.

#### Figure 1.20

Caption: Adding the start and accept states

[Figure description: The parity automaton is completed by choosing q_even as the start state and q_odd as the accepting state. It recognizes binary strings containing an odd number of 1s.]

#### Example 1.21

This example shows how to design a finite automaton £2 to recognize the regular language of all strings that contain the string 001 as a substring. For example, 0010, 1001, 001, and 11111110011111 are all in the language, but 11 and 0000 are not. How would you recognize this language if you were pretending to be £4? As symbols come in, you would initially skip over all 1s. If you come to a 0, then you note that you may have just seen the first of the three symbols in the pattern 001 you are seeking. If at this point you see a 1, there were too few 0s, so you go back to skipping over 1s. But if you see a 0 at that point, you should remember that you have just seen two symbols of the pattern. Now you simply need to continue scanning until you see a 1. If you find it, remember that you succeeded in finding the pattern and continue reading the input string until you get to the end. So there are four possibilities: You

1. haven’t just seen any symbols of the pattern,

2. have just seen a 0,

3. have just seen 00, or 4, have seen the entire pattern 001.

Assign the states 4g, go, goo, and qoo1 to these possibilities. You can assign the transitions by observing that from gq reading a 1 you stay in g, but reading a 0 you move to go. In go reading a 1 you return to q, but reading a 0 you move to goo. In goo, reading a 1 you move to qoo1, but reading a 0 leaves you in goo. Finally, in qoot reading a O or a 1 leaves you in goo1. The start state is g, and the only accept state is goo1, as shown in Figure 1.22.

<!-- PAGE 044 -->

[Source: PDF page 44]

#### Figure 1.22

Caption: Accepts strings containing 001

[Figure description: Four states track progress toward seeing the substring 001: no useful suffix, a suffix 0, a suffix 00, and the accepting state after 001 has appeared. Once the accepting state is reached, all further symbols leave it accepting.]

### Subsection: The Regular Operations

In the preceding two sections we introduced and defined finite automata and regular languages. We now begin to investigate their properties. Doing so will help develop a toolbox of techniques to use when you design automata to recognize particular languages. The toolbox also will include ways of proving that certain other languages are nonregular (i.e., beyond the capability of finite automata).

In arithmetic, the basic objects are numbers and the tools are operations for manipulating them, such as + and x. In the theory of computation the objects are languages and the tools include operations specifically designed for manipulating them. We define three operations on languages, called the regular operations, and use them to study properties of the regular languages.

#### Definition 1.23

Let A and B be languages. We define the regular operations union, concatenation, and star as follows.

- Union: A ∪ B = {x | x ∈ A or x ∈ B}.
- Concatenation: A ∘ B = {xy | x ∈ A and y ∈ B}.
- Star: A* = {x₁x₂…x_k | k ≥ 0 and each xᵢ ∈ A}.

You are already familiar with the union operation. It simply takes all the strings in both A and B and lumps them together into one language. The concatenation operation is a little trickier. It attaches a string from A in front of a string from B in all possible ways to get the strings in the new language. The star operation is a bit different from the other two because it applies to a single language rather than to two different languages. That is, the star operation is a unary operation instead of a binary operation. It works by attaching any number of strings in A together to get a string in the new language. Because

<!-- PAGE 045 -->

[Source: PDF page 45]

“any number” includes 0 as a possibility, the empty string é€ is always a member of A*, no matter what A is.

#### Example 1.24

Let the alphabet Σ be the standard 26 letters {a,b, ...,z}. If A = {good, bad} and B = {boy, girl}, then

AU B = {good, bad, boy, girl},

Ao B= {goodboy, goodgirl, badboy, badgirl}, and

A* = {e, good, bad, goodgood, goodbad, badgood, badbad,

goodgoodgood, goodgoodbad, goodbadgood, goodbadbad, ... }.

Let V = {1,2,3,... } be the set of natural numbers. When we say that VV is closed under multiplication we mean that, for any x and y in NV, the product x x y also is in NV. In contrast NV is not closed under division, as 1 and 2 are in NV but 1/2 is not. Generally speaking, a collection of objects is closed under some operation if applying that operation to members of the collection returns an object still in the collection. We show that the collection of regular languages is closed under all three of the regular operations. In Section 1.3 we show that these are useful tools for manipulating regular languages and understanding the power of finite automata. We begin with the union operation.

#### Theorem 1.25

The class of regular languages is closed under the union operation.

In other words, if A; and Ag are regular languages, so is Ai U Ag.

PROOF IDEA We have regular languages A; and Az and want to show that A, U Ao also is regular. Because A; and A are regular, we know that some finite automaton AZ, recognizes A; and some finite automaton Mz recognizes Ag. To prove that A; U Ape is regular we demonstrate a finite automaton, call it MW, that recognizes A; U Ag. This is a proof by construction. We construct Af from MM, and Mo. Machine M must accept its input exactly when either M4) or M2 would accept it in order to recognize the union language. It works by simulating both M, and My» and accepting if either of the simulations accept. How can we make machine M simulate 44; and M2? Perhaps it first simulates M, on the input and then simulates Mz on the input. But we must be careful here! Once the symbols of the input have been read and used to simulate M,, we can’t “rewind the input tape” to try the simulation on M2. We need another approach.

<!-- PAGE 046 -->

[Source: PDF page 46]

Pretend that you are M7. As the input symbols arrive one by one, you simulate both 44; and M2 simultaneously. That way only one pass through the input is necessary. But can you keep track of both simulations with finite memory? All you need to remember is the state that each machine would be in if it had read up to this point in the input. Therefore you need to remember a pair of states. How many possible pairs are there? If Ad; has ky states and Mg has kg states, the number of pairs of states, one from AM]; and the other from Mg, is the product ky x ko. This product will be the number of states in M, one for each pair. The transitions of M go from pair to pair, updating the current state for both My and My». The accept states of Af are those pairs wherein either M, or Mg is in an accept state.

PROOF

[OCR uncertain: Let Mj, recognize Ai, where M; = (Qi,Σ,61,q, fF), and]

Mp recognize Ay, where Mz = (Qa. Σ, 52, go, Fa).

Construct M to recognize A; U Ag, where M = (Q,2, 6, q0, F).

1. Q = {(ri,r2)| 71 € Qi and r2 € Qo}. This set is the Cartesian product of sets Q; and Q2 and is written Qy x Qo. It is the set of all pairs of states, the first from Q, and the second from Qo.

2. %, the alphabet, is the same as in My and Mp. In this theorem and in all subsequent similar theorems, we assume for simplicity that both Mj, and Mz have the same input alphabet Σ. The theorem remains true if they have different alphabets, Σ; and 2. We would then modify the proof to let Σ =, U No.

3. 6, the transition function, is defined as follows. For each (7), 72) € Q and each a € Σ, let

[OCR uncertain: 6((r1,72),a) = (5:(ri, a), 62(r2,a)).]

Hence 6 gets a state of M (which actually is a pair of states from M, and Mz), together with an input symbol, and returns M’s next state.

4. qo is the pair (q1, qa).

5. F is the set of pairs in which either member is an accept state of M, or Mo. We can write it as

[OCR uncertain: F = {(r1,r2)| m1 € Fy or rg € Fo}.]

This expression is the same as F = (F, x Q2)U(Q, x Fa). (Note that it ts not the same as F = Fy x F), What would that give us instead??)

3 This expression would define M’s accept states to be those for which both members of the pair are accept states. In this case M would accept a string only if both M4, and Mz accept it, so the resulting language would be the intersection and not the union. In fact, this result proves that the class of regular languages is closed under intersection.

<!-- PAGE 047 -->

[Source: PDF page 47]

This concludes the construction of the finite automaton M that recognizes the union of A; and Ag. This construction is fairly simple, and thus its correctness is evident from the strategy described in the proof idea. More complicated constructions require additional discussion to prove correctness. A formal correctness proof for a construction of this type usually proceeds by induction. For an example of a construction proved correct, see the proof of Theorem 1.54. Most of the constructions that you will encounter in this course are fairly simple and so do not require a formal correctness proof.

We have just shown that the union of two regular languages is regular, thereby proving that the class of regular languages is closed under the union operation. We now turn to the concatenation operation and attempt to show that the class of regular languages is closed under that operation, too.

#### Theorem 1.26

The class of regular languages is closed under the concatenation operation.

In other words, if A; and Ag are regular languages then so is A; 0 Ay.

To prove this theorem let’s try something along the lines of the proof of the union case. As before, we can start with finite automata My and M2 recognizing the regular languages A; and Ay. But now, instead of constructing automaton M to accept its input if either M, or M2 accept, it must accept if its input can be broken into two pieces, where (4; accepts the first piece and M2 accepts the second piece. The problem is that M7 doesn’t know where to break its input (i.e., where the first part ends and the second begins). To solve this problem we introduce a new technique called nondeterminism.

<!-- END SECTION 1.1 -->

<!-- BEGIN SECTION 1.2 -->

## Section 1.2: Nondeterminism

Nondeterminism is a useful concept that has had great impact on the theory of computation. So far in our discussion, every step of a computation follows in a unique way from the preceding step. When the machine is in a given state and reads the next input symbol, we know what the next state will be—it is determined. We call this deterministic computation. In a nondeterministic machine, several choices may exist for the next state at any point. Nondeterminism is a generalization of determinism, so every deterministic finite automaton is automatically a nondeterministic finite automaton. As Figure 1.27 shows, nondeterministic finite automata may have additional features.

<!-- PAGE 048 -->

[Source: PDF page 48]

#### Figure 1.27

Caption: The nondeterministic finite automaton N₁

[Figure description: A four-state NFA illustrates branching and an ε-transition. The start state loops on 0 and 1 and also has a 1-transition to the next state; that state has a transition labeled 0, ε to the third state; a 1-transition reaches the accepting state, which loops on 0 and 1.]

The difference between a deterministic finite automaton, abbreviated DFA, and a nondeterministic finite automaton, abbreviated NFA, is immediately apparent. First, every state of a DFA always has exactly one exiting transition arrow for each symbol in the alphabet. The nondeterministic automaton shown in Figure 1.27 violates that rule. State g; has one exiting arrow for 0, but it has two for 1; g2 has one arrow for 0, but it has none for 1. In an NFA a state may have zero, one, or many exiting arrows for each alphabet symbol.

Second, in a DFA, labels on the transition arrows are symbols from the alphabet. This NFA has an arrow with the label ¢. In general, an NFA may have arrows labeled with members of the alphabet or e. Zero, one, or many arrows may exit from each state with the label e. How does an NFA compute? Suppose that we are running an NFA on an input string and come to a state with multiple ways to proceed. For example, say that we are in state gq; in NFA Nj and that the next input symbol is a 1. After reading that symbol, the machine splits into multiple copies of itself and follows al/ the possibilities in parallel. Each copy of the machine takes one of the possible ways to proceed and continues as before. If there are subsequent choices, the machine splits again. If the next input symbol doesn’t appear on any of the arrows exiting the state occupied by a copy of the machine, that copy of the machine dies, along with the branch of the computation associated with it. Finally, if any one of these copies of the machine is in an accept state at the end of the input, the NFA accepts the input string. If a state with an € symbol on an exiting arrow is encountered, something similar happens. Without reading any input, the machine splits into multiple copies, one following each of the exiting ¢-labeled arrows and one staying at the current state. Then the machine proceeds nondeterministically as before. Nondeterminism may be viewed as a kind of parallel computation wherein nuultiple independent “processes” or “threads” can be running concurrently. When the NFA splits to follow several choices, that corresponds to a process “forking” into several children, each proceeding separately. If at least one of these processes accepts, then the entire computation accepts. Another way to think of a nondeterministic computation is as a tree of possibilities. The root of the tree corresponds to the start of the computation. Every branching point in the tree corresponds to a point in the computation at which the machine has multiple choices. The machine accepts if at least one of the computation branches ends in an accept state, as shown in Figure 1.28.

<!-- PAGE 049 -->

[Source: PDF page 49]

#### Figure 1.28

Caption: Deterministic and nondeterministic computations with an accepting branch

[Figure description: A deterministic computation follows one path from start to accept or reject. A nondeterministic computation forms a branching tree; the presence of even one accepting branch makes the input accepted.]

Let’s consider some sample runs of the NFA N; shown in Figure 1.27. The computation of N; on input 010110 is depicted in the following figure.

#### Figure 1.29

Caption: The computation of N₁ on input 010110

[Figure description: A computation tree follows all possible transitions of N₁ while reading 010110. Branches may split or stop, and an accepting branch demonstrates that the NFA accepts this input.]

<!-- PAGE 050 -->

[Source: PDF page 50]

On input 010110 start in the start state gq: and read the first symbol 0. From qi there is only one place to go on a O—namely, back to qi, so remain there. Next read the second symbol 1. In q, on a 1 there are two choices: either stay in gi or move to gz. Nondeterministically, the machine splits in two to follow each choice. Keep track of the possibilities by placing a finger on each state where a machine could be. So you now have fingers on states q, and gz. An € arrow exits state gz so the machine splits again; keep one finger on qo, and move the other to gg. You now have fingers on q1, gz, and q3.

When the third symbol 0 is read, take each finger in turn. Keep the finger on g; in place, move the finger on g2 to g3, and remove the finger that has been on qj. That last finger had no 0 arrow to follow and corresponds to a process that simply “dies.” At this point you have fingers on states q, and qs.

When the fourth symbol 1 is read, split the finger on q; into fingers on states qi and qe, then further split the finger on g2 to follow the € arrow to q3, and move the finger that was on q3 to gy. You now have a finger on each of the four states.

When the fifth symbol 1 is read, the fingers on q; and q3 result in fingers on states g1, G2, gz, and qu, as you saw with the fourth symbol. The finger on state gz is removed. The finger that was on q, stays on q4. Now you have two fingers on q4, so remove one, because you only need to remember that qy is a possible state at this point, not that it is possible for multiple reasons.

When the sixth and final symbol 0 is read, keep the finger on q, in place, move the one on gg to q3, remove the one that was on q3, and leave the one on ga in place. You are now at the end of the string, and you accept if some finger is on an accept state. You have fingers on states g1, g3, and qa, and as qq is an accept state, V; accepts this string.

What does N; do on input 0107 Start with a finger on q;. After reading the 0 you still have a finger only on q, but after the 1 there are fingers on qi, qo, and q3 (don’t forget the € arrow). After the third symbol 0, remove the finger on gs, move the finger on gz to qs, and leave the finger on gq; where it is. At this point you are at the end of the input, and as no finger is on an accept state, Nj rejects this input.

By continuing to experiment in this way, you will see that N; accepts all strings that contain either 101 or 11 as a substring. Nondeterministic finite automata are useful in several respects. As we will show, every NFA can be converted into an equivalent DFA, and constructing NFAs is sometimes easier than directly constructing DFAs. An NFA may be much smaller than its deterministic counterpart, or its functioning may be easier to understand. Nondeterminism in finite automata is also a good introduction to nondeterminism in more powerful computational models because finite automata are especially easy to understand. Now we turn to several examples of NFAs.

<!-- PAGE 051 -->

[Source: PDF page 51]

#### Example 1.30

Let A be the language consisting of all strings over {0,1} containing a 1 in the third position from the end (e.g., 000100 is in A but 0011 is not). The following four-state NFA N2 recognizes A.

#### Figure 1.31

Caption: The NFA N₂ recognizing A

[Figure description: A four-state NFA recognizes binary strings whose third symbol from the end is 1. Its start state loops on either symbol and may branch on a 1 into a chain that consumes exactly two more symbols before acceptance.]

One good way to view the computation of this NFA is to say that it stays in the start state q, until it “guesses” that it is three places from the end. At that point, if the input symbol is a 1, it branches to state gg and uses q3 and q4 to “check” on whether its guess was correct. As mentioned, every NFA can be converted into an equivalent DFA, but sometimes that DFA may have many more states. The smallest DFA for A contains eight states. Furthermore, understanding the functioning of the NFA is much easier, as you may see by examining the following figure for the DFA.

#### Figure 1.32

Caption: A DFA recognizing A

[Figure description: An eight-state DFA recognizes the same language as the four-state NFA in Figure 1.31. It illustrates the larger amount of state information required to track deterministically whether the third symbol from the end is 1.]

Suppose that we added ¢ to the labels on the arrows going from qz2 to g3 and from q3 to gq in machine N» in Figure 1.31. So both arrows would then have the label 0, 1, ¢ instead of just 0, 1. What language would Nz recognize with this modification? Try modifying the DFA in Figure 1.32 to recognize that language.

<!-- PAGE 052 -->

[Source: PDF page 52]

#### Example 1.33

Consider the following NFA N3 that has an input alphabet {0} consisting of a single symbol. An alphabet containing only one symbol is called a unary alphabet.

#### Figure 1.34

Caption: The NFA N₃

[Figure description: An ε-branch from the start selects between a two-state cycle and a three-state cycle, both using input symbol 0. The automaton accepts lengths divisible by 2 or by 3.]

This machine demonstrates the convenience of having € arrows. It accepts all strings of the form 0” where k is a multiple of 2 or 3. (Remember that the superscript denotes repetition, not numerical exponentiation.) For example, N3 accepts the strings ¢, 00, 000, 0000, and 000000, but not 0 or 00000. Think of the machine operating by initially guessing whether to test for a multiple of 2 or a multiple of 3 by branching into either the top loop or the bottom loop and then checking whether its guess was correct. Of course, we could replace this machine by one that doesn’t have € arrows or even any nondeterminism at all, but the machine shown is the easiest one to understand for this language.

#### Example 1.35

We give another example of an NFA in the following figure. Practice with it to satisfy yourself that it accepts the strings e€, a, baba, and baa, but that it doesn’t accept the strings b, bb, and babba. Later we use this machine to illustrate the procedure for converting NFAs to DFAs.

<!-- PAGE 053 -->

[Source: PDF page 53]

#### Figure 1.36

Caption: The NFA N₄

[Figure description: A three-state NFA over {a,b} illustrates nondeterminism and ε-transitions. Its relabeled version appears in Figure 1.42 and is used in the subset-construction example.]

### Subsection: Formal Definition Of A Nondeterministic Finite Automaton

The formal definition of a nondeterministic finite automaton is similar to that of a deterministic finite automaton. Both have states, an input alphabet, a transition function, a start state, and a collection of accept states. However, they differ in one essential way: in the type of transition function. In a DFA the transition function takes a state and an input symbol and produces the next state. In an NFA the transition function takes a state and an input symbol or the empty string and produces the set of possible next states. In order to write the formal definition, we need to set up some additional notation. For any set Q we write P(Q) to be the collection of all subsets of Q. Here P(Q) is called the power set of Q. For any alphabet Σ we write Σ, to be Σ U {e}. Now we can write the formal description of the type of the transition function in an NFA as 6: Q x Σ}_—>P(Q).

#### Definition 1.37

A nondeterministic finite automaton is a 5-tuple (Q, Σ, δ, q₀, F), where

1. Q is a finite set of states,
2. Σ is a finite alphabet,
3. δ: Q × Σ_ε → P(Q) is the transition function,
4. q₀ ∈ Q is the start state, and
5. F ⊆ Q is the set of accept states.

<!-- PAGE 054 -->

[Source: PDF page 54]

#### Example 1.38

Recall the NFA Ny:

[Figure description — Example 1.38: NFA N₁ from Figure 1.27 is redrawn. It has states q₁,q₂,q₃,q₄, start state q₁ and accepting state q₄. q₁ and q₄ loop on 0,1; q₁ → q₂ on 1, q₂ → q₃ on 0 or ε, and q₃ → q₄ on 1.]

The formal description of Ny is (Q, &. 4, q1. F), where

[OCR uncertain: 1.Q= {a 42,93, 94},]

2. Σ = {0,1},

3. δ is given as

| δ | 0 | 1 | ε |
| --- | --- | --- | --- |
| q₁ | {q₁} | {q₁,q₂} | ∅ |
| q₂ | {q₃} | ∅ | {q₃} |
| q₃ | ∅ | {q₄} | ∅ |
| q₄ | {q₄} | {q₄} | ∅ |

4. q, is the start state, and

[OCR uncertain: 5. F = {qa}.]

The formal definition of computation for an NFA is similar to that for a DFA. Let N = (Q,™,6,q9, ) be an NFA and w a string over the alphabet Σ. Then we say that N accepts w if we can write w as w = yiy2--: Ym, where each y; is a member of Σ, and a sequence of states rg,71, ...,7%m exists in @ with three conditions:

1. To = Gs

[OCR uncertain: 2. rig. € O(ri,Yi41), fori =0,...,.m—1, and 3.%m CF.]

Condition 1 says that the machine starts out in the start state. Condition 2 says that state 7;41 is one of the allowable next states when N is in state r; and reading Yyi+1. Observe that 6(ri, yi+1) is the set of allowable next states and so we say that rj4, is a member of that set. Finally, condition 3 says that the machine accepts its input if the last state is an accept state.

### Subsection: Equivalence Of NFAs And DFAs

Deterministic and nondeterministic finite automata recognize the same class of languages. Such equivalence is both surprising and useful. It is surprising because NFAs appear to have more power than DFAs, so we might expect that NFAs recognize more languages. It is useful because describing an NFA for a given language sometimes is much easier than describing a DFA for that language. Say that two machines are equivalent if they recognize the same language.

<!-- PAGE 055 -->

[Source: PDF page 55]

#### Theorem 1.39

Every nondeterministic finite automaton has an equivalent deterministic finite automaton.

PROOF IDEA [fa language is recognized by an NFA, then we must show the existence of a DFA that also recognizes it. The idea is to convert the NFA into an equivalent DFA that simulates the NFA.

Recall the “reader as automaton” strategy for designing finite automata. How would you simulate the NFA if you were pretending to be a DFA? What do you need to keep track of as the input string is processed? In the examples of NFAs you kept track of the various branches of the computation by placing a finger on each state that could be active at given points in the input. You updated the simulation by moving, adding, and removing fingers according to the way the NFA operates. All you needed to keep track of was the set of states having fingers on them. If k is the number of states of the NFA, it has 2" subsets of states. Each subset corresponds to one of the possibilities that the DFA must remember, so the DFA simulating the NFA will have 2* states. Now we need to figure out which will be the start state and accept states of the DFA, and what will be its transition function. We can discuss this more easily after setting up some formal notation.

PROOF Let N = (Q,».0,q0, F) be the NFA recognizing some language A. We construct a DFA M = (Q’, Σ, 6", qo’, F”) recognizing A. Before doing the full construction, let’s first consider the easier case wherein N has no € arrows. Later we take the € arrows into account.

1. Q’ = P(Q). Every state of M is a set of states of N. Recall that P(Q) is the set of subsets of Q.

2. For R € Q’ and a € & let 6’'(R, a) = {¢ € Q| ¢ € d(r,a) for some r € FR}. If R is a state of M, it is also a set of states of N. When M reads a symbol ain state R, it shows where a takes each state in /?. Because each state may go to a set of states, we take the union of all these sets. Another way to write this expression is

[OCR uncertain: 5'(R,a) = LJ (r,a).4]

[OCR uncertain: reR]

3. go’ = {go}. M starts in the state corresponding to the collection containing just the start state of N.

4. F’ = {R Σ Q’| R contains an accept state of NV}. The machine Af accepts if one of the possible states that N could be in at this point is an accept state.

4The notation Up O(7,a) means: the union of the sets 6(r, a) for each possible r in R.

<!-- PAGE 056 -->

[Source: PDF page 56]

Now we need to consider the e arrows. To do so we set up an extra bit of notation. For any state /? of Mf we define F(R) to be the collection of states that can be reached from # by going only along € arrows, including the members of R themselves. Formally, for R C @ let

E(R) = {q| ¢ can be reached from FR by traveling along 0 or more é arrows}.

Then we modify the transition function of M to place additional fingers on all states that can be reached by going along e arrows after every step. Replacing d(r, a) by E(4(r, a)) achieves this effect. Thus

6'(R,a) = {¢ € Q|¢ € E(4(r,a)) for some r € R}.

Additionally we need to modify the start state of MM to move the fingers initially to all possible states that can be reached from the start state of N along the € arrows. Changing go’ to be E({qo}) achieves this effect. We have now completed the construction of the DFA M that simulates the NFA NV. The construction of Mf obviously works correctly. At every step in the computation of M on an input, it clearly enters a state that corresponds to the subset of states that N could be in at that point. Thus our proof is complete.

If the construction used in the preceding proof were more complex we would need to prove that it works as claimed. Usually such proofs proceed by induction on the number of steps of the computation. Most of the constructions that we use in this book are straightforward and so do not require such a correctness

proof. An example of a more complex construction that we do prove correct appears in the proof of Theorem 1.54. Theorem 1.39 states that every NFA can be converted into an equivalent DFA. ‘Thus nondeterministic finite automata give an alternative way of characterizing the regular languages. We state this fact as a corollary of Theorem 1.39.

#### Corollary 1.40

A language is regular if and only if some nondeterministic finite automaton recognizes it.

One direction of the “if and only if” condition states that a language is regular if some NFA recognizes it. Theorem 1.39 shows that any NFA can be converted into an equivalent DFA. Consequently, if an NFA recognizes some language, so does some DFA, and hence the language is regular. The other direction of the “if and only if” condition states that a language is regular only if some NFA recognizes it. That is, if a language is regular, some NFA must be recognizing it. Obviously, this condition is true because a regular language has a DFA recognizing it and any DFA is also an NFA.

<!-- PAGE 057 -->

[Source: PDF page 57]

#### Example 1.41

Let’s illustrate the procedure we gave in the proof of Theorem 1.39 for converting an NFA to a DFA by using the machine Nq that appears in Example 1.35. For clarity, we have relabeled the states of N4 to be {1,2,3}. Thus in the formal description of N4 = (Q, {a,b}, 6,1, {1}), the set of states @ is {1, 2,3} as shown in the following figure. To construct a DFA D that is equivalent to N4, we first determine D’s states. N4 has three states, {1, 2,3}, so we construct D with eight states, one for each subset of N4’s states. We label each of D’s states with the corresponding subset. ‘Thus D’s state set is

{, {1}, {2}, {3}, {1.2}, {1.3}, {2.3}, {1,2,3} .

#### Figure 1.42

Caption: The NFA N₄

[Figure description: States are 1, 2, and 3; state 1 is the start and accepting state. There is an ε-transition from 1 to 3, a b-transition from 1 to 2, an a-loop at 2, a transition from 2 to 3 on a or b, and an a-transition from 3 to 1.]

Next, we determine the start and accept states of D. The start state is F({1}), the set of states that are reachable from 1 by traveling along e€ arrows, plus 1 itself. An € arrow goes from 1 to 3, so E({1}) = {1,3}. The new accept states are those containing N4’s accept state; thus {{1}, {1,2}, {1.3}, {1,2,3}}.

Finally, we determine D’s transition function. Each of D’s states goes to one place on input a and one place on input b. We illustrate the process of determining the placement of D’s transition arrows with a few examples. In D, state {2} goes to {2,3} on input a, because in Ng, state 2 goes to both 2 and 3 on input a and we can’t go farther from 2 or 3 along € arrows. State {2} goes to state {3} on input b, because in Nz, state 2 goes only to state 3 on input b and we can’t go farther from 3 along € arrows.

State {1} goes to § on a, because no a arrows exit it. It goes to {2} on b. Note that the procedure in Theorem 1.39 specifies that we follow the ¢ arrows after each input symbol is read. An alternative procedure based on following the € arrows before reading each input symbol works equally well, but that method is not illustrated in this example.

State {3} goes to {1,3} on a, because in Ny, state 3 goes to 1 on a and 1 in turn goes to 3 with an € arrow. State {3} on b goes to 0).

<!-- PAGE 058 -->

[Source: PDF page 58]

State {1.2} on a goes to {2.3} because 1 points at no states with a arrows and 2 points at both 2 and 3 with a arrows and neither points anywhere with € arrows. State {1,2} on b goes to {2,3}. Continuing in this way we obtain the following diagram for D.

#### Figure 1.43

Caption: A DFA D that is equivalent to the NFA N₄

[Figure description: The subset construction produces eight states labeled by the subsets of {1,2,3}. The start state is {1,3}; accepting states are those containing 1. Each DFA state records the set of NFA states that may currently be active.]

We may simplify this machine by observing that no arrows point at states {1} and {1,2}, so they may be removed without affecting the performance of the machine. Doing so yields the following figure.

#### Figure 1.44

Caption: DFA D after removing unnecessary states

[Figure description: The DFA from Figure 1.43 is simplified by removing the unreachable states {1} and {1,2}. The remaining machine recognizes the same language.]

### Subsection: Closure Under The Regular Operations

Now we return to the closure of the class of regular languages under the regular operations that we began in Section 1.1. Our aim is to prove that the union, concatenation, and star of regular languages are still regular. We abandoned the original attempt to do so when dealing with the concatenation operation was too complicated. The use of nondeterminism makes the proofs much easier.

<!-- PAGE 059 -->

[Source: PDF page 59]

First, let’s consider again closure under union. Earlier we proved closure under union by simulating deterministically both machines simultaneously via a Cartesian product construction. We now give a new proof to illustrate the technique of nondeterminism. Reviewing the first proof, appearing on page 45, may be worthwhile to see how much easier and more intuitive the new proof is.

#### Theorem 1.45

The class of regular languages is closed under the union operation.

PROOF IDEA We have regular languages A; and Ag and want to prove that A, U Ag is regular. The idea is to take two NFAs, Ny; and No for A; and Ao, and combine them into one new MFA, NV. Machine N must accept its input if either Ny or No accepts this input. The new machine has a new start state that branches to the start states of the old machines with e arrows. In this way the new machine nondeterministically guesses which of the two machines accepts the input. If one of them accepts the input, N will accept it, too. We represent this construction in the following figure. On the left, we indicate the start and accept states of machines N; and N2 with large circles and some additional states with small circles. On the right, we show how to combine N, and No into N by adding additional transition arrows.

#### Figure 1.46

Caption: Construction of an NFA N to recognize A₁ ∪ A₂

[Figure description: Two NFAs are combined by adding a new start state with ε-transitions to their original start states. Their accepting states remain accepting. A computation may choose either original machine.]

<!-- PAGE 060 -->

[Source: PDF page 60]

PROOF

[OCR uncertain: Let N, = (Q1, Σ, 61.41, /) recognize Ai, and]

No = (Qo, U, 02, qa, Fn) recognize Ag.

Construct N = (Q, =, 6, qo, F) to recognize A; U Ag.

[OCR uncertain: 1. Q= {qo} UQi UQs. The states of N are all the states of N, and No, with the addition of a new start state go.]

2. The state qq is the start state of N.

[OCR uncertain: 3. The accept states F = Fy U Fy. The accept states of N are all the accept states of N, and No. That way NV a]

accepts if either Nj accepts or No accepts.

4. Define 6 so that for any g € Q and anya € Σ,

[OCR uncertain: ji(ga) qeQi]

62(q,@) qe Qe

[OCR uncertain: {q1,g2} ¢@=q and a=e]

0 q=qanda fe.

Now we can prove closure under concatenation. Recall that earlier, without nondeterminism, completing the proof would have been difficult.

#### Theorem 1.47

The class of regular languages is closed under the concatenation operation.

PROOF IDEA We have regular languages A; and Ag and want to prove that A, o Ag is regular. The idea is to take two NFAs, Ny and No for A; and Ag, and combine them into a new NFA N as we did for the case of union, but this time in a different way, as shown in Figure 1.48.

Assign N’s start state to be the start state of N;. The accept states of N; have additional ¢ arrows that nondeterministically allow branching to N2 whenever N, is in an accept state, signifying that it has found an initial piece of the input that constitutes a string in A,. The accept states of N are the accept states of N2 only. Therefore it accepts when the input can be split into two parts, the first accepted by N; and the second by N2. We can think of N as nondeterministically guessing where to make the split.

<!-- PAGE 061 -->

[Source: PDF page 61]

#### Figure 1.48

Caption: Construction of N to recognize A₁ ∘ A₂

[Figure description: The accepting states of N₁ gain ε-transitions to the start of N₂. The combined NFA starts in N₁ and accepts in N₂, allowing a string to be split into a part in A₁ followed by a part in A₂.]

PROOF

Let Ni = (Qi, 2, 61,91. £1) recognize A, and

No = (Qe, 5,00, G2, F2) recognize Ap.

[OCR uncertain: Construct N = (Q, Σ, 6,91, fa) to recognize A; 0 Ap.]

[OCR uncertain: 1.Q=Q,UQ2. The states of N are all the states of Ny and No.]

2. The state gq; is the same as the start state of N).

3. The accept states Ff are the same as the accept states of No.

4. Define 6 so that for any g € Q and anya € Le,

[OCR uncertain: qeQiandg Zh]

[OCR uncertain: qe F,and a#e]

[OCR uncertain: Uf{go} ge Fianda=e]

[OCR uncertain: q € Qo.]

<!-- PAGE 062 -->

[Source: PDF page 62]

#### Theorem 1.49

The class of regular languages is closed under the star operation.

PROOF IDEA We havea regular language A; and want to prove that Aj also is regular. We take an NFA Nj for A; and modify it to recognize Aj, as shown in the following figure. The resulting NFA N will accept its input whenever it can be broken into several pieces and Nj accepts each piece. We can construct NV like N; with additional e arrows returning to the start state from the accept states. This way, when processing gets to the end of a piece that V; accepts, the machine NV has the option of jumping back to the start state to try to read in another piece that Ny accepts. In addition we must modify N so that it accepts €, which always is a member of Aj. One (slightly bad) idea is simply to add the start state to the set of accept states. This approach certainly adds e to the recognized language, but it may also add other, undesired strings. Exercise 1.15 asks for an example of the failure of this idea. The way to fix it is to add a new start state, which also is an accept state, and which has an € arrow to the old start state. This solution has the desired effect of adding € to the language without adding anything else.

#### Figure 1.50

Caption: Construction of N to recognize A₁*

[Figure description: A new accepting start state has an ε-transition to the old start state. The old accepting states have ε-transitions back to the old start, allowing zero or more repetitions of strings in A₁.]

[OCR uncertain: PROOF Let N; = (Qi, %,.61,q1, F1) recognize A). Construct N = (Q, 2,4, qo, F’) to recognize Aj.]

[OCR uncertain: 1. Q= {gw} UQi. The states of N are the states of N, plus a new start state.]

2. The state go is the new start state.

[OCR uncertain: 3. F = {qo} UF. The accept states are the old accept states plus the new start state.]

<!-- PAGE 063 -->

[Source: PDF page 63]

4. Define 6 so that for any g € Q and anya € &,,

[OCR uncertain: 61 (g. a) g€Q,andq ¢ Fy]

[OCR uncertain: 61 (gq, a) qé€F,and a#e]

[OCR uncertain: d(g,a) = 4 d:(g,a)U{qa} ge Fanda=e]

{qi} q=q and a=e

[OCR uncertain: 0 q= go and a fe.]

<!-- END SECTION 1.2 -->

<!-- BEGIN SECTION 1.3 -->

## Section 1.3: Regular Expressions

In arithmetic, we can use the operations + and x to build up expressions such as

(64+3)x 4.

Similarly, we can use the regular operations to build up expressions describing languages, which are called regular expressions. An example is:

[OCR uncertain: (OU 1)0*.]

The value of the arithmetic expression is the number 32. The value of a regular expression is a language. In this case the value is the language consisting of all strings starting with a 0 or a 1 followed by any number of Os. We get this result by dissecting the expression into its parts. First, the symbols 0 and 1 are shorthand for the sets {0} and {1}. So (0 U 1) means ({0} U {1}). The value of this part is the language {0,1}. The part 0* means {0}*, and its value is the language consisting of all strings containing any number of 0s. Second, like the x symbol in algebra, the concatenation symbol o often is implicit in regular expressions. Thus (0U1)0* actually is shorthand for (01) 0 0*. The concatenation attaches the strings from the two parts to obtain the value of the entire expression. Regular expressions have an important role in computer science applications. In applications involving text, users may want to search for strings that satisfy certain patterns. Regular expressions provide a powerful method for describing such patterns. Utilities such as AWK and GREP in UNIX, modern programming languages such as PERL, and text editors all provide mechanisms for the description of patterns by using regular expressions.

<!-- PAGE 064 -->

[Source: PDF page 64]

#### Example 1.51

Another example of a regular expression is

(OU 1)*

It starts with the language (0 U 1) and applies the * operation. The value of this expression is the language consisting of all possible strings of Os and 1s. If Σ = {0,1}, we can write Σ) as shorthand for the regular expression (0U 1). More generally, if Σ is any alphabet, the regular expression Σ describes the language consisting of all strings of length 1 over this alphabet, and &:* describes the language consisting of all strings over that alphabet. Similarly Σ*1 is the language that contains all strings that end in a 1. The language (0%*) U (£*1) consists of all strings that either start with a 0 or end with a 1.

In arithmetic, we say that x has precedence over + to mean that, when there is a choice, we do the x operation first. Thus in 2+ 3 x 4 the 3 x 4 is done before the addition. To have the addition done first we must add parentheses to obtain (2 + 3) x 4. In regular expressions, the star operation is done first, followed by concatenation, and finally union, unless parentheses are used to change the usual order.

### Subsection: Formal Definition Of A Regular Expression

#### Definition 1.52

Say that R is a regular expression if R is

1. a for some a in the alphabet Σ,
2. ε,
3. ∅,
4. (R₁ ∪ R₂), where R₁ and R₂ are regular expressions,
5. (R₁ ∘ R₂), where R₁ and R₂ are regular expressions, or
6. (R₁*), where R₁ is a regular expression.

In items 1 and 2, the regular expressions a and ε represent the languages {a} and {ε}, respectively. In item 3, the regular expression ∅ represents the empty language. In items 4, 5, and 6, the expressions represent the languages obtained by taking the union or concatenation of the languages R₁ and R₂, or the star of the language R₁, respectively.

the language containing a single string—namely, the empty string—whereas () represents the language that doesn’t contain any strings.

<!-- PAGE 065 -->

[Source: PDF page 65]

Seemingly, we are in danger of defining the notion of regular expression in terms of itself. If true, we would have a circular definition, which would be invalid. However, R, and R» always are smaller than R. Thus we actually are defining regular expressions in terms of smaller regular expressions and thereby avoiding circularity. A definition of this type is called an inductive definition. Parentheses in an expression may be omitted. If they are, evaluation is done in the precedence order: star, then concatenation, then union. For convenience, we let 2* be shorthand for RR*. In other words, whereas R* has all strings that are 0 or more concatenations of strings from F, the language /2* has all strings that that are 1 or more concatenations of strings from R. So R* Ue = R*. In addition, we let R* be shorthand for the concatenation of k 2’s with each other. When we want to distinguish between a regular expression R and the language that it describes, we write L(J2) to be the language of R.

#### Example 1.53

In the following instances we assume that the alphabet » is {0,1}.

. O*10* = {w w contains a single 1}. . *1e* = {w] w has at least one 1}. . *001h* = {w| w contains the string 001 as a substring}. 1*(01*)* = {w| every 0 in w is followed by at least one 1}. (=d)* = {w] w is a string of even length}.° (HEN)* = {w| the length of w is a multiple of three}. .01U10 = {01,10}. ob*0U1h*1U0U1 = {w| w starts and ends with the same symbol}. .(OUe)1* = 01* U1". The expression 0 U € describes the language {0,¢}, so the concatenation operation adds either 0 or ¢ before every string in 1*.

10. (OU e)(1 Ue) = {e, 0,1, 01}.

[OCR uncertain: 11. 1*0 = 9.]

Concatenating the empty set to any set yields the empty set.

12. 0* = {e}.

The star operation puts together any number of strings from the language to get a string in the result. If the language is empty, the star operation can put together 0 strings, giving only the empty string.

>The length of a string is the number of symbols that it contains.

<!-- PAGE 066 -->

[Source: PDF page 66]

If we let R be any regular expression, we have the following identities. They are good tests of whether you understand the definition.

RUO=R. Adding the empty language to any other language will not change it.

[OCR uncertain: Roe=h. Joining the empty string to any string will not change it.]

However, exchanging @ and ¢ in the preceding identities may cause the equalities to fail.

RU e may not equal R. For example, if R = 0, then L(t) = {0} but L(R Ue) = {0, e}.

Ro @ may not equal R. For example, if R = 0, then L(R) = {0} but L(Ro) = @.

Regular expressions are useful tools in the design of compilers for programming languages. Elemental objects in a programming language, called tokens, such as the variable names and constants, may be described with regular expressions. For example, a numerical constant that may include a fractional part and/or a sign may be described as a member of the language

(+U-Ue) (D*U Dt. D* UD*.D*)

where D = {0,1,2,3,4,5,6,7,8, 9} is the alphabet of decimal digits. Examples of generated strings are: 72, 3.14159, +7.,and-.01.

Once the syntax of the tokens of the programming language have been described with regular expressions, automatic systems can generate the lexical analyzer, the part of a compiler that initially processes the input program.

### Subsection: Equivalence With Finite Automata

Regular expressions and finite automata are equivalent in their descriptive power. This fact is surprising because finite automata and regular expressions superficially appear to be rather different. However, any regular expression can be converted into a finite automaton that recognizes the language it describes, and vice versa. Recall that a regular language is one that is recognized by some finite automaton.

#### Theorem 1.54

A language is regular if and only if some regular expression describes it.

This theorem has two directions. We state and prove each direction as a separate lemma.

<!-- PAGE 067 -->

[Source: PDF page 67]

#### Lemma 1.55

If a language is described by a regular expression, then it is regular.

PROOF IDEA Say that we have a regular expression /? describing some language A. We show how to convert A into an NFA recognizing A. By Corollary 1.40, if an NFA recognizes A then A is regular.

PROOF Let’s convert R& into an NFA N. We consider the six cases in the formal definition of regular expressions.

1.R = a for some ain Σ. Then L(R) = {a}, and the following NFA recognizes L(R).

[Figure description — proof, case 1: A two-state NFA has one transition labeled a from its start state to an accepting state. It recognizes the one-symbol language {a}.]

a DFA because it has some states with no exiting arrow for each possible input symbol. Of course, we could have presented an equivalent DFA here but an NFA is all we need for now, and it is easier to describe. Formally, N = ({q1 .go}, 5,56, 0, {q2}), where we describe 6 by saying that 6(g1, a) = {go} and that 6(r,b) = 0 forr 4 q, or b Fa.

2. R=e. Then L(R) = {e}, and the following NFA recognizes L(/2).

[Figure description — proof, case 2: A single state is both the start and accepting state and has no transitions. It recognizes {ε}.]

Formally, NV = ({q:}, 2.6. q1. {gi}), where 6(r, b) = for any r and b.

3. R=(. Then L(R) = 9, and the following NFA recognizes L (i).

[Figure description — proof, case 3: A single nonaccepting start state has no transitions. It recognizes the empty language ∅.]

Formally, N = ({q}. =. 6,9, 0), where 6(r,) = @ for any r and 6. 4.R=R,U Ro.

5. R= R,o Re.

6. R= Ri.

For the last three cases we use the constructions given in the proofs that the class of regular languages is closed under the regular operations. In other words, we construct the NFA for 22 from the NFAs for R; and Rp (or just R, in case 6) and the appropriate closure construction.

<!-- PAGE 068 -->

[Source: PDF page 68]

That ends the first part of the proof of Theorem 1.54, giving the easier direction of the if and only if condition. Before going on to the other direction, let’s consider some examples whereby we use this procedure to convert a regular expression to an NFA.

#### Example 1.56

We convert the regular expression (ab U a)* to an NFA in a sequence of stages. We build up from the smallest subexpressions to larger subexpressions until we have an NFA for the original expression, as shown in the following diagram. Note that this procedure generally doesn’t give the NFA with the fewest states. In this example, the procedure gives an NFA with eight states, but the smallest equivalent NFA has only two states. Can you find it?

#### Figure 1.57

Caption: Building an NFA from the regular expression (ab ∪ a)*

[Figure description: A sequence of NFAs builds the single-symbol machines, concatenates a with b, combines ab and a by ε-branching for union, and adds the star construction. The final NFA recognizes any concatenation of copies of a and ab, including the empty string.]

<!-- PAGE 069 -->

[Source: PDF page 69]

#### Example 1.58

In Figure 1.59, we convert the regular expression (a U b)*aba to an NFA. A few of the minor steps are not shown.

#### Figure 1.59

Caption: Building an NFA from the regular expression (a ∪ b)*aba

[Figure description: Intermediate NFAs represent a ∪ b, its star, and the suffix aba. Combining them yields an NFA for strings over {a,b} ending in aba.]

Now let’s turn to the other direction of the proof of Theorem 1.54.

#### Lemma 1.60

If a language is regular, then it is described by a regular expression.

PROOF IDEA We need to show that, if a language A is regular, a regular expression describes it. Because A is regular, it is accepted by a DFA. We describe a procedure for converting DFAs into equivalent regular expressions.

<!-- PAGE 070 -->

[Source: PDF page 70]

We break this procedure into two parts, using a new type of finite automaton called a generalized nondeterministic finite automaton, GNFA. First we show how to convert DFAs into GNFAs, and then GNFAs into regular expressions.

Generalized nondeterministic finite automata are simply nondeterministic finite automata wherein the transition arrows may have any regular expressions as labels, instead of only members of the alphabet or e. The GNFA reads blocks of symbols from the input, not necessarily just one symbol at a time as in an ordinary NFA. The GNFA moves along a transition arrow connecting two states by reading a block of symbols from the input, which themselves constitute a string described by the regular expression on that arrow. A GNFA is nondeterministic and so may have several different ways to process the same input string. It accepts its input if its processing can cause the GNFA to be in an accept state at the end of the input. The following figure presents an example of a GNFA.

#### Figure 1.61

Caption: A generalized nondeterministic finite automaton

[Figure description: A state diagram has transitions labeled with regular expressions, including unions, concatenations, and stars. A transition may consume an entire string matched by its label rather than a single input symbol.]

For convenience we require that GNFAs always have a special form that meets the following conditions.

* The start state has transition arrows going to every other state but no arrows coming in from any other state.

* There is only a single accept state, and it has arrows coming in from every other state but no arrows going to any other state. Furthermore, the accept state is not the same as the start state.

* Except for the start and accept states, one arrow goes from every state to every other state and also from each state to itself.

<!-- PAGE 071 -->

[Source: PDF page 71]

We can easily convert a DFA into a GNFA in the special form. We simply add a new start state with an € arrow to the old start state and a new accept state with € arrows from the old accept states. If any arrows have multiple labels (or if there are multiple arrows going between the same two states in the same direction), we replace each with a single arrow whose label is the union of the previous labels. Finally, we add arrows labeled @ between states that had no arrows. This last step won't change the language recognized because a transition labeled with 0 can never be used. From here on we assume that all GNFAs are in the special form.

Now we show how to convert a GNFA into a regular expression. Say that the GNFA has & states. Then, because a GNFA must have a start and an accept state and they must be different from each other, we know that k > 2. If k > 2, we construct an equivalent GNFA with & — 1 states. This step can be repeated on the new GNFA until it is reduced to two states. If k = 2, the GNFA has a single arrow that goes from the start state to the accept state. The label of this arrow is the equivalent regular expression. For example, the stages in converting a DFA with three states to an equivalent regular expression are shown in the following figure.

#### Figure 1.62

Caption: Typical stages in converting a DFA to a regular expression

[Figure description: The stages are a 3-state DFA, a 5-state GNFA after adding new endpoints, then GNFAs with 4, 3, and 2 states. The regular expression labeling the final start-to-accept arrow is the output.]

The crucial step is in constructing an equivalent GNFA with one fewer state when k > 2. We do so by selecting a state, ripping it out of the machine, and repairing the remainder so that the same language is still recognized. Any state will do, provided that it is not the start or accept state. We are guaranteed that such a state will exist because & > 2. Let’s call the removed state grip. After removing q,ip we repair the machine by altering the regular expressions that label each of the remaining arrows. The new labels compensate for the absence of grip by adding back the lost computations. The new label going from a state q; to a state gq; is a regular expression that describes all strings that would

<!-- PAGE 072 -->

[Source: PDF page 72]

take the machine from g; to q; either directly or via grip. We illustrate this approach in Figure 1.63.

#### Figure 1.63

Caption: Constructing an equivalent GNFA with one fewer state

[Figure description: Before removal, q_i can reach q_j directly through R₄ or through q_rip using R₁, zero or more repetitions of R₂, and R₃. After removing q_rip, the direct transition is labeled (R₁)(R₂)*(R₃) ∪ (R₄).]

In the old machine if g; goes to gp with an arrow labeled Ri, q@ip goes to itself with an arrow labeled Ro, G@ip goes to q; with an arrow labeled Rs, and gq; goes to g; with an arrow labeled R,, then in the new machine the arrow from g; to q; gets the Jabel

(Ri)(R2)"(Rs) U (Ra).

We make this change for each arrow going from any state q; to any state q;, including the case where g; = g;. The new machine recognizes the original language.

PROOF  Let’s now carry out this idea formally. First, to facilitate the proof, we formally define the new type of automaton introduced. A GNFA is similar to a nondeterministic finite automaton except for the transition function, which has the form

é: (Q _ { daccept} ) x (Q ~ {dstart}} —> R.

The symbol ® is the collection of all regular expressions over the alphabet Σ, and Qstare ANd accept are the start and accept states. If 6(q;,q;) = R, the arrow from state g; to state q; has the regular expression R as its label. The domain of the transition function is (Q — {accept }) x (Q = {qstart} ) because an arrow connects every state to every other state, except that no arrows are coming from Yaccept OF ZOINK tO Qstart-

<!-- PAGE 073 -->

[Source: PDF page 73]

#### Definition 1.64

A generalized nondeterministic finite automaton is a 5-tuple, (Q, Σ, δ, q_start, q_accept), where

1. Q is the finite set of states,
2. Σ is the input alphabet,
3. δ: (Q − {q_accept}) × (Q − {q_start}) → ℛ is the transition function,
4. q_start is the start state, and
5. q_accept is the accept state.

A GNFA accepts a string win %* if w = wywe--- we, where each w; is in D* and a sequence of states go, 1... ., x exists such that

1. Go = Gstart 1s the start state,

2. dk = accept 1S the accept state, and

3. for each i, we have w; € L(R;), where R; = 6(g;—-1, q;); in other words, R; is the expression on the arrow from q_ to qj.

Returning to the proof of Lemma 1.60, we let M be the DFA for language A, Then we convert Mf to a GNFA G by adding a new start state and a new accept state and additional transition arrows as necessary. We use the procedure CONVERT(G), which takes a GNFA and returns an equivalent regular expression. This procedure uses recursion, which means that it calls itself. An infinite loop is avoided because the procedure calls itself only to process a GNFA that has one fewer state. The case where the GNFA has two states is handled without recursion.

CONVERT(G):

1. Let & be the number of states of G.

2. Ifk = 2, then G must consist of a start state, an accept state, and a single arrow connecting them and labeled with a regular expression R. Return the expression R.

3. If k > 2, we select any state gi, € Q different from Qerare AD accept and let G’ be the GNFA (Q’, x, o’, Qstart: daccept) where

Q’ = Q ~ {Grip}.

and for any q € Q' — {daccepr} and any qj € Q! — {4starr} let

6'(qi. qj) = (R1)(R2)* (Rs) U (Ra),

for Ry = 6(4i, Grip), Re = 9(drip, Grip), 23 = O(Grip. gj), and Ry = 6(qi,4q;).

4. Compute CONVERT(G’) and return this value.

<!-- PAGE 074 -->

[Source: PDF page 74]

Next we prove that CONVERT returns a correct value.

#### Claim 1.65

For any GNFA G, CONVERT(G) is equivalent to G.

We prove this claim by induction on k, the number of states of the GNFA.

Basis: Prove the claim true for k = 2 states. If G has only two states, it can have only a single arrow, which goes from the start state to the accept state. The regular expression label on this arrow describes all the strings that allow G to get to the accept state. Hence this expression is equivalent to G.

Induction step: Assume that the claim is true for & — 1 states and use this assumption to prove that the claim is true for & states. First we show that G and G' recognize the same language. Suppose that G accepts an input w. Then in an accepting branch of the computation G enters a sequence of states:

[OCR uncertain: Ystart: 41; 42:93; +++ + Gaccept-]

Ifnone of them is the removed state qi;, clearly G’ also accepts w. The reason is that each of the new regular expressions labeling the arrows of G’ contains the old regular expression as part of a union.

If grip does appear, removing each run of consecutive q,ip states forms an accepting computation for G’. The states g; and g, bracketing a run have a new regular expression on the arrow between them that describes all strings taking gq; to qj Via Grip on G. So G" accepts w.

Conversely, suppose that G’ accepts an input w. As each arrow between any two states q; and qg; in G’ describes the collection of strings taking q, to g; in G, either directly or via grip, G must also accept w. Thus G and G” are equivalent. The induction hypothesis states that when the algorithm calls itself recursively on input G", the result is a regular expression that is equivalent to G’ because G’ has k — 1 states. Hence this regular expression also is equivalent to G, and the algorithm is proved correct. This concludes the proof of Claim 1.65, Lemma 1.60, and Theorem 1.54.

#### Example 1.66

In this example we use the preceding algorithm to convert a DFA into a regular expression. We begin with the two-state DFA in Figure 1.67(a). In Figure 1.67(b) we make a four-state GNFA by adding a new start state and a new accept state, called s and a instead of gstart and Gaccept 80 that we can draw them conveniently. To avoid cluttering up the figure, we do not draw the arrows

<!-- PAGE 075 -->

[Source: PDF page 75]

labeled 6, even though they are present. Note that we replace the label a,b on the self-loop at state 2 on the DFA with the label aUb at the corresponding point on the GNFA. We do so because the DFA’s label represents two transitions, one for a and the other for b, whereas the GNFA may have only a single transition going from 2 to itself. In Figure 1.67(c) we remove state 2, and update the remaining arrow labels. In this case the only label that changes is the one from 1 to a. In part (b) it was (), but in part (c) it is b(a U b)*. We obtain this result by following step 3 of the CONVERT procedure. State q; is state 1, state g; is a, and @rip is 2, so Ry = b, Ry =aUb, Rg = €, and Ry = 0. Therefore the new label on the arrow from 1 to a is (b)(aU b)*(e) UG. We simplify this regular expression to b(a U b)*. In Figure 1.67(d) we remove state 1 from part (c) and follow the same procedure. Because only the start and accept states remain, the label on the arrow joining them is the regular expression that is equivalent to the original DFA.

#### Figure 1.67

Caption: Converting a two-state DFA to an equivalent regular expression

[Figure description: Four panels show the original DFA, its GNFA form with new start and accept states, removal of state 2, and removal of state 1. The final equivalent regular expression is a*b(a ∪ b)*.]

<!-- PAGE 076 -->

[Source: PDF page 76]

#### Example 1.68

In this example we begin with a three-state DFA. The steps in the conversion are shown in the following figure.

#### Figure 1.69

Caption: Converting a three-state DFA to an equivalent regular expression

[Figure description: Successive panels add GNFA endpoints and eliminate the three original states, updating regular-expression transition labels. The final remaining arrow carries a regular expression equivalent to the original DFA.]

<!-- PAGE 077 -->

[Source: PDF page 77]

<!-- END SECTION 1.3 -->

<!-- BEGIN SECTION 1.4 -->

## Section 1.4: Nonregular Languages

To understand the power of finite automata you must also understand their limitations. In this section we show how to prove that certain languages cannot be recognized by any finite automaton.

Let’s take the language B = {0"1"| n > O}. If we attempt to find a DFA that recognizes B, we discover that the machine seems to need to remember how many Os have been seen so far as it reads the input. Because the number of Qs isn’t limited, the machine will have to keep track of an unlimited number of possibilities. But it cannot do so with any finite number of states.

Next, we present a method for proving that languages such as B are not regular. Doesn’t the argument already given prove nonregularity because the number of 0s is unlimited? It does not. Just because the language appears to require unbounded memory doesn’t mean that it is necessarily so. It does happen to be true for the language B, but other languages seem to require an unlimited number of possibilities, yet actually they are regular. For example, consider two languages over the alphabet Σ = {0,1}:

C = {w| w has an equal number of Os and 1s}, and

D = {w| w has an equal number of occurrences of 01 and 10 as substrings}.

At first glance a recognizing machine appears to need to count in each case, and therefore neither language appears to be regular. As expected, C' is not regular, but surprisingly D is regular!® Thus our intuition can sometimes lead us astray, which is why we need mathematical proofs for certainty. In this section we show how to prove that certain languages are not regular.

### Subsection: The Pumping Lemma For Regular Languages

Our technique for proving nonregularity stems from a theorem about regular languages, traditionally called the pumping lemma. This theorem states that all regular languages have a special] property. If we can show that a language does not have this property, we are guaranteed that it is not regular. The property states that all strings in the language can be “pumped” if they are at least as long as a certain special value, called the pumping length. That means each such string contains a section that can be repeated any number of times with the resulting string remaining in the language.

5See Problem 1.48.

<!-- PAGE 078 -->

[Source: PDF page 78]

#### Theorem 1.70

Pumping lemma If A is a regular language, then there is a number p (the pumping length) where, if s is any string in A of length at least p, then s may be divided into three pieces, s = xyz, satisfying the following conditions:

1. for each i ≥ 0, xyⁱz ∈ A,
2. |y| > 0, and
3. |xy| ≤ p.

Recall the notation where |s| represents the length of string s, yⁱ means that i copies of y are concatenated together, and y⁰ equals ε.

y # €. Observe that without condition 2 the theorem would be trivially true. Condition 3 states that the pieces x and y together have length at most p. It is an extra technical condition that we occasionally find useful when proving certain languages to be nonregular. See Example 1.74 for an application of condition 3.

PROOFIDEA Let M = (Q,,6,q1, fF) bea DFA that recognizes A. We assign the pumping length p to be the number of states of MM. We show that any string sin A of length at least p may be broken into the three pieces xyz satisfying our three conditions. What if no strings in A are of length at least p? Then our task is even easier because the theorem becomes vacuously true: Obviously the three conditions hold for all strings of length at least p if there aren’t any such strings.

If s in A has length at least p, consider the sequence of states that MM goes through when computing with input s. It starts with gq, the start state, then goes to, say, g3, then, say, g29, then gg, and so on, until] it reaches the end of s in state

13. With s in A, we know that M accepts s, so q13 is an accept state. If we let » be the length of s, the sequence of states qi, q3, G20, Go: --»;@13 has length n + 1. Because n is at least p, we know that n + 1 is greater than p, the number of states of MM. Therefore the sequence must contain a repeated state. This result is an example of the pigeonhole principle, a fancy name for the rather obvious fact that if p pigeons are placed into fewer than p holes, some hole has to have more than one pigeon in it. The following figure shows the string s and the sequence of states that goes through when processing s. State go is the one that repeats.

#### Figure 1.71

Caption: Example showing state q₉ repeating when M reads s

[Figure description: The input symbols s₁ through s_n are aligned with the sequence of states visited by the DFA. The repeated state q₉ supplies a loop that can be traversed repeatedly in the pumping-lemma proof.]

We now divide s into the three pieces x, y, and z. Piece x is the part of s

<!-- PAGE 079 -->

[Source: PDF page 79]

appearing before go, piece y is the part between the two appearances of gg, and piece z is the remaining part of s, coming after the second occurrence of gg. So x takes M from the state q; to qo, y takes M from gg back to gg and z takes M from qo to the accept state q13, as shown in the following figure.

#### Figure 1.72

Caption: Example showing how the strings x, y, and z affect M

[Figure description: The path labeled x leads from the start state to a repeated state; y labels a loop from that state to itself; z leads from it to an accepting state. Repeating or omitting y preserves acceptance.]

Let’s see why this division of s satisfies the three conditions. Suppose that we run M on input xryyz. We know that « takes M from q; to gg, and then the first y takes it from gg back to gg, as does the second y, and then z takes it to q13. With qi3 being an accept state, M accepts input ryyz. Similarly, it will accept xyz for any i > 0. For the case i = 0, ry’z = xz, which is accepted for similar reasons. That establishes condition 1.

Checking condition 2, we see that |y| > 0, as it was the part of s that occurred between two different occurrences of state gg.

In order to get condition 3, we make sure that qo is the first repetition in the sequence. By the pigeonhole principle, the first p+ 1 states in the sequence must contain a repetition. Therefore |xy| < p.

PROOF Let M = (Q,5,6,q, F’) bea DFA recognizing A and p be the number of states of M.

Let s = 51 82---s, bea string in A of length n, where n > p. Letri, ...,7n41 be the sequence of states that Mf enters w’ hile processing s, so ri41 = O(Ti, 8:) for 1 <i <n. This sequence has length n + 1, which is at least p + 1. Among the first p + 1 elements in the sequence, two must be the same state, by the pigeonhole principle. We call the first of t hese r; and the second r;. Because r; occurs among the first p+ 1 places in a sequence starting at r1, we have! < p+. Now let x = 8, -++ 8-1, y = $j +--+ $7-1, an dz = 81°+' Sn. As « takes M from r; to r;, y takes M from r; to r;, and z takes M/ from r; to Tn+1, which is an accept state, Af must accept xy'z for i > 0. We know that j 41,80 |y| > 0; and! < p+1, so |xy| < p. Thus we have satisfied all conditions of the pumping lemma.

<!-- PAGE 080 -->

[Source: PDF page 80]

To use the pumping lemma to prove that a language B is not regular, first assume that B is regular in order to obtain a contradiction. Then use the pumping lemma to guarantee the existence of a pumping length p such that all strings of length p or greater in B can be pumped. Next, find a string s in B that has length p or greater but that cannot be pumped. Finally, demonstrate that s cannot be pumped by considering al] ways of dividing s into «, y, and z (taking condition 3 of the pumping Jemma into account if convenient) and, for each such division, finding a value i where ry'z ¢ B. This final step often involves grouping the various ways of dividing s into several cases and analyzing them individually. The existence of s contradicts the pumping lemma if B were regular. Hence B cannot be regular.

Finding s sometimes takes a bit of creative thinking. You may need to hunt through several candidates for s before you discover one that works. Try members of B that seem to exhibit the “essence” of B’s nonregularity. We further discuss the task of finding s in some of the following examples.

#### Example 1.73

Let B be the language {0"1"] n > 0}. We use the pumping lemma to prove that B is not regular. The proof is by contradiction. Assume to the contrary that B is regular. Let p be the pumping length given by the pumping lemma. Choose s to be the string 0?1”. Because s is a member of B and s has length more than p, the pumping lemma guarantees that s can be split into three pieces, s = xyz, where for any i > 0 the string ry*z is in B. We consider three cases to show that this result is impossible.

1, The string y consists only of 0s. In this case the string xyyz has more Os than 1s and so is not a member of B, violating condition 1 of the pumping lemma. This case is a contradiction.

2. The string y consists only of 1s. This case also gives a contradiction.

3. The string y consists of both Os and 1s. In this case the string wyyz may have the same number of 0s and 1s, but they will be out of order with some 1s before 0s. Hence it is not a member of B, which is a contradiction.

Thus a contradiction is unavoidable if we make the assumption that B is regular, so B is not regular. Note that we can simplify this argument by applying condition 3 of the pumping lemma to eliminate cases 2 and 3. In this example, finding the string s was easy, because any string in B of length p or more would work. In the next two examples some choices for s do not work, so additional care is required.

#### Example 1.74

Let C = {w| w has an equal number of Os and 1s}. We use the pumping lemma to prove that C is not regular. The proof is by contradiction.

<!-- PAGE 081 -->

[Source: PDF page 81]

Assume to the contrary that C’ is regular. Let p be the pumping length given by the pumping lemma. As in Example 1.73, let s be the string 071”. With s being a member of C and having length more than p, the pumping lemma guarantees that s can be split into three pieces, s = xyz, where for any i > 0 the string xy‘z is in C. We would like to show that this outcome is impossible. But wait, it s possible! If we let x and z be the empty string and y be the string 071”, then xy’z always has an equal number of 0s and 1s and hence is in C’.. So it seems that s can be pumped.

Here condition 3 in the pumping lemma is useful. It stipulates that when pumping s it must be divided so that |xy| < p. That restriction on the way that s may be divided makes it easier to show that the string s = 0?1” we selected cannot be pumped. If |xy| < p, then y must consist only of 0s, so ryyz ¢ C. Therefore s cannot be pumped. That gives us the desired contradiction.’

Selecting the string s in this example required more care than in Example 1.73. If we had chosen s = (01)? instead, we would have run into trouble because we need a string that cannot be pumped and that string can be pumped, even taking condition 3 into account. Can you see how to pump it? One way to do so sets x = €, y = O1, and z = (01)?-'. Then zy’z € C for every value of

i. If you fail on your first attempt to find a string that cannot be pumped, don’t despair. Try another one! An alternative method of proving that C is nonregular follows from our knowledge that B is nonregular. If C were regular, C  0*1* also would be regular. The reasons are that the language 0*1* is regular and that the class of regular languages is closed under intersection, which we proved in footnote 3 (page 46). But CM 0*1* equals B, and we know that B is nonregular from Example 1.73.

#### Example 1.75

Let F = {ww| w € {0,1}*}. We show that F is nonregular, using the pumping lemma. Assume to the contrary that F is regular. Let p be the pumping length given by the pumping lemma. Let s be the string 0°10?1. Because s is a member of F and s has length more than p, the pumping lemma guarantees that s can be split into three pieces, s = xyz, satisfying the three conditions of the lemma. We show that this outcome is impossible.

Condition 3 is once again crucial, because without it we could pump s if we let x and 2 be the empty string. With condition 3 the proof follows because y must consist only of 0s, so xyyz ¢ F.

Observe that we chose s = 0?10? 1 to be a string that exhibits the “essence” of the nonregularity of F, as opposed to, say, the string 0?0?. Even though 0?0? is a member of F, it fails to demonstrate a contradiction because it can be pumped.

7We could have used condition 3 in Example 1.73, as well, to simplify its proof.

<!-- PAGE 082 -->

[Source: PDF page 82]

#### Example 1.76

In other words, D contains all strings of 1s whose length is a perfect square. We use the pumping lemma to prove that D is not regular. The proof is by contradiction.

Assume to the contrary that D is regular. Let p be the pumping length given by the pumping lemma. Let s be the string 1?”. Because s is a member of D and s has length at least p, the pumping lemma guarantees that s can be split into three pieces, s = xyz, where for any i > 0 the string zy’z is in D. As in the preceding examples, we show that this outcome is impossible. Doing so in this case requires a little thought about the sequence of perfect squares:

[OCR uncertain: 0,1, 4,9, 16, 25, 36, 49,...]

Note the growing gap between successive members of this sequence. Large members of this sequence cannot be near each other.

Now consider the two strings ryz and xy*z. These strings differ from each other by a single repetition of y, and consequently their lengths differ by the length of y. By condition 3 of the pumping lemma, |y| < p and thus |y| < p. We have |xyz| = p? and so |xy?z| < p? +p. But p?+p < p?+2p+1=(pt+1)?. Moreover, condition 2 implies that y is not the empty string and so |xy?z| > p?. Therefore the length of xyz lies strictly between the consecutive perfect squares p* and (p+1)*. Hence this length cannot be a perfect square itself. So we arrive at the contradiction xyz ¢ D and conclude that D is not regular.

#### Example 1.77

Sometimes “pumping down” is useful when we apply the pumping lemma. We use the pumping lemma to show that E = {0°1/| i > j} is not regular. The

proof is by contradiction. Assume that £ is regular. Let p be the pumping length for E given by the pumping lemma. Let s = 0?*11?. Then s can be split into ryz, satisfying the conditions of the pumping lemma. By condition 3, y consists only of Os. Let’s examine the string zyyz to see whether it can be in E. Adding an extra copy of y increases the number of 0s. But, — contains all strings in 0*1* that have more Os than 1s, so increasing the number of 0s will still give a string in E. No contradiction occurs. We need to try something else. The pumping lemma states that zy’z € E even when i = 0, so let’s consider the string zy°z = rz. Removing string y decreases the number of 0s in s. Recall that s has just one more 0 than 1. Therefore xz cannot have more 0s than 1s, so it cannot be a member of E. Thus we obtain a contradiction.

<!-- PAGE 083 -->

[Source: PDF page 83]

<!-- END SECTION 1.4 -->

## Exercises

### Exercise 1.1

The following are the state diagrams of two DFAs, MM, and M3. Answer the following questions about each of these machines.

[Figure description — Exercise 1.1: Two DFAs labeled M₁ and M₂ have input alphabet {a,b}. M₁ has three states; M₂ has four. Start arrows and double circles identify the start and accept states. The questions ask for these states, a run on aabb, and acceptance of aabb and ε. Notation check: consult the source diagram for the complete transition labels.]

of cho What is the start state?

What is the set of accept states?

What sequence of states does the machine go through on input aabb?

Does the machine accept the string aabb?

Does the machine accept the string e?

### Exercise 1.2

Give the formal description of the machines M; and Mp2 pictured in Exercise 1.1.

### Exercise 1.3

The formal description of a DFA M is (fa 92, 93,94, 95}, {u, d}, 6, gs, {q3}),

where 6 is given by the following table. Give the state diagram of this machine.

[OCR uncertain: ud]

[OCR uncertain: a | 4: ge]

[OCR uncertain: q2 | qi g3]

[OCR uncertain: qa | q2 44]

[OCR uncertain: g4 | 93 45]

qs | 44 Qs

### Exercise 1.4

Each of the following languages is the intersection of two simpler languages. In

each part, construct DFAs for the simpler languages, then combine them using the construction discussed in footnote 3 (page 46) to give the state diagram of a DFA for the language given. In all parts & = {a, b}.

a. {w| w has at least three a’s and at least two b’s} ‘b. {w]| w has at exactly two a’ and at least two b’s}

c. {wlw has an even number of a’s and one or two b’s} Ad. {w| w has an even number of a’s and each a is followed by at least one b}

e. {w| w starts with an a and has at most one b}

f. {w has an odd number of a’s and ends with a b}

[OCR uncertain: g]

g. {w| w has even length and an odd number of a's}

<!-- PAGE 084 -->

[Source: PDF page 84]

### Exercise 1.5

Each of t he following languages is the complement of a simpler language. In each

part, construct a DFA for the simpler language, then use it to give the state diagram of a DFA for the language given. In all parts Σ = {a, b}. Ra, {w w does not contain the substring ab} Ab. {w w does not contain the substring baba} ce. {w w contains neither the substrings ab nor ba}

w is any string not in a*b*}

e. {w w is any string not in (ab*)*}

f. {w w is any string not in a* U b*}

g. {w w is any string that doesn’t contain exactly two a’s}

w is any string except a and b}

### Exercise 1.6

Give state diagrams of DFAs recognizing the following languages. In all parts the

alphabet is {0,1}

Bao Fp reno w begins with a 1 and ends with a 0}

w contains at least three 1s}

}| w contains the substring 0101, i.e., w = 20101y for some x and y}

w has length at least 3 and its third symbol is a 0}

an w starts with 0 and has odd length, or starts with 1 and has even length}

w doesn’t contain the substring 110}

the length of w is at most 5}

w is any string except 11 and 111}

ional every odd position of w is a 1}

[OCR uncertain: PR ero w contains at least two Os and at most one 1}]

[OCR uncertain: , 0}]

roy w contains an even number of 0s, or contains exactly two 1s}

Th e empty set

All strings except the empty string

### Exercise 1.7

Give state diagrams of NFAs with the specified number of states recognizing each

of the following languages. In all parts the alphabet is {0,1}. Aa, Th e language {w| w ends with 00} with three states

b. Th e language of Exercise 1.6c with five states

c. Th e language of Exercise 1.61 with six states

d. Th e language {0} with two states

e. Th e language 0*1*0* with three states Af. Th e language 1*(001*)* with three states

g. Th e language {e} with one state

h. Th e language 0* with one state

### Exercise 1.8

Use the construction given in the proof of Theorem 1.45 to give the state diagrams

of NFAs recognizing the union of the languages described in

a. Exercises 1.6a and 1.6b.

b. Exercises 1.6c and 1.6f.

<!-- PAGE 085 -->

[Source: PDF page 85]

### Exercise 1.9

Use the construction given in the proof of Theorem 1.47 to give the state diagrams

of NFAs recognizing the concatenation of the languages described in

a. Exercises 1.6g and 1.6i.

b. Exercises 1.6b and 1.6m.

### Exercise 1.10

Use the construction given in the proof of Theorem 1.49 to give the state diagrams

of NFAs recognizing the star of the language described in

a. Exercise 1.6b.

b. Exercise 1.6).

c. Exercise 1.6m.

ALA Prove that every NFA can be converted to an equivalent one that has a single accept

state.

### Exercise 1.12

Let D = {w| w contains an even number of a’s and an odd number of b’s and does

not contain the substring ab}. Give a DFA with five states that recognizes D and a regular expression that generates D. (Suggestion: Describe D more simply.)

### Exercise 1.13

Let F be the language of all strings over {0,1} that do not contain a pair of 1s that

are separated by an odd number of symbols. Give the state diagram of a DFA with 5 states that recognizes F’. (You may find it helpful first to find a 4-state NFA for the complement of F’.)

### Exercise 1.14

a. Show that, if Mf is a DFA that recognizes language B, swapping the accept

and nonaccept states in M yields a new DFA that recognizes the complement

of B. Conclude that the class of regular languages is closed under complement.

b. Show by giving an example that, if M is an NFA that recognizes language

C, swapping the accept and nonaccept states in Mf doesn’t necessarily yield

a new NFA that recognizes the complement of C. Is the class of languages

recognized by NFAs closed under complement? Explain your answer.

### Exercise 1.15

Give a counterexample to show that the following construction fails to prove Theorem 1.49, the closure of the class of regular languages under the star operation.® Let Ni = (Q1,5, 61,91, Fi) recognize A;. Construct N = (Qi.%,6,q1, F’) as follows. N is supposed to recognize Aj.

a. The states of N are the states of Nj.

b. The start state of N is the same as the start state of N:. « F= {qi} U Fy.

The accept states F are the old accept states plus its start state.

d. Define 6 so that for any g € Q and anya € &.,

[OCR uncertain: sla) = {een q¢F or a#e]

[OCR uncertain: 6i(q,a)U{q} qe Fianda=e.]

(Suggestion: Show this construction graphically, as in Figure 1.50.)

8In other words, you must present a finite automaton, Ni, for which the constructed automaton N does not recognize the star of N1’s language.

<!-- PAGE 086 -->

[Source: PDF page 86]

### Exercise 1.16

Use the construction given in Theorem 1.39 to convert the following two nondeterministic finite automata to equivalent deterministic finite automata.

[Figure description — Exercise 1.16: Two NFA state diagrams, labeled (a) and (b), have input symbols a and b and include nondeterministic or ε-transitions. The exercise asks for equivalent DFAs using the subset construction. Notation check: exact transitions require the source diagram on PDF page 86.]

### Exercise 1.17

a. Give an NFA recognizing the language (01 U 001 U 010)".

b. Convert this NFA to an equivalent DFA. Give only the portion of the DFA

that is reachable from the start state.

### Exercise 1.18

Give regular expressions generating the languages of Exercise 1.6.

### Exercise 1.19

Use the procedure described in Lemma 1.55 to convert the following regular expressions to nondeterministic finite automata.

a. (0U1)*000(0U 1)"

b. (((00)*(11)) U 01)*

[OCR uncertain: c.]

### Exercise 1.20

For each of the following languages, give two strings that are members and two

strings that are not members—a total of four strings for each part. Assume the alphabet Σ = {a,b} in all parts.

[OCR uncertain: a. a”b* e. “*abl*bh*ab”]

b. a(ba)*b f. aba U bab

[OCR uncertain: c. a” Ub* g. (ce Ua)b]

d. (aaa)* h. (aU baU bb)b*

### Exercise 1.21

Use the procedure described in Lemma 1.60 to convert the following finite automata to regular expressions.

[Figure description — Exercise 1.21: Two finite-automaton state diagrams, labeled (a) and (b), are the inputs for conversion to regular expressions by Lemma 1.60. Notation check: consult the source diagram for exact state and transition labels.]

<!-- PAGE 087 -->

[Source: PDF page 87]

### Exercise 1.22

In certain programming languages, comments appear between delimiters such as /#and #/. Let C be the language of all valid delimited comment strings. A member of C must begin with /# and end with #/ but have no intervening #/. For simplicity, we'll say that the comments themselves are written with only the symbols a and b; hence the alphabet of C is Σ = {a,b, /, #}.

a. Give a DFA that recognizes C.

b. Give a regular expression that generates C’.

[OCR uncertain: A123 Let B be any language over the alphabet =. Prove that B = B* iff BB C B.]

### Exercise 1.24

A finite state transducer (FST) is a type of deterministic finite automaton whose output is a string and not just accept or reject. The following are state diagrams of finite state transducers 7; and To.

[Figure description — Exercise 1.24: Two finite state transducers, T₁ and T₂, label arrows with input/output pairs. T₁ uses numerical input and output symbols; T₂ uses input symbols a,b and binary outputs. Multiple input/output pairs may label one arrow. The surrounding text gives examples of their computations. Notation check: consult the source for all transitions.]

Each transition of an FST is labeled with two symbols, one designating the input symbol for that transition and the other designating the output symbol. The two symbols are written with a slash, /, separating them. In 7}, the transition from gi to gz has input symbol 2 and output symbol 1. Some transitions may have multiple input-output pairs, such as the transition in T, from qi to itself. When an FST computes on an input string w, it takes the input symbols w, ---w, one by one and, starting at the start state, follows the transitions by matching the input labels with the sequence of symbols wi---wn = w. Every time it goes along a transition, it outputs the corresponding output symbol. For example, on input 2212011, machine 7; enters the sequence of states gi, g2, g2, G2, 2, 91, Gi, qi and produces output 1111000. On input abbb, 72 outputs 1011. Give the sequence of states entered and the output produced in each of the following parts.

Fp ao T, on input 011 T2 on input b

7, on input 121 mo mo T2 on input bbbbbb

T, on input 211 T2 on input bbab

T, on input 0202 T2 on input €

### Exercise 1.25

Read the informal definition of the finite state transducer given in Exercise 1.24. Give a formal definition of this model, following the pattern in Definition 1.5 (page 35). Assume that an FST has an input alphabet Σ and an output alphabet P but not a set of accept states. Include a formal definition of the computation of an FST. (Hint: An FST is a 5-tuple. Its transition function is of the form 6: Qx N—>QxT,)

<!-- PAGE 088 -->

[Source: PDF page 88]

### Exercise 1.26

Using the solution you gave to Exercise 1.25, give a formal description of the machines T; and T depicted in Exercise 1.24.

### Exercise 1.27

Read the informal definition of the finite state transducer given in Exercise 1.24.

Give the state diagram of an FST with the following behavior. Its input and output alphabets are {0,1}. Its output string is identical to the input string on the even positions but inverted on the odd positions. For example, on input 0000111 it should output 1010010.

### Exercise 1.28

Convert the following regular expressions to NFAs using the procedure given in

Theorem 1.54. In all parts Σ = {a, b}.

a. a(abb)* Ub

b. a* U (ab)*

[OCR uncertain: c. (aU b*)a*b*]

### Exercise 1.29

[OCR uncertain: Use the pumping lemma to show that the following languages are not regular. Ag. Ay _ {or172”| n > a}]

b. Ap = {www w € {a,b}*} Ae. Az = {a |n>0} (Here, a?” means a string of 2” a’s.)

### Exercise 1.30

Describe the error in the following “proof” that 0*4* is nota regular language. (An

error must exist because 0° 1” zs regular.) The proof is by contradiction. Assume that 0*1* is regular. Let p be the pumping length for 0*1* given by the pumping lemma. Choose s to be the string 01”. You know that s is a member of 07 1*, but Example 1.73 shows that s cannot be pumped. Thus you have a contradiction. So 0*4* is not regular.

## Problems

### Problem 1.31

For any string w = wiwe-++ Wax, the reverse of w, written w®™, is the string w in

reverse order, wy +++ wow. For any language A, let A® = {w®| w € A}. Show that if A is regular, so is A®.

### Problem 1.32

L et

[OCR uncertain: Hi]

[OCR uncertain: 3 1 *]

1

“3 contains all size 3 columns of 0s and 1s. A string of symbols in U3 gives three rows of Os and 1s. Consider each row to be a binary number and let

B= {w € 53] the bottom row of w is the sum of the top two rows}.

For example,

[OCR uncertain: Ei [les om plies]

Show that B is regular. (Hint: Working with B™ is easier. You may assume the result claimed in Problem 1.31.)

<!-- PAGE 089 -->

[Source: PDF page 89]

### Problem 1.33

Let

[OCR uncertain: m= {Lo} [2] [ol fl]

Here, 2 contains all columns of Os and 1s of height two. A string of symbols in “2 gives two rows of Os and 1s. Consider each row to be a binary number and let

C = {w € X3| the bottom row of w is three times the top row}.

For example, [3] [7] [3] [3] € C, but [?] [7] [3 | ¢ C. Show that C is regular.

1 1 i)

(You may assume the result claimed in Problem 1.31.)

### Problem 1.34

Let Σ2 be the same as in Problem 1.33. Consider each row to be a binary number

and let

D = {w € %3| the top row of w is a larger number than is the bottom row}. For example, [3] [3 | [7] [3] € D, but [3 | [¢ | [7] (3 | ¢ D. Show that D is regular.

olla 1

### Problem 1.35

Let 2 be the same as in Problem 1.33. Consider the top and bottom rows to be

strings of Os and is and let

E = {w € Σ3| the bottom row of w is the reverse of the top row of w}.

Show that & is not regular.

### Problem 1.36

Let B, = {a*| where k is a multiple of n}. Show that for each n. > 1, the language

Br, is regular.

### Problem 1.37

Let C, = {2| x is a binary number that is a multiple of mn}. Show that for each

n > 1, the language C,, is regular.

### Problem 1.38

An all-NFA M is a 5-tuple (Q, Σ, 6, go, F) that accepts « € &* if every possible

state that M could be in after reading input «x is a state from F’. Note, in contrast, that an ordinary NFA accepts a string if some state among these possible states is an accept state. Prove that all-NFAs recognize the class of regular languages.

### Problem 1.39

The construction in Theorem 1.54 shows that every GNFA is equivalent to a GNFA

with only two states. We can show that an opposite phenomenon occurs for DFAs. Prove that for every k > 1 a language A; C {0,1}* exists that is recognized by a DFA with k states but not by one with only & — 1 states.

### Problem 1.40

Say that string x is a prefix of string y if a string z exists where xz = y and that «

is a proper prefix of y ifin addition « 4 y. In each of the following parts we define an operation on a language A. Show that the class of regular languages is closed under that operation. Aa. NOPREFIX(A) = {w € A| no proper prefix of w is a member of A}.

b. NOEXTEND(A) = {w € A| w is not the proper prefix of any string in A}.

### Problem 1.41

For languages A and B, let the perfect shuffle of A and B be the language

[OCR uncertain: {w| w= aibi---axbg, where a1---a, € Aand b, --- by € B, each a,b, € YF.]

Show that the class of regular languages is closed under perfect shuffle.

### Problem 1.42

For languages A and B, let the shuffle of A and B be the language

[OCR uncertain: {w| w = ab, ---agbe, where a) +--ax, € Aand b;-++ by € B, each a,b, € *}.]

Show that the class of regular languages is closed under shuffle.

<!-- PAGE 090 -->

[Source: PDF page 90]

### Problem 1.43

Let A be any language. Define DROP-OUT(A) to be the language containing all

strings that can be obtained by removing one symbol from a string in A. Thus, DROP-OUT(A) = {xz| xyz € A where x,z € D*,y € U}. Show that the class of regular languages is closed under the DROP-OUT operation. Give both a proof by picture and a more formal proof by construction as in Theorem 1.47. A144 Let B and C be languages over Σ = {0,1}. Define

BC ={weB| forsome y€C, strings w and y contain equal numbers of 1s}.

Show that the class of regular languages is closed under the < operation.

### Problem 1.45

Let A/B = {w| wa € A for some x € B}. Show that if A is regular and B is any

language then A/B is regular.

### Problem 1.46

Prove that the following languages are not regular. You may use the pumping

lemma and the closure of the class of regular languages under union, intersection, and complement.

[OCR uncertain: a. {0"1™0"| m,n > 0} Ab, {o71"| m4 n}]

c. {w| w € {0,1}* is nota palindrome}?

[OCR uncertain: d. {wtw| w,t € {0,1}*}]

### Problem 1.47

Let Σ = {1,#} and let

Y = {w| w = x#ro#--- #2, fork > 0, each 2; € 1°, and a; 4 x, fori J}.

Prove that Y is not regular.

### Problem 1.48

Let Σ = {0,1} and let

D = {wlw contains an equal number of occurrences of the substrings 01 and 10}.

Thus 101 € D because 101 contains a single 01 and a single 10, but 1010 ¢ D because 1010 contains two 10s and one 01. Show that D is a regular language.

### Problem 1.49

a. Let B= {1*y| y € {0,1}* and y contains at least k 1s, for k > 1}.

Show that B is a regular language.

b. Let C = {1*y| y € {0,1}* and y contains at most & 1s, for k > 1}.

Show that C isn’t a regular language.

41,50 Read the informal definition of the finite state transducer given in Exercise 1.24.

Prove that no FST can output w™ for every input w if the input and output alphabets are {0,1}.

### Problem 1.51

Let x and y be strings and let L be any language. We say that x and y are distinguishable by L if some string z exists whereby exactly one of the strings xz and yz is a member of L; otherwise, for every string z, we have xz € L whenever yz € L and we say that x and y are indistinguishable by L. If x and y are indistinguishable by L we write x =z y. Show that =, is an equivalence relation.

° palindrome is a string that reads the same forward and backward.

<!-- PAGE 091 -->

[Source: PDF page 91]

Ax1.52 Myhill-Nerode theorem. Refer to Problem 1.51. Let L be a language and let _X be a set of strings. Say that X is pairwise distinguishable by L if every two distinct strings in X are distinguishable by L. Define the index of L to be the maximum number of elements in any set that is pairwise distinguishable by L. The index of L may be finite or infinite.

a. Show that, if L is recognized by a DFA with k states, L has index at most k.

b. Show that, if the index of L is a finite number f, it is recognized by a DFA

with k states.

c. Conclude that L is regular iff it has finite index. Moreover, its index is the

size of the smallest DFA recognizing it.

### Problem 1.53

Let Σ = {0,1,+,=} and

ADD = {x=ytz| x,y,z are binary integers, and x is the sum of y and z}.

Show that ADD is not regular.

### Problem 1.54

Consider the language F = {a'b’c*| i,j,k > Oand ifi = 1 then j = k}.

a. Show that F is not regular.

b. Show that F acts like a regular language in the pumping lemma. In other

words, give a pumping length p and demonstrate that F satisfies the three

conditions of the pumping lemma for this value of p.

c. Explain why parts (a) and (b) do not contradict the pumping lemma.

### Problem 1.55

The pumping lemma says that every regular language has a pumping length p, such that every string in the language can be pumped if it has length p or more. If pis a pumping length for language A, so is any length p’ > p. The minimum pumping length for A is the smallest p that is a pumping length for A. For example, if A = 01", the minimum pumping length is 2. The reason is that the string s = 0 is in A and has length 1 yet s cannot be pumped, but any string in A of length 2 or more contains a 1 and hence can be pumped by dividing it so that z = 0, y = 1, and z is the rest. For each of the following languages, give the minimum pumping length and justify your answer.

Aa, 0001* f. e Ab. 0*17 g. 1*01*01*

[OCR uncertain: c. 001U0*1* h, 10(11*0)*o Ad. o*1*0*1* U10*4 i. 1011]

e. (01)* j. >*

### Problem 1.56

If A is a set of natural numbers and k is a natural number greater than 1, let

B,(A) = {w| w is the representation in base k of some number in A}.

Here, we do not allow leading Os in the representation of a number. For example, B2({3,5}) = {11, 101} and Bs ({3,5}) = {10, 12}. Give an example of a set A for which B2(A) is regular but B3(A) is not regular. Prove that your example works.

<!-- PAGE 092 -->

[Source: PDF page 92]

### Problem 1.57

If A is any language, let Ai be the set of all first halves of strings in A so that

Ai_ = {x| for some y, [x] = fy| and xy € A}.

[OCR uncertain: 1]

2

Show that, if A is regular, then so is Ax .

### Problem 1.58

If A is any language, let Ai _1 be the set of all strings in A with their middle thirds

[OCR uncertain: tt]

[OCR uncertain: 373]

removed so that

A = {xz| forsome y, |x| = |y| = [2| and yz € A}.

[OCR uncertain: i1]

[OCR uncertain: 3° °3]

Show that, if A is regular, then At t is not necessarily regular.

### Problem 1.59

Let M = (Q.™,6,q0, fF) be a DFA and let h be a state of M called its “home”. A synchronizing sequence for M and h is a string s € &* where 6(q,s) = h for every g € Q. (Here we have extended 6 to strings, so that 6(q, ) equals the state where M ends up when M starts at state g and reads input s.) Say that Af is synchronizable if it has a synchronizing sequence for some state h. Prove that, if M is a k-state synchronizable DFA, then it has a synchronizing sequence of length at most k®. Can you improve upon this bound?

### Problem 1.60

Let = {a,b}. For each k > 1, let C, be the language consisting of all strings that contain an a exactly k places from the right-hand end. Thus C, = “*ab*—'. Describe an NFA with & + 1 states that recognizes C,, both in terms of a state diagram and a formal description.

### Problem 1.61

Consider the languages Cx defined in Problem 1.60. Prove that for each k, no DFA can recognize C;, with fewer than O* states.

### Problem 1.62

Let Σ = {a,b}. For each k > 1, let Dy, be the language consisting of all strings that have at least one a among the last k symbols. Thus D, = S*a( Ue)". Describe a DFA with at most & + 1 states that recognizes D;,, both in terms of a state diagram and a formal description.

### Problem 1.63

a. Let A be an infinite regular language. Prove that A can be split into two

infinite disjoint regular subsets.

b. Let B and D be two languages. Write B Σ Dif B C D and D contains infinitely many strings that are not in B. Show that, if B and D are two

regular languages where B € D, then we can find a regular language C’

[OCR uncertain: where BE CED.]

### Problem 1.64

Let N be an NFA with k states that recognizes some language A.

[OCR uncertain: » Show that, if A is nonempty, A contains some string of length at most k.]

b. Show that, by giving an example, that part (a) is not necessarily true if you

replace both A’s by A.

2 Show that, if A is nonempty, A contains some string of length at most 2".

d. Show that the bound given in part (c) is nearly tight; that is, for each k,

demonstrate an NFA recognizing a language A; where Ax is nonempty and

where A;’s shortest member strings are of length exponential in k. Come as

close to the bound in (c) as you can.

<!-- PAGE 093 -->

[Source: PDF page 93]

### Problem 1.65

Prove that, for each n > 0, a language 2, exists where

a. B,, is recognizable by a NFA that has n states, and

b. if B, = A1U--: U Ag, for regular languages A,, then at least one of the A,

requires a DFA with exponentially many states.

## Selected Solutions

### Solution 1.1

For Mi: (a); (b) {a2}; Σ) a1, 92,493,491, 01; (d) No; (e) No For Ma: (a) qi; (b) ta1,94}; (Σ) ai, a1, 1, G2, G43, Cd) Yes; (€) Yes 12 Mo= ({q1, 42; q3}, {a,b}, d1.4q1, {q2}). Ms = ({q1, 42,93, 94}, {a, D}, da, 1, (a1. 44})- The transition functions are

[OCR uncertain: ab]

qi q2

q3 qa

[OCR uncertain: gq ql]

[OCR uncertain: qs 4]

### Solution 1.4

(b) The following are DFAs for the two languages {w| w has exactly two a’s} and {w| w has at least two b’s}:

[Figure description — Solution 1.4(b), component machines: One DFA counts a’s up to exactly two and then moves to a rejecting overflow state. A second DFA counts b’s until at least two have been seen and then remains accepting.]

Combining them using the intersection construction gives the DFA:

[Figure description — Solution 1.4(b), product machine: A grid of paired states combines the two counting DFAs by intersection. Accepting states require exactly two a’s and at least two b’s.]

Though the problem doesn’t request you to simplify the DFA, certain states can be combined to give

<!-- PAGE 094 -->

[Source: PDF page 94]

[Figure description — continuation of Solution 1.4(b): The product DFA is simplified by combining states that have identical future acceptance behavior. It still recognizes strings with exactly two a’s and at least two b’s.]

(d) These are DFAs for the two languages {w| w has an even number of a’s} and {t| each a is followed by at least one b}:

[Figure description — Solution 1.4(d), component machines: The first DFA tracks whether the number of a’s is even. The second rejects an a that is not followed by at least one b. Their intersection recognizes both requirements simultaneously.]

[Figure description — Solution 1.4(d), product construction: Paired states combine parity information with whether a b is required after the latest a. Accepting pairs satisfy both conditions.]

Though the problem doesn’t request you to simplify the DFA, certain states can be combined to give

[Figure description — Solution 1.4(d), simplified DFA: Equivalent product states are combined while preserving the language: an even number of a’s, with each a followed by at least one b.]

<!-- PAGE 095 -->

[Source: PDF page 95]

### Solution 1.5

(a) The left-hand DFA recognizes {w | w contains ab}. The right-hand DFA recognizes its complement, {w | w doesn’t contain ab}.

[Figure description — Solution 1.5(a): A DFA recognizing strings containing ab is shown beside its complement. The transitions are identical; the accepting and rejecting states are interchanged.]

(b) This DFA recognizes {w| w contains baba}.

[Figure description — Solution 1.5(b), first DFA: States track progress toward the substring baba. Once the entire substring is seen, the machine remains in an accepting state.]

This DFA recognizes {w| w does not contain baba}.

[Figure description — Solution 1.5(b), complement DFA: The same transitions are retained and accepting states are reversed, recognizing strings that do not contain baba.]

### Solution 1.7

(a) [Figure description: A three-state NFA has a start-state loop on 0,1, followed by two successive 0-transitions to an accepting state. It accepts binary strings ending in 00.]

(f) [Figure description: A three-state NFA has an accepting start state with a loop on 1. A 0-transition leads to a middle state, another 0-transition leads to a third state, and a 1-transition returns from that state to the start. The machine recognizes 1*(001*)*.]

### Solution 1.11

Let N = (Q,2,6,q0, F) be any NFA. Construct an NFA N’ with a single accept

state that accepts the same language as N. Informally, N’ is exactly like N except it has e-transitions from the states corresponding to the accept states of N, to a new accept state, accept. State gaccepr has no emerging transitions. More formally, N’ = (QU {accept}, E; 6", go, {Gaccepr }), where for each g € Qandaé Eu

[OCR uncertain: 1 5(q, a) ifa#Aecorgg F]

g.a)=

[OCR uncertain: * 45(q, a) U {accept } ifa = eand ge F]

and 6’ (daccept; @) = 9 for each a € De.

### Solution 1.23

We prove both directions of the “iff.”

(—) Assume that B = B* and show that BB C B. For every language BB C B* holds, soif B = B*, then BB C B. (—) Assume that BB C B and show that B = B*. For every language B C B*, so we need to show only B* C B. Ifw € Bt, then w = x212%2---x, where each xr, € Bandk > 1. Because 11,22 € B and BB C B, we have x22 € B. Similarly, because x) 22 is in B and x3 is in B, we have gigex3 € B. Continuing in this way, c1--- 2, € B. Hence w € B, and so we may conclude that B* C B.

<!-- PAGE 096 -->

[Source: PDF page 96]

The latter argument may be written formally as the following proof by induction. Assume that BB C B. Claim: For each k > 1, ifary..... zy € B,thena,---a, € B.

Basis: Prove fork = 1. This statement is obviously true.

Induction step: For each k > 1, assume that the claim is true for k and prove it to be true fork + 1. TIfazy...., Xe. tk+1 Σ B, then by the induction assumption, x; --- a2, € B. Therefore v1 --- ery. € BB, but BB C B, so x1---a_n4;1 € B. That proves the

induction step and the claim. The claim implies that, if BB C B, then B* C B.

1,29 (a) Assume that Ay = {0”1"2"|n > 0} is regular. Let p be the pumping length given by the pumping lemma. Choose s to be the string 0°12”. Because s is a member of A; and s is longer than p, the pumping lemma guarantees that s can be split into three pieces, s = «yz, where for any i > O the string xy‘z is in Ai. Consider two possibilities:

1. The string y consists only of Os, only of 1s, or only of 2s. In these cases the string wyyz will not have equal numbers of 0s, 1s, and 2s. Hence ryyz is not

a member of Aj, a contradiction.

2. The string y consists of more than one kind of symbol. In this case xyyz will have the Os, 1s, or 2s out of order. [lence wyyz is not a member of Aj,

a contradiction.

Fither way we arrive at a contradiction. Therefore, Aj is not regular. (c) Assume that Ay = {a2" | n > 0} is regular. Let pl be the pumping length given by the pumping lemma. Choose s to be the string a” . Because s is a member of A, and s is longer than p, the pumping lemma guarantees that s can be split into three pieces, s = xyz, satisfying the three conditions of the pumping lemma.

The third condition tells us that |zy| < p. Furthermore, p < 2” and so |y| < 2?. Therefore jayyz| = |xyz|+ |y| < 2? +2? = 2?*1. The second condition requires ly| > 1802? < |eyyz| < 2?+'. The length of ryyz cannot be a power of 2. Hence xyyz is not a member of A3, a contradiction. Therefore, Ag is not regular.

### Solution 1.40

Let M = (Q.%,5,qo, F) be an NFA recognizing A, where A is some regular

language. Construct M’ = (Q',Σ,6’,qo’, F’) recognizing NOPREFIX (A) as follows:

[OCR uncertain: hw N= .Q =a. i) ifr e F.]

For r € Q‘ and a € Σ define 6’(r,a) = a ifr ¢ F

[OCR uncertain: » go! = Qo.]

[OCR uncertain: F=F,]

<!-- PAGE 097 -->

[Source: PDF page 97]

### Solution 1.44

Let Mg = (Qz,Σ,68.98,FB) and Mc = (Qc,%,6c,q9c,Fc) be DFAs recognizing B and C' respectively. Construct NFA M = (Q,%, 6, qo, F) that recognizes B & Cas follows. To decide whether its input w is in B < C, the machine M checks that w € B, and in parallel, nondeterministically guesses a string y that contains the same number of 1s as contained in w and checks that y € C.

[OCR uncertain: 1. Q=QB x Qe.]

2. For (¢,r) € Q and a € Σ define

[OCR uncertain: {(6B(q, 0), r)} ifa—0]

[OCR uncertain: 8((ar).@) = § {(62(q.1),60(r.1))} fa =4]

{(q, de (7, 0))} ifa =e.

[OCR uncertain: 3. go = (9B, 9C).]

4. F=Fpx Fo.

### Solution 1.46

(b) Let B = {0 1"| m A n}. Observe that BM 0*1" = {0"1*| k > O}. If B were

regular, then B would be regular and so would BM0*1*. But we already know that {0"1"| k > 0} isn’t regular, so B cannot be regular. Alternatively, we can prove B to be nonregular by using the pumping lemma directly, though doing so is trickier. Assume that B = {01"| m # n} is regular. Let p be the pumping length given by the pumping lemma. Observe that p! is divisible by all integers from | to p, where p! = p(p — 1)(p — 2)---1. The string s = 0?1?*?! Σ B, and |s| > p. Thus the pumping lemma implies that s can be divided as xyz with x = 0%, y = 0°, and z = 0°1?t*', whereb > landa+b+c=p. Let s’ be the string ry’*'z, where i = p!/b. Then y’ = OF so yt! = 0° +?! and so ryz = Oto tet PlyPte! That gives ryz = oP+P'4P+P! ¢ Ba contradiction.

### Solution 1.50

Assume to the contrary that some FST T outputs w® on input w. Consider the

input strings 00 and 01. On input 00, T must output 00, and on input 01, 7 must output 10. In both cases the first input bit is a O but the first output bits differ. Operating in this way is impossible for an FST because it produces its first output bit before it reads its second input. Hence no such FST can exist.

### Solution 1.52

(a) We prove this assertion by contradiction. Let M be a k-state DFA that recognizes L. Suppose for a contradiction that L has index greater than k. That means some set X with more than k elements is pairwise distinguishable by L. Because M has & states, the pigeonhole principle implies that X contains two distinct strings x and y, where 6(qgo, 2) = 6(go, y). Here 6(go,z) is the state that A/ is in after starting in the start state go and reading input string x. Then, for any string z € &*, 5(qo, £22) = 6(qo, yz). Therefore either both xz and yz are in L or neither are in L. But then x and y aren’t distinguishable by L, contradicting our assumption that X is pairwise distinguishable by L. (b) Let X = {s1,...,8%} be pairwise distinguishable by L. We construct DFA M = (Q,%,6,qo,F) with k states recognizing L. Let Q = {q,..-,qu}, and define d(qi,a) to be qj, where s, =r s,a (the relation =z is defined in Problem 1.51). Note that s, =, s.a for some s; € X; otherwise, X U s;a would have k, + 1 elements and would be pairwise distinguishable by L, which would contradict the assumption that L has index k. Let F = {qil s. € L}. Let the start state qo be the q; such that s; =, ¢. M is constructed so that, for any state qi, {s/ 6(go, 8) = qi} = {| 8s =z si}. Hence M recognizes L.

<!-- PAGE 098 -->

[Source: PDF page 98]

(c) Suppose that L is regular and let k be the number of states in a DFA recognizing L. Then from part (a) L has index at most k. Conversely, if L has index k, then by part (b) it is recognized by a DFA with k states and thus is regular. To show that the index of L is the size of the smallest DFA accepting it, suppose that L’s index is exactly k. Then, by part (b), there is a k-state DFA accepting L. That is the smallest such DFA because if it were any smaller, then we could show by part (a) that the index of L is less than k.

LSS (a) The minimum pumping length is 4. The string 000 is in the language but

cannot be pumped, so 3 is not a pumping length for this language. If s has length 4 or more, it contains 1s. By dividing s onto xyz, where x is 000 and y is the first 1 and z is everything afterward, we satisfy the pumping lermma’s three conditions. (b) The minimum pumping length is 1. The pumping length cannot be 0 because the string ¢ is in the language and it cannot be pumped. Every nonempty string in the language can be divided into xyz, where x = ¢€ and y is the first character and z is the remainder. This division satisfies the three conditions. (d) The minimum pumping length is 3. The pumping length cannot be 2 because the string 11 is in the language and it cannot be pumped. Let s be a string in the language of length at least 3. If s is generated by 0*1*0*1*, we can write it as xyz, where x is the empty string, y is the first symbol of s, and z is the remainder of s. Breaking s up in this way shows that it can be pumped. If s is generated by 101, we can write it as yz, where x = 1 and y = 0 and z is the remainder of s. This division gives a way to pump s.

<!-- END CHAPTER 1 -->

---

<!-- BEGIN CHAPTER 2 -->

# Chapter 2: Context-Free Languages

<!-- PAGE 099 -->

[Source: PDF page 99]

In Chapter | we introduced two different, though equivalent, methods of describing languages: finite automata and regular expressions. We showed that many languages can be described in this way but that some simple languages, such as {0"1”| 2 > 0}, cannot.

In this chapter we present context-free grammars, a more powerful method of describing languages. Such grammars can describe certain features that have a recursive structure, which makes them useful in a variety of applications.

Context-free grammars were first used in the study of human languages. One way of understanding the relationship of terms such as noun, verb, and preposition and their respective phrases leads to a natural recursion because noun phrases may appear inside verb phrases and vice versa. Context-free grammars can capture important aspects of these relationships. An important application of context-free grammars occurs in the specification and compilation of programming languages. A grammar for a programming language often appears as a reference for people trying to learn the language syntax. Designers of compilers and interpreters for programming languages often start by obtaining a grammar for the language. Most compilers and interpreters contain a component called a parser that extracts the meaning of a program prior to generating the compiled code or performing the interpreted execution. A number of methodologies facilitate the construction of a parser once a context-free grammar is available. Some tools even automatically generate the parser from the grammar.

99

<!-- PAGE 100 -->

[Source: PDF page 100]

The collection of languages associated with context-free grammars are called the context-free languages. ‘They include all the regular languages and many additional languages. In this chapter, we give a formal definition of context-free grammars and study the properties of context-free languages. We also introduce pushdown automata, a class of machines recognizing the context-free languages. Pushdown automata are useful because they allow us to gain additional insight into the power of context-free grammars.

<!-- BEGIN SECTION 2.1 -->

## Section 2.1: Context-Free Grammars

The following is an example of a context-free grammar, which we call G1.

A—OAt

A-B

[OCR uncertain: Bot]

A grammar consists of a collection of substitution rules, also called productions. Each rule appears as a line in the grammar, comprising a symbol and a string separated by an arrow. The symbol is called a variable. The string consists of variables and other symbols called terminals. The variable symbols often are represented by capital letters. The terminals are analogous to the input alphabet and often are represented by lowercase letters, numbers, or special symbols. One variable is designated as the start variable. It usually occurs on the left-hand side of the topmost rule. For example, grammar G) contains three rules. G,’s variables are A and B, where A is the start variable. Its terminals are 0, 1, and #.

You use a grammar to describe a language by generating each string of that language in the following manner.

1. Write down the start variable. It is the variable on the left-hand side of the top rule, unless specified otherwise.

2. Find a variable that is written down and a rule that starts with that variable. Replace the written down variable with the right-hand side of that rule.

3. Repeat step 2 until no variables remain.

For example, grammar G generates the string 000#111. The sequence of substitutions to obtain a string is called a derivation. A derivation of string 000#111 in grammar G; is

A= 0A1 > 00A11 > 000A111 > 0006111 => 000#111

You may also represent the same information pictorially with a parse tree. An example of a parse tree is shown in Figure 2.1.

<!-- PAGE 101 -->

[Source: PDF page 101]

#### Figure 2.1

Caption: Parse tree for 000#111 in grammar G₁

[Figure description: The root A repeatedly expands using A → 0A1 and finally A → B, B → #. Reading the leaves from left to right gives 000#111.]

All strings generated in this way constitute the Janguage of the grammar. We write L(G) for the language of grammar G;. Some experimentation with the grammar G shows us that L(G) is {0"#1"| n > O}. Any language that can be generated by some context-free grammar is called a context-free language (CFL). For convenience when presenting a context-free grammar, we abbreviate several rules with the same left-hand variable, such as A — OA1 and A — B, into a single line A — 0A1 | B, using the symbol “ | ” as an “or.” The following is a second example of a context-free grammar, called Go, which describes a fragment of the English language.

(SENTENCE ) > (NOUN-PHRASE) (VERB-PHRASE) (NOUN-PHRASE ) — (CMPLX-NOUN) | (CMPLX-NOUN)(PREP-PHRASE)

(VERB-PHRASE — (CMPLX-VERB) | (CMPLX-VERB)(PREP-PHRASE) (PREP-PHRASE — ( PREP)(CMPLX-NOUN) (CMPLX-NOUN) —

= ( ARTICLE)(NOUN)

(CMPLX-VERB (VERB)

)> (VERB) (NOUN-PHRASE)

(ARTICLE) — a/ the

(NOUN) —> boy | girl | flower

(VERB) — touches | likes | sees

(PREP) — with

Grammar G2 has 10 variables (the capitalized grammatical terms written inside brackets); 27 terminals (the standard English alphabet plus a space character); and 18 rules. Strings in L(G2) include

a boy sees the boy sees a flower a girl with a flower likes the boy

Each of these strings has a derivation in grammar G2. The following is a derivation of the first string on this list.

<!-- PAGE 102 -->

[Source: PDF page 102]

(SENTENCE) = (NOUN-PHRASE) (VERB-PHRASE)

=> (CMPLX-NOUN) (VERB-PHRASE)

=> (ARTICLE) (NOUN) (VERB-PHRASE)

= a (NOUN)(VERB-PHRASE)

=a boy (VERB-PHRASE)

=a boy (CMPLX-VERB)

=a boy (VERB)

[OCR uncertain: => a boy sees]

### Subsection: Formal Definition Of A Context-Free Grammar

Let’s formalize our notion of a context-free grammar (CFG).

#### Definition 2.2

A context-free grammar is a 4-tuple (V, Σ, R, S), where

1. V is a finite set called the variables,
2. Σ is a finite set, disjoint from V, called the terminals,
3. R is a finite set of rules, with each rule being a variable and a string of variables and terminals, and
4. S ∈ V is the start variable.

Ifu, v, and w are strings of variables and terminals, and A — w is a rule of the grammar, we say that uAv yields wwv, written uAv => uwv. Say that u derives v, written u => v, if u = v or if a sequence uw), ug, ..., Up exists for k > 0 and

[OCR uncertain: Uu UL U2 sae Uk U.]

The language of the grammar is {w € *| S > w}. In grammar Gi, V = {A,B}, Σ = {0,1,#}, S = A, and A is the collection of the three rules appearing on page 100. In grammar Go,

V = {(SENTENCE), (NOUN-PHRASE), (VERB-PHRASE),

(PREP-PHRASE), (CMPLX-NOUN), (CMPLX-VERB),

(ARTICLE), (NOUN), (VERB), (PREP) },

and Σ = {a,b,c,...,z,“”}. The symbol “” is the blank symbol, placed invisibly after each word (a, boy, etc.), so the words won’t run together. Often we specify a grammar by writing down only its rules. We can identify the variables as the symbols that appear on the left-hand side of the rules and the terminals as the remaining symbols. By convention, the start variable is the variable on the left-hand side of the first rule.

<!-- PAGE 103 -->

[Source: PDF page 103]

### Subsection: Examples Of Context-Free Grammars

#### Example 2.3

Consider grammar G3 = ({S}, {a,b}, R, S). The set of rules, R, is

[OCR uncertain: S — aSb| SS /e.]

This grammar generates strings such as abab, aaabbb, and aababb. You can see more easily what this language is if you think of a as a left parenthesis “(” and b as a right parenthesis “)”. Viewed in this way, L(G3) is the language of all strings of properly nested parentheses.

#### Example 2.4

Consider grammar G4 = (V, &, R, (EXPR)). V is {(EXPR), (TERM), (FACTOR)} and Σ is {a, +, x, (,) }. The rules are

(EXPR) — (EXPR)+(TERM) | (TERM)

(TERM) — (TERM)x(FACTOR) | (FACTOR)

[OCR uncertain: (FACTOR) — ((EXPR)) |] a]

The two strings ataxa and (ata) xa can be generated with grammar G4. The parse trees are shown in the following figure.

#### Figure 2.5

Caption: Parse trees for the strings a+a×a and (a+a)×a

[Figure description: Two trees use expression, term, and factor variables. One groups multiplication before addition in a+a×a; the other uses parentheses to group a+a before multiplying by a.]

A compiler translates code written in a programming language into another form, usually one more suitable for execution. To do so the compiler extracts the meaning of the code to be compiled in a process called parsing. One rep-

<!-- PAGE 104 -->

[Source: PDF page 104]

resentation of this meaning is the parse tree for the code, in the context-free grammar for the programming language. We discuss an algorithm that parses context-free languages later in Theorem 7.16 and in Problem 7.43.

Grammar G4 describes a fragment of a programming language concerned with arithmetic expressions. Observe how the parse trees in Figure 2.5 “group” the operations. The tree for ataxa groups the x operator and its operands (the second two a’s) as one operand of the + operator. In the tree for (ata) xa, the grouping is reversed. These groupings fit the standard precedence of multiplication before addition and the use of parentheses to override the standard precedence. Grammar G’q is designed to capture these precedence relations.

### Subsection: Designing Context-Free Grammars

As with the design of finite automata, discussed in Section 1.1 (page 41), the design of context-free grammars requires creativity. Indeed, context-free grammars are even trickier to construct than finite automata because we are more accustomed to programming a machine for specific tasks than we are to describing languages with grammars. The following techniques are helpful, singly or in combination, when you’re faced with the problem of constructing a CFG. First, many CFLs are the union of simpler CFLs. If you must construct a CFG for a CFL that you can break into simpler pieces, do so and then construct individual grammars for each piece. These individual grammars can be easily merged into a grammar for the original language by combining their rules and then adding the new rule S — S| Sp | --- | S,, where the variables S; are the start variables for the individual grammars. Solving several simpler problems is often easier than solving one complicated problem. For example, to get a grammar for the language {0"1”|n >0}U{1"0"|n > O}, first construct the grammar

[OCR uncertain: Si —_ 0S,1 | €]

for the language {0"1"} n > 0} and the grammar

Sz — 1520 E€

for the language {1”0"| n > 0} and then add the rule S$ — Sj | S2 to give the grammar

S → S₁ | S₂

S₁ → 0S₁1 | ε

S₂ → 1S₂0 | ε.

<!-- PAGE 105 -->

[Source: PDF page 105]

Second, constructing a CFG for a language that happens to be regular is easy if you can first construct a DFA for that language. You can convert any DFA into an equivalent CFG as follows. Make a variable R; for each state g; of the DFA. Add the rule R; — af; to the CFG if 6(q;.a) = g; is a transition in the DFA. Add the rule R; — é if g; is an accept state of the DFA. Make Ry the start variable of the grammar, where qo is the start state of the machine. Verify on your own that the resulting CFG generates the same language that the DFA recognizes.

‘Third, certain context-free languages contain strings with two substrings that are “linked” in the sense that a machine for such a language would need to remember an unbounded amount of information about one of the substrings to verify that it corresponds properly to the other substring. This situation occurs in the language {0"1"| n > 0} because a machine would need to remember the number of 0s in order to verify that it equals the number of 1s. You can construct a CFG to handle this situation by using a rule of the form R > uhv, which generates strings wherein the portion containing the u’s corresponds to the portion containing the v’s.

Finally, in more complex languages, the strings may contain certain structures that appear recursively as part of other (or the same) structures. That situation occurs in the grammar that generates arithmetic expressions in Example 2.4. Any time the symbol a appears, an entire parenthesized expression might appear recursively instead. ‘lo achieve this effect, place the variable symbol generating the structure in the location of the rules corresponding to where that structure may recursively appear.

### Subsection: Ambiguity

Sometimes a grammar can generate the same string in several different ways. Such a string will have several different parse trees and thus several different meanings. This result may be undesirable for certain applications, such as programming languages, where a given program should have a unique interpretation.

If a grammar generates the same string in several different ways, we say that the string is derived ambiguously in that grammar. If a grammar generates some string ambiguously we say that the grammar is ambiguous.

For example, consider grammar Gs:

[OCR uncertain: (FXPR) — (EXPR)+(EXPR) | (EXPR)xX(EXPR) | ((EXPR)) | a]

This grammar generates the string ataxa ambiguously. The following figure shows the two different parse trees.

<!-- PAGE 106 -->

[Source: PDF page 106]

#### Figure 2.6

Caption: The two parse trees for the string a+a×a in grammar G₅

[Figure description: Two different trees generate the same expression under an ambiguous grammar. One groups it as (a+a)×a and the other as a+(a×a), demonstrating that the grammar does not enforce usual precedence.]

This grammar doesn’t capture the usual precedence relations and so may group the + before the x or vice versa. In contrast grammar Gy generates exactly the same language, but every generated string has a unique parse tree. Hence G4 is unambiguous, whereas G5 is ambiguous.

Grammar G» (page 101) is another example of an ambiguous grammar. The sentence the girl touches the boy with the flower has two different derivations. In Exercise 2.8 you are asked to give the two parse trees and observe their correspondence with the two different ways to read that sentence.

Now we formalize the notion of ambiguity. When we say that a grammar generates a string ambiguously, we mean that the string has two different parse trees, not two different derivations. Two derivations may differ merely in the order in which they replace variables yet not in their overall structure. To concentrate on structure we define a type of derivation that replaces variables in a fixed order. A derivation of a string w in a grammar G is a leftmost derivation if at every step the leftmost remaining variable is the one replaced. The derivation preceding Definition 2.2 (page 102) is a leftmost derivation.

#### Definition 2.7

A string w is derived ambiguously in context-free grammar G if it has two or more different leftmost derivations. Grammar G is ambiguous if it generates some string ambiguously.

Sometimes when we have an ambiguous grammar we can find an unambiguous grammar that generates the same language. Some context-free languages, however, can be generated only by ambiguous grammars. Such languages are called inherently ambiguous. Problem 2.29 asks you to prove that the language {a’b/c*|i = j or j = k} is inherently ambiguous.

### Subsection: Chomsky Normal Form

When working with context-free grammars, it is often convenient to have them in simplified form. One of the simplest and most useful forms is called the

<!-- PAGE 107 -->

[Source: PDF page 107]

Chomsky normal form. Chomsky normal form is useful in giving algorithms for working with context-free grammars, as we do in Chapters 4 and 7.

#### Definition 2.8

A context-free grammar is in Chomsky normal form if every rule is of the form

A → BC

A → a

where a is any terminal and A, B, and C are any variables—except that B and C may not be the start variable. In addition we permit the rule S → ε, where S is the start variable.

#### Theorem 2.9

Any context-free language is generated by a context-free grammar in Chomsky normal form.

PROOF IDEA We can convert any grammar G into Chomsky normal form. The conversion has several stages wherein rules that violate the conditions are replaced with equivalent ones that are satisfactory. First, we add a new start variable. Then, we eliminate all ¢ rules of the form A — e€. We also eliminate all unit rules of the form A — B. In both cases we patch up the grammar to be sure that it still generates the same language. Finally, we convert the remaining rules into the proper form.

PROOF First, we add a new start variable Sy and the rule Sy — 5S, where S' was the original start variable. This change guarantees that the start variable doesn’t occur on the right-hand side of a rule.

Second, we take care of all € rules. We remove an e-rule A — e€, where A is not the start variable. Then for each occurrence of an A on the right-hand side of a rule, we add a new rule with that occurrence deleted. In other words, if R —» wAv is a rule in which wu and v are strings of variables and terminals, we add rule R — uv. We do so for each occurrence of an A, so the rule R > uAvAw causes us to add R > uvAw, R — uAvw, and R — uvw. If we have the rule R— A, we add R — é€ unless we had previously removed the rule R — €. We repeat these steps until we eliminate all e rules not involving the start variable. Third, we handle all unit rules. We remove a unit rule A — B. Then, whenever a rule B — u appears, we add the rule A — wu unless this was a unit rule previously removed. As before, u is a string of variables and terminals. We repeat these steps until we eliminate all unit rules. Finally, we convert all remaining rules into the proper form. We replace each rule A — wu u9--- ux, where k > 3 and each u; is a variable or terminal symbol,

<!-- PAGE 108 -->

[Source: PDF page 108]

with the rules A —- u,A,, Ay — ugA2, Az > u3Asg,...,and Ap_o — up—1uk. The A,’s are new variables. If k = 2, we replace any terminal u; in the preceding rule(s) with the new variable U; and add the rule U; — uj.

#### Example 2.10

Let Ge be the following CFG and convert it to Chomsky normal form by using the conversion procedure just given. The series of grammars presented illustrates the steps in the conversion. Rules shown in bold have just been added. Rules shown in gray have just been removed.

1. The original CFG Gz is shown on the left. The result of applying the first step to make a new start variable appears on the right.

[OCR uncertain: So S]

[OCR uncertain: 5 — ASA | aB S > ASA]aB]

[OCR uncertain: A+ BIS ABS]

[OCR uncertain: B-ble B-ble]

2. Remove ¢€ rules B — e, shown on the left, and A — e, shown on the right.

[OCR uncertain: SoS So 7 S S > ASAlaBla S + ASAlaBla|SA|AS|S A=>B|Slle A+B\Sie Boobie Bob]

3a. Remove unit rules S — S, shown on the left, and Sy — S, shown on the right.

[OCR uncertain: S—+ ASA}aBla|SA|AS'S  § > ASAlaBla|SA| AS A> B|S A> B|S Bob Bob]

3b. Remove unit rules A Band A— S. So 2 ASAlaBla|SA|AS So + ASAlaBla|SA|AS

[OCR uncertain: S + ASAlaBla|SA|AS S— ASAlaBla|SA|AS A>B S| A> 8 )p|ASAlaBlla|SA|AS Bob Boab]

<!-- PAGE 109 -->

[Source: PDF page 109]

4. Convert the remaining rules into the proper form by adding additional variables and rules. The final grammar in Chomsky normal form is equivalent to Ge, which follows. (Actually the procedure given in Theorem 2.9 produces several variables U; along with several rules U; — a. We simplified the resulting grammar by using a single variable U and rule U — a.)

So > AA: |UBlal| SA| AS

[OCR uncertain: S —> AA, |UB\alSA|AS]

[OCR uncertain: A—>b|AA,|UBla|SA|AS]

A₁ → SA

[OCR uncertain: Una]

Bob

<!-- END SECTION 2.1 -->

<!-- BEGIN SECTION 2.2 -->

## Section 2.2: Pushdown Automata

In this section we introduce a new type of computational model called pushdown automata. These automata are like nondeterministic finite automata but have an extra component called a stack. The stack provides additional memory beyond the finite amount available in the control. The stack allows pushdown automata to recognize some nonregular languages. Pushdown automata are equivalent in power to context-free grammars. This equivalence is useful because it gives us two options for proving that a language is context free. We can give either a context-free grammar generating it or a pushdown automaton recognizing it. Certain Janguages are more easily described in terms of generators, whereas others are more easily described in terms of recognizers. The following figure is a schematic representation of a finite automaton. The control represents the states and transition function, the tape contains the input string, and the arrow represents the input head, pointing at the next input symbol to be read.

#### Figure 2.11

Caption: Schematic of a finite automaton

[Figure description: A finite-state control reads a one-directional input tape through a head. The control has no separate unbounded storage.]

<!-- PAGE 110 -->

[Source: PDF page 110]

With the addition of a stack component we obtain a schematic representation of a pushdown automaton, as shown in the following figure.

#### Figure 2.12

Caption: Schematic of a pushdown automaton

[Figure description: A finite-state control reads the input tape and accesses a separate stack, shown vertically with symbols such as x, y, and z. Only the top of the stack is directly available.]

A pushdown automaton (PDA) can write symbols on the stack and read them back later. Writing a symbol “pushes down” all the other symbols on the stack. At any time the symbol on the top of the stack can be read and removed. The remaining symbols then move back up. Writing a symbol on the stack is often referred to as pushing the symbol, and removing a symbol is referred to as popping it. Note that all access to the stack, for both reading and writing, may be done only at the top. In other words a stack is a “last in, first out” storage device. If certain information is written on the stack and additional information is written afterward, the earlier information becomes inaccessible until the later information is removed.

Plates on a cafeteria serving counter illustrate a stack. The stack of plates rests on a spring so that when a new plate is placed on top of the stack, the plates below it move down. The stack on a pushdown automaton is like a stack of plates, with each plate having a symbol written on it.

A stack is valuable because it can hold an unlimited amount of information. Recall that a finite automaton is unable to recognize the language {0"1"|n > 0} because it cannot store very large numbers in its finite memory. A PDA is able to recognize this language because it can use its stack to store the number of Os it has seen. Thus the unlimited nature of a stack allows the PDA to store numbers of unbounded size. The following informal description shows how the automaton for this language works.

Read symbols from the input. As each 0 is read, push it onto the stack. As soon as 1s are seen, pop a 0 off the stack for each 1 read. If reading the input is finished exactly when the stack becomes empty of Os, accept the input. If the stack becomes empty while 1s remain or if the 1s are finished while the stack still contains 0s or if any Os appear in the input following 1s, reject the input.

As mentioned earlier, pushdown automata may be nondeterministic. Deterministic and nondeterministic pushdown automata are not equivalent in power.

<!-- PAGE 111 -->

[Source: PDF page 111]

Nondeterministic pushdown automata recognize certain languages which no deterministic pushdown automata can recognize, though we will not prove this fact. We give languages requiring nondeterminism in Examples 2.16 and 2.18. Recall that deterministic and nondeterministic finite automata do recognize the same class of languages, so the pushdown automata situation is different. We focus on nondeterministic pushdown automata because these automata are equivalent in power to context-free grammars.

### Subsection: Formal Definition Of A Pushdown Automaton

The formal definition of a pushdown automaton is similar to that of a finite automaton, except for the stack. The stack is a device containing symbols drawn from some alphabet. The machine may use different alphabets for its input and its stack, so now we specify both an input alphabet Σ and a stack alphabet T.

At the heart of any formal definition of an automaton is the transition function, which describes its behavior. Recall that Σ, = =U fe} andl; =T vu {e}. The domain of the transition function is Q x =, x I. Thus the current state, next input symbol read, and top symbol of the stack determine the next move of a pushdown automaton. Either symbol may be ¢, causing the machine to move without reading a symbol from the input or without reading a symbol from the stack.

For the range of the transition function we need to consider what to allow the automaton to do when it is in a particular situation. It may enter some new state and possibly write a symbol on the top of the stack. The function 6 can indicate this action by returning a member of @ together with a member of I., that is, a member of Q x [I.. Because we allow nondeterminism in this model, a situation may have several legal next moves. The transition function incorporates nondeterminism in the usual way, by returning a set of members of Q x T,, that is, a member of P(Q x I). Putting it all together, our transition function 6 takes the form 6: Q x Σ. x Tl; > P(Q x Iz).

#### Definition 2.13

A pushdown automaton is a 6-tuple (Q, Σ, Γ, δ, q₀, F), where Q, Σ, Γ, and F are all finite sets, and

1. Q is the set of states,
2. Σ is the input alphabet,
3. Γ is the stack alphabet,
4. δ: Q × Σ_ε × Γ_ε → P(Q × Γ_ε) is the transition function,
5. q₀ ∈ Q is the start state, and
6. F ⊆ Q is the set of accept states.

<!-- PAGE 112 -->

[Source: PDF page 112]

A pushdown automaton Af = (Q,%.T. 6, qo, P) computes as follows. It accepts input w if w can be written as w = wy w---twWm, where each w; € X, and sequences of states ro, 71,.--. 7m € Q and strings so, $1,...,: Sm € I* exist that satisfy the following three conditions. The strings ; represent the sequence of stack contents that Mf has on the accepting branch of the computation.

1. ro = qo and sy = e. This condition signifies that A/ starts out properly, in the start state and with an empty stack.

2. For i = 0,..., m — 1, we have (ri4i.b) € 6(r;, wj41,a), where 8; = at and 8;41 = - bt for some a,b € T. and t € I*. This condition states that Af moves properly according to the state, stack, and next input symbol.

3. rm € F. This condition states that an accept state occurs at the input end.

### Subsection: Examples Of Pushdown Automata

#### Example 2.14

The following is the formal description of the PDA (page 110) that recognizes the language {0"1"| nn > 0}. Let Aq be (Q,5,T,46,q1, F), where

Q = {N, 92.93.44},

[OCR uncertain: S= {0.1},]

T = {0,$},

F = {q.q4}, and

6 is given by the following table, wherein blank entries signify 9.

Input: 0 1 E Stack: | 0 | $ € 0 $/e/0 $ E

[OCR uncertain: n {(q2.$)}]

[OCR uncertain: qa {(q2,0)} {(gs.€)}]

[OCR uncertain: 3 {(q3,€)} {(q4,€)}]

[OCR uncertain: q4]

We can also use a state diagram to describe a PDA, as shown in the Figures 2.15, 2.17, and 2.19. Such diagrams are similar to the state diagrams used to describe finite automata, modified to show how the PDA uses its stack when going from state to state. We write “a,b — c” to signify that when the machine is reading an a from the input it may replace the symbol } on the top of the stack with ac. Any of a, b, and c may be «. If a is €, the machine may make this transition without reading any symbol from the input. If b is e, the machine may make this transition without reading and popping any symbol from the stack. If cis €, the machine does not write any symbol on the stack when going along this transition.

<!-- PAGE 113 -->

[Source: PDF page 113]

#### Figure 2.15

Caption: State diagram for the PDA M₁ that recognizes {0ⁿ1ⁿ | n ≥ 0}

[Figure description: The PDA first places a bottom marker on its stack, pushes a 0 for each input 0, then pops a 0 for each input 1. An ε-transition accepts when the input and matching stack symbols are exhausted; a separate accepting start handles the empty string.]

The formal definition of a PDA contains no explicit mechanism to allow the PDA to test for an empty stack. This PDA is able to get the same effect by initially placing a special symbol $ on the stack. ‘Then if it ever sees the $ again, it knows that the stack effectively is empty. Subsequently, when we refer to testing for an empty stack in an informal description of a PDA, we implement the procedure in the same way.

Similarly, PDAs cannot test explicitly for having reached the end of the input string. This PDA is able to achieve that effect because the accept state takes effect only when the machine is at the end of the input. Thus from now on, we assume that PDAs can test for the end of the input, and we know that we can implement it in the same manner.

#### Example 2.16

This example illustrates a pushdown automaton that recognizes the language

{a'bic*| i,j,k > Oandi = j ori = k}.

Informally the PDA for this language works by first reading and pushing the a’s. When the a’s are done the machine has all of them on the stack so that it can match them with either the b’s or the c’s. This maneuver is a bit tricky because the machine doesn’t know in advance whether to match the a’s with the b’s or the c’s. Nondeterminism comes in handy here. Using its nondeterminism, the PDA can guess whether to match the a’s with the b’s or with the c’s, as shown in the following figure. Think of the machine as having two branches of its nondeterminism, one for each possible guess. If either of them match, that branch accepts and the entire machine accepts. In fact we could show, though we do not do so, that nondeterminism is essential for recognizing this language with a PDA.

<!-- PAGE 114 -->

[Source: PDF page 114]

#### Figure 2.17

Caption: State diagram for PDA M₂ that recognizes {aⁱbʲcᵏ | i,j,k ≥ 0 and i = j or i = k}

[Figure description: The PDA nondeterministically chooses one of two branches. One matches the number of a's against b's and then reads c's; the other matches a's against c's while reading the intervening b's.]

#### Example 2.18

In this example we give a PDA M3 recognizing the language {ww™|w € {0,1}*}. Recall that w® means w written backwards. The informal description of the PDA follows.

Begin by pushing the symbols that are read onto the stack. At each point nondeterministically guess that the middle of the string has been reached and then change into popping off the stack for each symbol read, checking to see that they are the same. If they were always the same symbol and the stack empties at the same time as the input is finished, accept; otherwise reject.

The following is the diagram of this machine.

#### Figure 2.19

Caption: State diagram for the PDA M₃ that recognizes {wwᴿ | w ∈ {0,1}*}

[Figure description: The PDA pushes a first portion of the input onto its stack, nondeterministically guesses the midpoint, and then matches the remaining input against symbols popped from the stack. It recognizes even-length binary palindromes.]

<!-- PAGE 115 -->

[Source: PDF page 115]

### Subsection: Equivalence With Context-Free Grammars

In this section we show that context-free grammars and pushdown automata are equivalent in power. Both are capable of describing the class of context-free languages. We show how to convert any context-free grammar into a pushdown automaton that recognizes the same language and vice versa. Recalling that we defined a context-free language to be any language that can be described with a context-free grammar, our objective is the following theorem.

#### Theorem 2.20

A language is context free if and only if some pushdown automaton recognizes it.

As usual for “if and only if” theorems, we have two directions to prove. In this theorem, both directions are interesting. First, we do the easier forward direction.

#### Lemma 2.21

If a language is context free, then some pushdown automaton recognizes it.

PROOF IDEA Let A bea CFL. From the definition we know that A has a CFG, G, generating it. We show how to convert G into an equivalent PDA, which we call P. The PDA P that we now describe will work by accepting its input w, if G generates that input, by determining whether there is a derivation for w. Recall that a derivation is simply the sequence of substitutions made as a grammar generates a string. Each step of the derivation yields an intermediate string of variables and terminals. We design P to determine whether some series of substitutions using the rules of G can lead from the start variable to w.

One of the difficulties in testing whether there is a derivation for w is in figuring out which substitutions to make. The PDA’s nondeterminism allows it to guess the sequence of correct substitutions. At each step of the derivation one of the rules for a particular variable is selected nondeterministically and used to substitute for that variable. The PDA P begins by writing the start variable on its stack. It goes through a series of intermediate strings, making one substitution after another. Eventually it may arrive at a string that contains only terminal symbols, meaning that it has used the grammar to derive a string. Then P accepts if this string is identical to the string it has received as input. Implementing this strategy on a PDA requires one additional idea. We need to see how the PDA stores the intermediate strings as it goes from one to another. Simply using the stack for storing each intermediate string is tempting. However, that doesn’t quite work because the PDA needs to find the variables in the intermediate string and make substitutions. The PDA can access only the top

<!-- PAGE 116 -->

[Source: PDF page 116]

symbol on the stack and that may be a terminal symbol instead of a variable. The way around this problem is to keep only part of the intermediate string on the stack: the symbols starting with the first variable in the intermediate string. Any terminal symbols appearing before the first variable are matched immediately with symbols in the input string. The following figure shows the PDA P.

#### Figure 2.22

Caption: P representing the intermediate string 01A1A0

[Figure description: A schematic CFG-simulating PDA shows the generated terminal prefix already consumed from the input while the unprocessed variables and terminals of the intermediate string remain on the stack. A bottom marker $ separates the working stack from its end.]

The following is an informal description of P.

1. Place the marker symbol $ and the start variable on the stack.

2. Repeat the following steps forever.

a. If the top of stack is a variable symbol A, nondeterministically select one of the rules for A and substitute A by the string on the right-hand

side of the rule.

b. If the top of stack is a terminal symbol a, read the next symbol from the input and compare it to a. If they match, repeat. If they do not

match, reject on this branch of the nondeterminism.

c. If the top of stack is the symbol $, enter the accept state. Doing so

accepts the input if it has all been read.

PROOF We now give the formal details of the construction of the pushdown automaton P = (Q,Σ,T,6,q,F). To make the construction clearer we use shorthand notation for the transition function. This notation provides a way to write an entire string on the stack in one step of the machine. We can simulate this action by introducing additional states to write the string one symbol at a time, as implemented in the following formal construction.

Let g and r be states of the PDA and let a be in Σ, and s be in [.. Say that we want the PDA to go from g to r when it reads a and pops s. Furthermore we want it to push the entire string u = wu) ---u; on the stack at the same time. We can implement this action by introducing new states qi, ... , qi—1 and setting the

<!-- PAGE 117 -->

[Source: PDF page 117]

transition function as follows

[OCR uncertain: 6(q, a, s) to contain (qi, ur),]

[OCR uncertain: 6(q1,.€,€) _ {(q2,ui-1)},]

[OCR uncertain: 6(g2,€,€) = {(qs. Ui-2)},]

[OCR uncertain: 5(qa-€.€) = {(r,wi)}.]

We use the notation (7, u) € 6(q, a, s) to mean that when gq is the state of the automaton, a is the next input symbol, and s is the symbol on the top of the stack, the PDA may read the a and pop the s, then push the string u onto the stack and go on to the state r. The following figure shows this implementation.

#### Figure 2.23

Caption: Implementing the shorthand (r, xyz) ∈ δ(q, a, s)

[Figure description: A transition that replaces stack symbol s by xyz is expanded into a chain of transitions through temporary states. The symbols are pushed in reverse order so x ends at the top of the stack.]

The states of P are Q = {dstart: Poop» Yaccept} U &, where E is the set of states we need for implementing the shorthand just described. The start state is qgtart- The only accept state is daccept- The transition function is defined as follows. We begin by initializing the stack to contain the symbols $ and S, implementing step | in the informal description: 6(qstart, €,£) = {(Gloop: 9$)}- Then we put in transitions for the main loop of step 2. First, we handle case (a) wherein the top of the stack contains a variable. Let 5(Qoop:€: A) = {(Goop: w)| where A — w is a rule in FR}. Second, we handle case (b) wherein the top of the stack contains a terminal. Let 3( oop: a, a) _ {(dloop; E)}. Finally, we handle case (c) wherein the empty stack marker $ is on the top of the stack. Let 5(Qoop: E, $) = {(daccept: e)}. The state diagram is shown in Figure 2.24

<!-- PAGE 118 -->

[Source: PDF page 118]

#### Figure 2.24

Caption: State diagram of P

[Figure description: The CFG-to-PDA construction has start, loop, and accept states. It begins by pushing the grammar's start variable above $, replaces a top variable A by a right-hand side w of a rule A → w using ε-input, and matches a terminal a on the stack with the same input symbol. It accepts when only the bottom marker remains.]

That completes the proof of Lemma 2.21.

#### Example 2.25

We use the procedure developed in Lemma 2.21 to construct a PDA P; from the following CFG G.

[OCR uncertain: S —+aTplb]

T— Tale

The transition function is shown in the following diagram.

#### Figure 2.26

Caption: State diagram of P₁

[Figure description: The general CFG-to-PDA construction is instantiated for S → aTb | b and T → Ta | ε. Chains of temporary states implement replacements by multi-symbol right-hand sides; terminal-matching loops consume a and b.]

<!-- PAGE 119 -->

[Source: PDF page 119]

Now we prove the reverse direction of Theorem 2.20. For the forward direction we gave a procedure for converting a CFG into a PDA. The main idea was to design the automaton so that it simulates the grammar. Now we want to give a procedure for going the other way: converting a PDA into a CFG. We design the grammar to simulate the automaton. This task is a bit tricky because “programming” an automaton is easier than “programming” a grammar.

#### Lemma 2.27

If a pushdown automaton recognizes some language, then it is context free.

PROOF IDEA We have a PDA P, and we want to make a CFG G that generates all the strings that P accepts. In other words, G should generate a string if that string causes the PDA to go from its start state to an accept state.

To achieve this outcome we design a grammar that does somewhat more. For each pair of states p and g in P the grammar will have a variable A,,. This variable generates all the strings that can take P from p with an empty stack to g with an empty stack. Observe that such strings can also take P from p to q, regardless of the stack contents at p, leaving the stack at g in the same condition as it was at p.

First, we simplify our task by modifying P slightly to give it the following three features.

1. It has a single accept state, daccept-

2. It empties its stack before accepting.

3. Each transition either pushes a symbol onto the stack (a push move) or pops one off the stack (a pop move), but it does not do both at the same time.

Giving P features 1 and 2 is easy. To give it feature 3, we replace each transition that simultaneously pops and pushes with a two transition sequence that goes through a new state, and we replace each transition that neither pops nor pushes with a two transition sequence that pushes then pops an arbitrary stack symbol. To design G so that A,, generates all strings that take P from p to gq, starting and ending with an empty stack, we must understand how P operates on these strings. For any such string x, P’s first move on x must be a push, because every move is either a push or a pop and P can’t pop an empty stack. Similarly, the last move on « must be a pop, because the stack ends up empty. Two possibilities occur during P’s computation on z. Either the symbol popped at the end is the symbol that was pushed at the beginning, or not. If so, the stack is empty only at the beginning and end of P’s computation on «. If not, the initially pushed symbol must get popped at some point before the end of « and thus the stack becomes empty at this point. We simulate the former possibility with the rule A,, — aA;,5, where a is the input read at the first move, b is the input read at the last move, r is the state following p, and s is the state preceding g. We simulate the latter possibility with the rule A,, > AprArg, where r is the state when the stack becomes empty.

<!-- PAGE 120 -->

[Source: PDF page 120]

PROOF Saythat P = (Q,%.1, 4,0, {accept}) and construct G. The variables of G are {Apg| p,q Σ Q}. The start variable is Aggy gaccen+ Now we describe G’s rules.

* For each p,g,r,s € Q, t € T, and a,b € Ne, if 6(p, a, e) contains (r,t) and 5(s, b, £) contains (g, €), put the rule A,, > aA,,b in G.

* For each p, g.r € Q, put the rule Az, > Ap,Arg in G.

* Finally, for each p € Q, put the rule A,, > € inG.

You may gain some insight for this construction from the following figures.

#### Figure 2.28

Caption: PDA computation corresponding to the rule A_pq → A_pr A_rq

[Figure description: A plot has input position on the horizontal axis and stack height on the vertical axis. The computation from p to q separates at an intermediate empty-stack point r, giving the two consecutive substrings generated by A_pr and A_rq.]

#### Figure 2.29

Caption: PDA computation corresponding to the rule A_pq → aA_rs b

[Figure description: A stack-height plot shows an initial push while reading a, a middle computation generated by A_rs above that stack symbol, and a final matching pop while reading b. Together they form a computation represented by A_pq.]

<!-- PAGE 121 -->

[Source: PDF page 121]

Now we prove that this construction works by demonstrating that A,, generates x if and only if (iff) « can bring P from p with empty stack to g with empty stack. We consider each direction of the iff as a separate claim.

#### Claim 2.30

If A,g generates x, then « can bring P from p with empty stack to g with empty stack.

We prove this claim by induction on the number of steps in the derivation of x from Apg.

Basis: The derivation has 1 step. A derivation with a single step must use a rule whose right-hand side contains no variables. The only rules in G where no variables occur on the right-hand side are A,, — €. Clearly, input ¢ takes P from p with empty stack to p with empty stack so the basis is proved.

Induction step: Assume true for derivations of length at most k, where k > 1, and prove true for derivations of length & 4+ 1. Suppose that A,, => 2 with k + 1 steps. The first step in this derivation is either Apq = GApsb or Apg = AprArg. We handle these two cases separately. In the first case, consider the portion y of x that A,, generates, so x = ayb. Because A, -> y with k steps, the induction hypothesis tells us that P can go from r on empty stack to s on empty stack. Because A,, — @Apsb is a rule of G, d(p, a, €) contains (r, t) and 6(s, b, t) contains (q, €), for some stack symbol t. Hence, if P starts at p with an empty stack, after reading a it can go to state r and push ¢ onto the stack. Then reading string y can bring it to s and leave t on the stack. Then after reading b it can go to state q and pop ¢ off the stack. Therefore x can bring it from p with empty stack to q with empty stack. In the second case, consider the portions y and z of x that Ap, and A,, respectively generate, so x = yz. Because Ap +> y in at most k steps and Arq 32 in at most k steps, the induction hypothesis tells us that y can bring P from p to r, and z can bring P from r to q, with empty stacks at the beginning and end. Hence «x can bring it from p with empty stack to g with empty stack. This completes the induction step.

#### Claim 2.31

If x can bring P from p with empty stack to g with empty stack, A,, generates xv.

We prove this claim by induction on the number of steps in the computation of P that goes from p to g with empty stacks on input xr.

<!-- PAGE 122 -->

[Source: PDF page 122]

Basis: The computation has 0 steps. If a computation has 0 steps, it starts and ends at the same state—say, p. So we must show that A,» => x. In 0 steps, P only has time to read the empty string, so x = €. By construction, G has the rule A,, — €, so the basis is proved.

Induction step: Assume true for computations of length at most k, where k > 0, and prove true for computations of length k + 1. Suppose that P has a computation wherein x brings p to g with empty stacks in k +1 steps. Either the stack is empty only at the beginning and end of this computation, or it becomes empty elsewhere, too.

In the first case, the symbol that is pushed at the first move must be the same as the symbol that is popped at the last move. Call this symbol ¢. Let a be the input read in the first move, b be the input read in the last move, r be the state after the first move, and s be the state before the last move. Then 6(p,a,¢) contains (r,¢) and 6(s, 6, t) contains (g, €), and so rule A,, > a@A,,b is in G.

Let y be the portion of x without a and b, so x = ayb. Input y can bring P from r to s without touching the symbol ¢ that is on the stack and so P can go from r with an empty stack to s with an empty stack on input y. We have removed the first and last steps of the & + 1 steps in the original computation on x so the computation on y has (k + 1) — 2 = k — 1 steps. Thus the induction hypothesis tells us that A,, => y. Hence Apq > 2. In the second case, let r be a state where the stack becomes empty other than at the beginning or end of the computation on x. Then the portions of the computation from p to r and from r to q each contain at most k steps. Say that y is the input read during the first portion and z is the input read during the second portion. The induction hypothesis tells us that Ap, = y and Arg = z, Because rule A,g 4 AprArg is in G, Apg => x, and the proof is complete.

That completes the proof of Lemma 2.27 and of Theorem 2.20.

We have just proved that pushdown automata recognize the class of contextfree languages. This proof allows us to establish a relationship between the regular languages and the context-free languages. Because every regular language is recognized by a finite automaton and every finite automaton is automatically a pushdown automaton that simply ignores its stack, we now know that every regular language is also a context-free language.

#### Corollary 2.32

Every regular language is context free.

<!-- PAGE 123 -->

[Source: PDF page 123]

#### Figure 2.33

Caption: Relationship of the regular and context-free languages

[Figure description: The region of regular languages lies entirely inside the larger region of context-free languages, showing that every regular language is context free.]

<!-- END SECTION 2.2 -->

<!-- BEGIN SECTION 2.3 -->

## Section 2.3: Non-Context-Free Languages

In this section we present a technique for proving that certain languages are not context free. Recall that in Section 1.4 we introduced the pumping lemma for showing that certain languages are not regular. Here we present a similar pumping lemma for context-free languages. It states that every context-free language has a special value called the pumping length such that all longer strings in the language can be “pumped.” This time the meaning of pumped is a bit more complex. It means that the string can be divided into five parts so that the second and the fourth parts may be repeated together any number of times and the resulting string still remains in the language.

### Subsection: The Pumping Lemma For Context-Free Languages

#### Theorem 2.34

Pumping lemma for context-free languages If A is a context-free language, then there is a number p (the pumping length) where, if s is any string in A of length at least p, then s may be divided into five pieces s = uvxyz satisfying the conditions

1. for each i ≥ 0, uvⁱxyⁱz ∈ A,
2. |vy| > 0, and
3. |vxy| ≤ p.

When s is being divided into uvryz, condition 2 says that either v or y is not the empty string. Otherwise the theorem would be trivially true. Condition 3

<!-- PAGE 124 -->

[Source: PDF page 124]

states that the pieces v, x, and y together have length at most p. This technical condition sometimes is useful in proving that certain languages are not context free.

PROOF IDEA Let A be a CFL and let G be a CFG that generates it. We must show that any sufficiently long string s in A can be pumped and remain in A. The idea behind this approach is simple.

Let s be a very long string in A. (We make clear later what we mean by “very long.”) Because s is in A, it is derivable from G and so has a parse tree. The parse tree for s must be very tall because s is very long. That is, the parse tree must contain some long path from the start variable at the root of the tree to one of the terminal symbols at a leaf. On this long path some variable symbol ? must repeat because of the pigeonhole principle. As the following figure shows, this repetition allows us to replace the subtree under the second occurrence of FR with the subtree under the first occurrence of R and still get a legal parse tree. Therefore, we may cut s into five pieces uvryz as the figure indicates, and we may repeat the second and fourth pieces and obtain a string still in the language. In other words, uv’ry'z is in A for any i > 0.

#### Figure 2.35

Caption: Surgery on parse trees

[Figure description: A parse tree contains two occurrences of the same variable R along a root-to-leaf path. Replacing the higher subtree by the lower one removes v and y; nesting another copy adds another v and y. The resulting leaf strings illustrate uvⁱxyⁱz.]

Let’s now turn to the details to obtain all three conditions of the pumping lemma. We also show how to calculate the pumping length p.

<!-- PAGE 125 -->

[Source: PDF page 125]

PROOF Let Gbea CFG for CFL A. Let } be the maximum number of symbols in the right-hand side of a rule (assume at least 2). In any parse tree using this grammar we know that a node can have no more than 6 children. In other words, at most b leaves are 1 step from the start variable; at most 6? leaves are within 2 steps of the start variable; and at most b” leaves are within h steps of the start variable. So, if the height of the parse tree is at most h, the length of the string generated is at most b”. Conversely, if a generated string is at least b” + 1 long, each of its parse trees must be at least h + 1 high. ’ Say |V| is the number of variables in G. We set p, the pumping length, to be bIVI+1 | Now if s is a string in A and its length is p or more, its parse tree must be at least |V| + 1 high, because b|Σ!+! > dIYl +1,

To see how to pump any such string s, let 7 be one of its parse trees. If s has several parse trees, choose 7 to be a parse tree that has the smallest number of nodes. We know that 7 must be at least |V| + 1 high, so it must contain a path from the root to a leaf of length at least |V| + 1. That path has at least |V| + 2 nodes; one at a terminal, the others at variables. Hence that path has at least |V| + 1 variables. With G having only |V| variables, some variable R appears more than once on that path. For convenience later, we select R to be a variable that repeats among the lowest |V| + 1 variables on this path.

We divide s into uvryz according to Figure 2.35. Each occurrence of R has a subtree under it, generating a part of the string s. The upper occurrence of R has a larger subtree and generates vxy, whereas the lower occurrence generates just x with a smaller subtree. Both of these subtrees are generated by the same variable, so we may substitute one for the other and still obtain a valid parse tree. Replacing the smaller by the larger repeatedly gives parse trees for the strings uv'ry’z at each i > 1. Replacing the larger by the smaller generates the string uaz. That establishes condition 1 of the lemma. We now turn to conditions 2 and 3.

(o get condition 2 we must be sure that both v and y are not e. If they were, the parse tree obtained by substituting the smaller subtree for the larger would have fewer nodes than 7 does and would still generate s. This result isn’t possible because we had already chosen 7 to be a parse tree for s with the smallest number of nodes. That is the reason for selecting 7 in this way.

In order to get condition 3 we need to be sure that vay has length at most p. In the parse tree for s the upper occurrence of R generates uy. We chose R so that both occurrences fall within the bottom |V| + 1 variables on the path, and we chose the longest path in the parse tree, so the subtree where A generates vey is at most |V| + 1 high. A tree of this height can generate a string of length at most bIVit! = p,

For some tips on using the pumping lemma to prove that languages are not context free, review the text preceding Example 1.73 (page 80) where we discuss the related problem of proving nonregularity with the pumping lemma for regular languages.

<!-- PAGE 126 -->

[Source: PDF page 126]

#### Example 2.36

Use the pumping lemma to show that the language B = {a"b"c"| n > 0} is not context free.

We assume that B is a CFL and obtain a contradiction. Let p be the pumping length for B that is guaranteed to exist by the pumping lemma. Select the string s = aPbPc?, Clearly s is a member of B and of length at least p. The pumping lemma states that s can be pumped, but we show that it cannot. In other words, we show that no matter how we divide s into uuryz, one of the three conditions of the lemma is violated.

First, condition 2 stipulates that either v or y is nonempty. Then we consider one of two cases, depending on whether substrings v and y contain more than one type of alphabet symbol.

1. When both v and y contain only one type of alphabet symbol, v does not contain both a’s and b’s or both b’s and c’s, and the same holds for y. In this case the string wv?xy?z cannot contain equal numbers of a’s, b’s, and c’s. Therefore it cannot be a member of B. That violates condition 1 of the lemma and is thus a contradiction.

2. When either » or y contain more than one type of symbol uv?xy?z may contain equal numbers of the three alphabet symbols but not in the correct order. Hence it cannot be a member of B and a contradiction occurs.

One of these cases must occur. Because both cases result in a contradiction, a contradiction is unavoidable. So the assumption that B is a CFL must be false. Thus we have proved that B is not a CFL.

#### Example 2.37

Let C = {a'bic®|0 <i <j < k}. We use the pumping lemma to show that C is not a CFL. This language is similar to language B in Example 2.36, but proving that it is not context free is a bit more complicated. Assume that C is a CFL and obtain a contradiction. Let p be the pumping length given by the pumping lemma. We use the string s = a?b?c” that we used earlier, but this time we must “pump down” as well as “pump up.” Let s = wexyz and again consider the two cases that occurred in Example 2.36.

1. When both v and y contain only one type of alphabet symbol, v does not contain both a’s and b’s or both b’s and c’s, and the same holds for y. Note that the reasoning used previously in case 1 no longer applies. The reason is that C’ contains strings with unequal numbers of a’s, b’s, and c’s as long as the numbers are not decreasing. We must analyze the situation more carefully to show that s cannot be pumped. Observe that because v and y contain only one type of alphabet symbol, one of the symbols a, b, or ¢ doesn’t appear in v or y. We further subdivide this case into three subcases according to which symbol does not appear.

<!-- PAGE 127 -->

[Source: PDF page 127]

a. The a’s do not appear. Then we try pumping down to obtain the string

uvixy?z = uxz. That contains the same number of a’s as s does, but

it contains fewer b’s or fewer c’s. Therefore it is not a member of C,

and a contradiction occurs.

b. The b’s do not appear. Then either a’s or c’s must appear in v or y because both can’t be the empty string. If a’s appear, the string uv?xy?z

contains more a’s than b’s, so it is not in C. If c’s appear, the string uv°xy°z contains more b’s than c’s, so it is not in C. Either way a

contradiction occurs.

c. The c’s do not appear. Then the string uv?xy?z contains more a’s or

more b’s than c’s, so it is not in C, and a contradiction occurs.

2. When either v or y contain more than one type of symbol, wv?ry*z will not contain the symbols in the correct order. Hence it cannot be a member of C, and a contradiction occurs.

Thus we have shown that s cannot be pumped in violation of the pumping lemma and that C’ is not context free.

#### Example 2.38

Let D = {ww| w € {0,1}*}. Use the pumping lemma to show that D is nota CFL. Assume that D is a CFL and obtain a contradiction. Let p be the pumping length given by the pumping lemma. This time choosing string s is less obvious. One possibility is the string oP10°1. It is a member of D and has length greater than p, so it appears to be a good candidate. But this string can be pumped by dividing it as follows, so it is not adequate for our purposes.

[OCR uncertain: OP 1 oP t]

[OCR uncertain: nen, en]

[OCR uncertain: 000:--000 0 1 > 0 000---0001]

[OCR uncertain: Se eR eee]

u vow sy z

Let’s try another candidate for s. Intuitively, the string 0?1”0?1” seems to capture more of the “essence” of the language D than the previous candidate did. In fact, we can show that this string does work, as follows. We show that the string s = 0101? cannot be pumped. This time we use condition 3 of the pumping lemma to restrict the way that s can be divided. It says that we can pump s by dividing s = uvxryz, where |vry| < p. First, we show that the substring vy must straddle the midpoint of s. Otherwise, if the substring occurs only in the first half of s, pumping s up to uv?ry?z moves a 1 into the first position of the second half, and so it cannot be of the form ww. Similarly, if vey occurs in the second half of s, pumping s up to uv?xy?z moves a 0 into the last position of the first half, and so it cannot be of the form ww. But if the substring vy straddles the midpoint of s, when we try to pump s down to wz it has the form 0?1'0/1”, where i and j cannot both be p. This string is not of the form ww. Thus s cannot be pumped, and D is not a CFL.

<!-- PAGE 128 -->

[Source: PDF page 128]

<!-- END SECTION 2.3 -->

## Exercises

### Exercise 2.1

Recall the CFG G4 that we gave in Example 2.4. For convenience, let’s rename its

variables with single letters as follows.

[OCR uncertain: EoE+T|T]

[OCR uncertain: T—-+TxF\|F]

[OCR uncertain: Fo CE) la]

Give parse trees and derivations for each string.

aa c. atata

b. ata d. ((a))

### Exercise 2.2

a. Use the languages A = {a™b"c"|m,n > O} and B= {a"b’c™| m,n > 0}

together with Example 2.36 to show that the class of context-free languages

is not closed under intersection.

b. Use part (a) and DeMorgan’s law (Theorem 0.20) to show that the class of

context-free languages is not closed under complementation.

### Exercise 2.3

Answer each part for the following context-free grammar G.

[OCR uncertain: R— XRX{|S]

S > aTblbTa

[OCR uncertain: T > XTX|X |e]

[OCR uncertain: X >alb]

a. What are the variables of G? i. True or False: T > T. b . What are the terminals of G? ‘True or False: X XX => aba. c . Which is the start variable of G? Bore. op ‘True or False: X = aba. d ‘True or False: T => XX.

Give three strings in L(G).

e. Give three strings wot in L(G). ‘True or False: 7 3 XXX.

f. True or False: S > e.

‘True or False: T => aba.

g. True or False: T’ => aba. Give a description in English of

h. ‘True or False: T > T. L(G).

### Exercise 2.4

Give context-free grammars that generate the following languages. In all parts the

alphabet Σ is {0,1}. Ra. {w w contains at least three 1s}

b. {w| w starts and ends with the same symbol}

c. {w| the length of w is odd} Ad. {fw the length of w is odd and its middle symbol is a 0}

e. {w] w= w®, tharis, w is a palindrome}

f. The empty set

<!-- PAGE 129 -->

[Source: PDF page 129]

### Exercise 2.5

Give informal descriptions and state diagrams of pushdown automata for the languages in Exercise 2.4.

### Exercise 2.6

Give context-free grammars generating the following languages. Sa. The set of strings over the alphabet {a,b} with more a’s than b’s

b. The complement of the language {a”b"| n > 0} Sc. {witx| w™ is a substring of x for w,a € {0,1}*}

d. {xi#r2#---#2%| k > 1, each x, € {a,b}", and for some iand j, 7, = 2°} A2,7 Give informal English descriptions of PDAs for the languages in Exercise 2.6.

### Exercise 2.8

Show that the string the girl touches the boy with the flower has two

different leftmost derivations in grammar G'z on page 101. Describe in English the two different meanings of this sentence.

### Exercise 2.9

Give a context-free grammar that generates the language

A= {a'b’c*|i = j or j = k where i, j,k > O}.

Is your grammar ambiguous? Why or why not?

### Exercise 2.10

Give an informal description of a pushdown automaton that recognizes the language A in Exercise 2.9.

### Exercise 2.11

Convert the CFG G4 given in Exercise 2.1 to an equivalent PDA, using the procedure given in Theorem 2.20.

### Exercise 2.12

Convert the CFG G given in Exercise 2.3 to an equivalent PDA, using the procedure

given in Theorem 2.20.

### Exercise 2.13

Let G = (V,%, R,S) be the following grammar. V = {S,7T,U}; Σ = {0, #}; and

R is the set of rules:

S > TT | U

[OCR uncertain: T > oT |To|#]

U — 0u00 | #

a. Describe L(G) in English.

b. Prove that L(G) is not regular.

### Exercise 2.14

Convert the following CFG into an equivalent CFG in Chomsky normal form,

using the procedure given in Theorem 2.9.

A— BAB|Ble

[OCR uncertain: B- 00\eé]

### Exercise 2.15

Give a counterexample to show that the following construction fails to prove that

the class of context-free languages is closed under star. Let A be a CFL that is generated by the CFG G = (V,X, R,S). Add the new rule S —+ SS and call the resulting grammar G". This grammar is supposed to generate A*.

### Exercise 2.16

Show that the class of context-free languages is closed under the regular operations,

union, concatenation, and star.

### Exercise 2.17

Use the results of Problem 2.16 to give another proof that every regular language is

context free, by showing how to convert a regular expression directly to an equivalent context-free grammar.

<!-- PAGE 130 -->

[Source: PDF page 130]

## Problems

### Problem 2.18

a. Let C be a context-free language and FR be a regular language. Prove that

the language C’M R is context free.

b. Use part (a) to show that the language A = {w| w € {a,b,c}* and contains

equal numbers of a’s, b’s, and c’s} is not a CFL.

### Problem 2.19

Let CFG G be

[OCR uncertain: So aSblbY |Ya]

Y > bY |aY Je

Give a simple description of L(G) in English. Use that description to give a CFG for L(G), the complement of L(G).

### Problem 2.20

Let A/B = {w| wa € A for some x € B}. Show that, if A is context free and B is

regular, then A/B is context free.

### Problem 2.21

Let Σ = {a,b}. Give a CFG generating the language of strings with twice as many

a’s as b's. Prove that your grammar is correct.

### Problem 2.22

[OCR uncertain: Let C = {x#y| 2, y € {0,1}* and 2 4 y}. Show that C is a context-free language.]

### Problem 2.23

Let D = {xylx,y € {0,1}* and |z| = |y| but « 4 y}. Show that D is a context-free

language.

### Problem 2.24

Let FE = {a’b’| i A j and 21 # 7}. Show that F is a context-free language.

### Problem 2.25

For any language A, let SUFFIX(A) = {v| uv € A for some string wu}. Show that

the class of context-free languages is closed under the SUFFIX operation.

### Problem 2.26

Show that, if G is a CFG in Chomsky normal form, then for any string w € L(G)

of length n > 1, exactly 2n — 1 steps are required for any derivation of w.

### Problem 2.27

Let G = (V,», R, (STM'T)) be the following grammar.

(STMT) — (ASSIGN) | (IF-THEN) | (IF-THLEN-ELSF)

(IF-THEN) — if condition then (STM'l)

(IF-THEN-ELSE) — if condition then (STMT) else (STMT)

(ASSIGN) — a:=1

& = {if, condition, then, else,a:=1}.

[OCR uncertain: V = {(STM1), (IF-THEN), (LF-THEN-ELSF), (ASSIGN) }]

G is a natural-looking grammar for a fragment of a programming language, but G is ambiguous.

a. Show that G is ambiguous.

b. Give a new unambiguous grammar for the same language.

### Problem 2.28

Give unambiguous CFGs for the following languages.

a. {win every prefix of w the number of a’s is at least the number of b’s}

b.  {w]| the number of a’s and b’s in w are equal}

c. {w| the number of a’s is at least the number of b’s}

### Problem 2.29

Show that the language A in Exercise 2.9 is inherently ambiguous.

<!-- PAGE 131 -->

[Source: PDF page 131]

### Problem 2.30

Use the pumping lemma to show that the following languages are not context free.

a. {0"1"0"1"| n > O} Ab, {0"#0°"#0°"| n > 0} Ac. {w#t| w is a substring of t, where w,t € {a.b}"}

[OCR uncertain: d. {ti#to#---#1,|k > 2, eacht, € {a,b}*, andt, = 1, for some i 4 7}]

### Problem 2.31

Let B be the language of all palindromes over {0.1} containing an equal number of Os and 1s. Show that B is not context free.

### Problem 2.32

Let Σ) = {1,2,3,4} and C = {w € %*| in w, the number of 1s equals the number of 2s, and the number of 3s equals the number of 4s}. Show that C is not context free.

### Problem 2.33

Show that F’ = {a’b’| i = kj for some positive integer k} is not context free.

### Problem 2.34

Consider the language B = L(G), where G is the grammar given in Exercise 2.13. The pumping lemma for context-free languages, Theorem 2.34, states the existence of a pumping length p for B. What is the minimum value of p that works in the pumping lemma? Justify your answer.

### Problem 2.35

Let G be a CFG in Chomsky normal form that contains 6 variables. Show that, if G generates some string with a derivation having at least 2° steps, L(G) is infinite.

### Problem 2.36

Give an example of a language that is not context free but that acts like a CFL in the pumping lemma. Prove that your example works. (See the analogous example for regular languages in Problem 1.54.)

### Problem 2.37

Prove the following stronger form of the pumping lemma, wherein both pieces v and y must be nonempty when the string s is broken up.

If A is a context-free language, then there is a number k where, if s is any string in A of length at least k, then s may be divided into five pieces, s = uvaxyz, satisfying the conditions:

a. foreachi > 0, uv'xy’z € A,

b. v #eandy #e, and

c. |vxy| ≤ k.

A238 Refer to Problem 1.41 for the definition of the perfect shuffle operation. Show that the class of context-free languages is not closed under perfect shuffle.

### Problem 2.39

Refer to Problem 1.42 for the definition of the shuffle operation. Show that the class of context-free languages is not closed under shuffle.

### Problem 2.40

Say that a language is prefix-closed if the prefix of any string in the language is also in the language. Let C’ be an infinite, prefix-closed, context-free language. Show that C contains an infinite regular subset.

### Problem 2.41

[OCR uncertain: Read the definitions of NOPREFIX (A) and NOEX TEND (A) in Problem 1.40.]

a. Show that the class of CFLs is not closed under NOPREFIX operation.

b. Show that the class of CFLs is not closed under NOEX TEND operation.

### Problem 2.42

Let Σ = {1,#} and Y = {w|] w = ti#lo#---#t, for k > 0, each t, € 1*, and t, # t, whenever i 4 j}. Prove that Y is not context free.

<!-- PAGE 132 -->

[Source: PDF page 132]

### Problem 2.43

For strings w and t, write w = ¢t if the symbols of w are a permutation of the symbols of t. In other words, w = ¢ if ¢ and w have the same symbols in the same quantities, but possibly in a different order. For any string w, define SCRAMBLE(w) = {t| t = w}. For any language A, let SCRAMBLE(A) = {i]t € SCRAMBLE(w) for some w € A}.

a. Show that, if Σ = {0,1}, then the SCRAMBLE of a regular language is

context free.

b. What happens in part (a) if Σ contains 3 or more symbols? Prove your

answer.

### Problem 2.44

If A and B are languages, define Ao B = {xyla € Aand y € B and |x| = |y|}. Show that if A and B are regular languages, then Ao B is a CFL.

### Problem 2.45

Let A= {wtw™| w,t € {0,1}* and |u| = |t/}. Prove that A is not a context-free language.

## Selected Solutions

### Solution 2.3

(a) R,X,S5,T; (b) a,b; (c) RB; (d) Three strings in G are ab, ba, and aab; (e) Three strings not in G are a,b, and €;  (f) False; (g) True; (h) False; (i) True; Gj) True; (k) False; (1) True; (m) True; (n) False; (0) L(G) consists of all strings over a and b that are not palindromes.

### Solution 2.4

[OCR uncertain: (a) S + R1iR1IR1IR (d) S > 0/050] 051 | 150]151]

[OCR uncertain: R-oOR|1Rle]

### Solution 2.6

(a) S —-» TaT (c) S 3 TX

[OCR uncertain: T > TT |aTblbTajale T — 0T0|171/#X]

T generates all strings with at least as X > 0X |1X le many a’s as b’s, and S forces an extra a.

### Solution 2.7

(a) The PDA uses its stack to count the number of a’s minus the number of b’s. It enters an accepting state whenever this count is positive. In more detail, it operates as follows. The PDA scans across the input. If it sees a b and its top stack symbol is an a, it pops the stack. Similarly, if it scans an a and its top stack symbol is a b, it pops the stack. In all other cases, it pushes the input symbol onto the stack. After the PDA finishes the input, if a is on top of the stack, it accepts. Otherwise it rejects. (c) The PDA scans across the input string and pushes every symbol it reads until it reads a #. If # is never encountered, it rejects. Then, the PDA skips over part of the input, nondeterministically deciding when to stop skipping. At that point, it compares the next input symbols with the symbols it pops off the stack. At any disagreement, or if the input finishes while the stack is nonempty, this branch of the computation rejects. If the stack becomes empty, the machine reads the rest of the input and accepts.

<!-- PAGE 133 -->

[Source: PDF page 133]

### Solution 2.8

Here is one derivation:

(SENTENCE) = (NOUN-PHRASF)(VERB-PHRASF) => (CMPLX-NOUN) (VERB-PHRASE) => (CMPLX-NOUN) (CMPLX-VERB) (PREP-PHRASF) => (ARTICLE) (NOUN) (CMPLX-VERB) (PREP-PHRASE) => The boy (VERB)(NOUN-PHRASE)(PREP-PHRASE) => The boy (VERB) (NOUN-PHRASE) (PREP)(CMPLX-NOUN) => The boy touches (NOUN-PHRASF) (PREP)(CMPLX-NOUN) => The boy touches (CMPLX-NOUN) (PREP) (CMPLX-NOUN) => The boy touches (ARTICLE) (NOUN) (PREP)(CMPLX-NOUN) => The boy touches the girl with (CMPLX-NOUN) > The boy touches the girl with (ARTICLE)(NOUN) > The boy touches the girl with the flower

Here is another derivation: (SENTENCE) = (NOUN-PHRASE) (VERB-PHRASE) => (CMPLX-NOUN)(VERB-PHRASE) = (ARTICLE) (NOUN) (VERB-PHRASE) => The boy (VERB-PHRASE) => The boy (CMPLX-VERB) => The boy (VERB) (NOUN-PHRASF) > The boy touches (NOUN-PHRASE) => The boy touches (CMPLX-NOUN)(PREP-PHRASE) => The boy touches (ARTICLE) (NOUN) (PREP-PHRASE) => The boy touches the girl (PRFP-PHRASF) > The boy touches the girl (PREP)(CMPLX-NOUN) => The boy touches the girl with (CMPLX-NOUN) => The boy touches the girl with (ARTICLE)(NOUN) > The boy touches the girl with the flower

Each of these derivations corresponds to a different English meaning. In the first derivation, the sentence means that the boy used the flower to touch the girl. In the second derivation, the girl is holding the flower when the boy touches her.

### Solution 2.18

(a) Let C be a context-free language and R be a regular language. Let P be the

PDA that recognizes C’, and D be the DFA that recognizes R. If @ is the set of states of P and Q’ is the set of states of D, we construct a PDA P’ that recognizes CM R with the set of states Q x Q’. P’ will do what P does and also keep track of the states of D. It accepts a string w if and only if it stops at a state g € Fp x Fp, where F'p is the set of accept states of P and Fp is the set of accept states of D. Since C/N Ris recognized by P’, it is context free. (b) Let FR be the regular language a*b*c*. If A were a CFL then AN R would be a CFL by part (a). However, AM R= {a"b"c"| nm > O}, and Example 2.36 proves that AM Ris not context free. Thus A is nota CFL.

### Solution 2.30

(b) Let B = {0"#0°"#0°"| n > O}. Let p be the pumping length given by the

pumping lemma. Let s = 0?#07?#0°. We show that s = uvayz cannot be pumped.

Neither v nor y can contain #, otherwise xv’wy*z contains more than two #s. Therefore, if we divide s into three segments by #’s: 0”, 07”, and 0°”, at least one of the segments is not contained within either » or y. Hence rv?wy’z is not in B because the 1 : 2: 3 length ratio of the segments is not maintained.

<!-- PAGE 134 -->

[Source: PDF page 134]

(c) Let C = {w#t| w is a substring of t, where w.t Σ f{a,b}*}. Let p be the pumping length given by the pumping lemma. Let s = a?b?#a?b”. We show that the string s = wexryz cannot be pumped. Neither v nor y can contain #, otherwise wv’ y°z does not contain # and therefore is not in C. If both v and y are nonempty and occur on the left-hand side of the #, the string uv’ry?z cannot be in C because it is longer on the left-hand side of the #. Similarly, if both strings occur on the right-hand side of the #, the string uv’ ry°z cannot be in C because it is again longer on the left-hand side of the #. If only one of v and y is nonempty (both cannot be nonempty), treat them as if both occurred on the same side o the # as above. The only remaining case is where both v and y are nonempty and straddle the #. But then v consists of b’s and y consists of a’s because of the third pumping lemma condition |vry| < p. Hence, uu?ry?z contains more b’s on the left-hand side of the #, so it cannot be a member of C.

### Solution 2.38

Let A be the language {0"1"| k > 0} and let B be the language {a*b**| k > O}.

The perfect shuffle of A and #B is the language C = {(0a)*(ob)*(1b)?*| & > O}. Languages A and B are easily seen to be CFLs, but C is not a CFL, as follows. If C were a CFL, let p be the pumping length given by the pumping lemma, and let s be the string (0a)?(0b)*(1b)*”, Because s is longer than p and s € C, we can divide 6 = uvayz satisfying the pumping lemma’s three conditions. Strings in C' contain twice as many ts as a’s. In order for uv?ay?z to have that property, the string vry must contain both 1s and a’s. But that is impossible, because they are separated by 2p symbols yet the third condition says that }uzy| < p. Hence C is not context free.

<!-- END CHAPTER 2 -->

---

# Part Two: Computability Theory

<!-- PAGE 135 -->

[Source: PDF page 135. Part divider.]

---

<!-- PAGE 136 -->

[Source: PDF page 136]

[Blank page: no printed text.]

<!-- BEGIN CHAPTER 3 -->

# Chapter 3: The Church-Turing Thesis

<!-- PAGE 137 -->

[Source: PDF page 137]

So far in our development of the theory of computation we have presented several models of computing devices. Finite automata are good models for devices that have a small amount of memory. Pushdown automata are good models for devices that have an unlimited memory that is usable only in the last in, first out manner of a stack. We have shown that some very simple tasks are beyond the capabilities of these models. Hence they are too restricted to serve as models of general purpose computers.

<!-- BEGIN SECTION 3.1 -->

## Section 3.1: Turing Machines

We turn now to a much more powerful model, first proposed by Alan Turing in 1936, called the Turing machine. Similar to a finite automaton but with an unlimited and unrestricted memory, a Turing machine is a much more accurate model of a general purpose computer. A Turing machine can do everything that a real computer can do. Nonetheless, even a Turing machine cannot solve certain problems. In a very real sense, these problems are beyond the theoretical limits of computation. The Turing machine model uses an infinite tape as its unlimited memory. It has a tape head that can read and write symbols and move around on the tape.

137

<!-- PAGE 138 -->

[Source: PDF page 138]

Initially the tape contains only the input string and is blank everywhere else. If the machine needs to store information, it may write this information on the tape. To read the information that it has written, the machine can move its head back over it. The machine continues computing until it decides to produce an output. The outputs accept and reject are obtained by entering designated accepting and rejecting states. If it doesn’t enter an accepting or a rejecting state, it will go on forever, never halting.

#### Figure 3.1

Caption: Schematic of a Turing machine

[Figure description: A finite control accesses a tape through a read/write head. The tape extends to the right, and the head can move in either direction while reading and replacing symbols.]

The following list summarizes the differences between finite automata and Turing machines.

1. A Turing machine can both write on the tape and read from it.

2. The read—write head can move both to the left and to the right.

3. The tape is infinite.

4. The special states for rejecting and accepting take effect immediately.

Let’s introduce a Turing machine , for testing membership in the language B= {w#wlw € {0,1}*}. We want M, to accept if its input is a member of B and to reject otherwise. To understand Mj, better, put yourself in its place by imagining that you are standing on a mile-long input consisting of millions of characters. Your goal is to determine whether the input is a member of B-—that is, whether the input comprises two identical strings separated by a # symbol. The input is too long for you to remember it all, but you are allowed to move back and forth over the input and make marks on it. The obvious strategy is to zig-zag to the corresponding places on the two sides of the # and determine whether they match. Place marks on the tape to keep track of which places correspond.

We design Md to work in that way. It makes multiple passes over the input string with the read—write head. On each pass it matches one of the characters on each side of the # symbol. To keep track of which symbols have been checked already, Md, crosses off each symbol as it is examined. If it crosses off all the symbols, that means that everything matched successfully, and MM, goes into an accept state. If it discovers a mismatch, it enters a reject state. In summary, M1’s algorithm is as follows.

<!-- PAGE 139 -->

[Source: PDF page 139]

M, = “On input string w:

1. Zig-zag across the tape to corresponding positions on either

side of the # symbol to check whether these positions contain

the same symbol. If they do not, or if no # is found, reject.

Cross off symbols as they are checked to keep track of which

symbols correspond.

2. When all symbols to the left of the # have been crossed off,

check for any remaining symbols to the right of the #. If any

symbols remain, reject; otherwise, accept.”

The following figure contains several snapshots of \4,’s tape while it is computing in stages 2 and 3 when started on input 011000#011000.

#### Figure 3.2

Caption: Snapshots of Turing machine M₁ computing on input 011000#011000

[Figure description: A sequence of tape-and-head snapshots shows M₁ comparing the binary strings on the two sides of #. Matching symbols are replaced by x; after all pairs match, the displayed computation accepts.]

This description of Turing machine ‘4, sketches the way it functions but does not give all its details. We can describe Turing machines in complete detail by giving formal descriptions analogous to those introduced for finite and pushdown automata. The formal descriptions specify each of the parts of the formal definition of the Turing machine model to be presented shortly. In actuality we almost never give formal descriptions of Turing machines because they tend to be very big.

### Subsection: Formal Definition Of A Turing Machine

The heart of the definition of a Turing machine is the transition function 6 because it tells us how the machine gets from one step to the next. For a Turing machine, 6 takes the form: Q xT —> Q xI x {L, R}. That is, when the machine

<!-- PAGE 140 -->

[Source: PDF page 140]

is in a certain state g and the head is over a tape square containing a symbol a, and if 6(g,a) = (r,b,L), the machine writes the symbol } replacing the a, and goes to state r. The third component is either L or R and indicates whether the head moves to the left or right after writing. In this case the L indicates a move to the left.

#### Definition 3.3

A Turing machine is a 7-tuple, (Q, Σ, Γ, δ, q₀, q_accept, q_reject), where Q, Σ, Γ are all finite sets and

1. Q is the set of states,
2. Σ is the input alphabet not containing the blank symbol ␣,
3. Γ is the tape alphabet, where ␣ ∈ Γ and Σ ⊆ Γ,
4. δ: Q × Γ → Q × Γ × {L, R} is the transition function,
5. q₀ ∈ Q is the start state,
6. q_accept ∈ Q is the accept state, and
7. q_reject ∈ Q is the reject state, where q_reject ≠ q_accept.

[Transcription note: ␣ represents the source's blank-tape symbol.]

A Turing machine M = (Q, Σ, 1, 4, qo, Gaccepts Yreject) Computes as follows. Initially M receives its input w = wiw)...w, € &* on the leftmost n squares of the tape, and the rest of the tape is blank (ie., filled with blank symbols). The head starts on the leftmost square of the tape. Note that Σ does not contain the blank symbol, so the first blank appearing on the tape marks the end of the input. Once M has started, the computation proceeds according to the rules described by the transition function. If A ever tries to move its head to the left off the left-hand end of the tape, the head stays in the same place for that move, even though the transition function indicates L. The computation continues until it enters either the accept or reject states at which point it halts. If neither occurs, M goes on forever. As a Turing machine computes, changes occur in the current state, the current tape contents, and the current head location. A setting of these three items is called a configuration of the Turing machine. Configurations often are represented in a special way. For a state g and two strings u and v over the tape alphabet [ we write u qv for the configuration where the current state is q, the current tape contents is uv, and the current head location is the first symbol of v. The tape contains only blanks following the last symbol of v. For example, 10119701111 represents the configuration when the tape is 101101111, the current state is g7, and the head is currently on the second 0. The following figure depicts a Turing machine with that configuration.

<!-- PAGE 141 -->

[Source: PDF page 141]

#### Figure 3.4

Caption: A Turing machine with configuration 1011q₇01111

[Figure description: The tape contains 101101111, the current state is q₇, and the head scans the second 0. The state name is inserted immediately before the scanned tape symbol in configuration notation.]

Here we formalize our intuitive understanding of the way that a Turing machine computes. Say that configuration C; yields configuration C, if the Turing machine can legally go from C) to C2 in a single step. We define this notion formally as follows.

Suppose that we have a, }, and c in T, as well as u and v in I and states q; and q;. In that case wa q, bv and uq; acu are two configurations. Say that

[OCR uncertain: uag bv yields ug; acv]

if in the transition function 6(q,;,b) = (q;,¢,L). That handles the case where the Turing machine moves leftward. For a rightward move, say that

[OCR uncertain: uag, bv yields  uacq,;v]

if 5(qi, 6) = (qj, ¢, R). Special cases occur when the head is at one of the ends of the configuration. For the left-hand end, the configuration gq; bu yields q,; cv if the transition is leftmoving (because we prevent the machine from going off the left-hand end of the tape), and it yields cq,;v for the right-moving transition. For the right-hand end, the configuration ua gq; is equivalent to uag;u because we assume that blanks follow the part of the tape represented in the configuration. Thus we can handle this case as before, with the head no longer at the right-hand end. The start configuration of M on input w is the configuration go w, which indicates that the machine is in the start state gq with its head at the leftmost position on the tape. In an accepting configuration the state of the configuration iS daccept- In a rejecting configuration the state of the configuration is Greject- Accepting and rejecting configurations are halting configurations and do not yield further configurations. Because the machine is defined to halt when in the States Gaccept AN rejects We equivalently could have defined the transition function to have the more complicated form 6: Q’ x T—+Q x I x {L, R}, where Q’ is Q without daccept 20d rejects A Turing machine M accepts input w if a sequence of configurations C, Co, ..., Cy exists, where

1. C; is the start configuration of M on input w,

2. each C; yields C41, and

3. Cy is an accepting configuration.

<!-- PAGE 142 -->

[Source: PDF page 142]

The collection of strings that Af accepts is the language of M, or the language recognized by M, denoted L(M).

#### Definition 3.5

Call a language Turing-recognizable if some Turing machine recognizes it.¹

When we start a Turing machine on an input, three outcomes are possible. The machine may accept, reject, or loop. By loop we mean that the machine simply does not halt. Looping may entail any simple or complex behavior that never leads to a halting state.

A Turing machine M can fail to accept an input by entering the Greject state and rejecting, or by looping. Sometimes distinguishing a machine that is looping from one that is merely taking a long time is difficult. For this reason we prefer Turing machines that halt on all inputs; such machines never loop. These machines are called deciders because they always make a decision to accept or reject. A decider that recognizes some language also is said to decide that language.

#### Definition 3.6

Call a language Turing-decidable or simply decidable if some Turing machine decides it.²

Next, we give examples of decidable languages. Every decidable language is Turing-recognizable. We present examples of languages that are Turingrecognizable but not decidable after we develop a technique for proving undecidability in Chapter 4.

### Subsection: Examples Of Turing Machines

As we did for finite and pushdown automata, we can formally describe a particular Turing machine by specifying each of its seven parts. However, going to that level of detail can be cumbersome for all but the tiniest Turing machines. Accordingly, we won’t spend much time giving such descriptions. Mostly we

'Tt is called a recursively enumerable language in some other textbooks. “It is called a recursive language in some other textbooks.

<!-- PAGE 143 -->

[Source: PDF page 143]

will give only higher level descriptions because they are precise enough for our purposes and are much easier to understand. Nevertheless, it is important to remember that every higher level description is actually just shorthand for its formal counterpart. With patience and care we could describe any of the Turing machines in this book in complete formal detail.

To help you make the connection between the formal descriptions and the higher level descriptions, we give state diagrams in the next two examples. You may skip over them if you already feel comfortable with this connection.

#### Example 3.7

Here we describe a Turing machine (TM) Mz that decides A = {02" | n > 0}, the language consisting of all strings of 0s whose length is a power of 2.

Mp2 = “On input string w:

1. Sweep left to right across the tape, crossing off every other 0.

2. Ifin stage 1 the tape contained a single 0, accept.

3. Ifin stage 1 the tape contained more than a single 0 and the

number of Os was odd, reject.

4. Return the head to the left-hand end of the tape.

5. Go to stage 1.”

Each iteration of stage 1 cuts the number of 0s in half. As the machine sweeps across the tape in stage 1, it keeps track of whether the number of 0s seen is even or odd. If that number is odd and greater than 1, the original number of 0s in the input could not have been a power of 2. Therefore the machine rejects in this instance. However, if the number of 0s seen is 1, the original number must have been a power of 2. So in this case the machine accepts. Now we give the formal description of Mz = (Q, Σ, 1,0, q1, Gaccepts Greject):

[OCR uncertain: Σ Q = {1, 42, 93: U4, 5: Aaccepts Freject }>]

* Σ = {0}, and

[OCR uncertain: °T = {0,xu}.]

* We describe 6 with a state diagram (see Figure 3.8).

* The start, accept, and reject states are 41, Gaccept, ANd Greject:

<!-- PAGE 144 -->

[Source: PDF page 144]

#### Figure 3.8

Caption: State diagram for Turing machine M₂

[Figure description: A Turing-machine state diagram implements the repeated-crossing-off algorithm for deciding whether a unary input has length a power of 2. Transition labels indicate the read symbol, replacement symbol, and head direction.]

In this state diagram, the label 0—u,R appears on the transition from q, to gq. This label signifies that, when in state g; with the head reading 0, the machine goes to state go, writes u, and moves the head to the right. In other words, 6(q1,0) = (g2,u,R). For clarity we use the shorthand 0—R in the transition from gg to qa, to mean that the machine moves to the right when reading 0 in state q3 but doesn’t alter the tape, so 6(q3,0) = (q4,0,R). This machine begins by writing a blank symbol over the leftmost 0 on the tape so that it can find the left-hand end of the tape in stage 4. Whereas we would normally use a more suggestive symbol such as # for the left-hand end delimiter, we use a blank here to keep the tape alphabet, and hence the state diagram, small. Example 3.11 gives another method of finding the left-hand end of the tape. Next we give a sample run of this machine on input 0000. The starting configuration is g,0000. The sequence of configurations the machine enters appears as follows; read down the columns and left to right.

[OCR uncertain: qi 0000 Ugsx0xu UXg5XXuU]

[OCR uncertain: uig2000 gsux0xu LUgG5 XXX]

[OCR uncertain: uxg300 Ug2x0xu Q5UXXXuU]

[OCR uncertain: ux0g40 uxqo0xu LiggXXxXu]

[OCR uncertain: UxO0xg3U UXXG3 Xu UXgoXxXu]

[OCR uncertain: ux0gs XU UXXXq3u UXxXggXku]

[OCR uncertain: uxgsOxuU UXXgs XU UXXXqou]

[OCR uncertain: UXXXUaccept]

<!-- PAGE 145 -->

[Source: PDF page 145]

#### Example 3.9

The following is a formal description of My, = (Q, 2.1.6, 41. daccept: Greject )» the Turing machine that we informally described (page 139) for deciding the language B = {wtw| w € {0,1}*}.

[OCR uncertain: "Q= {n, ++ +5914; Gaccept; Aroject }5]

Σ Y= {0,1,#}, andT = {0,1,#,x,u}.

* We describe 6 with a state diagram (see the following figure).

* The start, accept, and reject states are q1, accept» ANd Greject:

#### Figure 3.10

Caption: State diagram for Turing machine M₁

[Figure description: The state diagram implements matching the two halves of w#w. Branches remember whether a 0 or a 1 was marked, scan across # to check the matching symbol, and return left to process the next unmarked symbol. Omitted transitions lead to rejection.]

In Figure 3.10, which depicts the state diagram of TM Mj, you will find the label 0,1—R on the transition going from q3 to itself. That label means that the machine stays in g3 and moves to the right when it reads a O or a 1 in state q3. It doesn’t change the symbol on the tape.

Stage | is implemented by states g, through q¢, and stage 2 by the remaining states. To simplify the figure, we don’t show the reject state or the transitions going to the reject state. Those transitions occur implicitly whenever a state lacks an outgoing transition for a particular symbol. Thus, because in state gs no outgoing arrow with a # is present, if a # occurs under the head when the machine is in state gs, it goes to state Greject- For completeness, we say that the head moves right in each of these transitions to the reject state.

<!-- PAGE 146 -->

[Source: PDF page 146]

#### Example 3.11

Here, a TM Aly is doing some elementary arithmetic. It decides the language C = {a'bic*|i x 7 =kandi.j,k > 1}.

M3 = “On input string w:

1. Scan the input from left to right to determine whether it is a

member of a*b*c* and reject if it isn’t.

2. Return the head to the left-hand end of the tape.

3. Cross off an a and scan to the right until a b occurs. Shuttle

between the b’s and the c’s, crossing off one of each until all b’s

are gone. [fall c’s have been crossed off and some b’s remain,

reject.

4. Restore the crossed off b’s and repeat stage 3 if there is another

a to cross off. If all a’s have been crossed off, determine whether

all ¢’s also have been crossed off. If yes, accept; otherwise,

reject.”

Let’s examine the four stages of M3 more closely. In stage 1 the machine operates like a finite automaton. No writing is necessary as the head moves from left to right, keeping track by using its states to determine whether the input is in the proper form.

Stage 2 looks equally simple but contains a subtlety. How can the TM find the left-hand end of the input tape? Finding the right-hand end of the input is easy because it is terminated with a blank symbol. But the left-hand end has no terminator initially. One technique that allows the machine to find the lefthand end of the tape is for it to mark the leftmost symbol in some way when the machine starts with its head on that symbol. Then the machine may scan left until it finds the mark when it wants to reset its head to the left-hand end. Example 3.7 illustrated this technique; a blank symbol marks the left-hand end. A trickier method of finding the left-hand end of the tape takes advantage of the way that we defined the Turing machine model. Recall that, if the machine tries to move its head beyond the left-hand end of the tape, it stays in the same place. We can use this feature to make a left-hand end detector. To detect whether the head is sitting on the left-hand end the machine can write a special symbol over the current position, while recording the symbol that it replaced in the control. Then it can attempt to move the head to the left. If it is still over the special symbol, the leftward move didn’t succeed, and thus the head must have been at the left-hand end. If instead it is over a different symbol, some symbols remained to the left of that position on the tape. Before going farther, the machine must be sure to restore the changed symbol to the original. Stages 3 and 4 have straightforward implementations and use several states each.

<!-- PAGE 147 -->

[Source: PDF page 147]

#### Example 3.12

Here, a TM M, is solving what is called the element distinctness problem. It is given a list of strings over {0,1} separated by #s and its job is to accept if all the strings are different. The language is

[OCR uncertain: Bi = {#a)#aot---#ay| each x; € {0,1}* and 2; 4 x, for each i # jf}.]

Machine MM, works by comparing 71 with x2 through 2), then by comparing x2 with 23 through x, and so on. An informal description of the TM Md, deciding this language follows.

AM, = “On input w:

1. Place a mark on top of the leftmost tape symbol. If that symbol

was a blank, accept. If that symbol was a #, continue with the

next stage. Otherwise, reject.

2. Scan right to the next # and place a second mark on top of it. If

no # is encountered before a blank symbol, only x, was present,

so accept.

3. By zig-zagging, compare the two strings to the right of the

marked #s. If they are equal, reject.

4. Move the rightmost of the two marks to the next # symbol to

the right. If no # symbol is encountered before a blank symbol, move the leftmost mark to the next # to its right and the

rightmost mark to the # after that. This time, if no # is available

for the rightmost mark, all the strings have been compared, so

accept.

5. Go to Stage 3.”

This machine illustrates the technique of marking tape symbols. In stage 2, the machine places a mark above a symbol, # in this case. In the actual implementation, the machine has two different symbols, # and #, in its tape alphabet. Saying that the machine places a mark above a # means that the machine writes the symbol # at that location. Removing the mark means that the machine writes the symbol without the dot. In general we may want to place marks over various symbols on the tape. To do so we merely include versions of all these tape symbols with dots in the tape alphabet.

We conclude from the preceding examples that the described languages A, B,C, and E are decidable. All decidable languages are Turing-recognizable, so these languages are also Turing-recognizable. Demonstrating a language that is Turing-recognizable but not decidable is more difficult, which we do in Chapter 4.

<!-- PAGE 148 -->

[Source: PDF page 148]

<!-- END SECTION 3.1 -->

<!-- BEGIN SECTION 3.2 -->

## Section 3.2: Variants of Turing Machines

Alternative definitions of Turing machines abound, including versions with multiple tapes or with nondeterminism. They are called variants of the Turing machine model. The original model and its reasonable variants all have the saine power—they recognize the same class of languages. In this section we describe some of these variants and the proofs of equivalence in power. We call this invariance to certain changes in the definition robustness. Both finite automata and pushdown automata are somewhat robust models, but Turing machines have an astonishing degree of robustness.

To illustrate the robustness of the Turing machine model let’s vary the type of transition function permitted. In our definition, the transition function forces the head to move to the left or right after each step; the head may not simply stay put. Suppose that we had allowed the Turing machine the ability to stay put. The transition function would then have the form 6: Q@xT—>QxITx {L, R, S$}. Might this feature allow Turing machines to recognize additional languages, thus adding to the power of the model? Of course not, because we can convert any TM with the “stay put” feature to one that does not have it. We do so by replacing each stay put transition with two transitions, one that moves to the right and the second back to the left. This small example contains the key to showing the equivalence of TM variants. To show that two models are equivalent we simply need to show that we can simulate one by the other.

### Subsection: Multitape Turing Machines

A multitape Turing machine is like an ordinary Turing machine with several tapes. Each tape has its own head for reading and writing. Initially the input appears on tape 1, and the others start out blank. The transition function is changed to allow for reading, writing, and moving the heads on some or all of the tapes simultaneously. Formally, it is

[OCR uncertain: 6:QxT*k—QxIT* x {L,R,$}*,]

where k: is the number of tapes. The expression

[OCR uncertain: 3(qi, 1, ---,@%) = (qj,01, ---, 0%, L,R,...,L)]

means that, if the machine is in state g, and heads | through & are reading symbols a; through a;, the machine goes to state gj, writes symbols 6; through b,, and directs each head to move left or right, or to stay put, as specified. Multitape Turing machines appear to be more powerful than ordinary Turing machines, but we can show that they are equivalent in power. Recall that two machines are equivalent if they recognize the same language.

<!-- PAGE 149 -->

[Source: PDF page 149]

#### Theorem 3.13

Every multitape Turing machine has an equivalent single-tape Turing machine.

PROOF We show how to convert a multitape TM AZ to an equivalent singletape TM S. The key idea is to show how to simulate M with S.

Say that M has k tapes. Then S$ simulates the effect of & tapes by storing their information on its single tape. It uses the new symbol # as a delimiter to separate the contents of the different tapes. In addition to the contents of these tapes, S must keep track of the locations of the heads. It does so by writing a tape symbol with a dot above it to mark the place where the head on that tape would be. Think of these as “virtual” tapes and heads. As before, the “dotted” tape symbols are simply new symbols that have been added to the tape alphabet. The following figure illustrates how one tape can be used to represent three tapes.

#### Figure 3.14

Caption: Representing three tapes with one

[Figure description: Three virtual tapes and their head positions are encoded on one physical tape. Delimiter symbols # separate tape segments; marked versions of symbols record the virtual head locations.]

[OCR uncertain: S = “On input w= wy +--+ wy:]

1. First S puts its tape into the format that represents all k tapes

of M. The formatted tape contains

[OCR uncertain: es e es]

[OCR uncertain: #wyWe +--+ Wy #utu#t --- #]

2. To simulate a single move, S scans its tape from the first #,

which marks the left-hand end, to the (k + 1)st #, which marks

the right-hand end, in order to determine the symbols under

the virtual heads. Then S makes a second pass to update the

tapes according to the way that A/’s transition function dictates.

3. Ifatany point S moves one of the virtual heads to the right onto

a #, this action signifies that WW has moved the corresponding

head onto the previously unread blank portion of that tape. So

S' writes a blank symbol on this tape cell and shifts the tape

contents, from this cell until the rightmost #, one unit to the

tight. Then it continues the simulation as before.”

<!-- PAGE 150 -->

[Source: PDF page 150]

#### Corollary 3.15

A language is Turing-recognizable if and only if some multitape Turing machine recognizes it.

PROOF A Turing-recognizable language is recognized by an ordinary (singletape) Turing machine, which is a special case of a multitape Turing machine. That proves one direction of this corollary. The other direction follows from Theorem 3.13.

### Subsection: Nondeterministic Turing Machines

A nondeterministic Turing machine is defined in the expected way. At any point in a computation the machine may proceed according to several possibilities. The transition function for a nondeterministic Turing machine has the form

6:QxT—-P(Q xT x {L, R}).

The computation of a nondeterministic Turing machine is a tree whose branches correspond to different possibilities for the machine. If some branch of the computation leads to the accept state, the machine accepts its input. If you feel the need to review nondeterminism, turn to Section 1.2 (page 47). Now we show that nondeterminism does not affect the power of the Turing machine model.

#### Theorem 3.16

Every nondeterministic Turing machine has an equivalent deterministic Turing machine.

PROOF IDEA Wecan simulate any nondeterministic TM N with a deterministic TM D. The idea behind the simulation is to have D try all possible branches of N’s nondeterministic computation. If D ever finds the accept state on one of these branches, D accepts. Otherwise, D’s simulation will not terminate. We view N’s computation on an input w as a tree. Each branch of the tree represents one of the branches of the nondeterminism. Each node of the tree is a configuration of N. The root of the tree is the start configuration. The TM D searches this tree for an accepting configuration. Conducting this search carefully is crucial lest D fail to visit the entire tree. A tempting, though bad, idea is to have D explore the tree by using depth-first search. The depth-first search strategy goes all the way down one branch before backing up to explore other branches. If D were to explore the tree in this manner, D could go forever down one infinite branch and miss an accepting configuration on some other branch. Hence we design D to explore the tree by using breadth first search instead. This strategy explores all branches to the same depth before going on to explore any branch to the next depth. This method guarantees that D will visit every node in the tree until it encounters an accepting configuration.

<!-- PAGE 151 -->

[Source: PDF page 151]

PROOF The simulating deterministic TM D has three tapes. By Theorem 3.13 this arrangement is equivalent to having a single tape. The machine D uses its three tapes in a particular way, as illustrated in the following figure. Tape 1 always contains the input string and is never altered. Tape 2 maintains a copy of N’s tape on some branch of its nondeterministic computation. “Tape 3 keeps track of D’s location in N’s nondeterministic computation tree.

#### Figure 3.17

Caption: Deterministic TM D simulating nondeterministic TM N

[Figure description: The simulating deterministic machine has three tapes: an unchanged input tape, a tape simulating one branch of N, and an address tape recording a path in N's computation tree.]

Let’s first consider the data representation on tape 3. Every node in the tree can have at most b children, where 6 is the size of the largest set of possible choices given by V’s transition function. To every node in the tree we assign an address that is a string over the alphabet Σ, = {1,2, ...,b}. We assign the address 231 to the node we arrive at by starting at the root, going to its 2nd child, going to that node’s 3rd child, and finally going to that node’s Ist child. Each symbol in the string tells us which choice to make next when simulating a step in one branch in N’s nondeterministic computation. Sometimes a symbol may not correspond to any choice if too few choices are available for a configuration. In that case the address is invalid and doesn’t correspond to any node. Tape 3 contains a string over X). It represents the branch of N’s computation from the root to the node addressed by that string, unless the address is invalid. The empty string is the address of the root of the tree. Now we are ready to describe D.

1. Initially tape 1 contains the input w, and tapes 2 and 3 are empty.

2. Copy tape | to tape 2.

3. Use tape 2 to simulate N with input w on one branch of its nondeterministic computation. Before each step of N consult the next symbol on tape 3 to determine which choice to make among those allowed by N’s transition function. If no more symbols remain on tape 3 or if this nondeterministic choice is invalid, abort this branch by going to stage 4. Also go to stage 4 if a rejecting configuration is encountered. If an accepting configuration is encountered, accept the input.

4. Replace the string on tape 3 with the lexicographically next string. Simulate the next branch of N’s computation by going to stage 2.

<!-- PAGE 152 -->

[Source: PDF page 152]

#### Corollary 3.18

A language is Turing-recognizable if and only if some nondeterministic Turing machine recognizes it.

PROOF Any deterministic TM is automatically a nondeterministic TM, and so one direction of this theorem follows immediately. The other direction follows from Theorem 3.16.

We can modify the proof of Theorem 3.16 so that if N always halts on all branches of its computation, D will always halt. We call a nondeterministic Turing machine a decider if all branches halt on al] inputs. Exercise 3.3 asks you to modify the proof in this way to obtain the following corollary to Theorem 3.16.

#### Corollary 3.19

A language is decidable if and only if some nondeterministic Turing machine decides it.

### Subsection: Enumerators

As we mentioned earlier, some people use the term recursively enumerable language for Turing-recognizable language. That term originates from a type of Turing machine variant called an enumerator. Loosely defined, an enumerator is a Turing machine with an attached printer. The Turing machine can use that printer as an output device to print strings. Every time the Turing machine wants to add a string to the list, it sends the string to the printer. Exercise 3.4 asks you to give a formal definition of an enumerator. The following figure depicts a schematic of this model.

#### Figure 3.20

Caption: Schematic of an enumerator

[Figure description: A finite control and work tape are connected to a printer. The machine prints strings of the language one after another; strings such as aa, baba, and abba illustrate its output.]

<!-- PAGE 153 -->

[Source: PDF page 153]

An enumerator F starts with a blank input tape. If the enumerator doesn’t halt, it may print an infinite list of strings. The language enumerated by E is the collection of all the strings that it eventually prints out. Moreover, E may generate the strings of the language in any order, possibly with repetitions. Now we are ready to develop the connection between enumerators and Turingrecognizable languages.

#### Theorem 3.21

A language is Turing-recognizable if and only if some enumerator enumerates it.

PROOF First we show that if we have an enumerator /& that enumerates a language A, a TM M recognizes A. The TM M works in the following way.

[OCR uncertain: M = “On input w:]

1. Run £. Every time that & outputs a string, compare it with w.

2. If w ever appears in the output of FE, accept.”

Clearly, Af accepts those strings that appear on F’s list. Now we do the other direction. If TM M recognizes a language A, we can construct the following enumerator F for A. Say that 51, s2,83,... is a list of all possible strings in &*.

E = “Ignore the input.

1. Repeat the following for 7 = 1, 2,3,...

2. Run M fori steps on each input, $1, $2, ..., 3:.

3.  [fany computations accept, print out the corresponding s;.”

If M accepts a particular string s, eventually it will appear on the list generated by E£. In fact, it will appear on the list infinitely many times because Σ runs from the beginning on each string for each repetition of step 1. This procedure gives the effect of running M in parallel on all possible input strings.

### Subsection: Equivalence With Other Models

So far we have presented several variants of the Turing machine model and have shown them to be equivalent in power. Many other models of general purpose computation have been proposed. Some of these models are very much like Turing machines, but others are quite different. All share the essential feature of Turing machines—namely, unrestricted access to unlimited memory— distinguishing them from weaker models such as finite automata and pushdown automata. Remarkably, a models with that feature turn out to be equivalent in power, so long as they satisfy reasonable requirements.?

3For example, one requirement is the ability to perform only a finite amount of work in a single step.

<!-- PAGE 154 -->

[Source: PDF page 154]

To understand this phenomenon consider the analogous situation for programming languages. Many, such as Pascal and LISP, look quite different from one another in style and structure. Can some algorithm be programmed in one of them and not the others? Of course not—we can compile LISP into Pascal and Pascal into LISP, which means that the two languages describe exactly the same class of algorithms. So do al] other reasonable programming languages. The widespread equivalence of computational models holds for precisely the same reason. Any two computational models that satisfy certain reasonable requirements can simulate one another and hence are equivalent in power.

This equivalence phenomenon has an important philosophical corollary. Even though we can imagine many different computational models, the class of algorithms that they describe remains the same. Whereas each individual computational model has a certain arbitrariness to its definition, the underlying class of algorithms that it describes is natural, because the other models arrive at the same, unique class. This phenomenon has had profound implications for mathematics, as we show in the next section.

<!-- END SECTION 3.2 -->

<!-- BEGIN SECTION 3.3 -->

## Section 3.3: The Definition of Algorithm

Informally speaking, an algorithm is a collection of simple instructions for carrying out some task. Commonplace in everyday life, algorithms sometimes are called procedures or recipes. Algorithms also play an important role in mathematics. Ancient mathematical literature contains descriptions of algorithms for a variety of tasks, such as finding prime numbers and greatest common divisors. In contemporary mathematics algorithms abound.

Even though algorithms have had a long history in mathematics, the notion of algorithm itself was not defined precisely until the twentieth century. Before that, mathematicians had an intuitive notion of what algorithms were, and relied upon that notion when using and describing them. But that intuitive notion was insufficient for gaining a deeper understanding of algorithms. The following story relates how the precise definition of algorithm was crucial to one important mathematical problem.

### Subsection: Hilbert’S Problems

In 1900, mathematician David Hilbert delivered a now-famous address at the International Congress of Mathematicians in Paris. In his lecture, he identified twenty-three mathematical problems and posed them as a challenge for the coming century. The tenth problem on his list concerned algorithms. Before describing that problem, let’s briefly discuss polynomials. A polynomial is a sum of terms, where each term is a product of certain variables and a

<!-- PAGE 155 -->

[Source: PDF page 155]

constant called a coefficient. For example,

[OCR uncertain: 6-r-n-n-y 2-2 = br yz”]

is a term with coefficient 6, and

6x3 yz? + 8ry? — x3 ~ 10

is a polynomial with four terms over the variables x, y, and z. For this discussion, we consider only coefficients that are integers. A root of a polynomial is an assignment of values to its variables so that the value of the polynomial is 0. This polynomial has a root at x = 5, y = 3, and z = 0. This root is an integral root because all the variables are assigned integer values. Some polynomials have an integral root and some do not. Hilbert’s tenth problem was to devise an algorithm that tests whether a polynomial has an integral root. He did not use the term a/gorithm but rather “a process according to which it can be determined by a finite number of operations.”* Interestingly, in the way he phrased this problem, Hilbert explicitly asked that an algorithm be “devised.” Thus he apparently assumed that such an algorithm must exist—someone need only find it. As we now know, no algorithm exists for this task; it is algorithmically unsolvable. For mathematicians of that period to come to this conclusion with their intuitive concept of algorithm would have been virtually impossible. The intuitive concept may have been adequate for giving algorithms for certain tasks, but it was useless for showing that no algorithm exists for a particular task. Proving that an algorithm does not exist requires having a clear definition of algorithm. Progress on the tenth problem had to wait for that definition. The definition came in the 1936 papers of Alonzo Church and Alan Turing. Church used a notational system called the A-calculus to define algorithms. Turing did it with his “machines.” These two definitions were shown to be equivalent. This connection between the informal notion of algorithm and the precise definition has come to be called the Church-Iuring thesis. The Church-Turing thesis provides the definition of algorithm necessary to resolve Hilbert’s tenth problem. In 1970, Yuri Matijasevic, building on work of Martin Davis, Hilary Putnam, and Julia Robinson, showed that no algorithm exists for testing whether a polynomial has integral roots. In Chapter 4 we develop the techniques that form the basis for proving that this and other problems are algorithmically unsolvable.

#### Figure 3.22

Caption: The Church-Turing Thesis

[Figure description: An equivalence diagram connects the intuitive notion of algorithms with Turing-machine algorithms. It states the identification made by the Church-Turing thesis.]

+Translated from the original German.

<!-- PAGE 156 -->

[Source: PDF page 156]

Let’s phrase Hilbert’s tenth problem in our terminology. Doing so helps to introduce some themes that we explore in Chapters 4 and 5. Let

D = {p| pis a polynomial with an integral root}.

Hilbert’s tenth problem asks in essence whether the set PD is decidable. The answer is negative. In contrast we can show that D is Turing-recognizable. Before doing so, let’s consider a simpler problem. It is an analog of Hilbert’s tenth problem for polynomials that have only a single variable, such as 42° — 2x? + x — 7. Let

D, = {p| pis a polynomial over x with an integral root}.

Here is a TM Af, that recognizes D,:

M, = “The input is a polynomial p over the variable x.

1. Evaluate p with x set successively to the values 0, 1, —1, 2, —2,

3, —3,... [fat any point the polynomial evaluates to 0, accept.”

If p has an integral root, M4, eventually will find it and accept. If p does not have an integral root, M, will run forever. For the multivariable case, we can present a similar TM M that recognizes D. Here, Mf goes through all possible settings of its variables to integral values.

Both M, and Af are recognizers but not deciders. We can convert Mj, to be a decider for D, because we can calculate bounds within which the roots of a single variable polynomial must lie and restrict the search to these bounds. In Problem 3.21 you are asked to show that the roots of such a polynomial must lie between the values

Cmax

[OCR uncertain: +k—,]

[OCR uncertain: Cl]

where & is the number of terms in the polynomial, cmax is the coefficient with largest absolute value, and ¢; is the coefficient of the highest order term. If a root is not found within these bounds, the machine rejects. Matijasevic’s theorem shows that calculating such bounds for multivariable polynomials is impossible.

### Subsection: Terminology For Describing Turing Machines

We have come to a turning point in the study of the theory of computation. We continue to speak of Turing machines, but our real focus from now on is on algorithms. That is, the Turing machine merely serves as a precise model for the definition of algorithm. We skip over the extensive theory of Turing machines themselves and do not spend much time on the low-level programming of Turing machines. We need only to be comfortable enough with Turing machines to believe that they capture all algorithms. With that in mind, let’s standardize the way we describe Turing machine algorithms. Initially, we ask: What is the right level of detail to give when describing

<!-- PAGE 157 -->

[Source: PDF page 157]

such algorithms? Students commonly ask this question, especially when preparing solutions to exercises and problems. Let’s entertain three possibilities. The first is the formal description that spells out in full the Turing machine’s states, transition function, and so on. Itis the lowest, most detailed, level of description. The second is a higher level of description, called the implementation description, in which we use English prose to describe the way that the Turing machine moves its head and the way that it stores data on its tape. At this level we do not give details of states or transition function. Third is the high-level description, wherein we use English prose to describe an algorithm, ignoring the implementation details. At this level we do not need to mention how the machine manages its tape or head.

In this chapter we have given formal and implementation-level descriptions of various examples of Turing machines. Practice with lower level Turing machine descriptions helps you understand Turing machines and gain confidence in using them. Once you feel confident, high-level descriptions are sufficient.

We now set up a format and notation for describing Turing machines. The input to a Turing machine is always a string. If we want to provide an object other than a string as input, we must first represent that object as a string. Strings can easily represent polynomials, graphs, grammars, automata, and any combination of those objects. A Turing machine may be programmed to decode the representation so that it can be interpreted in the way we intend. Our notation for the encoding of an object O into its representation as a string is (O). If we have several objects O1,O2,...,O%, we denote their encoding into a single string (O1,O2, ...,Ox). The encoding itself can be done in many reasonable ways. It doesn’t matter which one we pick because a Turing machine can always translate one such encoding into another.

In our format, we describe Turing machine algorithms with an indented segment of text within quotes. We break the algorithm into stages, each usually involving many individual steps of the Turing machine’s computation. We indicate the block structure of the algorithm with further indentation. The first line of the algorithm describes the input to the machine. If the input description is simply w, the input is taken to be a string. If the input description is the encoding of an object as in (A), the Turing machine first implicitly tests whether the input properly encodes an object of the desired form and rejects it if it doesn’t.

#### Example 3.23

Let A be the language consisting of all strings representing undirected graphs that are connected. Recall that a graph is connected if every node can be reached from every other node by traveling along the edges of the graph. We write

A= {(G)| G is a connected undirected graph}.

The following is a high-level description of a TM M that decides A.

<!-- PAGE 158 -->

[Source: PDF page 158]

M = “On input (G), the encoding of a graph G:

1. Select the first node of G and mark it.

2. Repeat the following stage until no new nodes are marked:

3. For each node in G, mark it if it is attached by an edge to a

node that is already marked.

4. Scan all the nodes of G to determine whether they all are

marked. If they are, accept; otherwise, reject.”

For additional practice, let’s examine some implementation-level details of Turing machine M. Usually we won't give this level of detail in the future and you won’t need to either, unless specifically requested to do so in an exercise. First, we must understand how (G) encodes the graph G as a string. Consider an encoding that is a list of the nodes of G followed by a list of the edges of G. Each node is a decimal number, and each edge is the pair of decimal] numbers that represent the nodes at the two endpoints of the edge. The following figure depicts this graph and its encoding.

#### Figure 3.24

Caption: A graph G and its encoding ⟨G⟩

[Figure description: A four-node graph is accompanied by the encoding (1,2,3,4)((1,2),(2,3),(3,1),(1,4)). A list of vertices followed by a list of edges represents the graph as a string.]

When M receives the input (G), it first checks to determine whether the input is the proper encoding of some graph. To do so, M scans the tape to be sure that there are two lists and that they are in the proper form. The first list should be a list of distinct decimal numbers, and the second should be a list of pairs of decimal numbers. Then Af checks several things. First, the node list should contain no repetitions, and second, every node appearing on the edge list should also appear on the node list. For the first, we can use the procedure given in Example 3.12 for TM Mz, that checks element distinctness. A similar method works for the second check. If the input passes these checks, it is the encoding of some graph G. This verification completes the input check, and M goes on to stage |. For stage 1, MZ marks the first node with a dot on the leftmost digit. For stage 2, M scans the list of nodes to find an undotted node n, and flags it by marking it differently—say, by underlining the first symbol. Then M scans the list again to find a dotted node nz and underlines it, too.

<!-- PAGE 159 -->

[Source: PDF page 159]

Now M scans the list of edges. For each edge, M7 tests whether the two underlined nodes n; and ng are the ones appearing in that edge. If they are, M dots n,, removes the underlines, and goes on from the beginning of stage 2. If they aren’t, M checks the next edge on the list. If there are no more edges, {1,2} is not an edge of G. Then M moves the underline on nz to the next dotted node and now calls this node nz. It repeats the steps in this paragraph to check, as before, whether the new pair {n1, n2} is an edge. If there are no more dotted nodes, n; is not attached to any dotted nodes. Then M sets the underlines so that 7, is the next undotted node and ng is the first dotted node and repeats the steps in this paragraph. If there are no more undotted nodes, M has not been able to find any new nodes to dot, so it moves on to stage 4. For stage 4, M scans the list of nodes to determine whether all are dotted. If they are, it enters the accept state; otherwise it enters the reject state. This completes the description of TM M.

<!-- END SECTION 3.3 -->

## Exercises

### Exercise 3.1

This exercise concerns TM M2 whose description and state diagram appear in Example 3.7. In each of the parts, give the sequence of configurations that A/2 enters when started on the indicated input string.

a, 0. Ab. 00.

c. 000.

d. 000000.

### Exercise 3.2

This exercise concerns TM 4, whose description and state diagram appear in Ex-

[OCR uncertain: ample 3.9. In each of the parts, give the sequence of configurations that 4; enters when started on the indicated input string. Aa. 41.]

[OCR uncertain: b. 1#1.]

[OCR uncertain: c. 1##1.]

d. 10#11.

e. 10#10.

83.3 Modify the proof of Theorem 3.16 to obtain Corollary 3.19, showing that a language is decidable iff some nondeterministic Turing machine decides it. (You may assume the following theorem about trees. If every node in a tree has finitely many children and every branch of the tree has finitely many nodes, the tree itself has finitely many nodes.)

### Exercise 3.4

Give a formal definition of an enumerator. Consider it to be a type of two-tape

Turing machine that uses its second tape as the printer. Include a definition of the enumerated language.

<!-- PAGE 160 -->

[Source: PDF page 160]

### Exercise 3.5

Examine the formal definition of a Turing machine to answer the following questions, and explain your reasoning.

a. Cana Turing machine ever write the blank symbol u on its tape?

b. Can the tape alphabet I’ be the same as the input alphabet 2?

c. Cana Turing machine’s head ever be in the same location in two successive

steps?

d. Cana Turing machine contain just a single state?

### Exercise 3.6

In Theorem 3.21 we showed that a language is Turing-recognizable iff some enumerator enumerates it. Why didn’t we use the following simpler algorithm for the forward direction of the proof? As before, s1, s2,... is a list of all strings in &*.

E = “Ignore the input.

1. Repeat the following for i = 1,2,3,...

2. Run M on s,.

3. If it accepts, print out s,.”

### Exercise 3.7

Explain why the following is not a description of a legitimate Turing machine.

Mbaa = “The input is a polynomial p over variables x1, ...,rx.

1. Tryall possible settings of x, ...,v to integer values.

2. Evaluate p on all of these settings.

3. Ifany of these settings evaluates to 0, accept; otherwise, reject.”

### Exercise 3.8

Give implementation-level descriptions of Turing machines that decide the following languages over the alphabet {0,1}.

Aa. {w| w contains an equal number of Os and 1s}

b. {w| w contains twice as many 0s as 1s}

c. {w| w does not contain twice as many Os as 1s}

## Problems

### Problem 3.9

Let a k-PDA be a pushdown automaton that has k stacks. Thus a 0-PDA is an NFA and a 1-PDA is a conventional PDA. You already know that 1-PDAs are more powerful (recognize a larger class of languages) than 0-PDAs.

a. Show that 2-PDAs are more powerful than 1-PDAs.

b. Show that 3-PDAs are not more powerful than 2-PDAs.

(Hint: Simulate a Turing machine tape with two stacks.)

### Problem 3.10

Say that a write-once Turing machine is a single-tape TM that can alter each tape square at most once (including the input portion of the tape). Show that this variant Turing machine model is equivalent to the ordinary Turing machine model. (Hint: As a first step consider the case whereby the Turing machine may alter each tape square at most twice. Use lots of tape.)

<!-- PAGE 161 -->

[Source: PDF page 161]

### Problem 3.11

A Turing machine with doubly infinite tape is similar to an ordinary Turing machine, but its tape is infinite to the left as well as to the right. The tape is initially filled with blanks except for the portion that contains the input. Computation is defined as usual except that the head never encounters an end to the tape as it moves leftward. Show that this type of Turing machine recognizes the class of Turing-recognizable languages.

### Problem 3.12

A Turing machine with left reset is similar to an ordinary Turing machine, but the transition function has the form

6:QxT—-@Q xT x {R, RESET}.

If 6(g,a) = (r,b, RESET), when the machine is in state g reading an a, the machine’s head jumps to the left-hand end of the tape after it writes b on the tape and enters state r. Note that these machines do not have the usual ability to move the head one symbol left. Show that Turing machines with left reset recognize the class of Turing-recognizable languages.

### Problem 3.13

A Turing machine with stay put instead of left is similar to an ordinary Turing machine, but the transition function has the form

[OCR uncertain: 6:QxT—-QxTI x {R,S}.]

At each point the machine can move its head right or let it stay in the same position. Show that this Turing machine variant is mot equivalent to the usual version. What class of languages do these machines recognize?

### Problem 3.14

A queue automaton is like a push-down automaton except that the stack is replaced by a queue. A queue is a tape allowing symbols to be written only on the left-hand end and read only at the right-hand end. Each write operation (we’ll call it a push) adds a symbol to the left-hand end of the queue and each read operation (we'll call it a pufl) reads and removes a symbol at the right-hand end. As with a PDA, the input is placed on a separate read-only input tape, and the head on the input tape can move only from left to right. The input tape contains a cell with a blank symbol following the input, so that the end of the input can be detected. A queue automaton accepts its input by entering a special accept state at any time. Show that a language can be recognized by a deterministic queue automaton iff the language is Turing-recognizable.

### Problem 3.15

Show that the collection of decidable languages is closed under the operation of

Sa. union. d. complementation.

b. concatenation. e. intersection.

c. star.

### Problem 3.16

Show that the collection of Turing-recognizable languages is closed under the operation of

Ag. union. c. star.

b. concatenation. d. intersection.

### Problem 3.17

Let B = {{Mi), (Me), ...} be a Turing-recognizable language consisting of TM

descriptions. Show that there is a decidable language C’ consisting of TM descriptions such that every machine described in B has an equivalent machine in C' and vice versa.

<!-- PAGE 162 -->

[Source: PDF page 162]

### Problem 3.18

Show that a language is decidable iff some enumerator enumerates the language in lexicographic order.

### Problem 3.19

Show that every infinite Turing-recognizable language has an infinite decidable subset.

### Problem 3.20

Show that single-tape TMs that cannot write on the portion of the tape containing the input string recognize only regular languages.

### Problem 3.21

Let cyan” + con™ 1 +--+ + ene +en41 bea polynomial with a root at z = po. Let Cmax be the largest absolute value of a c,. Show that

Cm:

|xo| < (n + 1) lea]

[OCR uncertain: 1]

### Problem 3.22

Let A be the language containing only the single string 5, where

{‘ if life never wil] be found on Mars.

1 if life will be found on Mars someday.

Is A decidable? Why or why not? For the purposes of this problem, assume that the question of whether life will be found on Mars has an unambiguous YES or NO answer.

## Selected Solutions

### Solution 3.1

(b) ¢100, ug20, Uxg3u, Ugs XU, g5UXU, Uge XU, UXG2U, UXUGaccepe

### Solution 3.2

(a) qi 11, xq31, x1qgu, x1Ugrejccr.

### Solution 3.3

We prove both directions of the “iff.” First, if a language L is decidable, it can be decided by a deterministic Turing machine, and that is automatically a nondeterministic Turing machine. Second, if a language L is decided by a nondeterministic TM NV, we construct a deterministic TM Dy» that decides L. Machine Dz runs the same algorithm that appears in the TM D described in the proof of Theorem 3.16, with an additional Stage 5: Reject if all branches of the nondeterminism of N are exhausted. We argue that D» is a decider for L. If N accepts its input, D2 will eventually find an accepting branch and accept, too. If NV rejects its input, all of its branches halt and reject because it is a decider. Hence each of the branches has finitely many nodes, where each node represents one step of N’s computation along that branch. Therefore N’s entire computation tree on this input is finite, by virtue of the theorem about trees given in the statement of the exercise. Consequently D will halt and reject when this entire tree has been explored.

### Solution 3.5

(a) Yes. The tape alphabet I contains u. A Turing machine can write any characters in T on its tape. (b) No. Σ never contains u, but P always contains u. So they cannot be equal. (c) Yes. If the Turing machine attempts to move its head off the left-hand end of the tape, it remains on the same tape cell. (d) No. Any Turing machine must contain two distinct states accept ANd Grejecr- SO, a Turing machine contains at least two states.

<!-- PAGE 163 -->

[Source: PDF page 163]

### Solution 3.8

(a) “On input string w:

1. Scan the tape and mark the first 0 which has not been marked.

If no unmarked 0 is found, go to stage 4. Otherwise, move the

head back to the front of the tape.

2. Scan the tape and mark the first 1 which has not been marked.

If no unmarked 1 is found, reject.

w Move the head back to the front of the tape and go to stage 1.

4. Move the head back to the front of the tape. Scan the tape to see

ifany unmarked 1s remain. If none are found, accept; otherwise,

reject.”

### Solution 3.10

We first simulate an ordinary Turing machine by a write-twice Turing machine.

The write-twice machine simulates a single step of the original machine by copying the entire tape over to a fresh portion of the tape to the right-hand side of the currently used portion. “The copying procedure operates character by character, marking a character as it is copied. This procedure alters each tape square twice, once to write the character for the first time and again to mark that it has been copied. The position of the original Turing machine’s tape head is marked on the tape. When copying the cells at, or adjacent to, the marked position, the tape contents is updated according to the rules of the original Turing machine. To carry out the simulation with a write-once machine, operate as before, except that each cell of the previous tape is now represented by two cells. The first of these contains the original machine’s tape symbol and the second is for the mark used in the copying procedure. The input is not presented to the machine in the format with two cells per symbol, so the very first time the tape is copied, the copying marks are put directly over the input symbols.

### Solution 3.15

(a) For any two decidable languages Z1 and Lz, let M1 and M2 be the TMs that

decide them. We construct a TM Σ’ that decides the union of L; and Lz:

“On input w:

1. Run A; on w. Ifit accepts, accept.

2. Run Me on w. Ifit accepts, accept. Otherwise, reject.”

M' accepts w if either Mf, or Afz accepts it. If both reject, M’ rejects.

### Solution 3.16

(a) For any two Turing-recognizable languages £1 and La, let My; and Mz be the

TMs that recognize them. We construct a TM Af’ that recognizes the union of Ly and Le:

“On input w:

1. Run Af; and Adz alternatively on w step by step. If either accept,

accept. If both halt and reject, reject.”

Ifeither My and M2 accept w, A’ accepts w because the accepting TM arrives to its accepting state after a finite number of steps. Note that if both AZ; and Mg reject and either of them does so by looping, then Af’ will loop.

### Solution 3.22

The language A is one of the two languages, {0} or {1}. In either case the language

is finite, and hence decidable. If you aren’t able to determine which of these two languages is A, you won't be able to describe the decider for A, but you can give two Turing machines, one of which is A’s decider.

<!-- PAGE 164 -->

[Source: PDF page 164]

[Blank page: no printed text.]

<!-- END CHAPTER 3 -->

---

<!-- BEGIN CHAPTER 4 -->

# Chapter 4: Decidability

<!-- PAGE 165 -->

[Source: PDF page 165]

In Chapter 3 we introduced the Turing machine as a model of a general purpose computer and defined the notion of algorithm in terms of Turing machines by means of the Church-[uring thesis. In this chapter we begin to investigate the power of algorithms to solve problems. We demonstrate certain problems that can be solved algorithmically and others that cannot. Our objective is to explore the limits of algorithmic solvability. You are probably familiar with solvability by algorithms because much of computer science is devoted to solving problems. The unsolvability of certain problems may come as a surprise. Why should you study unsolvability? After all, showing that a problem is unsolvable doesn’t appear to be of any use if you have to solve it. You need to study this phenomenon for two reasons. First, knowing when a problem is algorithmically unsolvable is useful because then you realize that the problem must be simplified or altered before you can find an algorithmic solution. Like any tool, computers have capabilities and limitations that must be appreciated if they are to be used well. The second reason is cultural. Even if you deal with problems that clearly are solvable, a glimpse of the unsolvable can stimulate your imagination and help you gain an important perspective on computation.

165

<!-- PAGE 166 -->

[Source: PDF page 166]

<!-- BEGIN SECTION 4.1 -->

## Section 4.1: Decidable Languages

In this section we give some examples of languages that are decidable by algorithms. We focus on Janguages concerning automata and grammars. For example, we present an algorithm that tests whether a string is a member of a context-free language (CFL). These languages are interesting for several reasons. First, certain problems of this kind are related to applications. This problem of testing whether a CFL generates a string is related to the problem of recognizing and compiling programs in a programming language. Second, certain other problems concerning automata and grammars are not decidable by algorithms. Starting with examples where decidability is possible helps you to appreciate the undecidable examples.

### Subsection: Decidable Problems Concerning Regular Languages

We begin with certain computational problems concerning finite automata. We give algorithms for testing whether a finite automaton accepts a string, whether the language of a finite automaton is empty, and whether two finite automata are equivalent. Note that we chose to represent various computational problems by languages. Doing so is convenient because we have already set up terminology for dealing with languages. For example, the acceptance problem for DFAs of testing whether a particular deterministic finite automaton accepts a given string can be expressed as a language, Apra. This language contains the encodings of all DFAs together with strings that the DFAs accept. Let

Apra = {(B,w)| B is a DFA that accepts input string w'}.

The problem of testing whether a DFA B accepts an input w is the same as the problem of testing whether (/3, uw) is a member of the language Apra. Similarly, we can formulate other computational problems in terms of testing membership in a language. Showing that the language is decidable is the same as showing that the computational problem is decidable. In the following theorem we show that Apra is decidable. Hence this theorem shows that the problem of testing whether a given finite automaton accepts a given string is decidable.

#### Theorem 4.1

Apra is a decidable language.

<!-- PAGE 167 -->

[Source: PDF page 167]

PROOF IDEA We simply need to present a TM Σ that decides Apra.

AL = “On input (3B, w), where B is a DFA and w is a string:

1. Simulate 2 on input w.

2. If the simulation ends in an accept state, accept. If it ends in a

nonaccepting state, reject.”

PROOF We mention just a few implementation details of this proof. For those of you familiar with writing programs in any standard programming language, imagine how you would write a program to carry out the simulation.

First, let’s examine the input (73, w). Itis a representation of a DFA 2B together with a string w. One reasonable representation of B is simply a list of its five components, Q, Σ, 6, go, and F. When M receives its input, 7 first determines whether it properly represents a DFA 2 and a string w. If not, M rejects.

Then Af carries out the simulation directly. It keeps track of /3’s current state and /3’s current position in the input w by writing this information down on its tape. Initially, 2’s current state is go and B’s current input position is the leftmost symbol of w. The states and position are updated according to the specified transition function 6. When .M finishes processing the last symbol of w, M accepts the input if 2 is in an accepting state; M rejects the input if B is in a nonaccepting state.

We can prove a similar theorem for nondeterministic finite automata. Let

Anra = {(B,w)| B is an NFA that accepts input string w}.

#### Theorem 4.2

Anra is a decidable language.

PROOF WepresentaTMN that decides Anra. We could design N to operate like Af, simulating an NFA instead of a DFA. Instead, we’ll do it differently to illustrate a new idea: have N use M as a subroutine. Because AM is designed to work with DFAs, V first converts the NFA it receives as input to a DFA before passing it to M.

N = “On input (B, w) where B is an NFA, and w is a string:

1. Convert NFA 2 to an equivalent DFA C, using the procedure for

this conversion given in Theorem 1.39.

2. Run TJM Af from Theorem 4.1 on input (C, w).

3. If M accepts, accept; otherwise, reject.”

Running TM M in stage 2 means incorporating M into the design of N as a subprocedure.

<!-- PAGE 168 -->

[Source: PDF page 168]

Similarly, we can determine whether a regular expression generates a given string. Let Arex = {(R, w)| & is a regular expression that generates string w }.

#### Theorem 4.3

Apex is a decidable language.

PROOF The following TM P decides Apex.

P = “On input (R, w) where RF is a regular expression and w is a string:

1. Convert regular expression R to an equivalent NFA A by using

the procedure for this conversion given in Theorem 1.54.

2. Run TMN on input (A, w).

3. If N accepts, accept; if N rejects, reject.”

Theorems 4.1, 4.2, and 4.3 illustrate that, for decidability purposes, presenting the Turing machine with a DFA, NFA, or regular expression are all equivalent because the machine is able to convert one form of encoding to another.

Now we turn to a different kind of problem concerning finite automata: eniptiness testing for the language of a finite automaton. In the preceding three theorems we had to determine whether a finite automaton accepts a particular string. In the next proof we must determine whether a finite automaton accepts any strings at all. Let

EDFA = {(A)| Ais a DFA and L(A) a o}.

#### Theorem 4.4

Epea is a decidable language.

PROOF ADFA accepts some string iff reaching an accept state from the start state by traveling along the arrows of the DFA is possible. To test this condition we can design a TM T that uses a marking algorithm similar to that used in Example 3.23.

T = “On input (A) where A is a DFA:

1. Mark the start state of A.

2. Repeat until no new states get marked:

3. Mark any state that has a transition coming into it from any

state that is already marked.

4. Ifno accept state is marked, accept; otherwise, reject.”

<!-- PAGE 169 -->

[Source: PDF page 169]

The next theorem states that determining whether two DFAs recognize the same language is decidable. Let

EQ_DFA = {⟨A, B⟩ | A and B are DFAs and L(A) = L(B)}.

#### Theorem 4.5

EQ_DFA is a decidable language.

PROOF To prove this theorem we use Theorem 4.4. We construct a new DFA C from A and B, where C accepts only those strings that are accepted by either A or B but not by both. Thus, if A and B recognize the same language, C will accept nothing. The language of C is

L(C) = (L(A) ∩ complement(L(B))) ∪ (complement(L(A)) ∩ L(B)).

This expression is sometimes called the symmetric difference of L(A) and L(B) and is illustrated in the following figure. Here complement(L(A)) is the complement of L(A). The symmetric difference is useful here because L(C) = ∅ iff L(A) = L(B). We can construct C from A and B with the constructions for proving the class of regular languages closed under complementation, union, and intersection. These constructions are algorithms that can be carried out by Turing machines. Once we have constructed C we can use Theorem 4.4 to test whether L(C) is empty. If it is empty, L(A) and L(B) must be equal.

F = “On input ⟨A, B⟩, where A and B are DFAs:

1. Construct DFA C as described.
2. Run TM T from Theorem 4.4 on input ⟨C⟩.
3. If T accepts, accept. If T rejects, reject.”

#### Figure 4.6

Caption: The symmetric difference of L(A) and L(B)

[Figure description: Two overlapping circles represent L(A) and L(B). The two outer nonoverlapping regions are shaded; their shared intersection is unshaded. The shaded set is (L(A) ∩ complement(L(B))) ∪ (complement(L(A)) ∩ L(B)).]

<!-- PAGE 170 -->

[Source: PDF page 170]

### Subsection: Decidable Problems Concerning Context-Free Languages

Here, we describe algorithms to determine whether a CFG generates a particular string and to determine whether the language of a CFG is empty. Let

Acre = {(G, w)| G is a CFG that generates string w}.

#### Theorem 4.7

Acre is a decidable language.

PROOF IDEA For CFG G and string w we want to determine whether G generates w. One idea is to use G to go through all derivations to determine whether any is a derivation of w. This idea doesn’t work, as infinitely many derivations may have to be tried. If G does not generate w, this algorithm would never halt. This idea gives a Turing machine that is a recognizer, but not a decider, for Acre. To make this Turing machine into a decider we need to ensure that the algorithm tries only finitely many derivations. In Problem 2.26 (page 130) we showed that, if G were in Chomsky normal form, any derivation of w has 2n — 1 steps, where n is the length of w. In that case checking only derivations with 2n — 1 steps to determine whether G generates w would be sufficient. Only finitely many such derivations exist. We can convert G to Chomsky normal form by using the procedure given in Section 2.1.

PROOF TheTMS for Acgc follows.

S = “On input (G, w), where G is a CFG and w is a string:

1. Convert G to an equivalent grammar in Chomsky normal form.

2. List all derivations with 2n — 1 steps, where n is the length of

w, except if n = 0, then instead list all derivations with 1 step.

3. Ifany of these derivations generate w, accept; if not, reject.”

The problem of determining whether a CFG generates a particular string is related to the problem of compiling programming languages. The algorithm in TM § is very inefficient and would never be used in practice, but it is easy to describe and we aren’t concerned with efficiency here. In Part Three of this book we address issues concerning the running time and memory use of algorithms. In the proof of Theorem 7.16, we describe a more efficient algorithm for recognizing context-free languages.

<!-- PAGE 171 -->

[Source: PDF page 171]

Recall that we have given procedures for converting back and forth between CFGs and PDAs in Theorem 2.20. Hence everything we say about the decidability of problems concerning CFGs applies equally well to PDAs.

Let’s turn now to the emptiness testing problem for the language of a CFG. As we did for DFAs, we can show that the problem of determining whether a CFG generates any strings at all is decidable. Let

Ecerg = {(G)| Gis a CFG and L(G) = 0}.

#### Theorem 4.8

Ecrg is a decidable language.

PROOF IDEA To find an algorithm for this problem we might attempt to use TM S trom Theorem 4.7. It states that we can test whether a CFG generates some particular string w. Io determine whether L(G) = @ the algorithm might try going through all possible w’s, one by one. But there are infinitely many w’s to try, so this method could end up running forever. We need to take a different approach. In order to determine whether the language of a grammar is empty, we need to test whether the start variable can generate a string of terminals. The algorithm does so by solving a more general problem. It determines for each variable whether that variable is capable of generating a string of terminals. When the algorithm has determined that a variable can generate some string of terminals, the algorithm keeps track of this information by placing a mark on that variable. First, the algorithm marks all the terminal symbols in the grammar. Then, it scans all the rules of the grammar. If it ever finds a rule that permits some variable to be replaced by some string of symbols all of which are already marked, the algorithm knows that this variable can be marked, too. The algorithm continues in this way until it cannot mark any additional variables. The TM 2 implements this algorithm.

PROOF

R= “On input (G), where G is a CFG:

1. Mark all terminal symbols in G.

2. Repeat until no new variables get marked:

3. Mark any variable A where G has arule A > U;U2---U; and

each symbol U,...,U, has already been marked.

4. If the start variable is not marked, accept; otherwise, reject.”

<!-- PAGE 172 -->

[Source: PDF page 172]

Next we consider the problem of determining whether two context-free grammars generate the same language. Let

EQcrg = {(G. H)| G and H are CFGs and L(G) = L(H)}.

Theorem 4.5 gave an algorithm that decides the analogous language EQpra, for finite automata. We used the decision procedure for Epra to prove that EQpra is decidable. Because Ecrg also is decidable, you might think that we can use a similar strategy to prove that EQcrc is decidable. But something is wrong with this idea! The class of context-free languages is not closed under complementation or intersection, as you proved in Exercise 2.2. In fact, EQcpg is not decidable. The technique for proving so is presented in Chapter 5.

Now we show that every context-free language is decidable by a Turing machine.

#### Theorem 4.9

Every context-free language is decidable.

PROOF IDEA Let A be a CFL. Our objective is to show that A is decidable. One (bad) idea is to convert a PDA for A directly into a TM. That isn’t hard to do because simulating a stack with the TM’s more versatile tape is easy. The PDA for A may be nondeterministic, but that seems okay because we can convert it into a nondeterministic TM and we know that any nondeterministic TM can be converted into an equivalent deterministic TM. Yet, there is a difficulty. Some branches of the PDA’s computation may go on forever, reading and writing the stack without ever halting. The simulating TM then would also have some nonhalting branches in its computation, and so the TM would not be a decider. A different idea is necessary. Instead, we prove this theorem with the TM S that we designed in Theorem 4.7 to decide Acre.

PROOF Let G bea CFG for A and design a TM Mc; that decides A. We build a copy of G into Mg. It works as follows.

Mg = “On input w:

1. Run TM S on input (G, w)

2. Ifthis machine accepts, accept; if it rejects, reject.”

‘Theorem 4.9 provides the final link in the relationship among the four main classes of languages that we have described so far: regular, context free, decidable, and Turing-recognizable. The following figure depicts this relationship.

<!-- PAGE 173 -->

[Source: PDF page 173]

#### Figure 4.10

Caption: The relationship among classes of languages

[Figure description: Nested regions show regular languages inside context-free languages, inside decidable languages, inside Turing-recognizable languages.]

<!-- END SECTION 4.1 -->

<!-- BEGIN SECTION 4.2 -->

## Section 4.2: The Halting Problem

In this section we prove one of the most philosophically important theorems of the theory of computation: There is a specific problem that is algorithmically unsolvable. Computers appear to be so powerful that you may believe that all problems will eventually yield to them. The theorem presented here demonstrates that computers are limited in a fundamental way. What sort of problems are unsolvable by computer? Are they esoteric, dwelling only in the minds of theoreticians? No! Even some ordinary problems that people want to solve turn out to be computationally unsolvable.

In one type of unsolvable problem, you are given a computer program and a precise specification of what that program is supposed to do (e.g., sort a list of numbers). You need to verify that the program performs as specified (1.e., that it is correct). Because both the program and the specification are mathematically precise objects, you hope to automate the process of verification by feeding these objects into a suitably programmed computer. However, you will be disappointed. The general problem of software verification is not solvable by computer. In this section and Chapter 5 you will encounter several computationally unsolvable problems. Our objectives are to help you develop a feel for the types of problems that are unsolvable and to learn techniques for proving unsolvability. Now we turn to our first theorem that establishes the undecidability of a specific language: the problem of determining whether a Turing machine accepts a given input string. We call it Arm by analogy with Apra and Acrg. But, whereas

<!-- PAGE 174 -->

[Source: PDF page 174]

Apra and Acre were decidable, Atm is not. Let

Atm = {(M.w)| Misa TMand MM accepts w}.

#### Theorem 4.11

Atm is undecidable.

Before we get to the proof, let’s first observe that Atm is Turing-recognizable. Thus this theorem shows that recognizers ave more powerful than deciders. Requiring a TM to halt on all inputs restricts the kinds of languages that it can recognize. The following Turing machine U recognizes Atm.

U = “On input (AZ, w), where is a TM and w is a string:

1. Simulate M on input w.

2. If M ever enters its accept state, accept; if M ever enters its

reject state, reject.”

Note that this machine loops on input (44, w) if Σ! loops on w, which is why this machine does not decide Atm. If the algorithm had some way to determine that M was not halting on w, it could reject. Hence Atm is sometimes called the halting problem, As we demonstrate, an algorithm has no way to make this determination. The Turing machine U is interesting in its own right. It is an example of the universal Turing machine first proposed by Turing. This machine is called universal because it is capable of simulating any other Turing machine from the description of that machine. The universal Turing machine played an important early role in stimulating the development of stored-program computers.

### Subsection: The Diagonalization Method

The proof of the undecidability of the halting problem uses a technique called diagonalization, discovered by mathematician Georg Cantor in 1873. Cantor was concerned with the problem of measuring the sizes of infinite sets. If we have two infinite sets, how can we tell whether one is larger than the other or whether they are of the same size? For finite sets, of course, answering these questions is easy. We simply count the elements in a finite set, and the resulting number is its size. But, if we try to count the elements of an infinite set, we will never finish! So we can’t use the counting method to determine the relative sizes of infinite sets. For example, take the set of even integers and the set of all strings over {0,1}. Both sets are infinite and thus larger than any finite set, but is one of the two larger than the other? How can we compare their relative size? Cantor proposed a rather nice solution to this problem. He observed that two finite sets have the same size if the elements of one set can be paired with the elements of the other set. This method compares the sizes without resorting to counting. We can extend this idea to infinite sets. Let’s see what it means more precisely.

<!-- PAGE 175 -->

[Source: PDF page 175]

#### Definition 4.12

Assume that we have sets A and B and a function f from A to B. Say that f is one-to-one if it never maps two different elements to the same place—that is, if f(a) ≠ f(b) whenever a ≠ b. Say that f is onto if it hits every element of B—that is, if for every b ∈ B there is an a ∈ A such that f(a) = b. Say that A and B are the same size if there is a one-to-one, onto function f: A → B. A function that is both one-to-one and onto is called a correspondence. In a correspondence every element of A maps to a unique element of B and each element of B has a unique element of A mapping to it. A correspondence is simply a way of pairing the elements of A with the elements of B.

#### Example 4.13

Let N be the set of natural numbers {1,2,3,...} and let € be the set of even natural numbers {2,4,6,...}. Using Cantor’s definition of size we can see that N and € have the same size. The correspondence f mapping NV to € is simply f(n) = 2n. We can visualize f more easily with the help of a table.

n f(n)

rR Wh 2

4

6

Of course, this example seems bizarre. Intuitively, € seems smaller than VV because € is a proper subset of \’. But pairing each member of AV with its own member of € is possible, so we declare these two sets to be the same size.

#### Definition 4.14

A set A is countable if either it is finite or it has the same size as ℕ.

#### Example 4.15

Now we turn to an even stranger example. If we let Q = {™| m,n € N} be the set of positive rational numbers, Q seems to be much larger than VV. Yet these two sets are the same size according to our definition. We give a correspondence with NV to show that Q is countable. One easy way to do so is to list all the elements of Q. Then we pair the first element on the list with the number 1 from NV, the second element on the list with the number 2 from A, and so on. We must ensure that every member of Q appears only once on the list.

<!-- PAGE 176 -->

[Source: PDF page 176]

To get this list we make an infinite matrix containing all the positive rational numbers, as shown in Figure 4.16. The ith row contains all numbers with numerator i and the jth column has all numbers with denominator j. So the number . occurs in the ith row and jth column. Now we turn this matrix into a list. One (bad) way to attempt it would be to begin the list with all the elements in the first row. That isn’t a good approach because the first row is infinite, so the list would never get to the second row. Instead we list the elements on the diagonals, starting from the corner, which are superimposed on the diagram. The first diagonal contains the single element +, and the second diagonal contains the two elements 2 and 4. So the first three

I

elements on the list are +, , and 3. In the third diagonal a complication arises. It contains a, 5, and i. If we simply added these to the list, we would repeat + = 5. 32 2 We avoid doing so by skipping an element when it would cause a repetition. So we add only the two new elements } and ‘. Continuing in this way we obtain a

3

1

list of all the elements of Q.

#### Figure 4.16

Caption: A correspondence of ℕ and ℚ

[Figure description: A grid arranges positive rational numbers by numerator and denominator. A diagonal traversal enumerates them, skipping fractions representing numbers already listed, to pair each positive rational with a natural number.]

After seeing the correspondence of VV and Q, you might think that any two infinite sets can be shown to have the same size. After all, you need only demonstrate a correspondence, and this example shows that surprising correspondences do exist. However, for some infinite sets no correspondence with AV exists. These sets are simply too big. Such sets are called uncountable. The set of real numbers is an example of an uncountable set. A real number is one that has a decimal representation. The numbers 7 = 3.1415926... and V2 = 1.4142135... are examples of real numbers. Let be the set of real numbers. Cantor proved that R is uncountable. In doing so he introduced the diagonalization method.

<!-- PAGE 177 -->

[Source: PDF page 177]

#### Theorem 4.17

R is uncountable.

PROOF In order to show that FR is uncountable, we show that no correspondence exists between VV and R. The proof is by contradiction. Suppose that a correspondence f existed between VV and R. Our job is to show that f fails to work as it should. For it to be a correspondence, f must pair all the members of N with all the members of R. But we will find an z in R that is not paired with anything in NV, which will be our contradiction.

The way we find this x is by actually constructing it. We choose each digit of x to make x different from one of the real numbers that is paired with an element of A’. In the end we are sure that z is different from any real number that is paired.

We can illustrate this idea by giving an example. Suppose that the correspondence f exists. Let f(1) = 3.14159..., f(2) = 55.55555..., f(3) =..., and so on, just to make up some values for f. Then f pairs the number 1 with 3.14159..., the number 2 with 55.55555..., and so on. The following table shows a few values of a hypothetical correspondence f between NV and R.

n f(n)

1 3.14159...

2 | 55.55556...

3 0.12345...

4 0.50000...

We construct the desired x by giving its decimal representation. It is a number between 0 and 1, so all its significant digits are fractional digits following the decimal point. Our objective i is to ensure that x # f(n) for any n. To ensure that x #% f (41) we let the first digit of z be anything different from the first fractional digit 1 of f(1) = 3.14159.... Arbitrarily, we let it be 4. To ensure that x # f(2) we let the second digit of x be anything different from the second fractional digit 5 of f(2) = 55.555555.... Arbitrarily, we let it be 6. The third fractional digit of f(3) = 0.12345... is 3, so we let x be anything different—say, 4. Continuing in this way down the diagonal of the table for f, we obtain all the digits of z, as shown in the following table. We know that x is not f(n) for any n because it differs from f(n) in the nth fractional digit. (A slight problem arises because certain numbers, such as 0.1999... and 0.2000. .., are equal even though their decimal representations are different. We avoid this problem by never selecting the digits Σ or 9 when we construct 2.)

<!-- PAGE 178 -->

[Source: PDF page 178]

n f(n)

1 3.14159...

2 | 55.55555...

3 0.12345... z=0.4641...

4 0.50000...

The preceding theorem has an important application to the theory of computation. It shows that some languages are not decidable or even Turingrecognizable, for the reason that there are uncountably many languages yet only countably many Turing machines. Because each Turing machine can recognize a single language and there are more languages than Turing machines, some languages are not recognized by any Turing machine. Such languages are not Turing-recognizable, as we state in the following corollary.

#### Corollary 4.18

Some languages are not Turing-recognizable.

PROOF To show that the set of all Turing machines is countable we first observe that the set of all strings Σ* is countable, for any alphabet Σ. With only finitely many strings of each length, we may form a list of &* by writing down all strings of length 0, length 1, length 2, and so on. The set of all Turing machines is countable because each Turing machine has an encoding into a string (7). If we simply omit those strings that are not legal encodings of Turing machines, we can obtain a list of all Turing machines. To show that the set of all languages is uncountable we first observe that the set of all infinite binary sequences is uncountable. An infinite binary sequence is an unending sequence of Os and Is. Let B be the set of all infinite binary sequences. We can show that 8 is uncountable by using a proof by diagonalization similar to the one we used in Theorem 4.17 to show that R is uncountable. Let £ be the set of all languages over alphabet =. We show that £ is uncountable by giving a correspondence with 8, thus showing that the two sets are the same size. Let &* = {81,52,83,...}. Each language A € £ has a unique sequence in 5. The ith bit of that sequence is a | if s; € A and is a Oif s; ¢ A, which is called the characteristic sequence of A. For example, if A were the language of all strings starting with a 0 over the alphabet {0,1}, its characteristic sequence x 4 would be

[OCR uncertain: yee={e,0., 14 ,00, 01,10, 141 ,000,001,---}; A= { Oo, 00 , O1 , 000,001, --- } ; ya= 0 1 0 1 1 0 0 1 1]

The function f: £—B, where f(A) equals the characteristic sequence of A, is one-to-one and onto and hence a correspondence. Therefore, as B is un-

<!-- PAGE 179 -->

[Source: PDF page 179]

countable, £ is uncountable as well.

‘Thus we have shown that the set of all languages cannot be put into a correspondence with the set of all Turing machines. We conclude that some languages are not recognized by any Turing machine.

### Subsection: The Halting Problem Is Undecidable

Now we are ready to prove Theorem 4.11, the undecidability of the language

M isaTMand M accepts w}.

PROOF We assume that Atm is decidable and obtain a contradiction. Suppose that Hf is a decider for Atw. On input (M,w), where M is a TM and w is a string, {7 halts and accepts if Af accepts w. Furthermore, H halts and rejects if M fails to accept w. In other words, we assume that H is a TM, where

accept if M accepts w

reject if M does not accept w.

Now we construct a new Turing machine D with H as a subroutine. This new TM calls H to determine what Mf does when the input to M/ is its own description (7). Once D has determined this information, it does the opposite. That is, it rejects if M accepts and accepts if MM does not accept. The following is a description of D.

D = “On input (/), where M is a TM:

1. Run 7 on input (MM, (M)).

2. Output the opposite of what H outputs; that is, if H accepts,

reject and if H rejects, accept.”

Don’t be confused by the idea of running a machine on its own description! That is similar to running a program with itself as input, something that does occasionally occur in practice. For example, a compiler is a program that translates other programs. A compiler for the language Pascal may itself be written in Pascal, so running that program on itself would make sense. In summary,

D((M)) = accept if M does not accept (M)

~~ \ reject if M accepts (M).

What happens when we run D with its own description (D) as input? In that case we get

D((D)) = accept if D does not accept (D)

| reject if D accepts (D).

No matter what D does, it is forced to do the opposite, which is obviously a contradiction. Thus neither TM D nor TM # can exist.

<!-- PAGE 180 -->

[Source: PDF page 180]

Let’s review the steps of this proof. Assume that a TM HT decides Atm. Then use H to build a TM D that when given input (/) accepts exactly when M does not accept input (4). Finally, run D on itself. The machines take the following actions, with the last line being the contradiction.

¢ H accepts (\/, w) exactly when M accepts w.

¢ D rejects (./) exactly when M accepts (Mf).

* D rejects (D) exactly when D accepts (D).

Where is the diagonalization in the proof of Theorem 4.11? It becomes apparent when you examine tables of behavior for TMs H and D. In these tables we list all TMs down the rows, A4,, Mo, ... and all their descriptions across the columns, (41), (M2), ... The entries tell whether the machine in a given row accepts the input in a given column. The entry is accept if the machine accepts the input but is blank if it rejects or loops on that input. We made up the entries in the following figure to illustrate the idea.

#### Figure 4.19

Caption: Entry i, j is accept if Mᵢ accepts ⟨Mⱼ⟩

[Figure description: Rows list Turing machines and columns list their descriptions. An entry is marked accept if the row machine accepts the column description; blank entries can represent rejection or nontermination.]

In the following figure the entries are the results of running H on inputs corresponding to Figure 4.18. So if M43 does not accept input (2), the entry for row M3 and column (M2) is reject because H rejects input (M3, (Mo2)).

#### Figure 4.20

Caption: Entry i, j is the value of H on input ⟨Mᵢ, ⟨Mⱼ⟩⟩

[Figure description: The hypothetical decider H fills every entry of the machine-versus-description table with accept or reject, including cases in which the original machine would loop.]

<!-- PAGE 181 -->

[Source: PDF page 181]

In the following figure, we added D to Figure 4.19. By our assumption, H is a TM and so is D. Therefore it must occur on the list M41, Mo, ... of all TMs. Note that D computes the opposite of the diagonal entries. The contradiction occurs at the point of the question mark where the entry must be the opposite of itself.

#### Figure 4.21

Caption: If D is in the figure, a contradiction occurs at “?”

[Figure description: A row and column for the diagonal machine D are added to the table. D's answers reverse the diagonal answers predicted by H; the entry for D on its own description must disagree with itself, creating the contradiction.]

### Subsection: A Turing-Unrecognizable Language

In the preceding section we demonstrated a language—namely, Atm—that is undecidable. Now we demonstrate a language that isn’t even Turing-recognizable. Note that Arm will not suffice for this purpose because we showed that Atm is Turing-recognizable (page 174). The following theorem shows that, if both a language and its complement are Turing-recognizable, the language is decidable. Hence, for any undecidable language, either it or its complement is not Turing-recognizable. Recall that the complement of a language is the language consisting of all strings that are not in the language. We say that a language is co- Turing-recognizable if it is the complement of a Turing-recognizable language.

#### Theorem 4.22

A language is decidable iff it is Turing-recognizable and co-Turing-recognizable.

[OCR uncertain: In other words, a language is decidable exactly when both it and its complement are Turing-recognizable.]

PROOF We have two directions to prove. First, if A is decidable, we can easily see that both A and its complement A are Turing-recognizable. Any decidable language is Turing-recognizable, and the complement of a decidable language also is decidable. For the other direction, if both A and A are Turing-recognizable, we let My be the recognizer for A and Mp be the recognizer for A. The following Turing

<!-- PAGE 182 -->

[Source: PDF page 182]

machine M is a decider for A.

M = “On input w:

1. Run both M, and Mz on input w in parallel.

2. If M, accepts, accept; if Mz accepts, reject.”

Running the two machines in parallel means that M has two tapes, one for simulating M4) and the other for simulating AZ. In this case M takes turns simulating one step of each machine, which continues until one of them accepts. Now we show that M decides A. Every string w is either in A or A. Therefore either M, or Mz must accept w. Because M halts whenever M, or Mp accepts, M always halts and so it is a decider. Furthermore, it accepts all strings in A and rejects all strings not in A. So M is a decider for A, and thus A is decidable.

#### Corollary 4.23

Arm is not Turing-recognizable.

PROOF We know that Arm is Turing-recognizable. If Aru also were Turingrecognizable, Atm would be decidable. Theorem 4.11 tells us that Atm is not decidable, so At must not be Turing-recognizable.

<!-- END SECTION 4.2 -->

## Exercises

‘4.1 Answer all parts for the following DFA M and give reasons for your answers.

[Figure description — Exercise 4.1: A binary DFA M is shown for membership questions involving A_DFA, A_NFA, A_REX, E_DFA, and EQ_DFA. Notation check: the exact state and transition labels require the diagram on PDF page 182.]

a. Is (M,0100) € Apra? d. Is (M,0100) € Arex?

b. Is (M, 011) € Apega? e. Is (M) Σ Epra?

c. Is (M) € Apra? f. Is (M, M) rd EQora?

<!-- PAGE 183 -->

[Source: PDF page 183]

### Exercise 4.2

Consider the problem of determining whether a DFA and a regular expression are

equivalent. Express this problem as a language and show that it is decidable.

### Exercise 4.3

Let ALLpra = {{A)| Aisa DFA and L(A) = &*}. Show that ALLora is decidable.

### Exercise 4.4

Let Aécrg = {(G)| G is a CFG that generates €}. Show that Aeécreg is decidable.

### Exercise 4.5

Let X be the set {1,2,3, 4,5} and Y be the set {6,7,8,9,10}. We describe the

functions f: X—+Y and g: X—-Y in the following tables. Answer each part and give a reason for each negative answer.

| n | f(n) | g(n) |
| --- | --- | --- |
| 1 | 6 | 10 |
| 2 | 7 | 9 |
| 3 | 6 | 8 |
| 4 | 7 | 7 |
| 5 | 6 | 6 |

Aa. Is f one-to-one? Ad. Is g one-to-one?

b. Is f onto? e. Is g onto?

c. Is f a correspondence? f. Is g a correspondence?

### Exercise 4.6

Let B be the set of all infinite sequences over {0,1}. Show that B is uncountable,

using a proof by diagonalization.

### Exercise 4.7

Let T = {(2,9,&)| 4,9, & € N}. Show that T is countable.

### Exercise 4.8

Review the way that we define sets to be the same size in Definition 4.12 (page 175).

Show that “is the same size” is an equivalence relation.

## Problems

### Problem 4.9

[OCR uncertain: Let INFINITEpra = {(A)| A is a DFA and L(A) is an infinite language}. Show]

[OCR uncertain: that INFINITE pea is decidable.]

### Problem 4.10

Let INFINITEppa = {(M)| M is a PDAand L(M) is an infinite language}. Show

[OCR uncertain: that INFINITE pa is decidable. A411 Let A = {(M)| M is a DFA which doesn’t accept any string containing an odd]

number of 1s}. Show that A is decidable.

### Problem 4.12

Let A = {(R,S)| Rand S are regular expressions and L(R) C L(S)}. Show that

A is decidable. A413 Let Σ = {0,1}. Show that the problem of determining whether a CFG generates

some string in 1* is decidable. In other words, show that

{(G)| G is a CFG over {0,1} and 1° 7 L(G) 4 0}

is a decidable language.

### Problem 4.14

Show that the problem of determining whether a CFG generates all strings in 1* is

decidable. In other words, show that {(G)| G is a CFG over {0,1} and 1* C L(G)} is a decidable language.

<!-- PAGE 184 -->

[Source: PDF page 184]

### Problem 4.15

Let A = {(R)| Ris a regular expression describing a language containing at least

one string w that has 111 as a substring (i.e., w = 2111y for some x and y)}. Show that A is decidable.

### Problem 4.16

Prove that EQpra is decidable by testing the two DFAs on all strings up to a certain

size. Calculate a size that works.

### Problem 4.17

Let C be a language. Prove that C is Turing-recognizable iff a decidable language

D exists such that C = {z| dy ((z, y) € D)}.

### Problem 4.18

Let A and B be two disjoint languages. Say that language C' separates A and B if

AGC and B CC. Show that any two disjoint co-Turing-recognizable languages are separable by some decidable language.

### Problem 4.19

Let S = {(M)| M is a DFA that accepts w* whenever it accepts w}. Show that S

is decidable.

### Problem 4.20

A language is prefix-free if no member is a proper prefix of another member. Let

PREFIX-FREEgex = {R| R is a regular expression where L(R) is prefix-free}. Show that PREFIX-FREEpex is decidable. Why does a similar approach fail to show that PREFIX-FREE crc is decidable?

[OCR uncertain: A+ 4.21 Say that an NFA is ambiguous if it accepts some string along two different com-]

putation branches. Let AMBIGnea = {(N)| N is an ambiguous NFA}. Show that AMBI]Gwra is decidable. (Suggestion: One elegant way to solve this problem is to construct a suitable DFA and then run Epa on it.)

### Problem 4.22

A useless state in a pushdown automaton is never entered on any input string. Consider the problem of determining whether a pushdown automaton has any useless states. Formulate this problem as a language and show that it is decidable.

### Problem 4.23

Let BALora = {(M)}| M is a DFA that accepts some string containing an equal

number of 0s and 1s}. Show that BALpra is decidable. (Hint: Theorems about CFLs are helpful here.)

### Problem 4.24

Let PALpra = {(M)| M is a DFA that accepts some palindrome}. Show that

PALpea is decidable. (Hint: Theorems about CFLs are helpful here.)

### Problem 4.25

Let & = {(M)| M is a DFA that accepts some string with more Is than 0s}. Show

that E is decidable. (Hint: Theorems about CFLs are helpful here.)

### Problem 4.26

Let C = {(G,x)| G is a CFG that generates some string w, where z is a substring

of w}. Show that C' is decidable. (Suggestion: An elegant solution to this problem uses the decider for Ecrc.)

### Problem 4.27

Let Coreg = {(G,k)| L(G) contains exactly k strings where k > 0 or k = oo}.

Show that Ccrg is decidable.

### Problem 4.28

Let A be a Turing-recognizable language consisting of descriptions of Turing machines, {(1), (M2), ...}, where every M; is a decider. Prove that some decidable language D is not decided by any decider M4; whose description appears in A. (Hint: You may find it helpful to consider an enumcrator for A.)

<!-- PAGE 185 -->

[Source: PDF page 185]

## Selected Solutions

### Solution 4.1

(a) Yes. The DFA M accepts 0100.

(b) No. Af doesn’t accept 011. (c) No. This input has only a single component and thus is not of the correct form.

(d) No. The first component is not a regular expression and so the input is not of the correct form.

(e) No. Ad's language isn’t empty. (f) Yes. M accepts the same language as itself.

### Solution 4.5

(a) No, f is not one-to-one because f(1) = f(3).

(d) Yes, g is one-to-one.

### Solution 4.9

‘Vhe following TM I decides INFINITE.

7 = “Qn input (A) where A is a DFA:

1. Let k be the number of states of A.

mM pwn Construct a DFA D that accepts all strings of length k or more.

Construct a DFA M such that L(M) = L(A) L(D).

Test L(M) = @, using the Epra decider T from Theorem 4.4.

If T accepts, reject; if 7’ rejects, accept.”

This algorithm works because a DFA which accepts infinitely many strings must accept arbitrarily long strings. Therefore this algorithm accepts such DFAs. Conversely, if the algorithm accepts a DFA, the DFA accepts some string of length & or more, where k is the number of states of the DFA. This string may be pumped in the manner of the pumping lemma for regular languages to obtain infinitely many accepted strings.

### Solution 4.11

The following TM decides A.

“On input (Mf):

1. Construct a DFA O that accepts every string containing an odd

number of 1s.

Construct DFA 2B such that L(B) = L(M)M L(O).

Test whether L(B) = Q, using the Epa decider T from Theorem 4.4.

4. If T accepts, accept; if T rejects, reject.”

### Solution 4.13

You showed in Problem 2.18 that, if C is a context-free language and £ is a regular

language, then CM R is context free. Therefore 1* 9 L(G) is context free. The following TM decides A.

“On input (G):

1. Construct CFG A such that L(H) = 1* 9 L(G).

2. Test whether L(H) = 0), using the Ecrg decider R from Theorem 4.8.

3. If R accepts, reject; if R rejects, accept.”

<!-- PAGE 186 -->

[Source: PDF page 186]

### Solution 4.21

The following procedure decides AMBIGnra. Given an NFA N, we design a DFA

D that simulates N and accepts a string iff it is accepted by N along two different computational branches. Then we use a decider for Epra to determine whether D accepts any strings. Our strategy for constructing D is similar to the NFA to DFA conversion in the

proof of Theorem 1.39. We simulate N by keeping a pebble on each active state. We begin by putting a red pebble on the start state and on each state reachable from the start along e transitions. We move, add, and remove pebbles in accordance with N’s transitions, preserving the color of the pebbles. Whenever two or more pebbles are moved to the same state, we replace its pebbles with a blue pebble. After reading the input, we accept if a blue pebble is on an accept states of N. The DFA D has a state corresponding to each possible position of pebbles. For each state of N, three possibilities occur: it can contain a red pebble, a blue pebble, or no pebble. Thus, if N has n states, D will have 3” states. Its start state, accept states, and transition function are defined to carry out the simulation.

### Solution 4.23

The language of all strings with an equal number of 0s and 1s is a context-free

language, generated by the grammar S — 1505 |0S1S | e. Let P be the PDA that recognizes this language. Build a TM M for BALpra, which operates as follows. On input (B), where B is a DFA, use B and P to construct a new PDA A that recognizes the intersection of the languages of B and P. Then test whether R’s language is empty. If its language is empty, reject; otherwise, accept.

<!-- END CHAPTER 4 -->

---

<!-- BEGIN CHAPTER 5 -->

# Chapter 5: Reducibility

<!-- PAGE 187 -->

[Source: PDF page 187]

In Chapter 4 we established the Turing machine as our model of a general purpose computer. We presented several examples of problems that are solvable on a Turing machine and gave one example of a problem, Arm, that is computationally unsolvable. In this chapter we examine several additional unsolvable problems. In doing so we introduce the primary method for proving that problems are computationally unsolvable. It is called reducibility. A reduction is a way of converting one problem to another problem in such a way that a solution to the second problem can be used to solve the first problem. Such reducibilities come up often in everyday life, even if we don’t usually refer to them in this way.

For example, suppose that you want to find your way around a new city. You know that doing so would be easy if you had a map. Thus you can reduce the problem of finding your way around the city to the problem of obtaining a map of the city.

Reducibility always involves two problems, which we call A and B. If A reduces to B, we can use a solution to B to solve A. So in our example, A is the problem of finding your way around the city and B is the problem of obtaining a map. Note that reducibility says nothing about solving A or B alone, but only about the solvability of A in the presence of a solution to B. The following are further examples of reducibilities. The problem of traveling from Boston to Paris reduces to the problem of buying a plane ticket between the two cities. That problem in turn reduces to the problem of earning the money for the ticket. And that problem reduces to the problem of finding a job.

187

<!-- PAGE 188 -->

[Source: PDF page 188]

Reducibility also occurs in mathematical problems. For example, the problem of measuring the area of a rectangle reduces to the problem of measuring its length and width. The problem of solving a system of linear equations reduces to the problem of inverting a matrix.

Reducibility plays an important role in classifying problems by decidability and later in complexity theory as well. When A is reducible to B, solving A cannot be harder than solving 3 because a solution to B gives a solution to A. In terms of computability theory, if A is reducible to B and B is decidable, A also is decidable. Equivalently, if A is undecidable and reducible to B, B is undecidable. This last version is key to proving that various problems are undecidable.

In short, our method for proving that a problem is undecidable will be to show that some other problem already known to be undecidable reduces to it.

<!-- BEGIN SECTION 5.1 -->

## Section 5.1: Undecidable Problems from Language Theory

We have already established the undecidability of Atm, the problem of determuning whether a Turing machine accepts a given input. Let’s consider a related problem, HALT yy, the problem of determining whether a Turing machine halts (by accepting or rejecting) on a given input.! We use the undecidability of At to prove the undecidability of HALT 1m by reducing Aty to HALT tm. Let

HALT 1m = {(M,w)| M is a TMand M halts on input w}.

#### Theorem 5.1

HALT ry is undecidable.

PROOF IDEA This proof is by contradiction. We assume that HALT Ty is decidable and use that assumption to show that Atm is decidable, contradicting Theorem 4.11. The key idea is to show that Ary is reducible to HALT Tm. Let’s assume that we have a TM & that decides HALT Ty. Then we use R to construct 5, a TM that decides At. To get a feel for the way to construct S, pretend that you are S. Your task is to decide Atm. You are given an input of the form (M,w). You must output accept if M accepts w, and you must output

'In Section 4.2, we used the term halting problem for the language Atm even though HALT is the real halting problem. From here on we distinguish between the two by calling Atm the acceptance problem.

<!-- PAGE 189 -->

[Source: PDF page 189]

reject if M loops or rejects on w. Try simulating M on w. If it accepts or rejects, do the same. But you may not be able to determine whether M is looping, and in that case your simulation will not terminate. That’s bad, because you are a decider and thus never permitted to loop. So this idea, by itself, does not work. Instead, use the assumption that you have TM # that decides HALT +m. With F, you can test whether M halts on w. If R indicates that AY doesn’t halt on w, reject because (M, w) isn’t in Arm. However, if R indicates that M does halt on w, you can do the simulation without any danger of looping. Thus, if TM J? exists, we can decide At, but we know that Aty is undecidable. By virtue of this contradiction we can conclude that R does not exist. Therefore HALT tT) is undecidable.

PROOF  Let’s assume for the purposes of obtaining a contradiction that TM R decides HALT +m. We construct TM S to decide Atm, with S operating as follows.

S = “On input (4, w), an encoding of aTM M and a string w:

[OCR uncertain: 1. Run TM # on input (M,w).]

2. IfA rejects, reject.

3. If R accepts, simulate M on w until it halts.

4. If M has accepted, accept; if M has rejected, reject.” Clearly, if R decides HALT 1m, then S decides Atm. Because Atm is undecidable, HALT + also must be undecidable.

Theorem 5.1 illustrates our strategy for proving that a problem is undecidable. This strategy is common to most proofs of undecidability, except for the undecidability of Atm itself, which is proved directly via the diagonalization method. We now present several other theorems and their proofs as further examples of the reducibility method for proving undecidability. Let

Erm = {(M)| M is a TMand L(M) = 0}.

#### Theorem 5.2

Erm is undecidable.

PROOF IDEA We follow the pattern adopted in Theorem 5.1. We assume for the purposes of obtaining a contradiction that Et is decidable and then show that Atm is decidable—a contradiction. Let R be a TM that decides Erm. We use 2? to construct TM S' that decides Atm. How will S work when it receives input (M, w)?

<!-- PAGE 190 -->

[Source: PDF page 190]

One idea is for S to run # on input (M) and see whether it accepts. If it does, we know that L(M) is empty and therefore that M does not accept w. But, if R rejects (M), all we know is that L(M) is not empty and therefore that MW accepts some string, but we still do not know whether M accepts the particular string w. So we need to use a different idea.

Instead of running R on (M) we run # on a modification of (7). We modify (M) to guarantee that M rejects all strings except w, but on input w it works as usual. Then we use # to determine whether the modified machine recognizes the empty language. The only string the machine can now accept is w, so its language will be nonempty iff it accepts w. If accepts when it is fed a description of the modified machine, we know that the modified machine doesn’t accept anything and that Af doesn’t accept w.

PROOF Let's write the modified machine described in the proof idea using our standard notation. We call it M1.

M, = “On input z:

1. If a, reject.

2. If2=w, run M on input w and accept if M does.”

This machine has the string w as part of its description. It conducts the test of whether x = w in the obvious way, by scanning the input and comparing it character by character with w to determine whether they are the same. Putting all this together, we assume that TM R decides Eym and construct TM S that decides Ary as follows.

S = “On input (M, w), an encoding of a TM M and a string w:

1. Use the description of AZ and w to construct the TM Mj just

described.

2. Run # on input (M,).

3. If R accepts, reject; if R rejects, accept.”

Note that S must actually be able to compute a description of M, from a description of M and w. It is able to do so because it needs only add extra states to M that perform the x = w test. If R were a decider for Pty, S would be a decider for Aty. A decider for Atm Cannot exist, so we know that Et must be undecidable.

Another interesting computational problem regarding Turing machines concerns determining whether a given Turing machine recognizes a language that also can be recognized by a simpler computational model. For example, we let REGULAR» be the problem of determining whether a given Turing machine has an equivalent finite automaton. This problem is the same as determining

<!-- PAGE 191 -->

[Source: PDF page 191]

whether the Turing machine recognizes a regular language. Let

REGULAR TM = {(M)| M is a TMand L(M) is a regular language}.

#### Theorem 5.3

REGULAR I» is undecidable.

PROOF IDEA Asusual for undecidability theorems, this proof is by reduction from Aty. We assume that REGULAR tw is decidable by a TM R and use this assumption to construct a TM S that decides Atm. Less obvious now is how to use F’s ability to assist S' in its task. Nonetheless we can do so. The idea is for S' to take its input (4, w) and modify M so that the resulting TM recognizes a regular language if and only if M/ accepts w. We call the modified machine M2. We design M2 to recognize the nonregular language {0"1"| n > 0} if AZ does not accept w, and to recognize the regular language £* if M accepts w. We must specify how S can construct such an M2 from M and

w. Here, Mz works by automatically accepting all strings in {0"1"|} n > O}. In addition, if M accepts w, M2 accepts all other strings.

PROOF We let R be a TM that decides REGULAR» and construct TM S to decide Atm. Then S works in the following manner.

S = “On input (M,w), where M is a TM and w is a string:

1. Construct the following TM Mo.

Moz = “On input z:

1. If x has the form 01”, accept.

2. If x does not have this form, run M on input w and

accept if M accepts w.”

2. Run # on input (Mo).

3. If R accepts, accept; if R rejects, reject.”

Similarly, the problems of testing whether the language of a Turing machine is a context-free language, a decidable language, or even a finite language, can be shown to be undecidable with similar proofs. In fact, a general result, called Rice’s theorem, states that testing any property of the languages recognized by Turing machines is undecidable. We give Rice’s theorem in Problem 5.28. So far, our strategy for proving languages undecidable involves a reduction from Atm. Sometimes reducing from some other undecidable language, such as Ey, is more convenient when we are showing that certain languages are undecidable. The following theorem shows that testing the equivalence of two Turing machines is an undecidable problem. We could prove it by a reduction

<!-- PAGE 192 -->

[Source: PDF page 192]

from Aym, but we use this opportunity to give an example of an undecidability

proof by reduction from Eyy. Let

EQ ty = {(My. My)! My, and My are TMs and L(Af,) = L(Mg)}.

#### Theorem 5.4

EQty is undecidable.

PROOF IDEA Show that, if EQ), were decidable, Evy also would be decidable, by giving a reduction from Eyy to EQyy. The idea is simple. Ey is the problem of determining whether the language of a TM is empty. EQ+y is the problem of determining whether the languages of two TMs are the same. If one of these languages happens to be (), we end up with the problem of determining whether the language of the other machine is empty—that is, the Et problem. So in a sense, the Eym problem is a special case of the EQyy, problem wherein one of the machines is fixed to recognize the empty language. This idea makes giving the reduction easy.

PROOF We let TM R decide EQyy and construct TM S to decide Erm as follows.

S = “On input (MW), where M is a TM:

1. Run & on input (M, A2,), where Wy is a TM that rejects all inputs.

2. If R accepts, accept; if R rejects, reject.”

If R decides EQty, S decides Eym. But Ew is undecidable by Theorem 5.2, so E-Q71y also must be undecidable.

### Subsection: Reductions Via Computation Histories

The computation history method is an important technique for proving that Arm is reducible to certain languages. This method is often useful when the problem to be shown undecidable involves testing for the existence of something. For example, this method is used to show the undecidability of Hilbert’s tenth problem, testing for the existence of integral roots in a polynomial. The computation history for a Turing machine on an input is simply the sequence of configurations that the machine goes through as it processes the input. It is a complete record of the computation of this machine.

<!-- PAGE 193 -->

[Source: PDF page 193]

#### Definition 5.5

Let M be a Turing machine and w an input string. An accepting computation history for M on w is a sequence of configurations, C₁, C₂, …, C_ℓ, where C₁ is the start configuration of M on w, C_ℓ is an accepting configuration of M, and each Cᵢ legally follows from Cᵢ₋₁ according to the rules of M. A rejecting computation history for M on w is defined similarly, except that C_ℓ is a rejecting configuration.

Computation histories are finite sequences. If Mf doesn’t halt on w, no accepting or rejecting computation history exists for \f on w. Deterministic machines have at most one computation history on any given input. Nondeterministic machines may have many computation histories on a single input, corresponding to the various computation branches. For now, we continue to focus on deterministic machines. Our first undecidability proof using the computation history method concerns a type of machine called a linear bounded automaton.

#### Definition 5.6

A linear bounded automaton is a restricted type of Turing machine wherein the tape head isn't permitted to move off the portion of the tape containing the input. If the machine tries to move its head off either end of the input, the head stays where it is, in the same way that the head will not move off the left-hand end of an ordinary Turing machine's tape.

A linear bounded automaton is a Turing machine with a limited amount of memory, as shown schematically in the following figure. It can only solve problems requiring memory that can fit within the tape used for the input. Using a tape alphabet larger than the input alphabet allows the available memory to be increased up to a constant factor. Hence we say that for an input of length n, the amount of memory available is linear in n—thus the name of this model.

#### Figure 5.7

Caption: Schematic of a linear bounded automaton

[Figure description: A Turing-machine head is confined between the ends of the tape segment holding the input. The schematic illustrates memory bounded linearly in input length.]

<!-- PAGE 194 -->

[Source: PDF page 194]

Despite their memory constraint, linear bounded automata (LBAs) are quite powerful. For example, the deciders for Apra, Acrc, Epra, and Ecrg all are LBAs. Every CFL can be decided by an LBA. In fact, coming up with a decidable language that can’t be decided by an LBA takes some work. We develop the techniques to do so in Chapter 9.

Here, Acga is the problem of determining whether an LBA accepts its input. Even though A;ga is the same as the undecidable problem Atm where the Turing machine is restricted to be an LBA, we can show that A,ga is decidable. Let

Atpa = {(M,w)| M is an LBA that accepts string w}.

Before proving the decidability of ALga, we find the following lemma useful. It says that an LBA can have only a limited number of configurations when a string of length 7 is the input.

#### Lemma 5.8

Let M be an LBA with q states and g symbols in the tape alphabet. There are exactly gng” distinct configurations of M for a tape of length n.

PROOF Recall that a configuration of M is like a snapshot in the middle of its computation. A configuration consists of the state of the control, position of the head, and contents of the tape. Here, A/ has q states. The length of its tape is n, so the head can be in one of n positions, and g” possible strings of tape symbols appear on the tape. The product of these three quantities is the total number of different configurations of M with a tape of length n.

#### Theorem 5.9

ALBA is decidable.

PROOF IDEA _Inorder to decide whether LBA M accepts input w, we simulate M on w. During the course of the simulation, if 7 halts and accepts or rejects, we accept or reject accordingly. The difficulty occurs if MZ loops on w. We need to be able to detect looping so that we can halt and reject. The idea for detecting when MM is looping is that, as \f computes on w, it goes from configuration to configuration. If M ever repeats a configuration it would go on to repeat this configuration over and over again and thus be in a loop. Because M is an LBA, the amount of tape available to it is limited. By Lemma 5.8, Af can be in only a limited number of configurations on this amount of tape. Therefore only a limited amount of time is available to Af before it will enter some configuration that it has previously entered. Detecting that Σ is looping is possible by simulating M for the number of steps given by Lemma 5.8. If Mf has not halted by then, it must be looping.

<!-- PAGE 195 -->

[Source: PDF page 195]

PROOF The algorithm that decides Acga is as follows.

LE = “On input (M,w), where M is an LBA and w is a string:

1. Simulate M on w for gng” steps or until it halts.

2. If M has halted, accept if it has accepted and reject if it has

rejected. If it has not halted, reject.”

If MW on w has not halted within gng” steps, it must be repeating a configuration according to Lemma 5.8 and therefore looping. That is why our algorithm rejects in this instance.

Theorem 5.9 shows that LBAs and TMs differ in one essential way: For LBAs the acceptance problem is decidable, but for TMs it isn’t. However, certain other problems involving LBAs remain undecidable. One is the emptiness problem FE.pa = {(M)| M is an LBA where L(AJ) = 0}. To prove that Eiga is undecidable, we give a reduction that uses the computation history method.

#### Theorem 5.10

Epa is undecidable.

PROOF IDEA This proof is by reduction from Arm. We show that, if Eipa were decidable, Atm would also be. Suppose that Figa is decidable. How can we use this supposition to decide Atm?

For a TM M and an input w we can determine whether A/ accepts w by constructing a certain LBA B and then testing whether L(B) is empty. The language that B recognizes comprises all accepting computation histories for M on w. If M accepts w, this language contains one string and so is nonempty. If Mf does not accept w, this language is empty. If we can determine whether 3’s language is empty, clearly we can determine whether M accepts w. Now we describe how to construct B from Af and w. Note that we need to show more than the mere existence of /3. We have to show how a Turing machine can obtain a description of B, given descriptions of AY and w. We construct 8 to accept its input « if a is an accepting computation history for M on w. Recall that an accepting computation history is the sequence of configurations, C), Co,..., Cy that M goes through as it accepts some string w. For the purposes of this proof we assume that the accepting computation history is presented as a single string, with the configurations separated from each other by the # symbol, as shown in Figure 5.11.

<!-- PAGE 196 -->

[Source: PDF page 196]

#### Figure 5.11

Caption: A possible input to B

[Figure description: The input is a sequence of configurations C₁, C₂, …, C_ℓ separated by # symbols. It is intended to encode an accepting computation history.]

The LBA B works as follows. When it receives an input x, B is supposed to accept if 7 is an accepting computation for M on w. First, B breaks up x according to the delimiters into strings Ci, Co,..., Cy). Then B determines whether the C; satisfy the three conditions of an accepting computation history.

1. C; is the start configuration for M on w.

2. Each Ci+1 legally follows from C;.

3. C} is an accepting configuration for M.

The start configuration C) for M on w is the string qgwiw2--- wp, where qo is the start state for M on w. Here, B has this string directly built in, so it is able to check the first condition. An accepting configuration is one that contains the daccepr State, so B can check the third condition by scanning C) for Gaccept- The second condition is the hardest to check. For each pair of adjacent configurations, B checks on whether C;+, legally follows from C;. This step involves verifying that C; and C41 are identical except for the positions under and adjacent to the head in C;. These positions must be updated according to the transition function of 7. Then B verifies that the updating was done properly by zig-zagging between corresponding positions of C; and C;41. To keep track of the current positions while zig-zagging, B marks the current position with dots on the tape. Finally, if conditions 1, 2, and 3 are satisfied, B accepts its input. Note that the LBA B is ot constructed for the purposes of actually running it on some input—a common confusion. We construct B only for the purpose of feeding a description of B into the decider for E.ga that we have assumed to exist. Once this decider returns its answer we can invert it to obtain the answer to whether M accepts w. Thus we can decide Atm, a contradiction.

PROOF Now we are ready to state the reduction of Aty to E_ga. Suppose that TM & decides E_ga. Construct TM S that decides Aty as follows.

S = “On input (M,w), where A/ is a TM and w is a string:

1. Construct LBA B from M and w as described in the proof idea.

2. Run R on input (B).

3. If R rejects, accept; if R accepts, reject.”

If R accepts (B), then L(B) = 0. Thus M has no accepting computation history on w and Af doesn’t accept w. Consequently S rejects (M, w). Similarly, if R rejects (B), the language of B is nonempty. The only string that B can accept is an accepting computation history for M on w. Thus M must accept w. Consequently S accepts (M, w). Figure 5.12 illustrates LBA B.

<!-- PAGE 197 -->

[Source: PDF page 197]

#### Figure 5.12

Caption: LBA B checking a TM computation history

[Figure description: The LBA scans an input containing configurations separated by #. It checks adjacent configurations Cᵢ and Cᵢ₊₁ to verify that one legal machine transition connects them.]

We can also use the technique of reduction via computation histories to establish the undecidability of certain problems related to context-free grammars and pushdown automata. Recall that in Theorem 4.8 we presented an algorithm to decide whether a context-free grammar generates any strings—that is, whether L(G) = @. Now we show that a related problem is undecidable. It is the problem of determining whether a context-free grammar generates all possible strings. Proving that this problem is undecidable is the main step in showing that the equivalence problem for context-free grammars is undecidable. Let

ALLcrg = {(G)| G is a CFG and L(G) = &*}.

#### Theorem 5.13

ALLcrec is undecidable.

PROOF This proof is by contradiction. To get the contradiction we assume that ALLceg is decidable and use this assumption to show that At is decidable. This proof is similar to that of Theorem 5.10 but with a small extra twist: It is a reduction from Atm via computation histories, but we have to modify the representation of the computation histories slightly for a technical reason that we will explain later.

We now describe how to use a decision procedure for ALLIcrg to decide Atm. For a TM M and an input w we construct a CFG G that generates all strings if and only if M does not accept w. So, if M does accept w, G does not generate some particular string. This string is—guess what—the accepting computation history for M on w. That is, G is designed to generate all strings that are not accepting computation histories for M on w. To make the CFG G generate all strings that fail to be an accepting computation history for M on w, we utilize the following strategy. A string may fail to be an accepting computation history for several reasons. An accepting computation history for M on w appears as #C) #C)#---#C)#, where C; is the configuration of M on the ith step of the computation on w. Then, G generates all strings that

<!-- PAGE 198 -->

[Source: PDF page 198]

L. do not start with Ci,

2. do not end with an accepting configuration, or

3. where some C; does not properly yield C;;; under the rules of M.

If Mf does not accept w, no accepting computation history exists, so a// strings fail in one way or another. Therefore G would generate all strings, as desired.

Now we get down to the actual construction of G. Instead of constructing G, we construct a PDA D. We know that we can use the construction given in Theorem 2.20 (page 115) to convert D to a CFG. We do so because, for our purposes, designing a PDA is easier than designing a CFG. In this instance, D will start by nondeterministically branching to guess which of the preceding three conditions to check. One branch checks on whether the beginning of the input string is C; and accepts if it isn’t. Another branch checks on whether the input string ends with a configuration containing the accept state, daccept, and accepts if it isn’t.

The third branch is supposed to accept if some C; does not properly yield C41. It works by scanning the input until it nondeterministically decides that it has come to C;. Next, it pushes C; onto the stack until it comes to the end as marked by the # symbol. Then D pops the stack to compare with C;,1. They are supposed to match except around the head position where the difference is dictated by the transition function of M. Finally, D accepts if it is a mismatch or an improper update.

The problem with this idea is that, when D pops C; off the stack, it is in reverse order and not suitable for comparison with C,.1. At this point the twist in the proof appears: We write the accepting computation history differently. Every other configuration appears in reverse order. The odd positions remain written in the forward order, but the even positions are written backward. Thus an accepting computation history would appear as shown in the following figure.

#### Figure 5.14

Caption: Every other configuration written in reverse order

[Figure description: An accepting computation history is encoded as C₁#C₂ᴿ#C₃#C₄ᴿ#…#C_ℓ, alternating forward and reversed configurations. This lets a PDA compare adjacent configurations by pushing one and popping while reading the other.]

In this modified form, the PDA is able to push a configuration so that when it is popped, the order is suitable for comparison with the next one. We design D to accept any string that is not an accepting computation history in the modified form.

In Exercise 5.1 you can use Theorem 5.13 to show that EQc¢r¢ is undecidable.

<!-- PAGE 199 -->

[Source: PDF page 199]

<!-- END SECTION 5.1 -->

<!-- BEGIN SECTION 5.2 -->

## Section 5.2: A Simple Undecidable Problem

In this section we show that the phenomenon of undecidability is not confined to problems concerning automata. We give an example of an undecidable problem concerning simple manipulations of strings. It is called the Post correspondence problem, or PCP.

We can describe this problem easily as a type of puzzle. We begin with a collection of dominos, each containing two strings, one on each side. An individual domino looks like

Domino: [a / ab].

and a collection of dominos looks like

Collection of dominos: {[b / ca], [a / ab], [ca / a], [abc / c]}.

The task is to make a list of these dominos (repetitions permitted) so that the string we get by reading off the symbols on the top is the same as the string of symbols on the bottom. This list is called a match. For example, the following list is a match for this puzzle.

Matching list: [a / ab], [b / ca], [ca / a], [a / ab], [abc / c].

Reading off the top string we get abcaaabc, which is the same as reading off the bottom. We can also depict this match by deforming the dominos so that the corresponding symbols from top and bottom line up.

[Figure description: The dominos are stretched so that their upper and lower symbols align. The top concatenation a·b·ca·a·abc and bottom concatenation ab·ca·a·ab·c both read abcaaabc.]

For some collections of dominos finding a match may not be possible. For example, the collection

Collection of dominos: {[abc / ab], [ca / a], [acc / ba]}.

cannot contain a match because every top string is longer than the corresponding bottom string. The Post correspondence problem is to determine whether a collection of dominos has a match. This problem is unsolvable by algorithms. Before getting to the formal statement of this theorem and its proof, let’s state the problem precisely and then express it as a language. An instance of the PCP

<!-- PAGE 200 -->

[Source: PDF page 200]

is a collection P of dominos:

P = {[t₁ / b₁], [t₂ / b₂], …, [t_k / b_k]}.

[Transcription note: [top / bottom] denotes the top and bottom strings of one domino, not division.]

and a match is a sequence 71,72, ...,4, where ¢;,t;, +++ ti, = bi,bi, --+ b:,. The problem is to determine whether P has a match. Let

PCP = {(P)| P is an instance of the Post correspondence problem

with a match}.

#### Theorem 5.15

PCP is undecidable.

PROOF IDEA Conceptually this proof is simple, though it involves many technical details. The main technique is reduction from Arty via accepting computation histories. We show that from any TM M and input w we can construct an instance P where a match is an accepting computation history for M on w. If we could determine whether the instance has a match, we would be able to determine whether M accepts w. How can we construct P so that a match is an accepting computation history for M on w? We choose the dominos in P so that making a match forces a simulation of M to occur. In the match, each domino links a position or positions in one configuration with the corresponding one(s) in the next configuration. Before getting to the construction we handle three small technical points. (Don’t worry about them too much on your initial reading through this construction.) First, for convenience in constructing P, we assume that AZ on w never attempts to move its head off the left-hand end of the tape. That requires first altering M to prevent this behavior. Second, if w = e, we use the string u in place of w in the construction. Third, we modify the PCP to require that a match starts with the first domino,

[t₁ / b₁].

Later we show how to eliminate this requirement. We call this problem the modified Post correspondence problem (MPCP). Let

MPCP = {(P)| P is an instance of the Post correspondence problem

with a match that starts with the first domino}.

Now let’s move into the details of the proof and design P to simulate M on w.

PROOF We let TM R decide the PCP and construct S deciding Atm. Let

[OCR uncertain: M= (Q, u,T, 4, go, Gaccept» reject)]

where Q, &, I’, and 6, are the state set, input alphabet, tape alphabet, and transition function of A, respectively.

<!-- PAGE 201 -->

[Source: PDF page 201]

In this case S constructs an instance of the PCP / that has a match iff accepts w. To do that S first constructs an instance /” of the MPCP. We describe the construction in seven parts, each of which accomplishes a particular aspect of simulating M on w. To explain what we are doing we interleave the construction with an example of the construction in action.

Part 1. The construction begins in the following manner.

Put [# / #q₀w₁w₂⋯w_n#] into P′ as the first domino [t₁ / b₁].

Because J?’ is an instance of the MPCP, the match must begin with this domino. Thus the bottom string begins correctly with Cy) = gow, we--- wn, the first configuration in the accepting computation history for Af on w, as shown in the following figure.

#### Figure 5.16

Caption: Beginning of the MPCP match

[Figure description: The first domino has # on top and #q₀w₁w₂…w_n# on the bottom. The lower string therefore begins with the start configuration, leaving the top to catch up as later dominos simulate machine transitions.]

In this depiction of the partial match achieved so far, the bottom string consists of #qow1w2 --- w,# and the top string consists only of #. To get a match we need to extend the top string to match the bottom string. We provide additional dominos to allow this extension. The additional dominos cause M’s next configuration to appear at the extension of the bottom string by forcing a single-step simulation of M. In parts 2, 3, and 4, we add to P’ dominos that perform the main part of the simulation. Part 2 handles head motions to the right, part 3 handles head motions to the left, and part 4 handles the tape cells not adjacent to the head.

Part 2. For every a,b ∈ Γ and every q,r ∈ Q where q ≠ q_reject,

if δ(q,a) = (r,b,R), put [qa / br] into P′.

Part 3. For every a,b,c ∈ Γ and every q,r ∈ Q where q ≠ q_reject,

if δ(q,a) = (r,b,L), put [cqa / rcb] into P′.

<!-- PAGE 202 -->

[Source: PDF page 202]

Part 4. For every a ∈ Γ,

put [a / a] into P′.

Now we make up a hypothetical example to illustrate what we have built so far. Let = {0,1,2,u}. Say that w is the string 0100 and that the start state of M is qo. In state go, upon reading a 0, let’s say that the transition function dictates that M enters state g7, writes a 2 on the tape, and moves its head to the right. In other words, 5(qo, 0) = (7, 2, R).

Part 1 places the domino

[# / #q₀0100#] = [t₁ / b₁]

in P’, and the match begins:

[Figure description: The initial partial match has top string # and bottom string #q₀0100#.]

In addition, part 2 places the domino

[q₀0 / 2q₇]

as 6(qo, Σ) = (g7, 2, R} and part 4 places the dominos

[0 / 0], [1 / 1], [2 / 2], and [␣ / ␣]

in P’, as 0, 1, 2, andu are the members of P. That, together with part 5, allows us to extend the match to

[Figure description: Adding the right-move domino and copying dominos extends the top through #q₀0100#, while the bottom continues with #2q₇100#. The lower string is one configuration ahead of the upper string.]

Thus the dominos of parts 2, 3, and 4 let us extend the match by adding the second configuration after the first one. We want this process to continue, adding the third configuration, then the fourth, and so on. For it to happen we need to add one more domino for copying the # symbol.

<!-- PAGE 203 -->

[Source: PDF page 203]

Part 5.

Put [# / #] and [# / ␣#] into P′.

The first of these dominos allows us to copy the # symbol that marks the separation of the configurations. In addition to that, the second domino allows us to add a blank symbol u at the end of the configuration to simulate the infinitely many blanks to the right that are suppressed when we write the configuration.

Continuing with the example, let’s say that in state y7, upon reading a 1, M goes to state gs, writes a 0, and moves the head to the right. That is, 6(¢7, 1) = (gs, 0,R). Then we have the domino

[q₇1 / 0q₅] in P′.

So the latest partial match extends to

[Figure description: The partial match is extended from configuration 2q₇100 to 20q₅00. The top catches up with the old configuration while the bottom gains the next one.]

Then, suppose that in state gs, upon reading a 0, M goes to state gg, writes a 2, and moves its head to the left. So 6(q5,0) = (gq, 2, L). Then we have the dominos

[0q₅0 / q₉02], [1q₅0 / q₉12], [2q₅0 / q₉22], and [␣q₅0 / q₉␣2].

The first one is relevant because the symbol to the left of the head is a 0. The preceding partial match extends to

[Figure description: The first of these left-move dominos extends the history from 20q₅00 to 2q₉020, changing the scanned 0 to 2 and moving the head one position left.]

Note that, as we construct a match, we are forced to simulate M on input w. This process continues until Mf reaches a halting state. If an accept state occurs, we want to let the top of the partial match “catch up” with the bottom so that the match is complete. We can arrange for that to happen by adding additional dominos.

<!-- PAGE 204 -->

[Source: PDF page 204]

Part 6. For every a ∈ Γ,

put [a q_accept / q_accept] and [q_accept a / q_accept] into P′.

This step has the effect of adding “pseudo-steps” of the Turing machine after it has halted, where the head “eats” adjacent symbols until none are left. Continuing with the example, if the partial match up to the point when the machine halts in an accept state is

[Figure description: An accepting partial computation history has a final configuration 21q_accept02 at the bottom, while the top has not yet caught up.]

The dominos we have just added allow the match to continue:

[Figure description: The new dominos remove symbols adjacent to q_accept, producing shorter pseudo-configurations such as 1q_accept2, until only q_accept remains. These pseudo-steps allow the top string to catch up.]

Part 7. Finally we add the domino

[q_accept## / #]

and complete the match:

[Figure description: The final domino closes the remaining gap. The tail q_accept## in the top aligns with the remaining q_accept and # symbols at the bottom, completing the match.]

That concludes the construction of 7’. Recall that P’ is an instance of the MPCP whereby the match simulates the computation of M on w. To finish the proof, we recall that the MPCP differs from the PCP in that the match is required to start with the first domino in the list. If we view P’ as an instance of

<!-- PAGE 205 -->

[Source: PDF page 205]

the PCP instead of the MPCP, it obviously has a match, regardless of whether M halts on w. Can you find it? (Hint: It is very short.)

We now show how to convert P’ to P, an instance of the PCP that still simulates M on w. We do so with a somewhat technical trick. The idea is to build the requirement of starting with the first domino directly into the problem so that stating the explicit requirement becomes unnecessary. We need to introduce some notation for this purpose.

Let u = u₁u₂⋯u_n be any string of length n. Define ⋆u, u⋆, and ⋆u⋆ to be the three strings

⋆u = ⋆u₁⋆u₂⋆u₃⋯⋆u_n

u⋆ = u₁⋆u₂⋆u₃⋯u_n⋆

⋆u⋆ = ⋆u₁⋆u₂⋆u₃⋯⋆u_n⋆.

Here, ⋆u adds the symbol ⋆ before every character in u, u⋆ adds one after each character in u, and ⋆u⋆ adds one both before and after each character in u.

To convert [’ to ?, an instance of the PCP, we do the following. If P’ were the collection

{[t₁ / b₁], [t₂ / b₂], [t₃ / b₃], …, [t_k / b_k]},

we let P be the collection

{[⋆t₁ / ⋆b₁⋆], [⋆t₁ / b₁⋆], [⋆t₂ / b₂⋆], [⋆t₃ / b₃⋆], …, [⋆t_k / b_k⋆], [⋆◇ / ◇]}.

Considering P as an instance of the PCP, we see that the only domino that could possibly start a match is the first one,

[⋆t₁ / ⋆b₁⋆],

because it is the only one where both the top and the bottom start with the same symbol—namely, *. Besides forcing the match to start with the first domino, the presence of the *s doesn’t affect possible matches because they simply interleave with the original symbols. The original symbols now occur in the even positions of the match. The domino

[⋆◇ / ◇]

is there to allow the top to add the extra « at the end of the match.

<!-- PAGE 206 -->

[Source: PDF page 206]

<!-- END SECTION 5.2 -->

<!-- BEGIN SECTION 5.3 -->

## Section 5.3: Mapping Reducibility

We have shown how to use the reducibility technique to prove that various problems are undecidable. In this section we formalize the notion of reducibility. Doing so allows us to use reducibility in more refined ways, such as for proving that certain languages are not Turing-recognizable and for applications in complexity theory.

The notion of reducing one problem to another may be defined formally in one of several ways. The choice of which one to use depends on the application. Our choice is a simple type of reducibility called mapping reducibility.’

Roughly speaking, being able to reduce problem A to problem B by using a mapping reducibility means that a computable function exists that converts instances of problem A to instances of problem B. If we have such a conversion function, called a reduction, we can solve A with a solver for B. The reason is that any instance of A can be solved by first using the reduction to convert it to an instance of B and then applying the solver for B. A precise definition of mapping reducibility follows shortly.

### Subsection: Computable Functions

A Turing machine computes a function by starting with the input to the function on the tape and halting with the output of the function on the tape.

#### Definition 5.17

A function f: Σ* → Σ* is a computable function if some Turing machine M, on every input w, halts with just f(w) on its tape.

#### Example 5.18

All usual arithmetic operations on integers are computable functions. For example, we can make a machine that takes input (m,n) and returns m +n, the sum of m and n. We don’t give any details here, leaving them as exercises.

#### Example 5.19

Computable functions may be transformations of machine descriptions. For example, one computable function f takes input w and returns the description of a Turing machine (M"‘) if w = (M) is an encoding of a Turing machine M.

“Tt is called sany-one reducibility in some other textbooks.

<!-- PAGE 207 -->

[Source: PDF page 207]

The machine M’ is a machine that recognizes the same language as M, but never attempts to move its head off the left-hand end of its tape. The function f accomplishes this task by adding several states to the description of M. The function returns e€ if w is not a legal encoding of a Turing machine.

### Subsection: Formal Definition Of Mapping Reducibility

Now we define mapping reducibility. As usual we represent computational problems by languages.

#### Definition 5.20

Language A is mapping reducible to language B, written A ≤_m B, if there is a computable function f: Σ* → Σ*, where for every w,

w ∈ A ⇔ f(w) ∈ B.

The function f is called the reduction of A to B.

The following figure illustrates mapping reducibility.

#### Figure 5.21

Caption: Function f reducing A to B

[Figure description: Two regions represent languages A and B inside their respective string universes. Arrows under f send members of A into B and nonmembers of A outside B, preserving membership exactly.]

A mapping reduction of A to B provides a way to convert questions about membership testing in A to membership testing in B. To test whether w € A, we use the reduction f to map w to f(w) and test whether f(w) € B. The term mapping reduction comes from the function or mapping that provides the means of doing the reduction. If one problem is mapping reducible to a second, previously solved problem, we can thereby obtain a solution to the original problem. We capture this idea in the following theorem.

<!-- PAGE 208 -->

[Source: PDF page 208]

#### Theorem 5.22

If A <,, B and B is decidable, then A is decidable.

PROOF We let M be the decider for B and f be the reduction from A to B. We describe a decider N for A as follows.

N = “Qn input w:

1. Compute f(w).

2. Run M on input f(w) and output whatever Af outputs.”

Clearly, if w € A, then f(w) € B because f is a reduction from A to B. Thus M accepts f(w) whenever w € A. Therefore N works as desired.

The following corollary of Theorem 5.22 has been our main tool for proving undecidability.

#### Corollary 5.23

If A <,, Band A is undecidable, then B is undecidable.

Now we revisit some of our earlier proofs that used the reducibility method to get examples of mapping reducibilities.

#### Example 5.24

In Theorem 5.1 we used a reduction from Atm to prove that HALT ym is undecidable. This reduction showed how a decider for HALT 7m could be used to give a decider for Atm. We can demonstrate a mapping reducibility from Atm to HALT 7 as follows. To do so we must present a computable function f that takes input of the form (M7, w) and returns output of the form (M’, w’}, where

(M,w) € Atm if and only if (M',w') € HALT IM.

The following machine F' computes a reduction f.

F = “On input (Mf, w):

1. Construct the following machine ]M’.

[OCR uncertain: M' = “On input 2:]

1. Run M onz.

2. If M accepts, accept.

3. If M rejects, enter a loop.”

2. Output (M’, w).”

A minor issue arises here concerning improperly formed input strings. If TM F’ determines that its input is not of the correct form as specified in the input line “On input (M, w):” and hence that the input is not in Atm, the TM outputs a

<!-- PAGE 209 -->

[Source: PDF page 209]

string notin HALT 7 . Any string notin HALT yw will do. In general, when we describe a Turing machine that computes a reduction from A to B, improperly formed inputs are assumed to map to strings outside of B.

#### Example 5.25

The proof of the undecidability of the Post correspondence problem in Theorem 5.15 contains two mapping reductions. First, it shows that Atm <m MPCP and then it shows that MPCP <,, PCP. In both cases we can easily obtain the actual reduction function and show that it is a mapping reduction. As Exercise 5.6 shows, mapping reducibility is transitive, so these two reductions together imply that Atm <m PCP.

#### Example 5.26

A mapping reduction from Erm to EQyy lies in the proof of Theorem 5.4. In this case the reduction f maps the input (7) to the output (AZ, M,), where My is the machine that rejects all inputs.

#### Example 5.27

The proof of Theorem 5.2 showing that Erm is undecidable illustrates the difference between the formal notion of mapping reducibility that we have defined in this section and the informal notion of reducibility that we used earlier in this chapter. The proof shows that Etm is undecidable by reducing Atm to it. Let’s see whether we can convert this reduction to a mapping reduction. From the original reduction we may easily construct a function f that takes input (M,w) and produces output (A141), where M;, is the Turing machine described in that proof. But AZ accepts w iff L(A4,) is not empty so f is a mapping reduction from Arm to Erm. It still shows that Ey is undecidable because decidability is not affected by complementation, but it doesn’t give a mapping reduction from Atm to &ym. In fact, no such reduction exists, as you are asked to show in Exercise 5.5.

The sensitivity of mapping reducibility to complementation is important in the use of reducibility to prove nonrecognizability of certain languages. We can also use mapping reducibility to show that problems are not Turingrecognizable. The following theorem is analogous to Theorem 5.22.

#### Theorem 5.28

If A <» Band B is Turing-recognizable, then A is Turing-recognizable.

The proof is the same as that of Theorem 5.22, except that M/ and N are recognizers instead of deciders.

<!-- PAGE 210 -->

[Source: PDF page 210]

#### Corollary 5.29

If A <m Band A is not Turing-recognizable, then B is not Turing-recognizable.

In a typical application of this corollary, we let A be Atm, the complement of Atm. We know that Atm is not Turing-recognizable from Corollary 4.23. The definition of mapping reducibility implies that A <,, B means the same as A <,, B. To prove that B isn’t recognizable we may show that Atm <m B. We can also use mapping reducibility to show that certain problems are neither Turing-recognizable nor co-Turing-recognizable, as in the following theorem.

#### Theorem 5.30

EQr~ is neither Turing-recognizable nor co-Turing-recognizable.

PROOF First we show that £Q7y, is not Turing-recognizable. We do so by showing that Arm is reducible to EQyy. The reducing function f works as follows.

F = “On input (M,w) where M is a TM and w a string:

1. Construct the following two machines Af, and Mo.

M, = “On any input:

1. Reject.”

My, = “On any input:

1. Run M on w. If it accepts, accept.”

1. Run M on w. If it accepts, accept.”

2. Output ⟨M₁, M₂⟩.”

Here, M, accepts nothing. If M accepts w, Mz accepts everything, and so the two machines are not equivalent. Conversely, if doesn’t accept w, M2 accepts nothing, and they are equivalent. Thus f reduces Aty to EQyy, as desired.

To show that FQ+y is not Turing-recognizable we give a reduction from Atm to the complement of £Q7,,—namely, EQ7y. Hence we show that Atm <m EQtm.- The following TM G computes the reducing function g.

G = “The input is (M, w) where M is a TM and w a string:

1. Construct the following two machines M4; and Mp.

M, = “On any input:

1. Accept.”

Mz = “On any input:

1. Run M onw.

2. Ifit accepts, accept.”

2. Output (M, 5 M)).”

The only difference between f and g is in machine M,. In f, machine AM], always rejects, whereas in g it always accepts. In both f and g, M accepts w iff My always accepts. In g, M accepts w iff M/, and Mz are equivalent. That is why g is a reduction from Atm to EQ yy.

<!-- PAGE 211 -->

[Source: PDF page 211]

<!-- END SECTION 5.3 -->

## Exercises

### Exercise 5.1

Show that FQcrc¢ is undecidable.

### Exercise 5.2

Show that Qe, is co-Turing-recognizable.

### Exercise 5.3

Find a match in the following instance of the Post Correspondence Problem.

[OCR uncertain: ss) 2) 22). 2}]

### Exercise 5.4

If A <m B and B is a regular language, does that imply that A is a regular language? Why or why not? Show that Atm is not mapping reducible to Etm. In other words, show that no computable function reduces Atm to Erm. (Hint: Use a proof by contradiction, and facts you already know about Arm and Erm.) AS.6 Show that <,, is a transitive relation. AS 7 Show that if A is Turing-recognizable and A <j A, then A is decidable.

### Exercise 5.8

In the proof of Theorem 5.15 we modified the Turing machine M so that it never

tries to move its head off the left-hand end of the tape. Suppose that we did not make this modification to MM. Modify the PCP construction to handle this case.

## Problems

### Problem 5.9

Let T = {(M)| M is a TM that accepts w™ whenever it accepts w}. Show that T

is undecidable.

A510 Consider the problem of determining whether a two-tape Turing machine ever

writes a nonblank symbol on its second tape when it is run on input w. Formulate this problem as a language, and show that it is undecidable. As 11 Consider the problem of determining whether a two-tape Turing machine ever

writes a nonblank symbol on its second tape during the course of its computation on any input string. Formulate this problem as a language, and show that it is undecidable.

### Problem 5.12

Consider the problem of determining whether a single-tape Turing machine ever

writes a blank symbol over a nonblank symbol during the course of its computation on any input string. Formulate this problem as a language, and show that it is undecidable.

### Problem 5.13

A useless state in a Turing machine is one that is never entered on any input string.

Consider the problem of determining whether a Turing machine has any useless states. Formulate this problem as a language and show that it is undecidable.

<!-- PAGE 212 -->

[Source: PDF page 212]

### Problem 5.14

Consider the problem of determining whether a Turing machine M on an input

w ever attempts to move its head left when its head is on the left-most tape cell. Formulate this problem as a language and show that it is undecidable.

### Problem 5.15

Consider the problem of determining whether a Turing machine M on an input

w ever attempts to move its head left at any point during its computation on w. Formulate this problem as a language and show that it zs decidable.

### Problem 5.16

Let Tl = {0,1,u} be the tape alphabet for all TMs in this problem. Define the busy

beaver function BB: N—>N as follows. For each value of k, consider al] k-state TMs that halt when started with a blank tape. Let BB(&) be the maximum number of 1s that remain on the tape among all of these machines. Show that BB is not a computable function.

### Problem 5.17

Show that the Post Correspondence Problem is decidable over the unary alphabet

[OCR uncertain: u= {1}.]

### Problem 5.18

Show that the Post Correspondence Problem is undecidable over the binary alphabet Σ = {0,1}.

### Problem 5.19

In the silly Post Correspondence Problem, SPCP, in each pair the top string has the

same length as the bottom string. Show that the SPCP is decidable.

### Problem 5.20

Prove that there exists an undecidable subset of {1}*.

### Problem 5.21

Let AMBIGcrc = {(G)| G is an ambiguous CFG}. Show that AMBIGceg is undecidable. (Hint: Use a reduction from PCP. Given an instance

P = {[t₁ / b₁], [t₂ / b₂], …, [t_k / b_k]},

[OCR uncertain: S>T|B]

[OCR uncertain: T — tiTai | tee | tyTax | tiai | tee | tear]

[OCR uncertain: B- bi Bai |---| bg Bax | biai | +++ | bear ,]

where aj, ..., a, are new terminal symbols. Prove that this reduction works.)

### Problem 5.22

Show that A is Turing-recognizable iff A <m Atm. §.23 Show that A is decidable iff A <, 0*1”.

### Problem 5.24

Let J = {w] either w = Ox for some x € Atm, or w = ty for some y € Atm }.

Show that neither J nor J is Turing-recognizable.

### Problem 5.25

Give an example of an undecidable language B, where B <,, B.

### Problem 5.26

Define a two-headed finite automaton (2DFA) to be a deterministic finite automaton that has two read-only, bidirectional heads that start at the left-hand end of the input tape and can be independently controlled to move in either direction. The tape of a 2DFA is finite and is just large enough to contain the input plus two additional blank tape cells, one on the left-hand end and one on the right-hand end, that serve as delimiters. A 2DFA accepts its input by entering a special accept state. For example, a 2DFA can recognize the language {a"b"c"| n > O}.

a. Let Aspra = {(M,x)| M is a 2DFA and M accepts x}. Show that A2pra is

decidable.

b. Let Fopra = {(M)| M is a 2DFA and L(.M) = @}. Show that Epes is not

decidable.

<!-- PAGE 213 -->

[Source: PDF page 213]

### Problem 5.27

A two-dimensional finite automaton (2DIM-DFA) is defined as follows. The input

is an m x n rectangle, for any m,n > 2, The squares along the boundary of the rectangle contain the symbol # and the internal squares contain symbols over the input alphabet Σ. The transition function is a mapping Q x Σ > @ x {L,R,U,D} to indicate the next state and the new head position (Left, Right, Up, Down). The machine accepts when it enters one of the designated accept states. It rejects if it tries to move off the input rectangle or if it never halts. Two such machines are equivalent if they accept the same rectangles. Consider the problem of determining whether two of these machines are equivalent. Formulate this problem as a language, and show that it is undecidable. A*5 28 Rice’s theorem. Let P be any nontrivial property of the language of a Turing

machine. Prove that the problem of determining whether a given Turing machine’s language has property P is undecidable. In more formal terms, let P be a language consisting of Turing machine descriptions where P fulfills two conditions. First, P is nontrivial—it contains some, but not all, TM descriptions. Second, P is a property of the TM’s language—whenever L(Mi) = L(Mo), we have (M1) € P iff (M2) € P. Here, Mi and Mg are any TMs. Prove that P is an undecidable language.

### Problem 5.29

Show that both conditions in Problem 5.28 are necessary for proving that P is

undecidable.

### Problem 5.30

Use Rice’s theorem, which appears in Problem 5.28, to prove the undecidability of

each of the following languages. Ma. INFINITEty = {(M)| M is a TM and L(M) is an infinite language}.

[OCR uncertain: b. {(M)| M is a TMand 1011 € L(M)}. ce. ALL™ = {(M)| M is a TMand L(M) = =*}.]

### Problem 5.31

Let

[OCR uncertain: Ia) = {s +1. for odd x]

a/2 for even x

for any natural number z. If you start with an integer x and iterate f, you obtain a sequence, x, f(x), f(f(z)),... Stop if you ever hit 1. For example, if 2 = 17, you get the sequence 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1. Extensive computer tests have shown that every starting point between 1 and a large positive integer gives a sequence that ends in 1. But, the question of whether all positive starting points end up at 1 is unsolved; it is called the 3z + 1 problem. Suppose that Atm were decidable by a TM 7. Use H to describe a TM that is guaranteed to state the answer to the 3x + 1 problem.

### Problem 5.32

Prove that the following two languages are undecidable.

a. OVERLAP crc = {(G, H)| G and H are CFGs where L(G) L(H) # O}.

(Hint: Adapt the hint in Problem 5.21.)

b. PREFIX-FREEcre = {G| G is a CFG where L(G) is prefix-free}.

### Problem 5.33

Let S = {(M)| M is a TMand L(M) = {(M)}}. Show that neither S nor S is

Turing-recognizable.

### Problem 5.34

Consider the problem of determining whether a PDA accepts some string of the

form {wwlw € {0,1}*}. Use the computation history method to show that this problem is undecidable.

<!-- PAGE 214 -->

[Source: PDF page 214]

### Problem 5.35

Let X = {(M.w)| Af is a single-tape TM that never modifies the portion of the

tape that contains the input w}. Is X decidable? Prove your answer.

## Selected Solutions

### Solution 5.5

Suppose for a contradiction that Atm <in Erm via reduction f. It follows from the

definition of mapping reducibility that Atm <m Erm via the same reduction function f. However frm is Turing-recognizable and Arw is not Turing-recognizable, contradicting Theorem 5.28.

### Solution 5.6

Suppose A <,, Band B <,, C. Then there are computable functions f and

g such thatz € A => f(x) € Bandy € B <=> g{y) € C. Consider the composition function h(x) = g(f(x)). We can build a TM that computes / as follows: First, simulate a TM for f (such a TM exists because we assumed that f is computable) on input x and call the output y. Then simulate a TM for g on y. The output is h(a) = g(f(x)). Therefore h is a computable function. Moreover, 2 € A ==> h(x) € C. Hence A <y, C via the reduction function h.

### Solution 5.7

Suppose that A <n ‘A. Then A <, A via the same mapping reduction. Because A

is Turing-recognizable, Theorem 5.28 implies that A is Turing-recognizable, and then ‘Theorem 4.22 implies that A is decidable.

### Solution 5.8

You need to handle the case where the head is at the leftmost tape cell and attempts

to move left. To do so add dominos

[OCR uncertain: Fy]

#rb

for every g,r € Q and a,b € T, where 6(q, a) = (7,6, L).

### Solution 5.10

Let B = {(M,w)| M is a two-tape TM which writes a nonblank symbol on its

second tape when it is run on w}. Show that Atm reduces to B. Assume for the sake of contradiction that TM FR decides B. Then construct TM S that uses R to decide Atm.

S = “On input (M, w):

1. Use A to construct the following two-tape TM T.

T = “On input a:

1. Simulate M on «x using the first tape.

2. If the simulation shows that M accepts, write a nonblank symbol on the second tape.”

2. Run # on (T,w) to determine whether T on input w writes a

nonblank symbol on its second tape.

3. If Raccepts, M accepts w, therefore accept. Otherwise reject.”

<!-- PAGE 215 -->

[Source: PDF page 215]

S11 Let C = {(44)j MM is a two-tape TM which writes a nonblank symbol on its second

tape when it is run on some input}. Show that Atm reduces to C’. Assume for the sake of contradiction that TM J? decides C. Construct TM S that uses R to decide Ar.

S = “On input (MM, w):

1. Use Af and w to construct the following two-tape TM T,..

Tw = “On any input:

1. Simulate M on w using the first tape.

2. If the simulation shows that M accepts, write a nonblank symbol on the second tape.”

2. Run Ron (T,,) to determine whether 7, ever writes a nonblank

symbol] on its second tape.

3. If Raccepts, M accepts w, therefore accept. Otherwise reject.”

### Solution 5.28

Assume for the sake of contradiction that P is a decidable language satisfying the

properties and let Ry be a TM that decides P. We show how to decide Arm using Rp by constructing TM S. First let 7y be a TM that always rejects, so L(Ty) =@. You may assume that (7) ¢ P without loss of generality, because you could proceed with P instead of P if (7) € P. Because P is not trivial, there exists a TM T with (T) € P. Design S to decide Atw using Rp’s ability to distinguish between Ty and T.

S = “On input (M, w):

1. Use Mf and w to construct the following TM M,,.

M., = “On input x:

1. Simulate M on w. If it halts and rejects, reject.

If it accepts, proceed to stage 2.

2. Simulate T on x. If it accepts, accept.”

2. Use TM itp to determine whether (M,,) € P. If YES, accept.

If NO, reject.”

TM M,, simulates T if Af accepts w. Hence L(M,,) equals L(T) if M accepts w and otherwise. Therefore (M,w) € P iff M accepts w.

### Solution 5.30

(a) INFINITEy is a language of TM descriptions. It satisfies the two conditions

of Rice’s theorem. First, it is nontrivial because some TMs have infinite languages and others do not. Second, it depends only on the language. If two TMs recognize the same language, either both have descriptions in INFINITE 7 or neither do, Consequently, Rice’s theorem implies that INFINITE +m is undecidable.

<!-- PAGE 216 -->

[Source: PDF page 216]

[Blank page: no printed text.]

<!-- END CHAPTER 5 -->

---

<!-- BEGIN CHAPTER 6 -->

# Chapter 6: Advanced Topics in Computability Theory

<!-- PAGE 217 -->

[Source: PDF page 217]

In this chapter we delve into four deeper aspects of computability theory: (1) the recursion theorem, (2) logical theories, (3) Turing reducibility, and (4) descriptive complexity. The topic covered in each section is mainly independent of the others, except for an application of the recursion theorem at the end of the section on logical theories. Part Three of this book doesn’t depend on any material from this chapter.

<!-- BEGIN SECTION 6.1 -->

## Section 6.1: The Recursion Theorem

The recursion theorem is a mathematical result that plays an important role in advanced work in the theory of computability. It has connections to mathematical logic, the theory of self-reproducing systems, and even computer viruses. To introduce the recursion theorem, we consider a paradox that arises in the study of life. It concerns the possibility of making machines that can construct replicas of themselves. The paradox can be summarized in the following manner.

217

<!-- PAGE 218 -->

[Source: PDF page 218]

1. Living things are machines.

2. Living things can self-reproduce.

3. Machines cannot self-reproduce.

Statement | is a tenet of modern biology. We believe that organisms operate in a mechanistic way. Statement 2 is obvious. The ability to self-reproduce is an essential characteristic of every biological species.

For statement 3, we make the following argument that machines cannot selfreproduce. Consider a machine that constructs other machines, such as an automated factory that produces cars. Raw materials go in at one end, the manufacturing robots follow a set of instructions, and then completed vehicles come out the other end.

We claim that the factory must be more complex than the cars produced, in the sense that designing the factory would be more difficult than designing a car. This claim must be true because the factory itself has the car’s design within it, in addition to the design of all the manufacturing robots. The same reasoning applies to any machine A that constructs a machine B: A must be more complex than B. But a machine cannot be more complex than itself. Consequently, no machine can construct itself, and thus self-reproduction is impossible.

How can we resolve this paradox? The answer is simple: Statement 3 is incorrect. Making machines that reproduce themselves is possible. The recursion theorem demonstrates how.

### Subsection: Self-Reference

Let’s begin by making a Turing machine that ignores its input and prints out a copy of its own description. We call this machine SELF. To help describe SELF, we need the following lemma.

#### Lemma 6.1

There is a computable function g: &*—> &*, where if w is any string, g(w) is the description of a Turing machine P,, that prints out w and then halts.

PROOF Once we understand the statement of this lemma, the proof is easy. Obviously, we can take any string w and construct from it a Turing machine that has w built into a table so that the machine can simply output w when started. The following TM Q computes q(t).

Q = “On input string w:

1. Construct the following Turing machine P,,.

P,, = “On any input:

1. Erase input.

2. Write w on the tape.

3. Halt.”

2. Output (P,,).”

<!-- PAGE 219 -->

[Source: PDF page 219]

The Turing machine SELF is in two parts, A and B. We think of A and B as being two separate procedures that go together to make up SELF. We want SELF to print out (SELF) = (AB).

Part A runs first and upon completion passes control to B. The job of A is to print out a description of B, and conversely the job of B is to print out a description of A. The result is the desired description of SELF. The jobs are similar, but they are carried out differently. We show how to get part A first.

For A we use the machine P;gy, described by q((B)), which is the result of applying the function qg to (B). Thus part A is a Turing machine that prints out (B). Our description of A depends on having a description of B. So we can’t complete the description of A until we construct B. Now for part B. We might be tempted to define B with q((A)), but that doesn’t make sense! Doing so would define B in terms of A, which in turn is defined in terms of B. That would be a circular definition of an object in terms of itself, a logical transgression. Instead, we define B so that it prints A by using a different strategy: B computes A from the output that A produces. We defined (A) to be g((B)). Now comes the tricky part: If B can obtain (B), it can apply g to that and obtain (A). But how does B obtain (B)? It was left on the tape when A finished! So B only needs to look at the tape to obtain (B). Then after B computes g((B)) = (A), it combines A and B into a single machine and writes its description (AB) = (SELF) on the tape. In summary, we have:

A= Piz), and

B= “On input (4), where VM is a portion of a TM:

1. Compute q((\/)).

2. Combine the result with (47) to make a complete TM.

3. Print the description of this TM and halt.”

This completes the construction of SELF, for which a schematic diagram is presented in the following figure.

#### Figure 6.2

Caption: Schematic of SELF, a TM that prints its own description

[Figure description: SELF consists of parts A and B. Part A prints a description of B; part B uses that description to reconstruct A and combines the pieces, producing a description of the whole machine.]

<!-- PAGE 220 -->

[Source: PDF page 220]

If we now run SELF we observe the following behavior.

1. First A runs. It prints (B) on the tape.

2. B starts. It looks at the tape and finds its input, (B).

3. B calculates g((B)) = (A) and combines that with (B) into a

TM description, (SELF).

4. B prints this description and halts.

We can easily implement this construction in any programming language to obtain a program that outputs a copy of itself. We can even do so in plain English. Suppose that we want to give an English sentence that commands the reader to print a copy of the same sentence. One way to do so is to say:

Print out this sentence.

This sentence has the desired meaning because it directs the reader to print a copy of the sentence itself. However, it doesn’t have an obvious translation into a programming language because the self-referential word “this” in the sentence usually has no counterpart. But no self-reference is needed to make such a sentence, Consider the following alternative.

Print out two copies of the following, the second one in quotes: “Print out two copies of the following, the second one in quotes:”

In this sentence, the self-reference is replaced with the same construction used to make the TM SELF. Part B of the construction is the clause:

Print out two copies of the following, the second one in quotes:

Part A is the same, with quotes around it. A provides a copy of B to B so B can process that copy as the TM does. The recursion theorem provides the ability to implement the self-referential this into any programming language. With it, any program has the ability to refer to its own description, which has certain applications, as you will see. Before getting to that we state the recursion theorem itself. The recursion theorem extends the technique we used in constructing SELF so that a program can obtain its own description and then go on to compute with it, instead of merely printing it out.

#### Theorem 6.3

Recursion theorem [Let T be a Turing machine that computes a function t: &* x D*—>k*. There is a Turing machine R that computes a function r: O*-—+%*, where for every w,

r(w) = t(⟨R⟩, w).

The statement of this theorem seems a bit technical, but it actually represents something quite simple. To make a Turing machine that can obtain its own description and then compute with it, we need only make a machine, called T

<!-- PAGE 221 -->

[Source: PDF page 221]

in the statement, that receives the description of the machine as an extra input. Then the recursion theorem produces a new machine R, which operates exactly as T does but with R’s description filled in automatically.

PROOF The proof is similar to the construction of SELF. We construct a TM Rin three parts, A, B, and T, where T is piven by the statement of the theorem; a schematic diagram is presented in the following figure.

#### Figure 6.4

Caption: Schematic of R

[Figure description: The recursion-theorem machine R combines parts A, B, and T. A and B generate the description of the complete machine, and T then uses that description together with the original input.]

Here, A is the Turing machine Pig) described by q((BT)). To preserve the input w, we redesign q so that P,gr) writes its output following any string preexisting on the tape. After A runs, the tape contains w({ BT). Again, B is a procedure that examines its tape and applies gq to its contents. The result is (A). Then B combines A, B, and T into a single machine and obtains its description (ABT) = (2). Finally, it encodes that description together with w, places the resulting string (2, w) on the tape, and passes control to T.

### Subsection: Terminology For The Recursion Theorem

The recursion theorem states that Turing machines can obtain their own description and then go on to compute with it. At first glance this capability may seem to be useful only for frivolous tasks such as making a machine that prints a copy of itself. But, as we demonstrate, the recursion theorem is a handy tool for solving certain problems concerning the theory of algorithms. You can use the recursion theorem in the following way when designing Turing machine algorithms. If you are designing a machine M, you can include the phrase “obtain own description (A4)” in the informal description of M’s algorithm. Upon having obtained its own description, M can then go on to use it as it would use any other computed value. For example, M might simply print out (M) as happens in the TM SELF, or it might count the number of states in (/), or possibly even simulate (M). To illustrate this method we use the recursion theorem to describe the machine SELF.

<!-- PAGE 222 -->

[Source: PDF page 222]

SELF = “On any input:

1. Obtain, via the recursion theorem, own description (SELF).

2. Print (SELF).”

The recursion theorem shows how to implement the “obtain own description” construct. To produce the machine SELF, we first write the following machine T.

T = “On input (M, w):

1. Print (M/) and halt.”

The TM T receives a description of aTM M and a string w as input, and it prints the description of Mf. Then the recursion theorem shows how to obtain a TM R, which on input w, operates like T on input (f, w). Thus & prints the description of R, exactly what is required of the machine SELF.

### Subsection: Applications

A computer virus is a computer program that is designed to spread itself among computers. Aptly named, it has much in common with a biological virus. Computer viruses are inactive when standing alone as a piece of code, but when placed appropriately in a host computer, thereby “infecting” it, they can become activated and transmit copies of themselves to other accessible machines. Various media can transmit viruses, including the Internet and transferable disks. In order to carry out its primary task of self-replication, a virus may contain the construction described in the proof of the recursion theorem. Let’s now consider three theorems whose proofs use the recursion theorem. An additional application appears in the proof of Theorem 6.17 in Section 6.2. First we return to the proof of the undecidability of Atm. Recall that we earlier proved it in Theorem 4.11, using Cantor’s diagonal method. The recursion theorem gives us a new and simpler proof.

#### Theorem 6.5

Atm is undecidable.

PROOF We assume that Turing machine H decides Atm, for the purposes of obtaining a contradiction. We construct the following machine B.

B= “On input w:

1. Obtain, via the recursion theorem, own description (B).

2. Run F on input (B, wv).

3. Do the opposite of what H says. That is, accept if H rejects and

reject if H accepts.”

Running B on input w does the opposite of what H declares it does. Therefore HT cannot be deciding Aty. Done!

<!-- PAGE 223 -->

[Source: PDF page 223]

The following theorem concerning minima! Turing machines is another application of the recursion theorem.

#### Definition 6.6

If M is a Turing machine, then we say that the length of the description ⟨M⟩ of M is the number of symbols in the string describing M. Say that M is minimal if there is no Turing machine equivalent to M that has a shorter description. Let

MIN_TM = {⟨M⟩ | M is a minimal TM}.

#### Theorem 6.7

MIN yw is not Turing-recognizable.

PROOF Assume thatsome TM & enumerates MIN yy and obtain a contradiction. We construct the following TM C.

C = “On input w:

1. Obtain, via the recursion theorem, own description (C).

2. Run the enumerator £ untila machine D appears with a longer

description than that of C.

3. Simulate D on input w.”

Because MIN yy is infinite, £’s list must contain a TM with a longer description than C’s description. Therefore step 2 of C eventually terminates with some TM D that is longer than C. Then C simulates D and so is equivalent to it. Because C’ is shorter than D and is equivalent to it, D cannot be minimal. But D appears on the list that E produces. Thus we have a contradiction.

Our final application of the recursion theorem is a type of fixed-point theorem. A fixed point of a function is a value that isn’t changed by application of the function. In this case we consider functions that are computable transformations of Turing machine descriptions. We show that for any such transformation some Turing machine exists whose behavior is unchanged by the transformation. This theorem is sometimes called the fixed-point version of the recursion theorem.

#### Theorem 6.8

Let t: &*—-+%* be a computable function. Then there is a Turing machine F for which ¢((F)) describes a Turing machine equivalent to F. Here we'll assume that if a string isn’t a proper Turing machine encoding, it describes a Turing machine that always rejects immediately.

<!-- PAGE 224 -->

[Source: PDF page 224]

In this theorem, ¢ plays the role of the transformation, and F is the fixed point.

PROOF Let F be the following Turing machine.

F = “Qn input w:

1. Obtain, via the recursion theorem, own description (F).

2. Compute t((F)) to obtain the description of a TM G.

3. Simulate G on w.”

Clearly, (F) and t((F')) = (G) describe equivalent Turing machines because F simulates G.

<!-- END SECTION 6.1 -->

<!-- BEGIN SECTION 6.2 -->

## Section 6.2: Decidability of Logical Theories

Mathematical logic is the branch of mathematics that investigates mathematics itself. It addresses questions such as: What is a theorem? What is a proof? What is truth? Can an algorithm decide which statements are true? Are all true statements provable? We’ll touch on a few of these topics in our brief introduction to this rich and fascinating subject. We focus on the problem of determining whether mathematical statements are true or false and investigate the decidability of this problem. The answer depends on the domain of mathematics from which the statements are drawn. We examine two domains: one for which we can give an algorithm to decide truth and another for which this problem is undecidable. First we need to set up a precise language to formulate these problems. Our intention is to be able to consider mathematical statements such as

[OCR uncertain: 1. Vq spVx,y |p>q A (a,y>1— ayAp) |,]

[OCR uncertain: 2. Va,b,c,n [(a,b,c>0 An>2)—- a+b" zc" |, and]

[OCR uncertain: 3. VqpVi.y [p>q A (2,y>1 — (ayAp A ry#pt2)) |.]

Statement 1 says that infinitely many prime numbers exist, which has been known to be true since the time of Euclid, about 2,300 years ago. Statement 2 is Fermat’s last theorem, which been known to be true only since Andrew Wiles proved it a few years ago. Finally, statement 3 says that infinitely many prime pairs! exist. Known as the twin prime conjecture, it remains unsolved. To consider whether we could automate the process of determining which of these statements are true, we treat such statements merely as strings and define a language consisting of those statements that are true. Then we ask whether this language is decidable.

'Prime pairs are primes that differ by 2.

<!-- PAGE 225 -->

[Source: PDF page 225]

To make this a bit more precise, let’s describe the form of the alphabet of this language:

[OCR uncertain: {A,V,7.(,),V,@,4, Bi, ..., Rel.]

The symbols A, V, and 7, are called Boolean operations, “(” and “)” are the parentheses, the symbols V and 5 are called quantifiers; the symbol x is used to denote variables; and the symbols Rj, ..., Ry are called relations.

A formula is a well-formed string over this alphabet. For completeness, we’ll sketch the technical but obvious definition of a well-formed formula here, but feel free to skip this part and go on to the next paragraph. A string of the form Ri(a1,...,2,)) is an atomic formula. The value j is the arity of the relation symbol R;. All appearances of the same relation symbol in a well-formed formula must have the same arity. Subject to this requirement a string ¢ is a formula if it

1. is an atomic formula,

2. has the form ¢; A $2 or @, V d2 or 7@,, where @; and @2 are smaller formulas, or

3. has the form Jz; | é, ] or Vz; [¢1 ], where @, is a smaller formula.

A quantifier may appear anywhere in a mathematical statement. Its scope is the fragment of the statement appearing within the matched pair of parentheses or brackets following the quantified variable. We assume that all formulas are in prenex normal form, where all quantifiers appear in the front of the formula. A variable that isn’t bound within the scope of a quantifier is called a free variable. A formula with no free variables is called a sentence or statement.

#### Example 6.9

Among the following examples of formulas, only the last one is a sentence.

[OCR uncertain: 1. Ry (a1) A Ro(ar, 22,73)]

2. Van1 [Ry (x1) A Ro (21, Za, x3) |

[OCR uncertain: 3. Vary dre dr3 [Ri (a1) A Ro(a1, £2, 43) |.]

Having established the syntax of formulas, let’s discuss their meanings. The Boolean operations and the quantifiers have their usual meanings, but to determine the meaning of the variables and relation symbols we need to specify two items. One is the wmiverse over which the variables may take values. The other is an assignment of specific relations to the relation symbols. As we described in Section 0.2 (page 8), a relation is a function from k-tuples over the universe to { TRUE, FALSE}. The arity of a relation symbol must match that of its assigned relation.

2T£ we need to write several variables in a formula, we use the symbols w, y, z, or 21, £2, x3, and so on. We don’t list all the infinitely many possible variables in the alphabet to keep the alphabet finite. Instead, we list only the variable symbol «, and use strings of «’s to indicate other variables, as in xx for v2, xxx for x3, and so on.

<!-- PAGE 226 -->

[Source: PDF page 226]

A universe together with an assignment of relations to relation symbols is called a model.> Formally we say that a model M is a tuple (U, P;. .... Px), where U is the universe and P, through FP; are the relations assigned to symbols R, through R,. We sometimes refer to the language of a model to be the collection of formulas that use only the relation symbols the model assigns and that use each relation symbol with the correct arity. If ¢ is a sentence in the language of a model, ¢ is either true or false in that model. If ¢ is true in a model M, we say that M is a model of ¢.

If you feel overwhelmed by these definitions, concentrate on our objective in stating them. We want to set up a precise language of mathematical statements so that we can ask whether an algorithm can determine which are true and which are false. The following two examples should be helpful.

#### Example 6.10

Let ¢ be the sentence Vx Vy | Ri(x,y) V Ri(y,x) |. Let model M, = (WV, <) be the model whose universe is the natural numbers and which assigns the “less than or equal” relation to the symbol R;. Obviously, ¢ is true in model M, because either a < b or b < a for any two natural numbers a and b. However, if My, assigned “less than” instead of “less than or equal” to R,, then ¢ would not be true because it fails when x and y are equal.

If we know in advance which relation will be assigned to R;, we may use the customary symbol for that relation in place of R; with infix notation rather than prefix notation if customary for that symbol. Thus with model M, in mind, we could write ¢ as Vr Vy [a<y Vy<ax |.

#### Example 6.11

Now let Mz be the model whose universe is the real numbers ® and that assigns the relation PLUS to R1, where PLUS(a, b,c) = TRUE whenever a + b = c. Then Mg is a model of y = Vy ax Ry (a, 2, Y) |. However, if VV were used for the universe instead of R in Mg, the sentence would be false. As in Example 6.10, we may write y as Vy dx [ x +a = y| in place of Vy Ja | Ri(x.2,y) | when we know in advance that we will be assigning the addition relation to R;.

As Example 6.11 illustrates, we can represent functions such as the addition function by relations. Similarly, we can represent constants such as 0 and 1 by relations. Now we give one final definition in preparation for the next section. If M is a model, we let the theory of M, written Th(M), be the collection of true sentences in the language of that model.

3A model is also variously called an interpretation or a structure.

<!-- PAGE 227 -->

[Source: PDF page 227]

### Subsection: A Decidable Theory

Number theory is one of the oldest branches of mathematics and also one of its most difficult. Many innocent looking statements about the natural numbers with the plus and times operations have confounded mathematicians for centuries, such as the twin prime conjecture mentioned earlier.

In one of the celebrated developments in mathematical logic, Alonzo Church, building on the work of Kurt Gédel, showed that no algorithm can decide in general whether statements in number theory are true or false. Formally, we write (V+. x) to be the model whose universe is the natural numbers* with the usual + and x relations. Church showed that Th(V.+, x), the theory of this model, is undecidable.

Before looking at this undecidabie theory, let’s examine one that is decidable. Let (WV, +) be the same model, without the x relation. Its theory is Th(W, +). For example, the formula Va dy [wx +a= y | is true and is therefore a member of Th(W, +), but the formula dyVx | «+a = y| is false and is therefore not a member.

#### Theorem 6.12

Th(NV, +) is decidable.

PROOF IDEA This proof is an interesting and nontrivial application of the theory of finite automata that we presented in Chapter 1. One fact about finite automata that we use appears in Problem 1.32 (page 88) where you were asked to show that they are capable of doing addition if the input is presented in a special form. The input describes three numbers in parallel, by representing one bit of each number in a single symbol from an eight-symbol alphabet. Here we use a generalization of this method to present i-tuples of numbers in parallel using an alphabet with 2? symbols. We give an algorithm that can determine whether its input, a sentence ¢ in the language of (A, +), is true in that model. Let

[OCR uncertain: @ = Qi) Qoxe +++ Qrary [a].]

where Q;, ...,Q; each represent either J or V and 2 is a formula without quantifiers that has variables 71, ...,2;. For each i from 0 to /, define formula @; to be

[OCR uncertain: 1 = Qivitigs Qipotiga ++ Quy [w].]

Thus o9 = @ and @ = w. Formula @; has i free variables. For a), ....a; € MN write ¢;(a1, ...,a;) to be the sentence obtained by substituting the constants a, ....a; for the variables U1, ..-,2; in dj. For each i from 0 to J, the algorithm constructs a finite automaton A; that

4Σor convenience in this chapter, we change our usual definition of A’ to be {0, 1, 2,...}.

<!-- PAGE 228 -->

[Source: PDF page 228]

recognizes the collection of strings representing t-tuples of numbers that make @ true. The algorithm begins by constructing A; directly, using a generalization of the method in the solution to Problem 1.32. Then, for each i from | down to 1, it uses A; to construct A;_1. Finally, once the algorithm has Ao, it tests whether Ap accepts the empty string. If it does, @ is true and the algorithm accepts.

PROOF For i > 0 define the alphabet

0) 0 ie) 0 1

[OCR uncertain: y= r]odtdedtd did... ds]

ie] 0) 1 1 1

0 1 ce] 1 1

Hence %; contains all size 7 columns of Os and 1s. A string over U, represents 7 binary integers (reading across the rows). We also define No = {[{]}, where [} is a symbol. We now present an algorithm that decides Th(V, +). On input ¢ where ¢ is a sentence, the algorithm operates as follows. Write @ and define @; for each i from 0 to J, as in the proof idea. For each such 7 construct a finite automaton A; from @; that accepts strings over ΣΣ corresponding to i-tuples a, ..., a; whenever @;(a1, ...,a,) is true, as follows. To construct the first machine A), observe that ¢; = w is a Boolean combination of atomic formulas. An atomic formula in the language of Th(WV, +) is a single addition. Finite automata can be constructed to compute any of these individual relations corresponding to a single addition and then combined to give the automaton A;. Doing so involves the use of the regular language closure constructions for union, intersection, and complementation to compute Boolean combinations of the atomic formulas. Next, we show how to construct A; from Ajay. If & = Sri, bi41, we construct A; to operate as Aj,1 operates, except that it nondeterministically guesses the value of a;41 instead of receiving it as part of the input. More precisely, A; contains a state for each Aj, state and a new start state. Every time A; reads a symbol

[OCR uncertain: b,]

[OCR uncertain: b,-1]

b, I,

where every b; € {0,1} is a bit of the number a;, it nondeterministically guesses z Σ {0,1} and simulates A;,; on the input symbol

[OCR uncertain: by]

[OCR uncertain: bea]

[OCR uncertain: by]

[OCR uncertain: Lz J°*]

Initially, A; nondeterministically guesses the leading bits of z corresponding to suppressed leading 0s in b; through b; by nondeterministically branching from its new start state to all states that A;,, could reach from its start state with input

<!-- PAGE 229 -->

[Source: PDF page 229]

strings of the symbols

[OCR uncertain: 0 0]

[OCR uncertain: oe]

0 1

in Σ 441. Clearly, A; accepts its input (a1, ...,a;) if some aj+1 exists where A;,1 accepts (G1. ...,@i41).

If 6; = Vaig1 Oi41, it is equivalent to ~J2;+17 ¢;41. Thus we can construct the finite automaton that recognizes the complement of the language of A;+1, then apply the preceding construction for the 3 quantifier, and finally apply complementation once again to obtain A;.

Finite automaton Ag accepts any input iff 9 is true. So the final step of the algorithm tests whether Ap accepts e. If it does, @ is true and the algorithm accepts; otherwise, it rejects.

### Subsection: An Undecidable Theory

As we mentioned earlier, ThUV, +, x) is an undecidable theory. No algorithm exists for deciding the truth or falsity of mathematical statements, even when restricted to the language of (\’, +. x). This theorem has great importance philosophically because it demonstrates that mathematics cannot be mechanized. We state this theorem, but give only a brief sketch of its proof.

#### Theorem 6.13

Th(N, +, x) is undecidable.

Although it contains many details, the proof of this theorem is not difficult conceptually. It follows the pattern of the other proofs of undecidability presented in Chapter 4. We show that Th(N, +, x) is undecidable by reducing Atm to it, using the computation history method as previously described (page 192). The existence of the reduction depends on the following lemma.

#### Lemma 6.14

Let M be a Turing machine and w a string. We can construct from M and wa formula @,4,,, in the language of Th(W, +, x) that contains a single free variable a, whereby the sentence Ax @as.y is true iff Af accepts w.

PROOF IDEA Formula @;4,y “says” that x is a (suitably encoded) accepting computation history of Af on w. Of course, x actually is just a rather large integer, but it represents a computation history in a form that can be checked by using the + and x operations. The actual construction of @as,~ is too complicated to present here. It extracts individual symbols in the computation history with the + and x operations to check: the start configuration for Mf on w; that each configuration legally

<!-- PAGE 230 -->

[Source: PDF page 230]

follows from the one preceding it; and finally that the last configuration is accepting.

PROOF OF THEOREM 6.13 We give a mapping reduction from Atm to Th(V,+, x). The reduction constructs the formula @ay,~ from the input (Af, w), using Lemma 6.14. Then it outputs the sentence da 6y7,w.

Next, we sketch the proof of Kurt Gédel’s celebrated incompleteness theorem. Informally, this theorem says that, in any reasonable system of formalizing the notion of provability in number theory, some true statements are unprovable.

Loosely speaking, the formal proof 7 of a statement ¢ is a sequence of statements, S),52,...,5;, where S; = @ Each S; follows from the preceding statements and certain basic axioms about numbers, using simple and precise rules of implication. We don’t have space to define the concept of proof, but for our purposes assuming the following two reasonable properties of proofs will be enough.

1. The correctness of a proof of a statement can be checked by machine. Formally, {(. 7)| 7 is a proof of o} is decidable.

2. The system of proofs is sound. That is, if a statement is provable (i-e., has a

proof), it is true.

If a system of provability satisfies these two conditions, the following three theorems hold.

#### Theorem 6.15

The collection of provable statements in Th(V, +, x) is Turing-recognizable.

PROOF The following algorithm P accepts its input ¢ if @ is provable. Algorithm P tests each string as a candidate for a proof 7 of @, using the proof checker assumed in provability property 1. If it finds that any of these candidates is a proof, it accepts.

Now we can use the preceding theorem to prove our version of the incompleteness theorem.

<!-- PAGE 231 -->

[Source: PDF page 231]

#### Theorem 6.16

Some true statement in Th(V, +, x) is not provable.

PROOF Weé give a proof by contradiction. We assume to the contrary that al true statements are provable. Using this assumption, we describe an algorithm D that decides whether statements are true, contradicting Theorem 6.13.

On input ¢ algorithm D operates by running algorithm P given in the proo of Theorem 6.15 in parallel on inputs @ and >@. One of these two statements is true and thus by our assumption is provable. Therefore P must halt on one of the two inputs. By provability property 2, if @ is provable, then @ is true, and if =@ is provable, then @ is false. So algorithm D can decide the truth or falsity of o.

In the final theorem of this section we use the recursion theorem to give an explicit sentence in the language of (VV, +, x) that is true but not provable. In Theorem 6.16 we demonstrated the existence of such a sentence but didn’t actually describe one, as we do now.

#### Theorem 6.17

The sentence (inprovable, aS described in the proof of this theorem, is unprovable.

PROOF IDEA Construct a sentence that says: “This sentence is not provable,” using the recursion theorem to obtain the self-reference.

PROOF Let S be a TM that operates as follows.

S = “On any input:

1. Obtain own description (S) via the recursion theorem.

2. Construct the sentence y) = Je | Os, | , using Lemma 6.14.

3. Run algorithm P from the proof of Theorem 6.15 on input q).

4. IE£fstage 3 accepts, accept. If it halts and rejects, reject.”

Let Wunprovable be the sentence ~ described in stage 2 of algorithm S. That sentence is true iff S doesn’t accept 0 (the string 0 was selected arbitrarily). If S finds a proof of Wunprovabie, S accepts 0, and the sentence would thus be false. A false sentence cannot be provable, so this situation cannot occur. The only remaining possibility is that S fails to find a proof of Wunprovable and so S doesn’t accept 0. But then tunprovable is true, as we claimed.

<!-- PAGE 232 -->

[Source: PDF page 232]

<!-- END SECTION 6.2 -->

<!-- BEGIN SECTION 6.3 -->

## Section 6.3: Turing Reducibility

We introduced the reducibility concept in Chapter 5 as a way of using a solution to one problem to solve other problems. Thus, if A is reducible to B, and we find a solution to B, we can obtain a solution to A. Subsequently, we described mapping reducibility, a specific form of reducibility. But does mapping reducibility capture our intuitive concept of reducibility in the most general way? It doesn’t.

For example, consider the two languages Atm and Aty. Intuitively, they are reducible to one another because a solution to either could be used to solve the other by simply reversing the answer. However, we know that At is not mapping reducible to Atm because Atm is Turing-recognizable but Atm isn’t. Here we present a very general form of reducibility, called Turing reducibility, which captures our intuitive concept of reducibility more closely.

#### Definition 6.18

An oracle for a language B is an external device that is capable of reporting whether any string w is a member of B. An oracle Turing machine is a modified Turing machine that has the additional capability of querying an oracle. We write Mᴮ to describe an oracle Turing machine that has an oracle for language B.

We aren’t concerned with the way the oracle determines its responses. We use the term oracle to connote a magical ability and consider oracles for languages that aren’t decidable by ordinary algorithms, as the following example shows.

#### Example 6.19

Consider an oracle for Atyy. An oracle Turing machine with an oracle for Aty can decide more languages than an ordinary Turing machine can. Such a machine can (obviously) decide Atm itself, by querying the oracle about the input. It can also decide Erm, the emptiness testing problem for TMs with the following procedure called T4™.

T4™ = “On input (M), where M is a TM:

1. Construct the following TM NV.

N = “On any input:

1. Run M in parallel on all strings in S*.

2. If M accepts any of these strings, accept.”

2. Query the oracle to determine whether (V0) € Atm.

3. If the oracle answers NO, accept; if YES, reject.”

<!-- PAGE 233 -->

[Source: PDF page 233]

If 44’s language isn’t empty, N will accept every input and, in particular, input 0. Hence the oracle will answer YES, and T4™ will reject. Conversely, if M’s language is empty, 74™ will accept. Thus T74™ decides Et. We say that Et is decidable relative to Atm. That brings us to the definition of Turing reducibility.

#### Definition 6.20

Language A is Turing reducible to language B, written A ≤_T B, if A is decidable relative to B.

Example 6.19 shows that Eym is Turing reducible to Atm. Turing reducibility satisfies our intuitive concept of reducibility as shown by the following theorem.

#### Theorem 6.21

If A <7 B and B is decidable, then A is decidable.

PROOF If B is decidable, then we may replace the oracle for B by an actual procedure that decides B. Thus we may replace the oracle Turing machine that decides A by an ordinary Turing machine that decides A.

Turing reducibility is a generalization of mapping reducibility. If A <., B then A <y; B, because the mapping reduction may be used to give an oracle Turing machine that decides A relative to B. An oracle Turing machine with an oracle for Atm is very powerful. It can solve many problems that are not solvable by ordinary Turing machines. But even such a powerful machine cannot decide all languages (see Problem 6.4).

<!-- END SECTION 6.3 -->

<!-- BEGIN SECTION 6.4 -->

## Section 6.4: A Definition of Information

The concepts algorithm and information are fundamental in computer science. While the Church—Iuring thesis gives a universally applicable definition of algorithm, no equally comprehensive definition of information is known. Instead of a single, universal definition of information, several definitions are used— depending upon the application. In this section we present one way of defining information, using computability theory.

<!-- PAGE 234 -->

[Source: PDF page 234]

We start with an example. Consider the information content of the following two binary sequences:

A = 0101010101010101010101010101010101010101

B= 1110010110100011101010000111010011010111

Intuitively, sequence A contains little information because it is merely a repetition of the pattern 01 twenty times. In contrast, sequence B appears to contain more information. We can use this simple example to illustrate the idea behind the definition of information that we present. We define the quantity of information contained in an object to be the size of that object’s smallest representation or description. By a description of an object we mean a precise and unambiguous characterization of the object so that we may recreate it from the description alone. Thus sequence A contains little information because it has a small description, whereas sequence B apparently contains more information because it seems to have no concise description. Why do we consider only the shortest description when determining an object’s quantity of information? We may always describe an object, such as a string, by placing a copy of the object directly into the description. Thus we can obviously describe the preceding string B with a table that is 40 bits long containing a copy of 8. This type of description is never shorter than the object itself and doesn’t tell us anything about its information quantity. However, a description that is significantly shorter than the object implies that the information contained within it can be compressed into a small volume, and so the amount of information can’t be very large. Llence the size of the shortest description determines the amount of information. Now we formalize this intuitive idea. Doing so isn’t difficult, but we must do some preliminary work. First, we restrict our attention to objects that are binary strings. Other objects can be represented as binary strings, so this restriction doesn’t limit the scope of the theory. Second, we consider only descriptions that are themselves binary strings. By imposing this requirement, we may easily compare the length of the object with the length of its description. In the next section, we consider the type of description that we allow.

### Subsection: Minimal Length Descriptions

Many types of description language can be used in the definition of information. Selecting which language to use affects the characteristics of the definition. Our description language is based on algorithms.

<!-- PAGE 235 -->

[Source: PDF page 235]

One way to use algorithms to describe strings is to construct a Turing machine that prints out the string when it is started on a blank tape and then represent that Turing machine itself as a string. Thus the string representing the Turing machine is a description of the original string. A drawback to this approach is that a Turing machine cannot represent a table of information concisely with its transition function. Representing a string of n bits might use n states and n rows in the transition function table. That would result in a description that is excessively long for our purpose. Instead, we use the following more concise description language. We describe a binary string 2 with a Turing machine M and a binary input w to M. The length of the description is the combined length of representing M and w. We write this description with our usual notation for encoding several objects into a single binary string (AZ, w). But here we must pay additional attention to the encoding operation (- ,-) because we need to produce a concise result. We define the string (4, w) to be (A4)w, where we simply concatenate the binary string w onto the end of the binary encoding of Mf. The encoding (M) of M may be done in any standard way, except for the subtlety that we describe in the next paragraph. (Don’t worry about this subtle point on your first reading of this material. For now, skip past the next paragraph and the following figure.) Concatenating w onto the end of (4) to yield a description of x might run into trouble if the point at which (7) ends and w begins is not discernible from the description itself. Otherwise, several ways of partitioning the description (M)w into a syntactically correct TM and an input may occur, and then the description would be ambiguous and hence invalid. We avoid this problem by ensuring that we can locate the separation between (M) and w in (M)w. One way to do so is to write each bit of (A2) twice, writing 0 as 00 and 1 as 11, and then follow it with 01 to mark the separation point. We illustrate this idea in the following figure, depicting the description (M, w) of some string x.

#### Figure 6.22

Caption: Example of the format of the description ⟨M, w⟩ of some string x

[Figure description: The encoding doubles every bit of ⟨M⟩, then inserts delimiter 01, then appends w. The doubling prevents 01 from occurring as an aligned encoded bit and allows the machine description and input to be separated.]

Now that we have fixed our description language we are ready to define our measure of the quantity of information in a string.

<!-- PAGE 236 -->

[Source: PDF page 236]

#### Definition 6.23

Let x be a binary string. The minimal description of x, written d(x), is the shortest string ⟨M, w⟩ where TM M on input w halts with x on its tape. If several such strings exist, select the lexicographically first among them. The descriptive complexity⁵ of x, written K(x), is

K(x) = |d(x)|.

In other words, K(x) is the length of the minimal description of x2. The definition of K(x) is intended to capture our intuition for the amount of information in the string x. Next we establish some simple results about descriptive complexity.

#### Theorem 6.24

∃c ∀x [K(x) ≤ |x| + c].

This theorem says that the descriptive complexity of a string is at most a fixed constant more than its length. The constant is a universal one, not dependent on the string.

PROOF To prove an upper bound on K(z) as this theorem claims, we need only demonstrate some description of x that is no longer than the stated bound. Then the minimal description of x may be shorter than the demonstrated description, but not longer.

Consider the following description of the string x. Let M be a Turing machine that halts as soon as it is started. This machine computes the identity function—its output is the same as its input. A description of x is simply (M)x. Letting c be the length of (7) completes the proof.

Theorem 6.24 illustrates how we use the input to the Turing machine to represent information that would require a significantly larger description if stored instead by using the machine’s transition function. It conforms to our intuition that the amount of information contained by a string cannot be (substantially) more than its length. Similarly, intuition says that the information contained by the string xx is not significantly more than the information contained by x. The following theorem verifies this fact.

> Descriptive complexity is called Kolmogorov complexity or Kolmogorov-Cbaitin complexity in some treatments.

<!-- PAGE 237 -->

[Source: PDF page 237]

#### Theorem 6.25

∃c ∀x [K(xx) ≤ K(x) + c].

PROOF Consider the following Turing machine M, which expects an input of the form (N,w), where N is a Turing machine and w is an input for it.

M = “On input (N,w) where N is a TM and w is a string:

1. Run N on w until it halts and produces an output string s.

2. Output the string ss.”

A description of xz is (M)d(x). Recall that d(:r) is a minimal description of x. The length of this description is |(A£)| + |d(a)|, which is c + K(x) where c is the length of (M).

Next we examine how the descriptive complexity of the concatenation ry of two strings x and y is related to their individual complexities. Theorem 6.24 might lead us to believe that the complexity of the concatenation is at most the sum of the individual complexities (plus a fixed constant), but the cost of combining two descriptions leads to a greater bound, as described in the following theorem.

#### Theorem 6.26

[OCR uncertain: AeVay [K(ay) < 2K(z) + K(y) +e].]

PROOF We construct a TM M that breaks its input w into two separate descriptions. The bits of the first description d(x) are all doubled and terminated with string 01 before the second description d(y) appears, as described in the text preceding Figure 6.22. Once both descriptions have been obtained, they are run to obtain the strings x and y and the output xy is produced. The length of this description of xy is clearly twice the complexity of x plus the complexity of y plus a fixed constant for describing M. This sum is

[OCR uncertain: 2K(zr) + K(y) +c,]

and the proof is complete.

We may improve this theorem somewhat by using a more efficient method of indicating the separation between the two descriptions. One way avoids doubling the bits of d(a). Instead we prepend the length of d(x) as a binary integer that has been doubled to differentiate it from d(x). The description still contains enough information to decode it into the two descriptions of x and y, and it now has length at most

2 log.(K(xz)) + K(x) + K(y) +.

<!-- PAGE 238 -->

[Source: PDF page 238]

Further small improvements are possible. However, as Problem 6.25 asks you to show, we cannot reach the bound K() + K(y) + ¢.

### Subsection: Optimality Of The Definition

Now that we have established some of the elementary properties of descriptive complexity and you have had a chance to develop some intuition, we discuss some features of the definitions.

Our definition of K(x) has an optimality property among all possible ways of defining descriptive complexity with algorithms. Suppose that we consider a general description language to be any computable function p: %*—- b* and define the minimal description of x with respect to p, written d,(x), to be the lexicographically shortest string s where p(s) = x. Define K,(x) = |d,(x)|.

For example, consider a programming language such as LISP (encoded into binary) as the description language. Then dyigp(x) would be the minimal LISP program that outputs 2, and Kyigp(xz) would be the length of the minimal program.

The following theorem shows that any description language of this type is not significantly more concise than the language of Turing machines and inputs that we originally defined.

#### Theorem 6.27

For any description language p, a fixed constant c exists that depends only on p, where

Vi | K(x) < Kp(x) +c].

PROOF IDEA We illustrate the idea of this proof by using the LISP example. Suppose that z has a short description w in LISP. Let M be a TM that can interpret LISP and use the LISP program for x as M’s input w. Then (M, w) is a description of x that is only a fixed amount larger than the LISP description of x. The extra length is for the LISP interpreter M/.

PROOF Take any description language p and consider the following Turing machine M.

M = “On input w:

1. Output p(w).”

Then (M)d,(z) is a description of « whose length is at most a fixed constant greater than K,(x). The constant is the length of (47).

<!-- PAGE 239 -->

[Source: PDF page 239]

### Subsection: Incompressible Strings And Randomness

Theorem 6.24 shows that a string’s minimal description is never much longer than the string itself. Of course for some strings, the minimal description may be much shorter if the information in the string appears sparsely or redundantly. Do some strings lack short descriptions? In other words, is the minimal description of some strings actually as long as the string itself? We show that such strings exist. These strings can’t be described any more concisely than simply writing them out explicitly.

#### Definition 6.28

Let x be a string. Say that x is c-compressible if

K(x) ≤ |x| − c.

If x is not c-compressible, we say that x is incompressible by c. If x is incompressible by 1, we say that x is incompressible.

In other words, if x has a description that is c bits shorter than its length, x is c-compressible. If not, x is incompressible by c. Finally, if « doesn’t have any description shorter than itself, « is incompressible. We first show that incompressible strings exist, and then we discuss their interesting properties. In particular, we show that incompressible strings look like strings that are obtained from random coin tosses.

#### Theorem 6.29

Incompressible strings of every length exist.

PROOF IDEA The number of strings of length n is greater than the number of descriptions of length less than n. Each description describes at most one string. Therefore some string of length 7 is not described by any description of length less than n. That string is incompressible.

PROOF The number of binary strings of length n is 2”. Each description is a binary string, so the number of descriptions of length less than n is at most the sum of the number of strings of each length up to n — 1, or

[OCR uncertain: S > M14 244484--¢ 92S 27-1.]

[OCR uncertain: O<i<n—1]

Σ_(0≤i≤n−1) 2^i = 1 + 2 + 4 + 8 + ⋯ + 2^(n−1) = 2^n − 1.

<!-- PAGE 240 -->

[Source: PDF page 240]

#### Corollary 6.30

At least 2" ~ 2”~°*! + 1 strings of length n are incompressible by c.

PROOF Asin the proof of Theorem 6.29, at most 2”~ “+! — 1 strings of length n are c-compressible, because at most that many descriptions of length at most n —c exist. The remaining 2” — (2”~¢°*! — 1) are incompressible by c.

Incompressible strings have many properties that we would expect to find in randomly chosen strings. For example, we can show that any incompressible string of length n has roughly an equal number of 0s and 1s, and that the length of its longest run of Os is approximately logy n, as we would expect to find in a random string of that length. Proving such statements would take us too far afield into combinatorics and probability, but we will prove a theorem that forms the basis for these statements. That theorem shows that any computable property that holds for “almost all” strings also holds for all sufficiently long incompressible strings. As we mentioned in Section 0.2, a property of strings is simply a function f that maps strings to {TRUE, FALSE}. We say that a property bolds for almost all strings if the fraction of strings of length m on which it is FALSE approaches 0} as n grows large. A randomly chosen long string is likely to satisfy a computable property that holds for almost all strings. Therefore random strings and incompressible strings share such properties.

#### Theorem 6.31

Let f be a computable property that holds for almost all strings. Then, for any b > 0, the property f is FALSE on only finitely many strings that are incompressible by &.

PROOF Let M be the following algorithm.

M = “On input é, a binary integer:

1. Find the ith string s where f(s) = FALSE, considering the

strings ordered lexicographically.

2. Output string s.”

We can use M to obtain short descriptions of strings that fail to have property f as follows. For any such string «, let iz be the position or index of x on a list of all strings that fail to have property f, ordered by length and lexicographically within each length. Then (M,i,) is a description of x. The length of this description is |¢z| + ¢, where c is the length of (7). Because few strings fail to have property f, the index of x is small and its description is correspondingly short. Fix any number 6 > 0. Select n such that at most a 1/2°+°*! fraction of strings of length n or less fail to have property f. All sufficiently large n satisfy

<!-- PAGE 241 -->

[Source: PDF page 241]

this condition because f holds for almost all strings. Let x be a string of length n that fails to have property f. We have 2”*! — 1 strings of length n or less, so

[OCR uncertain: po ant} —1 n-b-c]

[OCR uncertain: ‘x Soper]

Therefore |i,| < —b—c, so the length of (M, iz) is at most (n—b—c)+c = n—b, which implies that

[OCR uncertain: K(z) <n~0.]

Thus every sufficiently long x that fails to have property f is compressible by 8. Hence only finitely many strings that fail to have property f are incompressible by 6, and the theorem is proved.

At this point exhibiting some examples of incompressible strings would be appropriate. However, as Problem 6.22 asks you to show, the K measure of complexity is not computable. Furthermore, no algorithm can decide in general whether strings are incompressible, by Problem 6.23. Indeed, by Problem 6.24, no infinite subset of them is Turing-recognizable. So we have no way to obtain long incompressible strings and would have no way to determine whether a string is incompressible even if we had one. The following theorem describes certain strings that are nearly incompressible, although it doesn’t provide a way to exhibit them explicitly.

#### Theorem 6.32

For some constant b, for every string x, the minimal description d(x) of x is incompressible by b.

PROOF Consider the following TM M:

M = “On input (R, y), where Ris a TM and y is a string:

1. Run Ron yand reject if its output is not of the form (S, z).

2. Run S on z and halt with its output on the tape.”

Let b be |(AZ)| + 1. We show that b satisfies the theorem. Suppose to the contrary that d(x) is b-compressible for some string x. Then

[OCR uncertain: \d(a(e))| < |d(e)| —b.]

But then (Af) d(d(x)) is a description of « whose length is at most

[OCR uncertain: \(M1)| + |d(d(a))| < (6 ~ 1) + ([d(a)| — 6) = |d(w)| — 1.]

This description of x is shorter than d(x), contradicting the latter’s minimality.

<!-- PAGE 242 -->

[Source: PDF page 242]

<!-- END SECTION 6.4 -->

## Exercises

### Exercise 6.1

Give an example in the spirit of the recursion theorem of a program in a real programming language (or a reasonable approximation thereof) that prints itself out.

### Exercise 6.2

Show that any infinite subset of MJN7t is not Turing-recognizable.

### Exercise 6.3

[OCR uncertain: Show thatif A <; Band B <; C then A <7 C.]

### Exercise 6.4

Let Atw’ = {(M,w)| M is an oracle TM and M4™ accepts w}. Show that Atm’

is undecidable relative to Atm.

### Exercise 6.5

Is the statement Jz Vy [at+y=y a member of Th(V’,+)? Why or why not?

What about the statement Jr Vy | e+y=x | ?

## Problems

### Problem 6.6

Describe two different Turing machines, . and N, that, when started on any

input, M@ outputs (NV) and N outputs (M).

### Problem 6.7

In the fixed-point version of the recursion theorem (Theorem 6.8) let the transformation t be a function that interchanges the states gaccept and reject in Turing machine descriptions. Give an example of a fixed point for ¢.

### Problem 6.8

[OCR uncertain: Show that Qs, £m EQ.]

### Problem 6.9

Use the recursion theorem to give an alternative proof of Rice’s theorem in Problem 5.28.

### Problem 6.10

Give a model of the sentence

beg = Va [ R(x, x) |

[OCR uncertain: AVex.y[ Riley) o Rily.2) |]

[OCR uncertain: AVx,y,2| (Ri(2,y) A Ri(y,2)) > Ri(x,z)}.]

### Problem 6.11

Let deq be defined as in Problem 6.10. Give a model of the sentence

[OCR uncertain: Or = eq]

[OCR uncertain: AV@,Yy [ Ri(a,y) a >Ra(z,y) |]

[OCR uncertain: Ave,y [>Ri(x,y) > (Re(x,y) ® Rely, 2) |]

[OCR uncertain: AVa,y.2 | (Ra(x.y) A Ra(y,2)) > Ra(e, 2) ]]

[OCR uncertain: AVex Ay | Ro(x.y)}.]

86.12 Let (NM, <) be the model with universe V and the “less than” relation. Show that

Th(N, <) is decidable.

<!-- PAGE 243 -->

[Source: PDF page 243]

### Problem 6.13

For each m > 1 let Z, = {0,1,2,...,m—1} and let Fn = (2Zm,+, x) be the

model whose universe is Z, and that has relations corresponding to the + and x relations computed modulo m. Show that for each m the theory Th(F,) is decidable.

### Problem 6.14

Show that for any two languages A and B a language J exists, where A <r J and

B<r J.

### Problem 6.15

Show that for any language A, a language B exists, where A <7 Band B gry A.

### Problem 6.16

Prove that there exist two languages A and B that are Turing-incomparable—that

is, where A £7 Band B &y A.

### Problem 6.17

Let A and B be two disjoint languages. Say that language C separates A and B

if A C Cand B C C. Describe two disjoint Turing-recognizable languages that aren't separable by any decidable language.

### Problem 6.18

In Corollary 4.18 we showed that the set of all languages is uncountable. Use this

result to prove that languages exist that are not recognizable by an oracle Turing machine with oracle for Atm.

### Problem 6.19

Recall the Post correspondence problem that we defined in Section 5.2 and its

associated language PCP. Show that PCP is decidable relative to Atm.

### Problem 6.20

Show how to compute the descriptive complexity of strings K(x) with an oracle

[OCR uncertain: for At.]

### Problem 6.21

Use the result of Problem 6.20 to give a function f that is computable with an

oracle for Atm, where for each n, f(m) is an incompressible string of length n.

### Problem 6.22

Show that the function K(z) is not a computable function.

### Problem 6.23

Show that the set of incompressible strings is undecidable.

### Problem 6.24

Show that the set of incompressible strings contains no infinite subset that is

Turing-recognizable.

### Problem 6.25

[OCR uncertain: Show that for any c, some strings x and y exist, where K(xy) > K(r) + K(y) +c.]

## Selected Solutions

### Solution 6.3

Say that MP decides A and M§ decides B. Use an oracle TM M3, where MY

decides A. Machine M3 simulates 1. Every time M; queries its oracle about some string z, machine Mg tests whether x € B and provides the answer to Mj. Because machine M3 doesn’t have an oracle for B and cannot perform that test directly, it simulates M2 on input x to obtain that information. Machine M3 can obtain the answer to M’s queries directly because these two machines use the same oracle, C.

### Solution 6.5

The statement dr Vy [zt+y=y | is amember of Th(V, +) because that statement

is true for the standard interpretation of + over the universe A’. Recall that we use NV = {0,1,2,...} in this chapter and so we may use x = 0. The statement daVy [ r+y=z | is nota member of Th(WV, +) because that statement isn’t true in this model. For any value of x, setting y = 1 causes r+-y==c to fail.

<!-- PAGE 244 -->

[Source: PDF page 244]

### Solution 6.9

Assume for the sake of contradiction that some TM X decides a property P, and P

satisfies the conditions of Rice’s theorem. One of these conditions says that TMs A and B exist where (A) € P and (B) ¢ P. Use A and Bto construct TM R:

R= “On input w:

1. Obtain own description (2) using the recursion theorem.

2. Run X on (R).

3. IfX accepts (A), simulate B on w.

If X rejects (Ff), simulate A on w.”

If (R) € P, then X accepts (2) and L(R) = L(B). But (B) ¢ P, contradicting (R) € P, because P agrees on TMs that have the same language. We arrive at a similar contradiction if (R) ¢ P. Therefore our original assumption is false. Every property satisfying the conditions of Rice’s theorem is undecidable.

### Solution 6.10

The statement ¢cq gives the three conditions of an equivalence relation. A model

(A, Ri), where A is any universe and ft; is any equivalence relation over A, is a model of deq. For example, let A be the integers Z and let Ri = {(2,7}| i € Z}.

### Solution 6.12

Reduce Th(V, <) to Th(WV,+), which we’ve already shown to be decidable. To

do so, show how to convert a sentence 1 over the language of Th(WV,<), to a sentence $2 over the language of Th(\V’,+) while preserving truth or falsity in the respective models. Replace every occurrence of ¢ < 7 in ¢1 by the formula 3k [ (@+k=7) A (k+k#k) | in @2, where & is a different new variable each time. Sentence @2 is equivalent to @1 because “i is less than 7” means that we can add a nonzero value to i and obtain 7. Putting ¢2 into prenex-normal form, as required by the algorithm for deciding Th(W, +), requires a bit of additional work. The new existential quantifiers are brought to the front of the sentence. To do so, these quantifiers must pass through Boolean operations that appear in the sentence. Quantifiers can be brought through the operations of A and V without change. Passing through — changes J to V and vice-versa. Thus ~ik y becomes the equivalent expression Vk sy, and ~Vk x) becomes 3k aw,

<!-- END CHAPTER 6 -->

---

# Part Three: Complexity Theory

<!-- PAGE 245 -->

[Source: PDF page 245. Part divider.]

---

<!-- PAGE 246 -->

[Source: PDF page 246]

[Blank page: no printed text.]

<!-- BEGIN CHAPTER 7 -->

# Chapter 7: Time Complexity

<!-- PAGE 247 -->

[Source: PDF page 247]

Even when a problem is decidable and thus computationally solvable in principle, it may not be solvable in practice if the solution requires an inordinate amount of time or memory. In this final part of the book we introduce computational complexity theory—an investigation of the time, memory, or other resources required for solving computational problems. We begin with time.

Our objective in this chapter is to present the basics of time complexity theory. First we introduce a way of measuring the time used to solve a problem. Then we show how to classify problems according to the amount of time required. After that we discuss the possibility that certain decidable problems require enormous amounts of time and how to determine when you are faced with such a problem.

<!-- BEGIN SECTION 7.1 -->

## Section 7.1: Measuring Complexity

Let’s begin with an example. Take the language A = {0*1*| k > 0}. Obviously A is a decidable language. How much time does a single-tape Turing machine need to decide A? We examine the following single-tape TM M; for A. We give

247

<!-- PAGE 248 -->

[Source: PDF page 248]

the Turing machine description at a low level, including the actual head motion on the tape so that we can count the number of steps that 7/1 uses when it runs.

M, = “On input string w:

1. Scan across the tape and reject if a 0 is found to the right of a 1.

2. Repeat if both 0s and 1s remain on the tape:

3. Scan across the tape, crossing off a single 0 and a single 1.

4. If Os still remain after all the 1s have been crossed off, or if 1s

still remain after all the 0s have been crossed off, reject. Otherwise, if neither Os nor 1s remain on the tape, accept.”

We analyze the algorithm for TM M, deciding A to determine how much time it uses.

The number of steps that an algorithm uses on a particular input may depend on several parameters. For instance, if the input is a graph, the number of steps may depend on the number of nodes, the number of edges, and the maximum degree of the graph, or some combination of these and/or other factors. For simplicity we compute the running time of an algorithm purely as a function of the length of the string representing the input and don’t consider any other parameters. In worst-case analysis, the form we consider here, we consider the longest running time of all inputs of a particular length. In average-case analysis, we consider the average of all the running times of inputs of a particular length.

#### Definition 7.1

Let M be a deterministic Turing machine that halts on all inputs. The running time or time complexity of M is the function f: ℕ → ℕ, where f(n) is the maximum number of steps that M uses on any input of length n. If f(n) is the running time of M, we say that M runs in time f(n) and that M is an f(n) time Turing machine. Customarily we use n to represent the length of the input.

### Subsection: Big-O And Small-O Notation

Because the exact running time of an algorithm often is a complex expression, we usually just estimate it. In one convenient form of estimation, called asymptotic analysis, we seek to understand the running time of the algorithm when it is run on large inputs. We do so by considering only the highest order term of the expression for the running time of the algorithm, disregarding both the coefficient of that term and any lower order terms, because the highest order term dominates the other terms on large inputs.

<!-- PAGE 249 -->

[Source: PDF page 249]

For example, the function f(n) = 6n° + 2n? + 20n + 45 has four terms, and the highest order term is 6n°. Disregarding the coefficient 6, we say that f is asymptotically at most n°. The asymptotic notation or big-O notation for describing this relationship is f(n) = O(n?). We formalize this notion in the following definition. Let Rt be the set of nonnegative real numbers.

#### Definition 7.2

Let f and g be functions f, g: ℕ → ℝ⁺. Say that f(n) = O(g(n)) if positive integers c and n₀ exist such that for every integer n ≥ n₀

f(n) ≤ c g(n).

When f(n) = O(g(n)) we say that g(n) is an upper bound for f(n), or more precisely, that g(n) is an asymptotic upper bound for f(n), to emphasize that we are suppressing constant factors.

Intuitively, f(n) = O(g(n)) means that f is less than or equal to g if we disregard differences up to a constant factor. You may think of O as representing a suppressed constant. In practice, most functions f that you are likely to encounter have an obvious highest order term h. In that case write f(n) = O(g(n)), where g is h without its coefficient.

#### Example 7.3

Let fi(n) be the function 5n* + 2n? 4+ 22n +6. Then, selecting the highest order term 5n° and disregarding its coefficient 5 gives fi(n) = O(n?). Let’s verify that this result satisfies the formal definition. We do so by letting c be 6 and no be 10. Then, 5n? + 2n? + 22n + 6 < 6n® for every n > 10. In addition, f)(n) = O(n*) because n4 is larger than n° and so is still an asymptotic upper bound on fy. However, f(n) is not O(n”). Regardless of the values we assign to c and no, the definition remains unsatisfied in this case.

#### Example 7.4

The big-O interacts with logarithms in a particular way. Usually when we use logarithms we must specify the base, as in x = logy n. The base 2 here indicates that this equality is equivalent to the equality 2" = n. Changing the value of the base } changes the value of log, n by a constant factor, owing to the identity log, n = logs n/ log, b. Thus, when we write f(n) = O(log 7), specifying the base is no longer necessary because we are suppressing constant factors anyway. Let fo(n) be the function 3n log, n + 5n logs logy n + 2. In this case we have fa(n) = O(n log n} because log n dominates log log n.

<!-- PAGE 250 -->

[Source: PDF page 250]

Big-O notation also appears in arithmetic expressions such as the expression f(n) = O(n?) + O(n). In that case each occurrence of the O symbol represents a different suppressed constant. Because the O(n?) term dominates the O(n) term, that expression is equivalent to f(n) = O(n”). When the O symbol occurs in an exponent, as in the expression f(n) = 2”), the same idea applies. This expression represents an upper bound of 2°” for some constant c.

The expression f(n) = 200°”) occurs in some analyses. Using the identity n = 2!82” and thus that n° = 2°18”, we see that 2908”) represents an upper bound of n° for some c. The expression n°) represents the same bound in a different way, because the expression O(1) represents a value that is never more than a fixed constant.

Frequently we derive bounds of the form n° for c greater than 0. Such bounds are called polynomial bounds. Bounds of the form 2”) are called exponential bounds when 6 is a real number greater than 0.

Big-O notation has a companion called small-o notation. Big-O notation says that one function is asymptotically no more than another. To say that one function is asymptotically Jess than another we use small-o notation. The difference between the big-O and small-o notations is analogous to the difference between < and <.

#### Definition 7.5

Let f and g be functions f, g: ℕ → ℝ⁺. Say that f(n) = o(g(n)) if

lim_(n→∞) f(n)/g(n) = 0.

In other words, f(n) = o(g(n)) means that, for any real number c > 0, a number n₀ exists, where f(n) < c g(n) for all n ≥ n₀.

#### Example 7.6

The following are easy to check.

1. Yn = o(n).

2. n = o(nloglogn).

3. nloglogn = o(nlogn). 4, nlogn = o(n*).

5. n? = o(n3).

[OCR uncertain: However, f (7m) is never o( f(n)).]

<!-- PAGE 251 -->

[Source: PDF page 251]

### Subsection: Analyzing Algorithms

Let’s analyze the TM algorithm we gave for the language A = {0*1*|k > 0}. We repeat the algorithm here for convenience.

M, = “On input string w:

1. Scan across the tape and reject if a 0 is found to the right of a 1.

2. Repeat if both 0s and 1s remain on the tape:

3. Scan across the tape, crossing off a single 0 and a single 1.

4. If Os still remain after all the 1s have been crossed off, or if 1s

still remain after all the 0s have been crossed off, reject. Otherwise, if neither 0s nor 1s remain on the tape, accept.”

To analyze M, we consider each of its four stages separately. In stage 1, the machine scans across the tape to verify that the input is of the form 0*1*. Performing this scan uses n steps. As we mentioned earlier, we typically use n to represent the length of the input. Repositioning the head at the left-hand end of the tape uses another n steps. So the total used in this stage is 2n steps. In big-O notation we say that this stage uses O(n) steps. Note that we didn’t mention the repositioning of the tape head in the machine description. Using asymptotic notation allows us to omit details of the machine description that affect the running time by at most a constant factor.

In stages 2 and 3, the machine repeatedly scans the tape and crosses off a 0 and 1 on each scan. Each scan uses O(n) steps. Because each scan crosses off two symbols, at most n/2 scans can occur. So the total time taken by stages 2 and 3 is (n/2)O(n) = O(n?) steps.

In stage 4 the machine makes a single scan to decide whether to accept or reject. The time taken in this stage is at most O(n).

Thus the total time of M; on an input of length n is O(n) + O(n?) + O(n), or O(n*). In other words, its running time is O(n”), which completes the time analysis of this machine.

Let’s set up some notation for classifying languages according to their time requirements.

#### Definition 7.7

Let t: ℕ → ℝ⁺ be a function. Define the time complexity class, TIME(t(n)), to be the collection of all languages that are decidable by an O(t(n)) time Turing machine.

Recall the language A = {0*1*| k > 0}. The preceding analysis shows that A € TIME(n?) because M, decides A in time O(n?) and TIME(n?) contains all languages that can be decided in O(n?) time.

<!-- PAGE 252 -->

[Source: PDF page 252]

Is there a machine that decides A asymptotically more quickly? In other words, is A in TIME(t(n)) for t(n) = o(n?)? We can improve the running time by crossing off two Os and two 1s on every scan instead of just one because doing so cuts the number of scans by half. But that improves the running time only by a factor of 2 and doesn’t affect the asymptotic running time. The following machine, Mo, uses a different method to decide A asymptotically faster. It shows that A € TIME(n log n).

Ms = “On input string w:

1. Scan across the tape and reject if 0 is found to the right of a 1.

2. Repeat as long as some Os and some 1s remain on the tape:

3. Scan across the tape, checking whether the total number of

Os and 1s remaining is even or odd. If it is odd, reject.

4. Scan again across the tape, crossing off every other 0 starting

with the first 0, and then crossing off every other 1 starting

with the first 1.

5. If no Os and no 1s remain on the tape, accept. Otherwise,

reject.”

Before analyzing Mz, let’s verify that it actually decides A. On every scan performed in stage 4, the total number of 0s remaining is cut in half and any remainder is discarded. Thus, if we started with 13 Os, after stage 4 is executed a single time only 6 0s remain. After subsequent executions of this stage, 3, then 1, and then 0 remain. This stage has the same effect on the number of 1s. Now we examine the even/odd parity of the number of Os and the number of 1s at each execution of stage 3. Consider again starting with 13 Os and 13 1s. The first execution of stage 3 finds an odd number of Os (because 13 is an odd number) and an odd number of 1s. On subsequent executions an even number (6) occurs, then an odd number (3), and an odd number (1). We do not execute this stage on 0 Os or 0 1s because of the condition on the repeat loop specified in stage 2. For the sequence of parities found (odd, even, odd, odd) if we replace the evens with 0s and the odds with 1s and then reverse the sequence, we obtain 1101, the binary representation of 13, or the number of 0s and 1s at the beginning. The sequence of parities always gives the reverse of the binary representation. When stage 3 checks to determine that the total number of 0s and 1s remaining is even, it actually is checking on the agreement of the parity of the Os with the parity of the 1s. If all parities agree, the binary representations of the numbers of 0s and of 1s agree, and so the two numbers are equal. To analyze the running time of M2, we first observe that every stage takes O(n) time. We then determine the number of times that each is executed. Stages 1 and 5 are executed once, taking a total of O(n) time. Stage 4 crosses off at least half the Os and 1s each time it is executed, so at most 1 + log, n iterations of the repeat loop occur before all get crossed off. Thus the total time of stages 2, 3, and 4 is (1 + logy n)O(n), or O(n logn). The running time of Mo is O(n) + O(nlog n) = O(nlog n).

<!-- PAGE 253 -->

[Source: PDF page 253]

Earlier we showed that A € TIME(n?), but now we have a better bound— namely, A € TIME(n logn). This result cannot be further improved on singletape Turing machines. In fact, any language that can be decided in o(n log n) time on a single-tape Turing machine is regular, as Problem 7.47 asks you to show.

We can decide the language A in O(n) time {also called Linear time) if the Turing machine has a second tape. The following two-tape TM M3 decides A in linear time. Machine .\f3 operates differently from the previous machines for A. It simply copies the Os to its second tape and then matches them against the 1s.

M3 = “On input string w:

1. Scan across the tape and reject if a 0 is found to the right of a 1.

2. Scan across the 0s on tape | until the first 1. At the same time,

copy the 0s onto tape 2.

3. Scan across the 1s on tape | until the end of the input. For each 1 read on tape 1, cross off a 0 on tape 2. If all 0s are crossed off

before all the 1s are read, reject.

4. Ifall the Os have now been crossed off, accept. If any Os remain,

reject.”

This machine is simple to analyze. Each of the four stages uses O(7) steps, so the total running time is O(n) and thus is linear. Note that this running time is the best possible because m steps are necessary just to read the input. Let’s summarize what we have shown about the time complexity of A, the amount of time required for deciding A. We produced a single-tape TM MM, that decides A in O(n”) time and a faster single tape TM My that decides A in O(nlogn) ume. The solution to Problem 7.47 implies that no single-tape TM can do it more quickly. Then we exhibited a two-tape TM Mg that decides A in O(n) time. Hence the time complexity of A on a single-tape TM is O(n log n) and on a two-tape TM it is O(n). Note that the complexity of A depends on the model of computation selected. This discussion highlights an important difference between complexity theory and computability theory. In computability theory, the Church—Turing thesis implies that all reasonable models of computation are equivalent—that is, they all decide the same class of languages. In complexity theory, the choice of model affects the time complexity of languages. Languages that are decidable in, say, linear time on one model aren’t necessarily decidable in linear time on another. In complexity theory, we classify computational problems according to their time complexity. But with which model do we measure time? The same language may have different time requirements on different models. Fortunately, time requirements don’t differ greatly for typical deterministic models. So, if our classification system isn’t very sensitive to relatively small differences in complexity, the choice of deterministic model isn’t crucial. We discuss this idea further in the next several sections.

<!-- PAGE 254 -->

[Source: PDF page 254]

### Subsection: Complexity Relationships Among Models

Here we examine how the choice of computational model can affect the time complexity of languages. We consider three models: the single-tape Turing machine; the multitape Turing machine; and the nondeterministic Turing machine.

#### Theorem 7.8

Let t(n) be a function, where ¢(n) > n. Then every t(n) time multitape Turing machine has an equivalent O(t?(n)) time single-tape Turing machine.

PROOF IDEA _ The idea behind the proof of this theorem is quite simple. Recall that in Theorem 3.13 we showed how to convert any multitape TM into a single-tape TM that simulates it. Now we analyze that simulation to determine how much additional time it requires. We show that simulating each step of the multitape machine uses at most O(t(n)) steps on the single-tape machine. Hence the total time used is O(t?(n)) steps.

PROOF Let M bea k-tape TM that runs in t(n) time. We construct a singletape TM S that runs in O(¢?(n)) time. Machine S$ operates by simulating MM, as described in Theorem 3.13. To review that simulation, we recall that S' uses its single tape to represent the contents on all k of M’s tapes. The tapes are stored consecutively, with the positions of M’s heads marked on the appropriate squares.

Initially, S puts its tape into the format that represents all the tapes of M and then simulates M]’s steps. To simulate one step, S scans all the information stored on its tape to determine the symbols under M’s tape heads. Then S makes another pass over its tape to update the tape contents and head positions. If one of M’s heads moves rightward onto the previously unread portion of its tape, S must increase the amount of space allocated to this tape. It does so by shifting a portion of its own tape one cell to the right. Now we analyze this simulation. For each step of M, machine S makes two passes over the active portion of its tape. The first obtains the information necessary to determine the next move and the second carries it out. The length of the active portion of $’s tape determines how long S takes to scan it, so we must determine an upper bound on this length. To do so we take the sum of the lengths of the active portions of M’s k tapes. Each of these active portions has length at most t(n) because M uses t(n) tape cells in t(n) steps if the head moves rightward at every step and even fewer if a head ever moves leftward. Thus a scan of the active portion of S’s tape uses O(t(n)) steps. To simulate each of M!’s steps, S performs two scans and possibly up to k rightward shifts. Each uses O(t(n)) time, so the total time for S to simulate one of M’s steps is O(t(n)). Now we bound the total time used by the simulation. The initial stage, where S' puts its tape into the proper format, uses O(n) steps. Afterward, S simulates each of the t(n) steps of M, using O(t(n)) steps, so this part of the simulation uses t(n) x O(t(n)) = O(t?(n)) steps. Therefore the entire simulation of M uses

<!-- PAGE 255 -->

[Source: PDF page 255]

O(n) + O(t?(n)) steps.

We have assumed that t(n) > n (a reasonable assumption because M could not even read the entire input in less time). Therefore the running time of S is O(t?(n)) and the proof is complete.

Next, we consider the analogous theorem for nondeterministic single-tape Turing machines. We show that any language that is decidable on such a machine is decidable on a deterministic single-tape Turing machine that requires significantly more time. Before doing so, we must define the running time of a nondeterministic Turing machine. Recall that a nondeterministic Turing machine is a decider if all its computation branches halt on all inputs.

#### Definition 7.9

Let N be a nondeterministic Turing machine that is a decider. The running time of N is the function f: ℕ → ℕ, where f(n) is the maximum number of steps that N uses on any branch of its computation on any input of length n, as shown in the following figure.

#### Figure 7.10

Caption: Measuring deterministic and nondeterministic time

[Figure description: A deterministic computation is one path; a nondeterministic computation is a branching tree with accepting and rejecting leaves. The nondeterministic running time f(n) is the length of the longest branch on inputs of length n.]

The definition of the running time of a nondeterministic Turing machine is not intended to correspond to any real-world computing device. Rather, it is a useful mathematical definition that assists in characterizing the complexity of an important class of computational problems, as we demonstrate shortly.

<!-- PAGE 256 -->

[Source: PDF page 256]

#### Theorem 7.11

Let ¢(n) be a function, where ¢(n) > n. Then every ¢(n) time nondeterministic single-tape Turing machine has an equivalent 20”) time deterministic singletape Turing machine.

PROOF Let N bea nondeterministic TM running in t(n) time. We construct a deterministic TM D that simulates N as in the proof of Theorem 3.16 by searching ’s nondeterministic computation tree. Now we analyze that simulation.

On an input of length n, every branch of N’s nondeterministic computation tree has a length of at most t(n). Every node in the tree can have at most b children, where b is the maximum number of legal choices given by V’s transition function. Thus the total number of leaves in the tree is at most b!™,

The simulation proceeds by exploring this tree breadth first. In other words, it visits all nodes at depth d before going on to any of the nodes at depth d + 1. The algorithm given in the proof of Theorem 3.16 inefficiently starts at the root and travels down to a node whenever it visits that node, but eliminating this inefficiency doesn’t alter the statement of the current theorem, so we leave it as is. The total number of nodes in the tree is less than twice the maximum number of leaves, so we bound it by O(b'™). The time for starting from the root and traveling down to a node is O(¢(n)). Therefore the running time of D is O(E(n)bh™) = 20K),

As described in Theorem 3.16, the TM D has three tapes. Converting to a single-tape TM at most squares the running time, by j heorem 7.8. Thus the running time of the single-tape simulator is (QOH)? = QOBHn) = QO(Hn)), and the theorem is proved.

<!-- END SECTION 7.1 -->

<!-- BEGIN SECTION 7.2 -->

## Section 7.2: The Class P

‘Theorems 7.8 and 7.11 illustrate an important distinction. On the one hand, we demonstrated at most a square or polynomial difference between the time complexity of problems measured on deterministic single-tape and multitape Turing machines. On the other hand, we showed at most an exponential difference between the time complexity of problems on deterministic and nondeterministic Turing machines.

### Subsection: Polynomial Time

For our purposes, polynomial differences in running time are considered to be small, whereas exponential differences are considered to be large. Let’s look at

<!-- PAGE 257 -->

[Source: PDF page 257]

why we chose to make this separation between polynomials and exponentials rather than between some other classes of functions.

First, note the dramatic difference between the growth rate of typically occurring polynomials such as n° and typically occurring exponentials such as 2”. For example, let n be 1000, the size of a reasonable input to an algorithm. In that case, n° is 1 billion, a large, but manageable number, whereas 2” is a number much larger than the number of atoms in the universe. Polynomial time algorithms are fast enough for many purposes, but exponential time algorithms rarely are useful.

Exponential time algorithms typically arise when we solve problems by exhaustively searching through a space of solutions, called brute-force search. For example, one way to factor a number into its constituent primes is to search through all potential divisors. The size of the search space is exponential, so this search uses exponential time. Sometimes, brute-force search may be avoided through a deeper understanding of a problem, which may reveal a polynomial time algorithm of greater utility. All reasonable deterministic computational models are polynomially equivalent. That is, any one of them can simulate another with only a polynomial increase in running time. When we say that all reasonable deterministic models are polynomially equivalent, we do not attempt to define reasonable. However, we have in mind a notion broad enough to include models that closely approximate running times on actual computers. For example, Theorem 7.8 shows that the deterministic single-tape and multitape Turing machine models are polynomially equivalent.

From here on we focus on aspects of time complexity theory that are unaffected by polynomial differences in running time. We consider such differences to be insignificant and ignore them. Doing so allows us to develop the theory in a way that doesn’t depend on the selection of a particular model of computation. Remember, our aim is to present the fundamental properties of computation, rather than properties of Turing machines or any other special model. You may feel that disregarding polynomial differences in running time is absurd. Real programmers certainly care about such differences and work hard just to make their programs run twice as quickly. However, we disregarded constant factors a while back when we introduced asymptotic notation. Now we propose to disregard the much greater polynomial differences, such as that between time nand time n°.

Our decision to disregard polynomial differences doesn’t imply that we consider such differences unimportant. On the contrary, we certainly do consider the difference between time n and time n? to be an important one. But some questions, such as the polynomiality or nonpolynomiality of the factoring problem, do not depend on polynomial differences and are important, too. We merely choose to focus on this type of question here. Ignoring the trees to see the forest doesn’t mean that one is more important than the other—it just gives a different perspective. Now we come to an important definition in complexity theory.

<!-- PAGE 258 -->

[Source: PDF page 258]

#### Definition 7.12

P is the class of languages that are decidable in polynomial time on a deterministic single-tape Turing machine. In other words,

P = ⋃_k TIME(n^k).

The class P plays a central role in our theory and is important because

1. P is invariant for all models of computation that are polynomially equivalent to the deterministic single-tape Turing machine, and

2. P roughly corresponds to the class of problems that are realistically solvable on a computer.

Item 1 indicates that P is a mathematically robust class. It isn’t affected by the particulars of the model of computation that we are using.

Item 2 indicates that P is relevant from a practical standpoint. When a problem is in P, we have a method of solving it that runs in time n* for some constant k. Whether this running time is practical depends on & and on the application. Of course, a running time of n}°° is unlikely to be of any practical use. Nevertheless, calling polynomial time the threshold of practical solvability has proven to be useful. Once a polynomial time algorithm has been found for a problem that formerly appeared to require exponential time, some key insight into it has been gained, and further reductions in its complexity usually follow, often to the point of actual practical utility.

### Subsection: Examples Of Problems In P

When we present a polynomial time algorithm, we give a high-level description of it without reference to features of a particular computational model. Doing so avoids tedious details of tapes and head motions. We need to follow certain conventions when describing an algorithm so that we can analyze it for polynomiality. We describe algorithms with numbered stages. The notion of a stage of an algorithm is analogous to a step of a Turing machine, though of course, implementing one stage of an algorithm on a Turing machine, in general, will require many Turing machine steps. When we analyze an algorithm to show that it runs in polynomial time, we need to do two things. First, we have to give a polynomial upper bound (usually in big-O notation) on the number of stages that the algorithm uses when it runs on an input of length n. Then, we have to examine the individual stages in the description of the algorithm to be sure that each can be implemented in polynomial time on a reasonable deterministic model. We choose the stages when we describe the algorithm to make this second part of the analysis easy to

<!-- PAGE 259 -->

[Source: PDF page 259]

do. When both tasks have been completed, we can conclude that the algorithm runs in polynomial time because we have demonstrated that it runs for a polynomial number of stages, each of which can be done in polynomial time, and the composition of polynomials is a polynomial.

One point that requires attention is the encoding method used for problems. We continue to use the angle-bracket notation (-) to indicate a reasonable encoding of one or more objects into a string, without specifying any particular encoding method. Now, a reasonable method is one that allows for polynomial time encoding and decoding of objects into natural internal representations or into other reasonable encodings. Familiar encoding methods for graphs, automata, and the like all are reasonable. But note that unary notation for encoding numbers (as in the number 17 encoded by the unary string 11111111111111111) isn’t reasonable because it is exponentially larger than truly reasonable encodings, such as base & notation for any k > 2.

Many computational problems you encounter in this chapter contain encodings of graphs. One reasonable encoding of a graph is a list of its nodes and edges. Another is the adjacency matrix, where the (i, j)th entry is 1 if there is an edge from node i to node j and 0 if not. When we analyze algorithms on graphs, the running time may be computed in terms of the number of nodes instead of the size of the graph representation. In reasonable graph representations, the size of the representation is a polynomial in the number of nodes. Thus, if we analyze an algorithm and show that its running time is polynomial (or exponential) in the number of nodes, we know that it is polynomial (or exponential) in the size of the input. The first problem concerns directed graphs. A directed graph G contains nodes s and t, as shown in the following figure. The PATH problem is to determine whether a directed path exists from s to t. Let

PATH = {(G,s,t)| Gis a directed graph that has a directed path from s to ¢}.

#### Figure 7.13

Caption: The PATH problem: Is there a path from s to t?

[Figure description: A directed graph marks nodes s and t. The question asks whether some directed path connects s to t, without requiring that it visit all vertices.]

<!-- PAGE 260 -->

[Source: PDF page 260]

#### Theorem 7.14

PATH € P.

PROOF IDEA We prove this theorem by presenting a polynomial time algorithm that decides PATH. Before describing that algorithm, let’s observe that a brute-force algorithm for this problem isn’t fast enough.

A brute-force algorithm for PATH proceeds by examining all potential paths in G and determining whether any is a directed path from s to t. A potential path is a sequence of nodes in G having a length of at most m, where m is the number of nodes in G. (If any directed path exists from s to t, one having a length of at most 7. exists because repeating a node never is necessary.) But the number of such potential paths is roughly m™, which is exponential in the number of nodes in G. Therefore this brute-force algorithm uses exponential time.

To get a polynomial time algorithm for PATH we must do something that avoids brute force. One way is to use a graph-searching method such as breadthfirst search. Here, we successively mark all nodes in G that are reachable from s by directed paths of length 1, then 2, then 3, through m. Bounding the running time of this strategy by a polynomial is easy.

PROOF A polynomial time algorithm M for PATH operates as follows.

M = “On input (G,s,t) where G is a directed graph with nodes s and #:

1. Place a mark on node s.

2. Repeat the following until no additional nodes are marked:

3. Scan all the edges of G. If an edge (a, 6) is found going from

a marked node a to an unmarked node b, mark node b.

4. Iftis marked, accept. Otherwise, reject.”

Now we analyze this algorithm to show that it runs in polynomial time. Obviously, stages | and 4 are executed only once. Stage 3 runs at most m times because each time except the last it marks an additiona] node in G. Thus the total number of stages used is at most 1 + 1 + m, giving a polynomial in the size of G.

Stages | and 4 of M are easily implemented in polynomial time on any reasonable deterministic model. Stage 3 involves a scan of the input and a test of whether certain nodes are marked, which also is easily implemented in polynomial time. Hence M is a polynomial time algorithm for PATH.

Let’s turn to another example of a polynomial time algorithm. Say that two numbers are relatively prime if 1 is the largest integer that evenly divides them both. For example, 10 and 21 are relatively prime, even though neither of them is a prime number by itself, whereas 10 and 22 are not relatively prime because both are divisible by 2. Let RELPRIME be the problem of testing whether two

<!-- PAGE 261 -->

[Source: PDF page 261]

numbers are relatively prime. Thus

RELPRIME = {{x, y)| x and y are relatively prime}.

#### Theorem 7.15

RELPRIME e€ P.

PROOF IDEA One algorithm that solves this problem searches through all possible divisors of both numbers and accepts if none are greater than 1. However, the magnitude of a number represented in binary, or in any other base k notation for k > 2, is exponential in the length of its representation. Therefore this brute-force algorithm searches through an exponential number of potential divisors and has an exponential running time.

Instead, we solve this problem with an ancient numerical procedure, called the Euclidean algorithm, for computing the greatest common divisor. The greatest common divisor of natural numbers x and y, written gcd(x, y), is the largest integer that evenly divides both z and y. For example, gcd(18, 24) = 6. Obviously, x and y are relatively prime iff gcd(x,y) = 1. We describe the Euclidean algorithm as algorithm EF in the proof. It uses the mod function, where x mod y is the remainder after the integer division of x by y.

PROOF The Euclidean algorithm EF is as follows. E = “On input (x,y), where « and y are natural numbers in binary:

1. Repeat until y = 0:

2. Assign x «~ « mod y.

3. Exchange 2 and y.

4. Output x.”

Algorithm R solves RELPRIME, using E as a subroutine.

R = “On input (2, y), where x and y are natural numbers in binary:

1. Run £ on (2, y).

2. If the result is 1, accept. Otherwise, reject.”

Clearly, if E runs correctly in polynomial time, so does R and hence we only need to analyze EF for time and correctness. The correctness of this algorithm is well known so we won’t discuss it further here. To analyze the time complexity of E, we first show that every execution of stage 2 (except possibly the first), cuts the value of x by at least half. After stage 2 is executed, x < y because of the nature of the mod function. After stage 3, x > y because the two have been exchanged. Thus, when stage 2 is subsequently executed, x > y. If a/2 > y, then a mod y < y < 2/2 and x drops by at least half. If 2/2 < y, then x mod y = x — y < x/2 and x drops by at least half.

<!-- PAGE 262 -->

[Source: PDF page 262]

The values of x and y are exchanged every time stage 3 is executed, so each of the original values of x and y are reduced by at least half every other time through the loop. Thus the maximum number of times that stages 2 and 3 are executed is the lesser of 2 log, x and 2 log, y. These logarithms are proportional to the lengths of the representations, giving the number of stages executed as O(n). Each stage of E uses only polynomial time, so the total running time is polynomial.

The final example of a polynomial time algorithm shows that every contextfree language is decidable in polynomial time.

#### Theorem 7.16

Every context-free language is a member of P.

PROOF IDEA In Theorem 4.9 we proved that every CFL is decidable. To do so we gave an algorithm for each CFL that decides it. If that algorithm runs in polynomial time, the current theorem follows as a corollary. Let’s recall that algorithm and find out whether it runs quickly enough. Let L be a CFL generated by CFG G that is in Chomsky normal form. From Problem 2.26, any derivation of a string w has 2n — 1 steps, where n is the length of w because G is in Chomsky normal form. The decider for L works by trying all possible derivations with 2n — 1 steps when its input is a string of length n. If any of these is a derivation of w, the decider accepts; if not, it rejects. A quick analysis of this algorithm shows that it doesn’t run in polynomial time. The number of derivations with k steps may be exponential in k, so this algorithm may require exponential time. To get a polynomial time algorithm we introduce a powerful technique called dynamic programming. This technique uses the accumulation of information about smaller subproblems to solve larger problems. We record the solution to any subproblem so that we need to solve it only once. We do so by making a table of all subproblems and entering their solutions systematically as we find them. In this case, we consider the subproblems of determining whether each variable in G generates each substring of w. The algorithm enters the solution to this subproblem in an n x 7 table. For i < j the (7, 7)th entry of the table contains the collection of variables that generate the substring wjwi41---w,. For i > j the table entries are unused. The algorithm fills in the table entries for each substring of w. First it fills in the entries for the substrings of length 1, then those of length 2, and so on. It uses the entries for the shorter lengths to assist in determining the entries for the longer lengths.

<!-- PAGE 263 -->

[Source: PDF page 263]

For example, suppose that the algorithm has already determined which variables generate all substrings up to length k. To determine whether a variable A generates a particular substring of length k+1 the algorithm splits that substring into two nonempty pieces in the & possible ways. For each split, the algorithm examines each rule A — BC to determine whether B generates the first piece and C’ generates the second piece, using table entries previously computed. If both B and C generate the respective pieces, A generates the substring and so is added to the associated table entry. The algorithm starts the process with the strings of length 1 by examining the table for the rules A = b.

PROOF The following algorithm D implements the proof idea. Let G be a CFG in Chomsky normal form generating the CFL L. Assume that S is the start variable. (Recall that the empty string is handled specially in a Chomsky normal form grammar. The algorithm handles the special case in which w = € in stage 1.) Comments appear inside double brackets.

[OCR uncertain: D = “On input w= wy-- + wn:]

1. Ifw=eand S —€ isarule, accept. [handle w = « case ]

2. Fori=1 ton: [ examine each substring of length 1] 3 For each variable A: 4 ‘Test whether A — b is a rule, where b = w;. 5 If so, place A in table (i, i).

6. For] = 2 ton: [J is the length of the substring ]

7. Fori=1ton—/41: [iis the start position of the substring | 8 Let j =i+i—1, [7 is the end position of the substring ] 9 Fork =itoj—-1: [ & is the split position | 0 For each rule A — BC: 10. 1 1. If table(i, k) contains B and table(k + 1,7) contains

C, put A in table(i, 7).

12. IfS isin table(1,n), accept. Otherwise, reject.”

Now we analyze D. Each stage is easily implemented to run in polynomial time. Stages 4 and 5 run at most nv times, where v is the number of variables in G and is a fixed constant independent of n; hence these stages run O(n) times. Stage 6 runs at most n times. Each time stage 6 runs, stage 7 runs at most n times. Each time stage 7 runs, stages 8 and 9 run at most n times. Each time stage 9 runs, stage 10 runs r times, where r is the number of rules of G and is another fixed constant. Thus stage 11, the inner loop of the algorithm, runs O(n?) times. Summing the total shows that D executes O(n?) stages.

<!-- PAGE 264 -->

[Source: PDF page 264]

<!-- END SECTION 7.2 -->

<!-- BEGIN SECTION 7.3 -->

## Section 7.3: The Class NP

As we observed in Section 7.2, we can avoid brute-force search in many problems and obtain polynomial time solutions. However, attempts to avoid brute force in certain other problems, including many interesting and useful ones, haven’t been successful, and polynomial time algorithms that solve them aren’t known to exist.

Why have we been unsuccessful in finding polynomial time algorithms for these problems? We don’t know the answer to this important question. Perhaps these problems have, as yet undiscovered, polynomial time algorithms that rest on unknown principles. Or possibly some of these problems simply cannot be solved in polynomial time. They may be intrinsically difficult.

One remarkable discovery concerning this question shows that the complexities of many problems are linked. A polynomial time algorithm for one such problem can be used to solve an entire class of problems. To understand this phenomenon, let’s begin with an example.

A Hamiltonian path in a directed graph G is a directed path that goes through each node exactly once. We consider the problem of testing whether a directed graph contains a Hamiltonian path connecting two specified nodes, as shown in the following figure. Let

HAMPATH = {(G,s,t)| Gis a directed graph

with a Hamiltonian path from s to t}.

#### Figure 7.17

Caption: A Hamiltonian path goes through every node exactly once

[Figure description: A directed graph highlights a path from s to t that visits every node exactly once. It illustrates the certificate used for the HAMPATH problem.]

We can easily obtain an exponential time algorithm for the HAMPATH problem by modifying the brute-force algorithm for PATH given in Theorem 7.14. We need only add a check to verify that the potential path is Hamiltonian. No one knows whether HAMPATH is solvable in polynomial time. The HAMPATH problem does have a feature called polynomial verifiabil-

<!-- PAGE 265 -->

[Source: PDF page 265]

ity that is important for understanding its complexity. Even though we don’t know of a fast (i.e., polynomial time) way to determine whether a graph contains a Hamiltonian path, if such a path were discovered somehow (perhaps using the exponential time algorithm), we could easily convince someone else of its existence, simply by presenting it. In other words, verifying the existence of a Hamiltonian path may be much easier than determining its existence.

Another polynomially verifiable problem is compositeness. Recall that a natural number is composite if it is the product of two integers greater than 1 (i.e., a composite number is one that is not a prime number). Let

COMPOSITES = {| x = pq, for integers p,q > 1}.

We can easily verify that a number is composite—all that is needed is a divisor of that number. Recently, a polynomial time algorithm for testing whether a number is prime or composite was discovered, but it is considerably more complicated than the preceding method for verifying compositeness.

Some problems may not be polynomially verifiable. For example, take HAMPATH, the complement of the HAMPATH problem. Even if we could determine (somehow) that a graph did mor have a Hamiltonian path, we don’t know of a way for someone else to verify its nonexistence without using the same exponential time algorithm for making the determination in the first place. A formal definition follows.

#### Definition 7.18

A verifier for a language A is an algorithm V, where

A = {w | V accepts ⟨w, c⟩ for some string c}.

We measure the time of a verifier only in terms of the length of w, so a polynomial time verifier runs in polynomial time in the length of w. A language A is polynomially verifiable if it has a polynomial time verifier.

A verifier uses additional information, represented by the symbol c in Definition 7.18, to verify that a string w is a member of A. This information is called a certificate, or proof, of membership in A. Observe that, for polynomial verifiers, the certificate has polynomial length (in the length of w) because that is all the verifier can access in its time bound. Let’s apply this definition to the languages HAMPATH and COMPOSITES. For the HAMPATH problem, a certificate for a string (G, s,t) Σ HAMPATH simply is the Hamiltonian path from s to t. For the COMPOSITES problem, a certificate for the composite number « simply is one of its divisors. In both cases the verifier can check in polynomial time that the input is in the language when it is given the certificate.

<!-- PAGE 266 -->

[Source: PDF page 266]

#### Definition 7.19

NP is the class of languages that have polynomial time verifiers.

The class NP is important because it contains many problems of practical interest. From the preceding discussion, both HAMPATH and COMPOSITES are members of NP. As we mentioned, COMPOSITES is also a member of P which is a subset of NP, but proving this stronger result is much more difficult. The term NP comes from nondeterministic polynomial time and is derived from an alternative characterization by using nondeterministic polynomial time Turing machines. Problems in NP are sometimes called NP-problems. The following is a nondeterministic Turing machine (NTM) that decides the HAMPATH problem in nondeterministic polynomial time. Recall that in Definition 7.9 we defined the time of a nondeterministic machine to be the time used by the longest computation branch.

N, = “On input (G, s,t), where G is a directed graph with nodes s and t:

1. Write a list of m numbers, p1, ...,Pm, where m is the number

of nodes in G. Each number in the list is nondeterministically

selected to be between 1 and m.

2. Check for repetitions in the list. If any are found, reject. we Check whether s = p; andt = p». If either fail, reject.

4. For each i between 1 and mm — 1, check whether (p;, pj+1) is an

edge of G. If any are not, reject. Otherwise, all tests have been

passed, so accept.”

To analyze this algorithm and verify that it runs in nondeterministic polynomial time, we examine each of its stages. In stage 1, the nondeterministic selection clearly runs in polynomial time. In stages 2 and 3, each part is a simple check, so together they run in polynomial time. Finally, stage 4 also clearly runs in polynomial time. Thus this algorithm runs in nondeterministic polynomial time.

#### Theorem 7.20

A language is in NP iff it is decided by some nondeterministic polynomial time Turing machine.

PROOF IDEA We show how to convert a polynomial time verifier to an equivalent polynomial time NTM and vice versa. The NTM simulates the verifier by guessing the certificate. The verifier simulates the NTM by using the accepting branch as the certificate.

PROOF For the forward direction of this theorem, let A € NP and show that A is decided by a polynomial time NTM .V. Let V be the polynomial time verifier for A that exists by the definition of NP. Assume that V is a TM that runs in time n® and construct N as follows.

<!-- PAGE 267 -->

[Source: PDF page 267]

N = “On input w of length n:

1. Nondeterministically select string c of length at most n*.

2. Run V on input (w,c).

3. IfV accepts, accept; otherwise, reject.”

To prove the other direction of the theorem, assume that A is decided by a polynomial time NTM N and construct a polynomial time verifier V as follows.

V = “On input (w.c), where w and care strings:

1. Simulate N on input w, treating each symbol of c as a description of the nondeterministic choice to make at each step (as in

the proof of Theorem 3.16).

2. If this branch of N’s computation accepts, accept; otherwise,

reject.”

We define the nondeterministic time complexity class NTIME(t(n)) as analogous to the deterministic time complexity class TIME(t(n)).

#### Definition 7.21

NTIME(t(n)) = {L | L is a language decided by a O(t(n)) time nondeterministic Turing machine}.

#### Corollary 7.22

NP =U, NTIME(n*).

The class NP is insensitive to the choice of reasonable nondeterministic computational model because all such models are polynomially equivalent. When describing and analyzing nondeterministic polynomial time algorithms, we follow the preceding conventions for deterministic polynomial time algorithms. Each stage of a nondeterministic polynomial time algorithm must have an obvious implementation in nondeterministic polynomial time on a reasonable nondeterministic computational model. We analyze the algorithm to show that every branch uses at most polynomially many stages.

### Subsection: Examples Of Problems In NP

A clique in an undirected graph is a subgraph, wherein every two nodes are connected by an edge. A k-clique is a clique that contains k nodes. Figure 7.23 illustrates a graph having a 5-clique

<!-- PAGE 268 -->

[Source: PDF page 268]

#### Figure 7.23

Caption: A graph with a 5-clique

[Figure description: An undirected graph highlights five vertices and all edges between them. Those vertices induce a complete subgraph, demonstrating a 5-clique.]

The clique problem is to determine whether a graph contains a clique of a specified size. Let

CLIQUE = {(G,k)| G is an undirected graph with a k-clique}.

#### Theorem 7.24

CLIQUE is in NP.

PROOF IDEA The clique is the certificate.

PROOF The following is a verifier V for CLIQUE.

V = “On input ((G, k), ¢):

1. Test whether c is a set of k nodes in G

2. Test whether G contains all edges connecting nodes in c.

3. Ifboth pass, accept; otherwise, reject.”

ALTERNATIVE PROOF If you prefer to think of NP in terms of nondeterministic polynomial time Turing machines, you may prove this theorem by giving one that decides CLIQUE. Observe the similarity between the two proofs.

N = “On input (G, k), where G is a graph:

1. Nondeterministically select a subset c of k nodes of G.

2. ‘Test whether G contains all edges connecting nodes in c.

3. Ifyes, accept; otherwise, reject.”

Next we consider the SUBSET-SUM problem concerning integer arithmetic. In this problem we have a collection of numbers 21, ...,2, and a target number ¢. We want to determine whether the collection contains a subcollection that

<!-- PAGE 269 -->

[Source: PDF page 269]

adds up to ¢. Thus

SUBSET-SUM = {(S,t)| S = {11, ...,2,} and for some

{yi.---. yt} C {ar, ..., 2%}, we have My; = t}.

For example, ({4, 11,16, 21,27}, 25) ¢ SUBSET-SUM because 4 + 21 = 25. Note that {21, ...,2,} and {y1, ...,y} are considered to be multisets and so allow repetition of elements.

#### Theorem 7.25

SUBSET-SUM is in NP.

PROOF IDEA The subset is the certificate.

PROOF The following is a verifier V for SUBSET-SUM.

V = “On input ((5,¢),c):

1. ‘Test whether c is a collection of numbers that sum to ¢.

2. ‘Test whether S$ contains all the numbers in c.

3. Ifboth pass, accept; otherwise, reject.”

ALTERNATIVE PROOF We can also prove this theorem by giving a nondeterministic polynomial time Turing machine for SUBSET-SUM as follows.

N = “On input (S, ¢):

1. Nondeterministically select a subset ¢ of the numbers in S.

2. ‘Test whether c is a collection of numbers that sum to ¢.

3. If the test passes, accept; otherwise, reject.”

Observe that the complements of these sets, CLIQUE and SUBSET-SUM, are not obviously members of NP. Verifying that something is zot present seems to be more difficult than verifying that it is present. We make a separate complexity class, called coNP, which contains the languages that are complements of languages in NP. We don’t know whether coNP is different from NP.

### Subsection: The P Versus NP Question

As we have been saying, NP is the class of languages that are solvable in polynomial time on a nondeterministic Turing machine, or, equivalently, it is the class of languages whereby membership in the language can be verified in polynomial time. P is the class of languages where membership can be tested in polynomial time. We summarize this information as follows, where we loosely refer to

<!-- PAGE 270 -->

[Source: PDF page 270]

polynomial time solvable as solvable “quickly.”

P = the class of languages for which membership can be decided quickly. NP = the class of languages for which membership can be verified quickly.

We have presented examples of languages, such as HAMPATH and CLIQUE, that are members of NP but that are not known to be in P. The power of polynomial verifiability seems to be much greater than that of polynomial decidability. But, hard as it may be to imagine, P and NP could be equal. We are unable to prove the existence of a single language in NP that is not in P.

The question of whether P = NP is one of the greatest unsolved problems in theoretical computer science and contemporary mathematics. If these classes were equal, any polynomially verifiable problem would be polynomially decidable. Most researchers believe that the two classes are not equal because people have invested enormous effort to find polynomial time algorithms for certain problems in NP, without success. Researchers also have tried proving that the classes are unequal, but that would entail showing that no fast algorithm exists to replace brute-force search. Doing so is presently beyond scientific reach. The following figure shows the two possibilities.

#### Figure 7.26

Caption: One of these two possibilities is correct

[Figure description: Two set diagrams show the unresolved alternatives: P is a proper subset of NP, or P = NP. The first places P inside a larger NP region; the second represents both classes by one region.]

The best method known for solving languages in NP deterministically uses exponential time. In other words, we can prove that

NP ⊆ EXPTIME = ⋃_k TIME(2^(n^k)),

but we don’t know whether NP is contained in a smaller deterministic time complexity class.

<!-- END SECTION 7.3 -->

<!-- END CHAPTER 7 -->

---

<!-- END TRANSCRIPT -->
