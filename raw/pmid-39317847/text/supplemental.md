# supplemental.pdf

## Page 1

nature chemical biology
ASurtpicplleementary information https://doi.org/10.1038/s41589-024-01730-1
Partitioning of a 2-bit hash function across
66 communicating cells
In the format provided by the
authors and unedited

## Page 2

Supplementary Information
Partitioning of a 2-bit hash function across 66 communicating cells
Jai P. Padmakumar, Jessica Sun, William Cho, Yangruirui Zhou, Christopher Krenz, Woo Zhong Han,
Douglas Densmore, Eduardo D. Sontag, and Christopher A. Voigt
Supplementary Figure 1: Schematic describing the complete hashing of a message by the 2-bit MD5
algorithm ................................................................................................................................................. 2
Supplementary Figure 2: Block diagram of partitioning algorithm ......................................................... 4
Supplementary Figure 3: Diagram of edge coloring algorithm ................................................................ 6
Supplementary Figure 4: Strain design to measure crosstalk, sensors, reference promoters, and cell-cell
communication device ............................................................................................................................ 7
Supplementary Figure 5: Replicates of crosstalk measurements between phage repressors and promoters
................................................................................................................................................................. 8
Supplementary Figure 6: Sensor responses from the sensor array transferred from E. coli Marionette.
................................................................................................................................................................. 9
Supplementary Figure 7: Induction of receiver cells by exogenous signaling chemicals ........................ 10
Supplementary Figure 8: Transmission of a signal from a sender cell to a receiver cell ......................... 11
Supplementary Figure 9: MD5 circuit showing subcircuit numbering .................................................... 12
Supplementary Figure 10: Conversion of arbitrary units to RNAP/s ....................................................... 14
Supplementary Figure 11: Representative raw cytometry distributions for subcircuits ......................... 15
Supplementary Figure 12: Comparison of the growth of the strain containing the largest subcircuit (E. coli
sc5) with the parental strain. ................................................................................................................... 16
Supplementary Figure 13: Propagation of the signal through layers of subcircuits in a co-culture ........ 17
Supplementary Figure 14: Example of full MD5 hash based on the individual empirical response of E. coli
strains carrying the subcircuits ................................................................................................................ 18
Supplementary Figure 15: Flow cytometry gating strategy ..................................................................... 19
Supplementary Figure 16: Plasmid maps of strains used in this study .................................................... 20
Supplementary Gate Datasheets ............................................................................................................. 21
Supplementary Subcircuit Datasheets ..................................................................................................... 34
Supplementary Table 1: Sources and names of phage repressors/promoters ....................................... 76
Supplementary Table 2: Sources and names of phage repressors/promoters not in final gate set ....... 77
Supplementary Table 3: Gate response function parameters (genome) ................................................ 78
Supplementary Table 4: Gate response function parameters (plasmid) ................................................. 79
Supplementary Table 5: Parameterization of receiver devices ............................................................... 80
Supplementary Table 6: Response function parameters for sender-to-receiver cell communication .... 81
Supplementary Table 7: Sensor data used by Cello ................................................................................. 82
Supplementary Table 8: List of strains encoding gates ........................................................................... 83
Supplementary Table 9: List of strains containing subcircuits ................................................................. 84
Supplementary Table 10: Other strains used in this work ....................................................................... 85
Supplementary Table 11: DNA sequences for parts in this study ............................................................ 86
Supplementary Methods: Methods for Supplementary Information ..................................................... 95
1

## Page 3

module md5Core(a_i, b_i, c_i, d_i, round_i, m_i, s_i, t_i, a_o); Split message into 16 2-bit chunks, MJ
parameter WIDTH = 2; M1 M2 M3M4M5M6M7M8M9M10M11M12M13M14M15M16
input [0:WIDTH-1] a_i, b_i, c_i, d_i; Example input message (M) = 01 01 10 00 11 00 11 0b bb bb bb bb bb bb bb bb
input [0:1] round_i;
input [0:WIDTH-1] m_i;
i
i
n
n
p
p
u
u
t
t
[
[
0
0
:
:
1
W
]
I D
s
T
_
H
i
-
;
1] t_i;
Round 1, Iteration 1 function call = MD5(A
1
, B
1
, C
1
, D
1
, R, M1, S
1
, T
1
) Ai Bi Ci Di
output [0:WIDTH-1] a_o; 1. Y 1 = f(R) = F(B 1 , C 1 , D 1 )
wire [0:WIDTH-1] a_i, b_i, c_i, d_i; 2. Y= (A + Y) modulo 100
wire [0:1] round_i; 2 1 1 f(R)
wire [0:WIDTH-1] a_o, tmpa; 3. Y 3 = (M1 + Y 2 ) modulo 100
reg [0:WIDTH-1] f; 4. Y= (T+ Y) modulo 100 MJ
function [0:WIDTH-1] F; 4 1 3
input [0:WIDTH-1] x, y, z; 5. Y 5 = Y 4 <<< S 1 Ti
b e g i n F = (x & y) | ((~x) & z); 6. Y 6 = (B 1 + Y 5 ) modulo 100 <<<Si
end Then let O 1 = Y 6 and update:
endfunction A = D
2 1
function [0:WIDTH-1] G; B = O
input [0:WIDTH-1] x, y, z; 2 1
b e g i n G = (x & z) | ((~z) & y); C D 2 = = B C 1 Ai+1 Bi+1 Ci+1 Di+1
end 2 1
endfunction Round 1, Iteration 2 function call = MD5(A 2 , B 2 , C 2 , D 2 , R, M2, S 2 , T 2 )
function [0:WIDTH-1] H; = MD5(D, O, B, C, R, M2, S, T) = O
input [0:WIDTH-1] x, y, z; 1 1 1 1 2 2 2
begin Then update:
H = (x ^ y ^ z); A = D= C
3 2 1
end B = O
endfunction 3 2
function [0:WIDTH-1] I; C 3 = B 2 = O 1
input [0:WIDTH-1] x, y, z; D = C= B
3 2 1
begin
I = (y ^ (x | (~z))); Round 1, Iteration 3 function call = MD5(A, B, C, D, R, M3, S, T)
3 3 3 3 3 3
end = MD5(C, O, O, B, R, M3, S, T) = O
endfunction 1 2 1 1 3 3 3
Then update:
assign tmp = a_i + f + m_i + t_i;
assign a_o = b_i + ((tmp << s_i) | (tmp >> (WIDTH - s_i))); A 4 = D 3 = B 1
always @ (a_i, b_i, c_i, d_i, round_i, m_i, s_i, t_i) B = O
begin C 4 = B 3 = O
case (round_i) 4 3 2
`CORE_ROUND1: D 4 = C 3 = O 1
begin
f = F(b_i, c_i, d_i); Round 1, Iteration 4 function call = MD5(A, B, C, D, R, M4, S, T)
end 4 4 4 4 4 4
= MD5(B, O, O, O, R, M3, S, T) = O
`CORE_ROUND2: 1 3 2 1 3 3 4
begin Then update:
f = G(b_i, c_i, d_i); A = D= O
end B 5 = O 4 1
`CORE_ROUND3: 5 4
C = B= O
begin 5 4 3
f = H(b_i, c_i, d_i); D = C= O
5 4 2
end
`CORE_ROUND4:
begin
f = I(b_i, c_i, d_i);
end Continue 12 more iterations
endcase
end
endmodule Round 2, Iteration 1 function call = MD5(A 17 , B 17 , C 17 , D 17 , R, M2, S 17 , T 17 )
Same as previous iterations but Y = f(R)= G(B, C, D)
1 2
Inputs:
MJ = portion of message (2-bit value) Continue 16 more iterations
A = part of final hash (2-bit value)
i
B i = part of final hash (2-bit value) Round 3, Iteration 1 function call = MD5(A 33 , B 33 , C 33 , D 33 , R, M5, S 33 , T 33 )
C i = part of final hash (2-bit value) Same as previous iterations but Y 1 = f(R 3 ) = H(B, C, D)
D = part of final hash (2-bit value)
i
T 1 ••• T 64 = predefined constants (2-bit values) Continue 16 more iterations
S ••• S = predefined left shifts (2-bit values)
1 64
R = indicates round number (2-bit value) Round 4, Iteration 1 function call = MD5(A , B , C , D , R, M1, S , T )
49 49 49 49 33 33
Same as previous iterations but Y = f(R) = I(B, C, D)
1 4
Continue 16 more iterations
f(R) =
Final 8-bit hash = CONCATENATE(A , B C D )
65 65, 65, 65
2

## Page 4

Supplementary Figure 1: Schematic describing the complete hashing of a message by the 2-bit
MD5 algorithm. (A) Hashing requires 4 rounds of 16 iterations each to hash a 32-bit input message,
outputting an 8-bit hash. Verilog code describing the circuit is shown on the left (blue box). The code
describes a circuit that can perform any single iteration, which is composed of the operations shown in
the diagram on the right (blue box) and takes eight 2-bit variables as inputs. In the diagram, the lines show
how different inputs flow through a single iteration. The red box denotes a modulo operation and the <<<
denotes a left shift operation. To begin, a 32-bit message is broken into 16 2-bit chunks (the “j” superscript
indicates a chunk of the message). If the message is shorter than 32-bits, as in the example above, the
message is 0-padded to 32-bits long (the “b” represents an arbitrary bit). The “i” subscript indicates the
iteration number. At each iteration, the variables A, B, C, and D are updated with values dependent on
the particular iteration (A , B , C , D are initially set to 00, 01, 10, 11). Within a single iteration, we can
1 1 1 1
consider six different calculations for clarity (Y … Y ). Once the iteration is complete, the B value used for
1 6
the next iteration (B in the right diagram) is updated with the value from Y . O is the output value from
i+1 6 i
a particular iteration. Note on the fifth iteration, the initial values of A, B, C, D have all been updated.
Different rounds perform the same series of calculations but have a different calculation for Y based one
1
of four functions, F(), G(), H(), and I(). The different functions used to calculate Y in different rounds are
1
shown in the bottom gray box where f(R) is an indicator function that determines which function to use
in each round. In the first round, the message is passed into each iteration in order (j = i). However, in
subsequent rounds, the message is passed into each iteration in a different order (for example, in Round
2 Iteration 1, M2 is used rather than M1). After all 64 iterations have been completed, the final values of
A, B, C, D are strung together to produce a final 8-bit hash in the CONCATENATE() step. T and S are tables
of 64 pre-computed constants. Tis a single constant from the T table that is added in the ith iteration (Y ).
i 4
S is a single constant from the S table that is used in the ith iteration and indicates the number of bits to
i
left shift (Y ).
5
3

## Page 5

4

## Page 6

Start
Logic minimized
circuit diagram
Sort gates by # of
intergate connections
Are all gates Yes
assigned to a End
subcircuit?
No
Randomly select a
candidate gate, defined
Store current subcircuit
as those with the least
intergate connections
Does subcircuit Yes
contain max # of
gates?
No
Generate list of
candidate gates
Are there remaining No
candidate gates?
Yes
Add randomly selected
Remove selected gate
candidate gate to
from candidate gates
subcircuit
No Does subcircuit
satisfy total #
channels?
Yes
Keep selected gate
in current subcircuit
5

## Page 7

Supplementary Figure 2: Block diagram of the circuit partitioning algorithm. The steps to
generate the initial partition prior to the merging step are shown (Methods). The input is a circuit diagram,
and the output is a set of subcircuits satisfying the user specified constraints where each gate is assigned
to a particular subcircuit. The initial gate is chosen randomly from the set of gates containing the fewest
intergate connections. Once these are exhausted, gates are randomly selected from those containing next
lowest number of gate connections. When a candidate gate is added to the subcircuit, the algorithm
determines if adding the gate causes the subcircuit to require more than the user specified number of
communication channels available. If it does, the gate is not added to the subcircuit.
6

## Page 8

Supplementary Figure 3: Diagram of edge coloring algorithm. (A) Transformation of edge coloring
into node coloring problem. The partitioned circuit diagram requiring communication channel assignment
(or “edge coloring”) from Figure 1a is shown as an example. The circuit diagram was transformed into a
graph where each node represents a gate that must send a signal to another cell (Methods). Edges were
drawn between gates that require different colors. For example, gate 1 must have a different color than
gates 2, 3, and 5. Therefore, node 1 contains edges connecting it to nodes 2, 3, and 5. By constructing the
graph like so, the edges can be colored by assigning nodes colors such that no two connected nodes have
the same color. (B) Node coloring was performed using the Welsh-Powell algorithm. Nodes were ordered
by number of edges (if multiple nodes have the same number of edges, their order was random). The
algorithm then proceeded to choose colors for each node such that no two connected nodes have the
same colors. The color options available as each node was colored are shown below the graphs in dashed
boxes. By preferring to reuse colors whenever possible, it sought to minimize the total number of colors
required. Once all nodes were colored, they were mapped back to the original circuit diagram where the
node color for each numbered gate becomes the communication channel assigned to that gate.
7

## Page 9

A B
OC6 LuxR Van VanRAM
P LuxB P VanCC
s M en a s ri o o r n a e r t r te a y attB2 s M en a s ri o o r n a e r t r te a y attB2 OHC14 CinRAM IPTG LacI
OriC attB7 OriC P Cin P Tac
PhlFAM TetR
DAPG aTc
E. coli E. coli
JAI_MKC300 JAI_MKC300 P PhlF P Tet
CymRAM AraCAM
Cuma Ara
P CymRC P Bad
DT54FRTattR2 R6K oriT kanR FRT P Sensor yfp attL2 DT3
RiboJ
B0034 DT65
LacI pC-HSL
IPTG
P Tac jr(#) attR7 DT3 attL2 P ( R #) iboJ yfp DT54FRTattR2 R6K oriT kanR FRT rpaRAM P J23100 P Rpa*A yfp attL2 DT3
B0034 DT65 SccJ RiboJ
ECK120010850 RBS640 M13 central B0034 DT65
C D
DT54FRTattR2 R6K oriT kanR FRTP Tac luxI attL2 DT3
DT54FRTP J23101 yfp attL2 DT3 R C ib H o R J BS3cB0015
RiboJ
B0034
DT54FRTattR2 R6K oriT kanR FRTP Tac cinI attL2 DT3
DT54FRTattR2 R6K oriT kanR FRTP J23101 rfp attL2 DT3 R C ib H o R J BS3t B0015
RiboJ
B0064 ECK120017009
DT54FRTattR2 R6K oriT kanR FRT P Tac rpaI rpaL talS attL2 DT3
DT54FRTattR2 R6K oriT kanR FRTP J R 2 i 3 b 1 o 0 J 1 rfp attL2 DT3 R C i H bo R J BS3t B0015
B0034 ECK120033737
P
Tac phlA phlC phlB phlDB0015
RiboJ
DT54FRTattR2 R6K oriT kanR FRTP Tet P R Ta i c boJ yfp attL2 DT3 kanR p15a
B0034 DT65
DT54FRTattR2 R6K oriT kanR FRT P Tac yfp attL2 DT3
RiboJ
B0034 DT65
Supplementary Figure 4: Strain design to measure crosstalk, sensors, reference promoters, and
cell-cell communication devices. The parent was E. coli JAI_MKC300, unless noted. All strains are provided
in Supplementary Tables 8, 9, and 10. Genetic part sequences are in Supplementary Table 11. (A) Strains
used for crosstalk experiments (Figure 2c, Supplementary Figure 5). These experiments required 144
strains combining repressor genes and output promoters (# refers to 1 of 12 repressors). The
repressors/promoters were integrated into attB7/attB2 landing pads. (B) Strains used for assaying the
sensor array derived from E. coli Marionette-Wild (Supplementary Figure 6) and receiver cells (E. coli rLux,
rCin, rPhl, rRpa) (Figures 2e, 2f, 2g, 3c, 3d, 4b, Supplementary Figures 7 and 8). The strains to assay the
sensors were: E. coli JAI_MKC322 (OC6), E. coli JAI_MKC323 (OHC14), E. coli JAI_MKC334 (DAPG), E. coli
JAI_MKC335 (Cuma), E. coli JAI_MKC336 (Van), E. coli JAI_MKC337 (IPTG), E. coli JAI_MKC338 (aTc), and
E. coli JAI_MKC340 (Ara). These strains differ only in the promoter (marked by P ). The exception was
sensor
E. coli rRpa, where the regulator gene rpaRAM is encoded in the receiver device (E. coli JAI_MKC269). (C)
Strains carrying the reference promoter (BBa_J23101) in attB2. Three strains were built where it is fused
to different fluorescent reporter genes: yfp (E. coli YJP_MKC254, derived from E. coli YJP_MKC174) while
the rfp (E. coli JAI_MKC399, derived from E. coli JAI_MKC300) and bfp (E. coli JAI_MKC400, derived from
E. coli JAI_MKC300). The bottom two constructs show E. coli JAI_MKC148 (derived from E. coli
YJP_MKC174) and E. coli JAI_MKC337 (derived from E. coli JAI_MKC300) used to convert the x-axis into
promoter activity (arbitrary units) from inducer concentration (Methods). (D) Sensor strains used in cell-
cell communication experiments (E. coli sLux, sCin, sRpa, and sPhl). The sender device for DAPG (in E. coli
sPhl) was carried on a plasmid while sLux, sCin, and sRpa were integrated into attB2.
8

## Page 10

P
JR11
100
P
JR12
10-3
Supplementary Figure 5: Replicates of crosstalk measurements between phage repressors and
promoters. These data were used to make the heatmap shown in Figure 2d. The points represent three
replicates performed on different days and the bars are the means of these experiments. Repressor
expression was induced with 1 mM IPTG. Genome schematics of the 144 E. coli strains used to make these
measurements are provided in Supplementary Figure 4.
9
tuptuO
)s/PANR(
100
10-3
tuptuO
)s/PANR(
100
P
JR10
10-3
tuptuO
)s/PANR(
100
P
JR9
10-3
tuptuO
)s/PANR(
100
P
JR8
10-3
tuptuO
)s/PANR(
100
P
JR7
10-3
tuptuO
)s/PANR(
100
P
JR6
10-3
tuptuO
)s/PANR(
100
P
JR5
10-3
tuptuO
)s/PANR(
100
P
JR4
10-3
tuptuO
)s/PANR(
100
P
JR3
10-3
tuptuO
)s/PANR(
100
P
JR2
10-3
tuptuO
)s/PANR(
100
P
JR1
10-3
tuptuO
)s/PANR(
JR1 JR2 JR3 JR4 JR5 JR6 JR7 JR8 JR9 JR10 JR11 JR12
Promoters Repressors

## Page 11

phlFAM cymRAM luxR vanRAM lacIAM tetR araCAM araE betIAM ttgRAM pcaUAM nahRAM cinRAM
Marionette Sensor array
10-4
DAPG Cuma OC6 Van IPTG aTc Ara Sal OHC14
Supplementary Figure 6: Sensor responses from the sensor array transferred from E. coli
Marionette. The construct for the sensor array from E. coli Marionette-Wild1 was cloned into the glvC
locus of E. coli JAI_MKC299 to create E. coli JAI_MKC300 (Supplementary Table 10). Note that in the
previous work, the sensor array was not characterized with genome-encoded output promoters (they
were characterized on a plasmid). These data were required by Cello to design the subcircuits. Nine strains
were built by inserting the output promoter fused to yfp into the attB2 landing pad to create the sensor
strains (Supplementary Figure 4). The response shown are for the nine sensors used in this manuscript to
the following inducer concentrations: 25 µM DAPG, 100 µM Cuma, 10 µM OC6, 100 µM Van, 1000 µM
IPTG, 200 nM aTc, 4000 µM Ara, 100 µM Sal and 10 µM OHC14. The points represent three replicates
taken on different days and the bars are the means of these data. The ON/OFF values used by Cello are
provided in Supplementary Table 6.
10
)s/PANR(
tuptuO
P P P P P P P P P
PhlF CymRC LuxB VanCC Tac Tet Bad SalTTC Cin
100
10-1
10-2
10-3
- + - + - + - + - + - + - + - + - +
Inducers:

## Page 12

100 100
luxR P LuxB
10-1 10-1
cinRAMP
Cin
10-2 10-2
rpaRAM P Rpa*A
10-3 10-3
phlFAMP
PhlF
10-4 10-4
0 10-4 10-3 10-2 10-1 100 101 0 10-4 10-3 10-2 10-1 100 101
OC6 (µM) OHC14 (µM)
100
10-1
10-2
10-3
10-4
0 10-4 10-3 10-2 10-1 100 101
DAPG (µM)
Supplementary Figure 7: Induction of receiver cells by exogenous signaling chemicals. The
receiver strains were: E. coli rLux, rCin, rRpa, and rPhl (Supplementary Figure 4). For E. coli rLux induction
values of OC6 were: 0, 0.0001, 0.0005, 0.001, 0.005, 0.01, 0.05, 0.1, 0.5, 1, 5, and 10 μM. For E. coli rCin,
induction values of OHC14 were: 0, 0.0001, 0.001, 0.005, 0.01, 0.05, 0.1, 0.25, 1, 5, and 10 μM. For E. coli
rRpa, induction values of pC-HSL were: 0, 0.0005, 0.001, 0.01, 0.025, 0.05, 0.1, 0.5, 1, 2.5, 5, and 10 μM.
For E. coli rPhl, induction values of DAPG were: 0, 0.0001, 0.001, 0.01, 0.1, 0.25, 0.5, 1, 2, 5, 10, and 20
μM. The points represent three replicates performed on different days and the lines are fits to Equation
2 (parameters in Supplementary Table 5).
11
)s/PANR(
tuptuO
)s/PANR(
tuptuO
100
10-1
10-2
10-3
10-4
0 10-4 10-3 10-2 10-1 100 101
pC-HSL (µM)

## Page 13

OC6
P Tac luxI luxR P LuxB
OHC14
P Tac cinI cinRAMP Cin
pC-HSL
P Tac rpaI rpaLtalS rpaRAM P Rpa*A
DAPG
P TacphlA phlC phlB phlD phlFAMP PhlF
Supplementary Figure 8: Transmission of a signal from a sender cell to a receiver cell. These data
were used to build the response functions of the combined sender and receiver devices (Methods). The
sender strains were induced with the following concentrations of IPTG: 0, 10, 20, 30, 40, 50, 70, 100, 150,
200, and 1000 µM. The y-axes are the activities of the output promoters (P , P , P , and P ) in the
LuxB Cin Rpa*A PhlF
receiver strains. The points represent three replicates taken on different days and the lines are fit to
Equation 2 (parameters in Supplementary Table 7). The genome diagrams for the strains are shown in
Supplementary Figure 4 (E. coli sLux, sCin, sRpa, sPhl and E. coli rLux, rCin, rRpa, rPhl).
12
)s/PANR(
tuptuO
100
10-1
10-2
10-3
10-4
10-4 10-3 10-2 10-1 100
100 100
10-1 10-1
10-2 10-2
10-3 10-3
10-4 10-4
10-4 10-3 10-2 10-1 100 10-4 10-3 10-2 10-1 100
Input (RNAP/s) Input (RNAP/s)
)s/PANR(
tuptuO
100
10-1
10-2
10-3
10-4
10-4 10-3 10-2 10-1 100

## Page 14

13
s0 s1 a0 t0
sc28
sc27
m0 b0
sc9
c0
sc8
d0
sc7 sc6
r0 r1
sc5
c1
sc4
o0
sc3
sc13
d1
o1
sc2
b1
sc1
sc10 E
a1 m1 t1 s0 s1 a0
F
t0
D
m0
I
b0
B
c0
D
F
C
I
d0
E
G
A
D
F
r0
F
H
F
B
F
E
r1
G
F
D
c1
D
F
A
o0
A
d1
E
C
F
H
o1
b1
E
C
A
a1
A
m1 t1
sc10
sc22 F
sc31
sc D 18
sc
I 38
sc40
sc30
sc12
sc20 B
sc38
sc D 18
sc F 22
sc32
sc C 11
I
sc17 sc E 10
sc21
sc G 23
sc22
s s c c A 2 1 9 9
sc18
F
sc F 22
D
sc
H 24
sc F 22
sc B 20
sc14
sc22
sc34
sc10
F
E
sc16
sc23
sc15
sc D 18
G
sc F 22
sc F 22
sc A 19
sc D 18
sc37
sc19
sc41
A
sc E 10
sc C 11
sc F 22
sc H 24
sc25
sc26
sc33
sc36
sc39
sc11
sc19
C
A
sc19 A
B A

## Page 15

Supplementary Figure 9: MD5 circuit showing subcircuit numbering. (A) This circuit diagram is a
reproduction of Figure 4a. A-I lettering indicates identical subcircuits used in multiple locations (Figure
4b). (B) The subcircuit numbers label each individual subcircuit and correspond to the numbering in the
Supplementary Subcircuit Datasheets and Supplementary Table 9.
14

## Page 16

Supplementary Figure 10: Conversion of arbitrary units to RNAP/s. (A) Schematics of the three E.
coli strains carrying the BBa_J23101 reference promoter2 fused to different reporter genes. (B) Measured
fluorescences of the three reference strains, performed by cytometry (Methods). Reference promoter
refers to the fluorescence obtained with the labeled strain. Autofluorescence was measured with E. coli
JAI_MKC300. (C) Fluorescence measured from E. coli JAI_MKC148, which was used to map NOT gate
response function input units from units of µM IPTG to arbitrary units of fluorescence. The following
concentrations of inducers were used: 0, 10, 20, 30, 40, 50, 70, 100, 150, 200, 1000 µM IPTG. (D) Each
measured median fluorescence value from part C was converted to RNAP/s using the equation:
(0.102)[(<YFP> ) – (<YFP> )]/[(<YFP> ) – (<YFP> )] where (<YFP> ), (<YFP> ),
measured blank BBa_J23101 blank measured BBa_J23101
and <YFP> )].
blank
15

## Page 17

Supplementary Figure 11: Representative raw cytometry distributions for subcircuits. Blue
distributions represent states predicted by Cello to be ON and orange distributions are those predicted to
be OFF. These data correspond to the bar graphs shown for each subcircuit in the Supplementary
Subcircuit Datasheets. The best performing subcircuits: (A) E. coli sc28 and (B) E. coli sc39. Inducers were
IPTG/DAPG and OHC14/DAPG/Cuma, respectively. The largest subcircuits: (C) E. coli sc5 and (D) E. coli
sc33. Inducers were aTc/Cuma and IPTG/OHC14, respectively. The worst performing subcircuits (lowest
"circuit score:" (E) E. coli sc27 and (F) E. coli sc9. Inducers are IPTG/aTc and aTc/pC-HSL, respectively.
Unless otherwise noted, arbitrary units (AU) indicates fluorescence produced by YFP. The circuit score was
determined by the ratio of the highest OFF state to lowest ON state.
16

## Page 18

50
40
30
20
10
0
Supplementary Figure 12: Comparison of the growth of the strain containing the largest subcircuit
(E. coli sc5) with the parental strain. (A) Cell density after growth in M9 medium (Methods). Cells were
induced with 10 nM aTc and 100 µM cumate. The parent strain was E. coli JAI_MKC300, containing the
sensor array but empty landing pads (no subcircuit). E. coli sc5 includes the DAPG sender device encoded
on plJAI_614 and 20 µg/mL gentamicin was used in those cultures. (B) Growth rates calculated using the
equation in Methods. Bars show the means doubling time of each replicate for E. coli sc5 (Figure 3b).
Points represent three replicates taken on different days and bars show the means of these data.
17
)nim(
emit
gnilbuoD
aTc
aTc Cuma
Cuma
E.coli
E.coli E.coli sc5 JAI_MKC300
E.coli sc5 JAI_MKC300
)
DO(
ytisned
lleC
006
A B
1.0
0.8
0.6
0.4
0.2
0
Time (hr): 02 02 02 02 02

## Page 19

Supplementary Figure 13: Propagation of the signal through layers of subcircuits in a co-culture.
Three layers were chosen, where the signal propagates starts with E. coli sc2 and propagates through E.
coli sc4. (A) Experimental schematic for testing 3-layer subcircuits (Methods). The combination of inducers
being tested were added to the media used for all steps in the co-culture. Layer 3 is shown as E. coli rCin.
Identical experiments were performed when Layer 3 is E. coli rRpa. (B) Schematic of the combined
subcircuits. Detailed schematics for E. coli sc2, sc4, rCin, and rRpa are provided in the Supplementary
Subcircuit Datasheets and Supplementary Figure 7. The outputs of the receiver cells in Layer 3 are shown
for all combinations of inputs (1000 mM IPTG, 4000 mM Ara, 200nM aTc). The bars are the mean activities
of the output promoters of the receiver devices and points are replicates performed on different days.
The horizontal marks at the top of the graph indicate the states where the receiver device should be on.
18

## Page 20

Iteration
A
MD5 Circuit
MD5 C (b i i r n c a u r it y ) Inputs C 1 ( o 0 t n = o = v + R e - i i r N n n t d d A b u u P in c c / a e e s r r r y ) , o S u r u t e p b c u c e t i r i ( v c R e u N r it c A 1 e P t ll o /s ) Conv to e r b t i R na N r A y P/s C 1 ( o 0 t n = o = v + R e - i i r N n n t d d A b u u P in c c / a e e s r r r y ) , o S u r u t e p b c u c e t i r i ( v c R e u N r it c A 2 e P t ll o /s ) Conv to e r b t i R na N r A y P/s C 1 ( o 0 t n = o = v + R e - i i r N n n t d d A b u u P in c c / a e e s r r r y ) , o S u u r t e p b c u c e t ir i ( c v R u e N i r t c A N e P l t l / o s ) Conv to e r b t i R na N r A y P/s
ON (1)
OFF (0)
B
M1M2M3M4M5M6M7M8M9M10M11M12M13M14M15M16
MIT input message (M) = 01 00 11 01 01 00 10 01 01 01 01 00 bb bb bb bb
Inputs Iteration Outputs
1 10 20 30 40 50 60
t
m1
a1
1
b,a
1
b,b
b1,c
1
d,a
d1,b
c1,a
M01001101 c 1 ,b
I01001001 r 1r 1 d 0 d 1 o 0 o 1b 0 b 1 c 0 c 1
0 10111110
T01010100 d 0 ,a
d,b
c0,a
c0,b
b0,a
0
b,b
0
b,c
0
b,d
m0
t0
a0
s0
1
s
0
RNAP/s0.0 0.1 0.2 0.3 0.4 0.5 0.6
Supplementary Figure 14: Example of full MD5 hash based on the individual empirical response of
E. coli strains carrying the subcircuits. (A) Schematic showing the calculation of the response. The
empirically-measured response of each strain (Supplementary Datasheets) is used to calculate the MD5
circuit as a whole as shown. The inputs to the MD5 circuit are used as inputs to the first layer (Subcircuit
1) and the signal is propagated through the layers until the last one (Subcircuit N). At each layer, the
inputs to the subcircuits are the min and max signals in RNAP/s, as measured by the small molecule
sensors connected to that subcircuit when it was characterized (Supplementary Datasheets). Only one
path through the MD5 circuit is shown for clarity. This process is iterated 64 times in order to complete
the hashing function. (B) The values of all the inputs to the MD5 circuit at iteration. The example is shown
for the 2-bit hash of “MIT” to “10111110”.
19
)s/PANR(
tuptuO
100
10-1
10-2
10-3
10-3 10-2 10-1 100
Input (RNAP/s)

## Page 21

Supplementary Figure 15: Flow cytometry gating strategy. > 30,000 events were collected and
gating was performed based on forward scatter (FSC-H) and side scatter (SSC-H) as indicated by the black
rectangle. (A) for E. coli overnight cultures: 1,500-10,000 FSC-H and 5,000-10,000 SSC-H. (B) For E. coli in
mid-exponential phase: 3,00-11,500 FSC-H and 10,000-50,000 SSC-H.
20

## Page 22

P P P P P
bfJ23101 bfJ23116’ bfJ23101 JR1 Tet
RiboJ int2 RiboJ10 int7 RiboJ int2 yfp RiboJ RiboJ69 jr3
B0032 tr3 B0032 B0032 tr3 DT65 B0034 Rj31 RpoC
M13 central
plJAI_69
plJAI_365 plJAI_505
specR pSC101(ts) specR pSC101(ts) ampR pSC101
P P
CymRC JR3
P P BydvJ jr4 RiboJ60 jr8
Bad L Rj41 Rj81 DT56
P ECK120029600
J23119
plJAI_506
cas9 gam beta exo tR3
gRNArrnB colE1 ampR pSC101
plCHR_1013
plAF_1013 P P P
P JR4 JR4 JR7
R
kanR araC λ repressor (ts) pSC101(ts) ampR hsv(tk) Ribo R J7 j2 1 1 jr2 ilvGEDA RiboJ R 6 j 0 91 jr9 DT86 Rib B o 0 J 064 rfp
ECK120017009
plJAI_507
P P
Tet Tac P
Tac ampR pSC101
RiboJ yfp
B0064 L3S2P21 RiboJ phlA phlC phlB phlDB0015 P P
Tac JR(#)
plJAI_RPUin plJAI_617
kanR p15a gmR p15a jr(#) attp7 RiboJ yfp attp2
B0034 DT65
P
BBa_J23101 P plJAI_JR(1-12)-cross plJAI_pJR(1-12)-cross
JR11
ampR oriT R6K kanR oriT R6K
RiboJ yfp
B0064 L3S2P21 RiboJ phlA phlC phlB phlDB0015
pJSBS_RPU plJAI_614
kanR p15a gmR pSC101
Supplementary Figure 16: Plasmid maps used in this study. Plasmid maps not shown in other
figures are provided in this figure. plJAI69 and plJAI_365 were used to construct E. coli JAI_MKC4 and
JAI_MKC324. plCHR_1013 and plAF_1013 were used to knockout araC to construct E. coli JAI_MKC299.
plJAI_505 to plJAI-507 were used as cloning vectors to assemble plJAI_531, the plasmid integrated into
the attB2 landing pad to build E. coli sc5. plJAI_RPUin and pJSBS_RPU were used to convert units to RNAP/s
for the plasmid-encoded NOT gates (Supplementary Gate Datasheets). plJAI_468 shows the DAPG sender
device used in E. coli sPhl (Supplementary Figure 4). plJAI_614 shows a derivative with a lower copy origin
used in some subcircuit strains (Supplementary Subcircuit Datasheets). plJAI_JR#-cross and plJAI_pJR#-
cross show the plasmids used for the cross-talk strains, where # is the repressor 1-12 (Supplementary
Figure 4). Part plasmid sequences are provided in Supplementary Table 11.
21

## Page 23

22

## Page 24

23

## Page 25

24

## Page 26

25

## Page 27

26

## Page 28

27

## Page 29

28

## Page 30

29

## Page 31

30

## Page 32

31

## Page 33

32

## Page 34

33

## Page 35

34

## Page 36

Subcircuit number
The plasmids number indicating which
plasmid was integrated into each landing
pad is shown here (Supplementary In cases where the identical
The location of the subcircuit within the larger MD5 circuit is shown highlighted in a red
Table 9). The plasmids are colored by subcircuit is used in multiple
box. Incoming and outgoing cell-cell communication channels are highlighted. In cases
landing pad. In addition, the plasmid locations, the upstream and
where the identical subcircuit is used multiple times, all locations are boxed. See Figure
used for DAPG production is shown, if downstream subcircuits are
4a and Supplementary Figure 9 for full size versions of these diagrams.
present. Total recombinant DNA is the indicated for each location
sum of all DNA integrated into the the subcircuit is in.
genome and the DAPG production
plasmid (if applicable). Note this
includes the Marionette sensor array
(12,598 bp).
Subcircuits that are used multiple times in different locations are marked A-I in Figure 4b.
Subcircuit diagram
A diagram of the subcircuit along with its inducers is shown here. The upstream cells and downstream cells that the circuit
communicates with are indicated and labeled by their strain names. Gates are colored by repressor color.
In cases where the output(s) are sensed by more than one downstream strain, multiple dotted lines are shown. When a strain
was used in multiple locations, the input and output strains are shown for two example subcircuits and separated by a comma.
Genetic map
Genome schematic of the strain containing
the subcircuit. The parental strain indicated
inside the genome. Landing pads in use
are shown. “Sensor array” refers to a Schematics of each plasmid integrated into the genomic landing pads. Part
7-sensor array carried in the attB5 landing sequences are provided in Supplementary Table 11 and sequences for all
pad (plYJP_064-Sensor) characterized in constructs are provided as GenBank files in Supplemental File 3.
Park 2020. “Marionette sensor array”
refers to the 12-sensor array shown in
Supplementary Figure 6.
Circuit data
The data encompassing the circuit function and communication to receiver cells are shown. Inducers and states are shown on
the bottom. The predicted by Cello is shown in gray bars and points represent measured output.
For cell-cell communication, the bars show the mean output from the receiver cell indicated at the bottom. Bars are colored by
communication signal. The black overbar indicates states that are expected to be ON. The four reciever cells, each sensing a
particular signal and converting it to a fluorescent output, used to generate the cell-cell communication data are shown below the
bar graphs.
100 nM p-Coumarate was added to the media for circuits that produced pC-HSL. Inducers were added at the following
concentrations: 1000 µM IPTG, 200 nM aTc, 100 µM Cuma , 100 µM Van, 4000 µM Ara, 10 µM OC6, 10 µM OHC14, 10 nM
pC-HSL, 25 µM DAPG. Data was collected in M9 liquid media without antibiotics, except for strains that produced DAPG, where
20 µg/mL of gentamicin was added.
Points represent replicates taken on different days. At least three replicates were taken for each circuit.
35

## Page 37

Subcircuit sc1
Strain: E. coli sc1 m a
t1
1 1
b1
Total recombinant DNA: 22,558 bp d1 o1
attB2 integrated plasmid: plJAI_242 c1 o0
attB5 integrated plasmid: plYJP_064-Sensor
r1
r0
DAPG production plasmid: plJAI_543 d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
g12
b(IPTG) DAPG g29
1 g118
Genetic map
sensor array
attB2 DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P Tac jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
OriC
E. coli
YJP_MKC174 P JR11 phlA phlC phlB phlD B0015
RiboJ
p15a
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc1 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
IPTG IPTG
E. coli: sc1 rPhl
36

## Page 38

Subcircuit sc2
Strain: E. coli sc2 m a
t1
1 1
Total recombinant DNA: 29,633 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_477 c1 o0
attB7 integrated plasmid: plJAI_478
r1
r0
attB5 integrated plasmid: plJAI_515
d0
DAPG production plasmid: plJAI_544
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
DAPG sc4
d(IPTG) OC6 sc11
1 sc15
b(Ara)
1
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP Tac jr7 P JR7 jr11 attL2 DT3
PlmJ SarJ
Rj72 DT36 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP Bad jr11 P JR11 yfp attR7DT104
OriC attB7 SarJ RiboJ
Rj111 DT19 B0034 DT65
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 luxI attL5 DT5
RiboJ
CHRBS3c B0015
P
JRR7iboJ phlA phlC phlB phlD B0015
p15a
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc2 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
IPTG IPTG
Ara Ara
E. coli: sc2 rLux sc2 rPhl
37

## Page 39

Subcircuit sc3
Strain: E. coli sc3 m b a
t1
1 1 1
Total recombinant DNA: 26,158 bp d1 o1
c1 o0
attB2 integrated plasmid: plJAI_563 r1
attB7 integrated plasmid: plJAI_564 r0
attB5 integrated plasmid: plJAI_532 d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
OC6
d(aTc) sc18
1
c(Cuma) OHC14 sc10
1 sc13
sc4 pC-HSL
Genetic map
DT54FRTattR2 R6K oriT kanR FRT rpaRAM P J23100 P CymRC jr11 P JR11 jr7 P JR7 yfp attL2 DT3
SccJ SarJ PlmJ RiboJ
ECK120010850 RBS640 M13 central Rj111 DT19 Rj72 DT36 B0034 DT65
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRT P Tet jr11 P Rpa*A jr7 attR7DT104
OriC attB7 SarJ PlmJ
Rj111 DT19 Rj72 DT36
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRT P JR11 luxI P JR7 cinI attL5 DT5
RiboJ10 RiboJ
CHRBS3c DT82 CHRBS3t B0015
Subcircuit data
Fluorescent reporters Communication from E. coli g3 to Reciever Cells
100 100
10-1 tu p 10-1
tu
p tu O
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
tu
O
re vie
ce
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
R
10-5 10-5
aTc aTc
Cuma Cuma
pC-HSL pC-HSL
E. coli: g3 rCin g3 rLux
38

## Page 40

Subcircuit sc4
Strain: E. coli sc4 m a
t1
1 1
Total recombinant DNA: 27,477 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_545 c1 o0
attB7 integrated plasmid: plJAI_546
r1
r0
attB5 integrated plasmid: plJAI_535
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
OHC14 sc10
c 1 (aTc) pC-HSL sc3
sc2 DAPG
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP Tet jr7 P JR7 jr11 attL2 DT3
PlmJ SarJ
Rj72 DT36 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP PhlF jr11 P JR11 yfp attR7DT104
OriC attB7 SarJ RiboJ
Rj111 DT19 B0034 DT65
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR7 cinI P JR11 rpaI rpaL talS attL5 DT5
RiboJ AraJ
CHRBS3t B0015 CHRBS3t M13 central
Subcircuit data
Fluorescent reporters Communication from E. coli sc4 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
aTc aTc
DAPG DAPG
E. coli: sc4 rRpa sc4 rCin
39

## Page 41

Subcircuit sc5
Strain: E. coli sc5 m a
t1
1 1
Amount of recombinant DNA: 30,713 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_531 c1 o0
attB7 integrated plasmid: plJAI_492
r1
r0
attB5 integrated plasmid: plJAI_574 d0
DAPG production plasmid: plJAI_614 c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
pC-HSL sc15
r 1 (aTc) sc16
DAPG sc14
sc10
r(Cuma) OC6 sc22
0 sc18
Genetic map
DT54FRT attR2 R6K oriT kanR FRT yfp P JR1 P CymRC jr3 P Tet jr4 P JR3 jr8 P JR4 jr2 P JR4 jr9 P JR7 rfp attL2 DT3
RiboJ RiboJ69 BydvJ RiboJ60 RiboJ71 RiboJ64 RiboJ57
B0034 Rj31 Rj41 Rj81 Rj21 Rj91 B0064
DT65 RpoC ECK120029600 DT56 ilv geda DT86 ECK120017009
DT60FRT attL7 R6K oriT ampR FRT P CymRC jr8 P JR3 jr2 P Tet jr9 P JR8 jr1 P JR2 jr11 P JR9 jr7 P JR11 bfp attR7DT104
RiboJ60 RiboJ71 RiboJ64 RiboJ54 SarJ PlmJ RiboJ
Rj81 Rj21 Rj91 Rj13 Rj111 Rj72 B0034
DT56 ilv geda DT86 Ret0 DT19 DT36 ECK120033737
attB5
s M en a s ri o o r n a e r t r te a y attB2 DT101 FRTattR5 R6K oriT tetR FRT P JR1 luxI P JR7 rpaI rpaL talS attL5 DT5
RiboJ10 AraJ
OriC attB7 CHRBS3c CHRBS3t
DT82 M13 central
E. coli
P
JAI_MKC300 JR11 phlA phlC phlB phlD B0015
RiboJ
pSC101
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc5 to Reciever Cells
100 100
10-1 tu p 10-1
tu
p tu O
)s/P
A N R
(1
1
1
0
0
0
-
-
-
4
3
2
tu
O
re vie
ce
)s/P
A N R
(1
1
1
0
0
0
-
-
-
4
3
2
R
10-5 10-5
aTc aTc
Cuma Cuma
YFP RFP BFP E. coli: sc5 rLux sc5 rRpa sc5 rPhl
40

## Page 42

Subcircuit sc6
Strain: E. coli sc6 m a
t1
1 1
Total recombinant DNA: 20,237 bp b d 1 1 o1
DAPG production plasmid: plJAI_615 c1 o0
r1
r0
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
r 0 (aTc) DAPG sc19
sc20
r(Cuma)
1
Genetic map
Marionette
sensor array
OriC P P
CymRC Tet phlA phlC phlB phlD B0015
RiboJ
pSC101
gmR
E. coli
JAI_MKC300
Subcircuit data
Communication from E. coli sc6 to Reciever Cells
100
tu
p 10-1
tu
O
re
vie
ce
R
)s/P
A
N R
(
1
1
1
0
0
0
-
-
-
4
3
2
10-5
aTc
Cuma
E. coli: sc6 rPhl
41

## Page 43

Subcircuit sc7
Strain: E. coli sc7 m b a
t1
1 1 1
Total recombinant DNA: 32,135 bp d1 o1
c1 o0
attB2 integrated plasmid: plJAI_611 r1
attB7 integrated plasmid: plJAI_612 r0
attB5 integrated plasmid: plJAI_650 d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
b(Van) OC6 sc16
0 sc12
d 0 (IPTG) OHC14 sc8
pC-HSL
c(aTc) sc9
0
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR7 jr1 P JR3 jr11 P JR1 yfp P Tac jr7 attL2 DT3
RiboJ54 SarJ RiboJ PlmJ
Rj14 Ret0 Rj111 DT19 B0034 Rj72 DT36
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRT rfp P JR11 P VanCC jr1 P JR7 jr11 P Tet jr3 attR7DT104
OriC attB7 RiboJ57RiboJ54 SarJ RiboJ69
ECK120017009 B0064 Rj14 Ret0 Rj111 DT19 Rj31 rpoC
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR1 luxI P JR11 cinI P JR3 rpaI rpaL talS attL5 DT5
RiboJ10 RiboJ AraJ
CHRBS3c DT82 CHRBS3t B0015CHRBS3t M13 central
Subcircuit data
Fluorescent reporters Communication from E. coli sc7 to Reciever Cells
100 100
10-1 tu p 10-1
tu
p tu O
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
tu
O
re vie
ce
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
R
10-5 10-5
IPTG IPTG
aTc aTc
Van Van
YFP RFP E. coli: sc7 rLux sc7 rCin sc7 rRpa
42

## Page 44

Subcircuit sc8
Strain: E. coli sc8 m b a
t1
1 1 1
Total recombinant DNA: 31,563 bp d1 o1
c1 o0
attB2 integrated plasmid: plJAI_563 r1
attB7 integrated plasmid: plJAI_565 r0
attB5 integrated plasmid: plJAI_515 d0
DAPG production plasmid: plJAI_544 c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
OC6
d(aTc) sc16
0
c(Cuma) DAPG sc17
0 sc18
sc7 OHC14
Genetic map
DT54FRTattR2 R6K oriT kanR FRT rpaRAM P J23100 P CymRC jr11 P JR11 jr7 P JR7 yfp attL2 DT3
SccJ SarJ PlmJ RiboJ
ECK120010850 RBS640 M13 central Rj111 DT19 Rj72 DT36 B0034 DT65
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRT P Tet jr11 P Cin jr7 attR7DT104
OriC attB7 SarJ PlmJ
Rj111 DT19 Rj72 DT36
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 luxI attL5 DT5
RiboJ
CHRBS3c B0015
P
JRR7iboJ phlA phlC phlB phlD B0015
p15a
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc8 to Reciever Cells
100 100
10-1 tu p 10-1
tu
p tu O
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
tu
O
re vie
ce
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
R
10-5 10-5
aTc aTc
Cuma Cuma
OHC14 OHC14
E. coli: sc8 rPhl sc8 rLux
43

## Page 45

Subcircuit sc9
Strain: E. coli sc9 m a
t1
1 1
Total recombinant DNA: 25,180 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_545 c1 o0
attB7 integrated plasmid: plJAI_547
r1
r0
attB5 integrated plasmid: plJAI_525
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
OC6 sc18
sc40
b(aTc) OHC14 sc12
0 sc10
sc7 pC-HSL
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP Tet jr7 P JR7 jr11 attL2 DT3
PlmJ SarJ
Rj72 DT36 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRT rpaRAM P J23100 P PhlF jr11 P JR11 yfp attR7DT104
OriC attB7 SccJ SarJ RiboJ
RBS640 Rj111 B0034
ECK120010850 M13 central DT19 DT65
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR7 luxI P JR11 cinI attL5 DT5
RiboJ RiboJ
CHRBS3c CHRBS3t
B0015 B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc9 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
aTc aTc
pC-HSL pC-HSL
E. coli: sc9 rCin sc9 rLux
44

## Page 46

Subcircuit sc10
Strain: E. coli sc10
s
s
c
c
1
4 sc11, sc14 m a
t1
1 1
Total recombinant DNA: 25,835 bp sc1 sc11 b d 1 1 o1
attB2 integrated plasmid: plJAI_508 sc3 c1 o0
attB7 integrated plasmid: plJAI_512 sc5
r1
sc21 r0
attB5 integrated plasmid: plJAI_516 sc9
d0
sc34
sc20 c0
sc18 b0
m0
a
t0
0
s s1
0
Circuit represents cell “E” in Figure 4b
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc1, sc5 DAPG pC-HSL
sc11, sc21
sc3, sc9 OHC14
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P Cin jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP PhlF jr11 attR7DT104
OriC attB7 SarJ
Rj111 DT19
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 rpaI rpaL talS attL5 DT5
RiboJ
CHRBS3t B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc10 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
OHC14 OHC14
DAPG DAPG
E. coli: sc10 rRpa
45

## Page 47

Subcircuit sc11
Strain: E. coli sc11 sc10 m a
t1
1 1
Total recombinant DNA: 23,346 bp sc2 sc19 b d 1 1 o1
attB2 integrated plasmid: plJAI_509 sc10 c1 o0
attB7 integrated plasmid: plJAI_513 sc13
sc22 r1
r0
attB5 integrated plasmid: plJAI_514 sc32
sc22, sc19 d0
sc30
c0
b0
m0
a
t0
0
s s1
0
Circuit represents cell “C” in Figure 4b
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc10, sc10 pC-HSL OHC14 sc22, sc19
sc13, sc2 OC6
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P LuxB jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRT rpaRAM P J23100 P Rpa*A jr11 attR7DT104
OriC attB7 SccJ SarJ
ECK120010850 RBS640 M13 centralRj111 DT19
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 cinI attL5 DT5
RiboJ
CHRBS3t B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc11 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
pC-HSL pC-HSL
OC6 OC6
E. coli: sc11 rCin
46

## Page 48

Subcircuit sc12
Strain: E. coli sc12 m a
t1
1 1
Total recombinant DNA: 25,809 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_508 c1 o0
attB7 integrated plasmid: plJAI_511
r1
r0
attB5 integrated plasmid: plJAI_516
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc7 OC6 pC-HSL
sc20
sc9 OHC14
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P Cin jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP LuxB jr11 attR7DT104
OriC attB7 SarJ
Rj111 DT19
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 rpaI rpaL talS attL5 DT5
RiboJ
CHRBS3t B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc12 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1 1
1
0 0
0
- -
-
3 2
4
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
OHC12 OHC14
OC6 OC6
E. coli: sc12 rRpa
47

## Page 49

Subcircuit sc13
Strain: E. coli sc13 m a
t1
1 1
Total recombinant DNA: 23,653 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_548 c1 o0
attB7 integrated plasmid: plJAI_478
r1
r0
attB5 integrated plasmid: plJAI_515
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc3 OHC14 OC6 sc11
sc12
b(Ara)
1
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP Cin jr7 P JR7 jr11 attL2 DT3
PlmJ SarJ
Rj72 DT36 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP Bad jr11 P JR11 yfp attR7DT104
OriC attB7 SarJ RiboJ
Rj111 DT19 B0034 DT65
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 luxI attL5 DT5
RiboJ
CHRBS3c B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc13 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
OHC14 OHC14
Ara Ara
E. coli: sc13 rLux
48

## Page 50

Subcircuit sc14
Strain: E. coli sc14 m a
t1
1 1
Total recombinant DNA: 19,683 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_568 c1 o0
attB7 integrated plasmid: plJAI_573
r1
r0
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc10 pC-HSL OHC14 sc22
sc5 DAPG
Genetic map
Marionette attB2 DT54FRTattR2 R6K oriT kanR FRTP PhlF cinI attL2 DT3
sensor array
RiboJ
OriC attB7 CHRBS3t B0015
E. coli DT60FRTattL7 R6K oriT ampR FRT rpaRAM P J23100 P Rpa*A cinI attR7DT104
JAI_MKC300 SccJ RiboJ
ECK120010850 RBS640 M13 central CHRBS3t B0015
Subcircuit data
Communication from E. coli sc14 to Reciever Cells
100
tu
p 10-1
tu
O
re
vie
ce
R
)s/P
A
N R
(
1
1
1
0
0
0
-
-
-
4
3
2
10-5
pC-HSL
DAPG
E. coli: sc14 rCin
49

## Page 51

Subcircuit sc15
Strain: E. coli sc15 m a
t1
1 1
Total recombinant DNA: 24,148 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_558 c1 o0
DAPG production plasmid: plJAI_616
r1
r0
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc2 OC6 DAPG sc18
sc5 pC-HSL
Genetic map
Marionette attB2 DT54FRTattR2 R6K oriT kanR FRT rpaRAM Scc P J J23100 P R Rp ib a o *A J yfp attL2 DT53
sensor array ECK120010850 RBS640 M13 central B0034 DT65
OriC
E. coli P P
JAI_MKC300 Rpa*A LuxB phlA phlC phlB phlD B0015
RiboJ
pSC101
gmR
Subcircuit data
Communication from E. coli sc15 to Reciever Cells
100
tu
p 10-1
tu
O
re
vie
ce
R
)s/P
A
N R
(
1
1
1
0
0
0
-
-
-
4
3
2
10-5
pC-HSL
OC6
E. coli: sc15 rPhl
50

## Page 52

Subcircuit sc16
Strain: E. coli sc16 m a
t1
1 1
Total recombinant DNA: 19,657 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_569 c1 o0
attB7 integrated plasmid: plJAI_573
r1
r0
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc5 pC-HSL OHC14 sc22
sc7 OC6
Genetic map
Marionette attB2 DT54FRTattR2 R6K oriT kanR FRTP LuxB cinI attL2 DT3
sensor array
RiboJ
OriC attB7 CHRBS3t B0015
E. coli DT60FRTattL7 R6K oriT ampR FRT rpaRAM P J23100 P Rpa*A cinI attR7DT104
JAI_MKC300 SccJ RiboJ
ECK120010850 RBS640 M13 central CHRBS3t B0015
Subcircuit data
Communication from E. coli sc16 to Reciever Cells
100
10-1
tu p tu O
)s/P
A N R1 1 0 0 - - 3 2
(
10-4
10-5
pC-HSL
OC6
E. coli: sc16 rCin
51

## Page 53

Subcircuit sc17
Strain: E. coli sc17 m a
t1
1 1
Total recombinant DNA: 23,478 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_549 c1 o0
attB7 integrated plasmid: plJAI_478
r1
r0
attB5 integrated plasmid: plJAI_515
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc8 DAPG OC6 sc21
sc22
b(Ara)
0
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP PhlF jr7 P JR7 jr11 attL2 DT3
PlmJ SarJ
Rj72 DT36 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP Bad jr11 P JR11 yfp attR7DT104
OriC attB7 SarJ RiboJ
Rj111 DT19 B0034 DT65
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 luxI attL5 DT5
RiboJ
CHRBS3c B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc17 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
DAPG DAPG
Ara Ara
E. coli: sc17 rLux
52

## Page 54

Subcircuit sc18
sc8
Strain: E. coli sc18 sc9
sc22
m a
t1
1 1
Total recombinant DNA: 22,406 bp sc s 1 c 5 3 sc22 b d 1 1 o1
attB2 integrated plasmid: plJAI_509 c1 o0
attB7 integrated plasmid: plJAI_512 sc22 sc24 r1
sc5 r0
attB5 integrated plasmid: plJAI_514
sc31
sc22, sc10
d0
sc19 c0
sc22 g110 m
b0
0
sc19 a t0 0
s s1
0
Circuit represents cell “D” in Figure 4b
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc8, sc15 DAPG OHC14 sc22, sc22
sc9, sc3 OC6
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P LuxB jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP PhlF jr11 attR7DT104
OriC attB7 SarJ
Rj111 DT19
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 cinI attL5 DT5
RiboJ
CHRBS3t B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc18 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
OC6 OC6
DAPG DAPG
E. coli: sc18 rCin
53

## Page 55

Subcircuit sc19
sc11
Strain: E. coli sc19 sc6
sc23
m a
t1
1 1
Total recombinant DNA: 22,520 bp s s c c 2 2 8 2 sc18 b d 1 1 o1
attB2 integrated plasmid: plJAI_508 c1 o0
attB7 integrated plasmid: plJAI_512 sc25 sc34, sc22, sc22 r1
sc26 r0
attB5 integrated plasmid: plJAI_515
sc18
sc18
d0
sc34 c0
sc38 sc35, sc38 m
b0
0
sc37 a t0 0
s s1
0
Circuit represents cell “A” in Figure 4b
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc11, sc28 OHC14 OC6 sc23, sc18
sc6, sc22 DAPG
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P Cin jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP PhlF jr11 attR7DT104
OriC attB7 SarJ
Rj111 DT19
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 luxI attL5 DT5
RiboJ
CHRBS3c B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc19 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
OHC12 OHC14
DAPG DAPG
E. coli: sc19 rLux
54

## Page 56

Subcircuit sc20
S To tr t a a i l n r : e E co . m co b li i n s a c n 2 t 0 DNA: 23,289 bp s s c c 1 2 0 2 sc36 m b d a
t1
1 1 1 1 o1
a
a
t
t
t
t
B
B
2
7
i
i
n
n
t
t
e
e
g
g
r
r
a
a
t
t
e
e
d
d
p
p
l
l
a
a
s
s
m
m
i
i
d
d
:
:
p
p
l
l
J
J
A
A
I
I
_
_
5
5
1
1
0
3
sc
s
1
c6
2 sc23 c r1 1 o0
r0
attB5 integrated plasmid: plJAI_515
d0
c0
b0
m0
a
t0
0
s s1
0
Circuit represents cell “B” in Figure 4b
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc10, sc12 pC-HSL OC6 sc36, sc23
sc22, sc6 DAPG
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P PhlF jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRT rpaRAM P J23100 P Rpa*A jr11 attR7DT104
OriC attB7 SccJ SarJ
ECK120010850 RBS640 M13 centralRj111 DT19
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 luxI attL5 DT5
RiboJ
CHRBS3c B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc20 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
pC-HSL pC-HSL
DAPG DAPG
E. coli: sc20 rLux
55

## Page 57

Subcircuit sc21
Strain: E. coli sc21 m a
t1
1 1
Total recombinant DNA: 27,046 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_550 c1 o0
attB7 integrated plasmid: plJAI_652
r1
r0
DAPG production plasmid: plJAI_543
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
DAPG
sc10 pC-HSL sc19
sc17 OC6
Genetic map
DT54FRTattR2 R6K oriT kanR FRT rpaRAM P J23100 P Rpa*A jr7 P JR7 jr11 attL2 DT3
SccJ PlmJ SarJ
ECK120010850 RBS640 M13 centralRj72 DT36 Rj111 DT19
Marionette attB2
sensor array
OriC attB7
DT60FRTattL7 R6K oriT ampR FRT P Lux*TA jr11 P JR11 yfp attR7DT104
SarJ RiboJ
Rj111 DT19 B0034 DT65
E. coli
JAI_MKC300
P
JR11 phlA phlC phlB phlD B0015
RiboJ
p15a
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc21 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
pC-HSL pC-HSL
OC6 OC6
E. coli: sc21 rPhl
56

## Page 58

Subcircuit sc22 sc14 sc11
sc23 sc20
T S a o t t t r t B a a 2 i l n r : i e n E c te o . g m c r o a b li t i n e s a d c n 2 p t 2 la D s N m A id : : 2 p 5 l , J 3 A 5 I 6 _ 5 b 0 p 8 s
s
s s c
c
c c 1
1
1 1 6
3
8 7 s s c c 2 1 4 8
s
s s s
c
c c c
1
1 1 3
9
8 9 5 s s c c 1 3 8 8 m b d a c
t1
1 1 1 1 1 o o 1 0
attB7 integrated plasmid: plJAI_511 sc8 sc33 r1
sc11 r0
DAPG production plasmid: plJAI_543 sc24
sc5 d0
s
s
c
c
2
2
3
4 sc29, sc19, sc32 m b
c0
0 0
sc18 sc25 a t0 0
sc24 s s1
0
Circuit represents cell “F” in Figure 4b
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc14, sc18 OHC14 DAPG sc23, sc18
sc13, sc17 OC6
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P Cin jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP LuxB jr11 attR7DT104
OriC attB7 SarJ
Rj111 DT19
E. coli
JAI_MKC300
P
JR11 phlA phlC phlB phlD B0015
RiboJ
p15a
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc22 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
OHC14 OHC14
OC6 OC6
E. coli: sc22 rPhl
57

## Page 59

Subcircuit sc23
T S o tr t a a i l n r : e E co . m co b li i n s a c n 2 t 3 DNA: 18,717 bp s s c c 2 1 2 9 sc24 m b d a
t1
1 1 1 1 o1
a
a
t
t
t
t
B
B
2
7
i
i
n
n
t
t
e
e
g
g
r
r
a
a
t
t
e
e
d
d
p
p
l
l
a
a
s
s
m
m
i
i
d
d
:
:
p
p
l
l
J
J
A
A
I
I
_
_
5
5
6
7
9
1
s
s
c
c
2
2
1
0
sc22 c r1 1 o0
r0
d0
c0
b0
m0
a
t0
0
s s1
0
Circuit represents cell “G” in Figure 4b
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc22, sc21 DAPG OHC14 sc24, sc22
sc19, sc20 OC6
Genetic map
Marionette attB2 DT54FRTattR2 R6K oriT kanR FRTP LuxB cinI attL2 DT3
sensor array
RiboJ
OriC attB7 CHRBS3t B0015
E. coli DT60FRTattL7 R6K oriT ampR FRTP PhlF cinI attR7DT104
JAI_MKC300 RiboJ
CHRBS3t B0015
Subcircuit data
Communication from E. coli sc23 to Reciever Cells
100
tu
p 10-1
tu
O
re
vie
ce
R
)s/P
A
N R
(
1
1
1
0
0
0
-
-
-
4
3
2
10-5
DAPG
OC6
E. coli: sc23 rCin
58

## Page 60

Subcircuit sc24
S To tr t a a i l n r : e E co . m co b li i n s a c n 2 t 4 DNA: 18,669 bp s s c c 2 1 2 8 sc22 m b d a
t1
1 1 1 1 o1
a
a
t
t
t
t
B
B
2
7
i
i
n
n
t
t
e
e
g
g
r
r
a
a
t
t
e
e
d
d
p
p
l
l
a
a
s
s
m
m
i
i
d
d
:
:
p
p
l
l
J
J
A
A
I
I
_
_
5
5
7
7
0
2
s
s
c
c
2
2
2
3
sc22 c r1 1 o0
r0
d0
c0
b0
m0
a
t0
0
s s1
0
Circuit represents cell “H” in Figure 4b
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc22, sc22 DAPG OC6 sc22, sc22
sc18, sc23 OHC14
Genetic map
Marionette attB2 DT54FRTattR2 R6K oriT kanR FRTP Cin luxI attL2 DT3
sensor array
RiboJ
OriC attB7 CHRBS3c B0015
E. coli DT60FRTattL7 R6K oriT ampR FRTP PhlF luxI attR7DT104
JAI_MKC300 RiboJ
CHRBS3c B0015
Subcircuit data
Communication from E. coli sc24 to Reciever Cells
100
tu
p 10-1
tu
O
re
vie
ce
R
)s/P
A
N R
(
1
1
1
0
0
0
-
-
-
4
3
2
10-5
DAPG
OC6
E. coli: sc24 rLux
59

## Page 61

Subcircuit sc25
Strain: E. coli sc25 m a
t1
1 1
Total recombinant DNA: 29,076 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_627 c1 o0
attB7 integrated plasmid: plJAI_628
r1
r0
attB5 integrated plasmid: plJAI_532
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
a(IPTG)
1
OC6
sc26
sc22 DAPG OHC14
sc19
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP Tac jr2 P PhlF jr1 P JR1 jr7 P JR7 jr11 P JR11 yfp attL2 DT3
RiboJ71 RiboJ54 PlmJ SarJ RiboJ
Rj21 ilv Geda Rj13 Ret0 Rj72 DT36 Rj111 DT19 B0034 DT65
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP JR1 jr2 P Tac jr1 P PhlF jr7 P JR2 jr11 attR7DT104
OriC attB7 RiboJ71 RiboJ54 PlmJ SarJ
Rj21 ilv Geda Rj13 Ret0 Rj72 DT36 Rj111 DT19
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 luxI P JR7 cinI attL5 DT5
RiboJ10 RiboJ
CHRBS3c DT82 CHRBS3t B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc25 to Reciever Cells
100 100
10-1 tu 10-1
p
tu
p tu O
)s/P
A N R
(1
1
1
0
0
0
-
-
-
4
3
2
tu
O
re vie
ce
)s/P
A N R
(1
1
1
0
0
0
-
-
-
4
3
2
R
10-5 10-5
IPTG IPTG
DAPG DAPG
E. coli: sc25 rLux sc25 rCin
60

## Page 62

Subcircuit sc26
Strain: E. coli sc26 m a
t1
1 1
Total recombinant DNA: 33,776 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_483 c1 o0
attB7 integrated plasmid: plJAI_484
r1
r0
attB5 integrated plasmid: plJAI_514
d0
DAPG production plasmid: plJAI_544
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
OHC14
sc33
sc25 OC6
m 1 (IPTG) DAPG sc19
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP LuxB jr8 P Tac jr1 P JR8 jr7 P JR1 jr11 P JR11 yfp attL2 DT3
RiboJ60 RiboJ54 PlmJ SarJ RiboJ
Rj81 DT56 Rj13 Ret0 Rj72 DT36 Rj111 DT19 B0034 DT65
attB5
Marionette attB2
sensor array
OriC attB7 DT60FRTattL7 R6K oriT ampR FRTP LuxB jr1 P JR9 jr7 P JR7 jr11 P Tac jr9 attR7DT104
RiboJ54 PlmJ SarJ RiboJ64
Rj13 Ret0 Rj72 DT36 Rj111 DT19 Rj92 DT86
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 cinI attL5 DT5
RiboJ
CHRBS3t B0015
P
JR7 phlA phlC phlB phlD B0015
RiboJ
p15a
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc26 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
IPTG IPTG
OC6 OC6
E. coli: sc26 rCin sc26 rPhl
61

## Page 63

Subcircuit sc27
Strain: E. coli sc27 m a
t1
1 1
Total recombinant DNA: 31,766 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_485 c1 o0
attB7 integrated plasmid: plJAI_486
r1
r0
DAPG production plasmid: plJAI_614
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
m(IPTG)
0
DAPG
sc28
t(aTc)
0
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP Tac jr7 P JR7 jr9 P Tet jr1 P JR9 jr11 P JR11 yfp attL2 DT3
PlmJ RiboJ64 RiboJ54 SarJ RiboJ
Rj72 DT36 Rj91 DT86 Rj13 Ret0 Rj111 DT19 B0034 DT65
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP Tet jr7 P Tac jr9 P JR7 jr1 P JR1 jr11 attR7DT104
OriC attB7 PlmJ RiboJ64 RiboJ54 SarJ
Rj72 DT36 Rj91 DT86 Rj13 Ret0 Rj111 DT19
E. coli
JAI_MKC300 P
JR11 phlA phlC phlB phlD B0015
RiboJ
pSC101
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc27 to Reciever Cells
100 100
10-1 tu p 10-1
tu
p tu O
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
tu
O
re vie
ce
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
R
10-5 10-5
IPTG IPTG
aTc aTc
E. coli: sc27 rPhl
62

## Page 64

Subcircuit sc28
Strain: E. coli sc28 m a
t1
1 1
Total recombinant DNA: 28,331 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_487 c1 o0
attB7 integrated plasmid: plJAI_488
r1
r0
attB5 integrated plasmid: plJAI_533
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc27 DAPG
OC6 sc31
sc32
a(IPTG) OHC14 sc19
0 sc30
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP Tac jr3 P Tac jr9 P PhlF jr1 P JR3 jr11 P JR9 jr7 attL2 DT3
RiboJ69 RiboJ64 RiboJ54 SarJ PlmJ
Rj31 rpoC Rj93 DT86 Rj13 Ret0 Rj111 DT19 Rj72 DT36
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP PhlF jr9 P JR1 jr11 P JR11 jr7 P JR7 jr8 P JR8 yfp attR7DT104
OriC attB7 RiboJ64 SarJ PlmJ RiboJ60 RiboJ
Rj92 DT86 Rj111 DT19 Rj72 DT36 Rj81 DT56 B0034 DT65
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR8 luxI P JR7 cinI attL5 DT5
RiboJ10 RiboJ
CHRBS3c DT82 CHRBS3t B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc28 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
IPTG IPTG
DAPG DAPG
E. coli: sc28 rLux sc28 rCin
63

## Page 65

Subcircuit sc29
Strain: E. coli sc29 m a
t1
1 1
b1
Total recombinant DNA: 22,932 bp d1 o1
attB7 integrated plasmid: plJAI_546 c1 o0
attB5 integrated plasmid: plJAI_516
r1
r0
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
pC-HSL sc30
sc22 DAPG sc31
Genetic map
attB5
s M en a s ri o o r n a e r t r te a y DT60FRTattL7 R6K oriT ampR FRTP PhlF jr11 P JR11 yfp attR7DT104
SarJ RiboJ
OriC attB7 Rj111 DT19 B0034 DT65
JAI E _M . c K o C li 300 DT101FRTattR5 R6K oriT tetR FRTP JR11 rpaI rpaL talS attL5 DT5
RiboJ
CHRBS3t B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc29 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
DAPG DAPG
E. coli: sc29 rRpa
64

## Page 66

Subcircuit sc30
Strain: E. coli sc30 m a
t1
1 1
Total recombinant DNA: 23,460 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_508 c1 o0
attB7 integrated plasmid: plJAI_513
r1
r0
attB5 integrated plasmid: plJAI_515
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc29 pC-HSL OC6 sc11
sc28 OHC14
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P Cin jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRT rpaRAM P J23100 P Rpa*A jr11 attR7DT104
OriC attB7 SccJ SarJ
ECK120010850 RBS640 M13 centralRj111 DT19
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 luxI attL5 DT5
RiboJ
CHRBS3c B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc30 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
pC-HSL pC-HSL
OHC14 OHC14
E. coli: sc30 rLux
65

## Page 67

Subcircuit sc31
Strain: E. coli sc31 m a
t1
1 1
Total recombinant DNA: 26,125 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_509 c1 o0
attB7 integrated plasmid: plJAI_513
r1
r0
DAPG production plasmid: plJAI_543
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc29 pC-HSL DAPG sc18
sc28 OC6
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P LuxB jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRT rpaRAM P J23100 P Rpa*A jr11 attR7DT104
OriC attB7 SccJ SarJ
ECK120010850 RBS640 M13 centralRj111 DT19
E. coli
JAI_MKC300
P
JR11 phlA phlC phlB phlD B0015
RiboJ
p15a
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc31 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
pC-HSL pC-HSL
OC6 OC6
E. coli: sc31 rPhl
66

## Page 68

Subcircuit sc32
Strain: E. coli sc32 m a
t1
1 1
Total recombinant DNA: 25,638 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_509 c1 o0
attB7 integrated plasmid: plJAI_512
r1
r0
attB5 integrated plasmid: plJAI_516
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc28 OC6 pC-HSL
sc20
sc22 DAPG
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P LuxB jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP PhlF jr11 attR7DT104
OriC attB7 SarJ
Rj111 DT19
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR11 rpaI rpaL talS attL5 DT5
RiboJ
CHRBS3t B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc32 to Reciever Cells
100 100
10-1
tu
p 10-1
tu
p tu O
)s/P
A N R
(1
1
1
0
0
0
-
-
-
4
3
2
tu
O
re vie
ce R
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
10-5 10-5
DAPG DAPG
OC6 OC6
E. coli: sc32 rRpa
67

## Page 69

Subcircuit sc33
Strain: E. coli sc33 m a
t1
1 1
Total recombinant DNA: 32,325 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_561 c1 o0
attB7 integrated plasmid: plJAI_562
r1
r0
attB5 integrated plasmid: plJAI_536
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc26 OHC14
OC6 sc38
sc22
t(IPTG) pC-HSL sc36
1
sc37
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP Tac jr3 P Tac jr9 P Cin jr1 P JR3 jr11 P JR9 jr7 attL2 DT3
RiboJ69 RiboJ64 RiboJ54 SarJ PlmJ
Rj31 rpoC Rj93 DT86 Rj13 Ret0 Rj111 DT19 Rj72 DT36
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP Cin jr9 P JR1 jr11 P JR11 jr7 P JR7 jr8 P JR8 yfp attR7DT104
OriC attB7 RiboJ64 SarJ PlmJ RiboJ60 RiboJ
Rj92 DT86 Rj111 DT19 Rj72 DT36 Rj8 DT56 B0034 DT65
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR8 luxI P JR11 rpaI rpaL talS attL5 DT5
RiboJ10 AraJ
CHRBS3c DT82 CHRBS3t M13 central
Subcircuit data
Fluorescent reporters Communication from E. coli sc33 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
IPTG IPTG
OHC14 OHC14
E. coli: sc33 rLux sc33 rRpa
68

## Page 70

Subcircuit sc34
Strain: E. coli sc34 m a
t1
1 1
b1
Total recombinant DNA: 22,453 bp d1 o1
attB7 integrated plasmid: plJAI_551 c1 o0
DAPG production plasmid: plJAI_543
r1
r0
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc19 OC6 DAPG s s c c 1 1 0 9
Genetic map
Marionette DT60FRTattL7 R6K oriT ampR FRTP LuxB jr11 P JR11 yfp attR7DT104
sensor array SarJ RiboJ
Rj111 DT19 B0034 DT65
OriC attB7
E. coli
P
JAI_MKC300 JR11 phlA phlC phlB phlD B0015
RiboJ
p15a
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc34 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
OC6 OC6
E. coli: sc34 rPhl
69

## Page 71

Subcircuit sc35
Strain: E. coli sc35 m a
t1
1 1
Total recombinant DNA: 32,239 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_493 c1 o0
attB7 integrated plasmid: plJAI_494
r1
r0
attB5 integrated plasmid: plJAI_538
d0
DAPG production plasmid: plJAI_543
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc19 OC6
s(aTc) DAPG sc38
1
s(Cuma)
0 OHC14
sc22
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP LuxB jr11 P CymRC jr1 P JR11 yfp attL2 DT3
SarJ RiboJ54 RiboJ
Rj111 DT19 Rj13 Ret0 B0034 DT65
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP Tet jr8 P JR8 jr1 P JR1 jr7 P JR7 jr11 attR7DT104
OriC attB7 RiboJ60 RiboJ54 PlmJ SarJ
Rj81 DT56 Rj13 Ret0 Rj72 DT36 Rj111 DT19
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR7 cinI attL5 DT5
RiboJ
CHRBS3t B0015
P
JR11 phlA phlC phlB phlD B0015
RiboJ
p15a
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc35 to Reciever Cells
100 100
10-1 tu p 10-1
tu
p tu O
)s/P
A N R
(1
1
1
0
0
0
-
-
-
4
3
2
tu
O
re vie
ce
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
R
10-5 10-5
Cuma Cuma
aTc aTc
Lux Lux
E. coli: sc35 rCin sc35 rPhl
70

## Page 72

Subcircuit sc36
Strain: E. coli sc36 m a
t1
1 1
Total recombinant DNA: 24,267 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_550 c1 o0
attB7 integrated plasmid: plJAI_652
r1
r0
attB5 integrated plasmid: plJAI_514 d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
OHC14
sc33 pC-HSL sc19
sc20 OC6
Genetic map
DT54FRTattR2 R6K oriT kanR FRT rpaRAM P J23100 P Rpa*A jr7 P JR7 jr11 attL2 DT3
attB5 SccJ PlmJ SarJ
ECK120010850 RBS640 M13 centralRj72 DT36 Rj111 DT19
Marionette attB2
sensor array
OriC attB7
DT60FRTattL7 R6K oriT ampR FRT P Lux*TA jr11 P JR11 yfp attR7DT104
SarJ RiboJ
Rj111 DT19 B0034 DT65
E. coli
JAI_MKC300
DT101FRTattR5 R6K oriT tetR FRTP JR11 cinI attL5 DT5
RiboJ
CHRBS3t B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc36 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
pC-HSL pC-HSL
OC6 OC6
E. coli: sc36 rCin
71

## Page 73

Subcircuit sc37
Strain: E. coli sc37 m a
t1
1 1
Total recombinant DNA: 26.322 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_508 c1 o0
attB7 integrated plasmid: plJAI_513
r1
r0
DAPG production plasmid: plJAI_543
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc33 pC-HSL DAPG sc19
sc18 OHC14
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP JR11 yfp P Cin jr11 attL2 DT3
RiboJ SarJ
B0034 DT65 Rj111 DT19
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRT rpaRAM P J23100 P Rpa*A jr11 attR7DT104
OriC attB7 SccJ SarJ
ECK120010850 RBS640 M13 centralRj111 DT19
E. coli
JAI_MKC300
P
JR11 phlA phlC phlB phlD B0015
RiboJ
p15a
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc37 to Reciever Cells
100 100
10-1
tu
p 10-1
tu p tu O
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
tu
O re vie
ce
R
)s/P
A N R
(
1
1 1
0
0 0
-
- -
4
3 2
10-5 10-5
pC-HSL pC-HSL
OHC14 OHC14
E. coli: sc37 rPhl
72

## Page 74

Subcircuit sc38
S To tr t a a i l n r : e E co . m co b li i n s a c n 3 t 8 DNA: 24,319 bp s s c c 3 3 3 5 sc40 m b d a
t1
1 1 1 1 o1
attB2 integrated plasmid: plJAI_495 s
s
c
c
1
2
9
2
sc39 c r1 1 o0
attB7 integrated plasmid: plJAI_496 r0
attB5 integrated plasmid: plJAI_538 d0
c0
b0
m0
a
t0
0
*Circuit represents cell “I” in Figure 4b
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
sc33, sc19 OC6
s 1 (aTc) OHC14 sc40, sc39
sc35, sc22 DAPG
Genetic map
DT54FRTattR2 R6K oriT kanR FRT P LuxB jr11 P JR11 jr7 P JR7 yfp attL2 DT3
SarJ PlmJ RiboJ
Rj111 DT19 Rj72 DT36 B0034 DT65
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRT P Tet jr11 P PhlF jr7 attR7DT104
OriC attB7 SarJ PlmJ
Rj111 DT19 Rj72 DT36
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRT P JR7 cinI attL5 DT5
RiboJ
CHRBS3t B0015
Subcircuit data
Fluorescent reporters Communication from E. coli g112 to Reciever Cells
100 100
10-1 tu p 10-1
tu
p tu O
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
tu
O
re vie
ce
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
R
10-5 10-5
aTc aTc
OC6 OC6
DAPG DAPG
EE.. ccoollii:: g112 rCin
73

## Page 75

Subcircuit sc39
Strain: E. coli sc39 m a
t1
1 1
Total recombinant DNA: 26,998 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_603 c1 o0
attB7 integrated plasmid: plJAI_605
r1
r0
attB5 integrated plasmid: plJAI_539
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
b(Cuma)
1
sc38 OHC14 O
1
sc1 DAPG OC6 sc41
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP CymRC jr1 P JR1 jr11 P JR11 yfp P Cin jr3 attL2 DT3
RiboJ54 SarJ RiboJ RiboJ69
Rj13 Ret0 Rj111 DT19 B0034 Rj31 rpoC
attB5
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP JR9 jr1 P Cin jr9 P JR3 jr11 P PhlF jr3 attR7DT104
OriC attB7 RiboJ54 RiboJ64 SarJ RiboJ69
Rj13 Ret0 Rj92 DT86 Rj111 DT19 Rj31 rpoC
E. coli
JAI_MKC300
DT101 FRTattR5 R6K oriT tetR FRTP JR3 luxI attL5 DT5
RiboJ
CHRBS3c B0015
Subcircuit data
Fluorescent reporters Communication from E. coli sc39 to Reciever Cells
100 100
10-1 tu p 10-1
tu
p tu O
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
tu
O
re vie
ce
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
R
10-5 10-5
OHC14 OHC14
DAPG DAPG
Cuma Cuma
E. coli: sc39 rLux
74

## Page 76

Subcircuit sc40
Strain: E. coli sc40 m a
t1
1 1
Total recombinant DNA: 29,831 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_603 c1 o0
attB7 integrated plasmid: plJAI_604
r1
r0
DAPG production plasmid: plJAI_543
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Communication Cell (Downstream)
b(Cuma)
0
sc38 OHC14 DAPG sc41
sc9 OC6
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP CymRC jr1 P JR1 jr11 P JR11 yfp P Cin jr3 attL2 DT3
RiboJ54 SarJ RiboJ RiboJ69
Rj13 Ret0 Rj111 DT19 B0034 Rj31 rpoC
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP JR9 jr1 P Cin jr9 P JR3 jr11 P LuxB jr3 attR7DT104
OriC attB7 RiboJ54 RiboJ64 SarJ RiboJ69
Rj13 Ret0 Rj92 DT86 Rj111 DT19 Rj31 rpoC
E. coli
JAI_MKC300 P
JR11 phlA phlC phlB phlD B0015
RiboJ
p15a
gmR
Subcircuit data
Fluorescent reporters Communication from E. coli sc40 to Reciever Cells
100 100
10-1 tu p 10-1
tu
p tu O
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
tu
O
re vie
ce
)s/P
A N R
( 1
1
1
0
0
0
-
-
-
4
3
2
R
10-5 10-5
OHC14 OOHHCC1144
OC6 OC6
Cuma CCuummaa
EE.. ccoollii:: sc40 rPhl
75

## Page 77

Subcircuit sc41
Strain: E. coli sc41 m a
t1
1 1
Total recombinant DNA: 22,369 bp b d 1 1 o1
attB2 integrated plasmid: plJAI_501 c1 o0
attB7 integrated plasmid: plJAI_502
r1
r0
d0
c0
b0
m0
a
t0
0
s s1
0
Subcircuit diagram
Cell (upstream) Inputs Circuit Output
sc39 OC6
O
0
sc40 DAPG
Genetic map
DT54FRTattR2 R6K oriT kanR FRTP LuxB jr11 P JR11 jr9 P PhlF jr8 P JR8 yfp attL2 DT3
SarJ RiboJ64 RiboJ60 RiboJ
Rj111 DT19 Rj93 DT86 Rj8 DT56 B0034 DT65
Marionette attB2
sensor array DT60FRTattL7 R6K oriT ampR FRTP PhlF jr11 P LuxB jr9 P JR11 jr8 P JR9 yfp attR7DT104
OriC attB7 SarJ RiboJ64 RiboJ60 RiboJ
Rj111 DT19 Rj92 Rj8 DT56 B0034 DT65
E. coli
JAI_MKC300
Subcircuit data
Fluorescent reporters
100
10-1
tu p tu O
)s/P
A N R1 1 0 0 - - 3 2
(
10-4
10-5
OC6
DAPG
76

## Page 78

Supplementary Table 1: Sources and names of phage repressors/promoters
Repressor Name from Phage Bacterial host species Promoter Synthetic Promoter name Ref
name literature name promoter? from literature
JR1 CI Lambda E. coli PJR1 No PR 3
JR2 P22 c2 repressor P22 Salmonella PJR2 No PR 4,5
JR3 CI TP901-1 Lactococcus lactis PJR3 Yes PL 5-8
JR4 Rro r1t Lactococcus lactis PJR4 Yes PR 9,10
JR5 CI2009 Tuc2009 Lactococcus lactis subsp. cremoris PJR5 No PR 9
JR6 CI Phage 186 E. coli PJR6 No PR 11
JR7 CI 933W E. coli PJR7 No PR 12,13
JR8 C P2 Hy dis E. coli PJR8 No Pe 14
JR9 C P2 E. coli PJR9 Yes Pe 15
JR10 CI VP58.5 Vibrio parahaemolyticus PJR10 No PORF44 16
JR11 C Wphi E. coli PJR11 No Pe 15,17
JR12 L5 gp71 L5 Mycobacterium smegmatis PJR12 Yes PLeft 18-20
77

## Page 79

Supplementary Table 2: Sources and names of phage repressors/promoters not in final gate set
Repressor name Phage Bacterial host species Promoter name Removal Reason Ref
from literature from literature
CI 434 E. coli PR Unable to find strong RBS 21
for genome expression
CI A2 Lacticaseibacillus casei PR Toxic 22
Bxb1 gp69 Bxb1 Mycobacterium smegmatis PLeft No repression 19
C repressor DMS3 Pseudomonas aeruginosa PR1 No repression 23
CI HK022 E. coli PR Cross talk with TP901-1 24
CI or CB N15 E. coli PR2 Cross talk with P22 25
C repressor Phi105 Bacillus subtilis PR Low dynamic range 26
CI PhiLC3 Lactococcus lactis P2 Low dynamic range 27
78

## Page 80

Supplementary Table 3: Gate response function parameters (genome)
Parametersa
Gateb y (RNAP/s) y (RNAP/s) K (RNAP/s) n
max min D
JR1-3 0.39 0.004 0.004 2.3
JR1-4 0.53 0.005 0.017 2.1
JR2-1 0.25 0.011 0.022 1.6
JR3-1 0.33 0.003 0.003 1.5
JR4-1 0.36 0.006 0.006 1.8
JR5-1 0.14 0.005 0.011 1.6
JR6-1 0.29 0.005 0.063 3.2
JR7-1 0.16 0.002 0.003 2.6
JR7-2 0.38 0.003 0.008 2.1
JR8-1 0.15 0.001 0.019 1.9
JR9-1 0.19 0.003 0.049 2.7
JR9-2 0.19 0.003 0.010 2.2
JR9-3 0.10 0.002 0.003 2.5
JR10-1 0.49 0.005 0.005 1.8
JR11-1 0.27 0.002 0.011 2.0
JR12-1 0.18 0.002 0.011 1.7
a. The parameters were obtained through a fit to Equation 1. The response functions are shown
in Figure 2c and the Supplementary Gate Datasheets.
b. The number after the dash refers to different RBSs (see Supplementary Gate Datasheets). See
Supplementary Table 8 for a strain list.
79

## Page 81

Supplementary Table 4: Gate response function parameters (plasmid)
Parametersa
Gateb y (RNAP/s) y (RNAP/s) K (RNAP/s) n
max min D
JR1-1 1.10 0.01 0.02 4.0
JR1-2 1.20 0.02 0.05 3.4
JR2-2 1.10 0.02 0.05 2.3
JR3-2 1.65 0.01 0.03 4.8
JR4-2 0.92 0.02 0.10 2.8
JR6-1 1.10 0.02 0.05 3.8
JR7-3 0.90 0.06 0.08 1.8
JR8-2 0.75 0.02 0.04 1.7
JR9-4 0.93 0.03 0.18 3.2
JR11-2 1.10 0.02 0.05 2.3
JR12-2 0.75 0.24 0.16 1.7
a. The parameters were obtained through a fit to Equation 1. The response functions are shown
in the Supplementary Gate Datasheets.
b. The number after the dash refers to different RBSs. See Supplementary Gate Datasheets for a
description of the RBS naming and plasmid numbers.
80

## Page 82

Supplementary Table 5: Receiver device parameters
Parametersa
Receiver y max (RNAP/s) y min (RNAP/s) K D (µM) n
E. coli rLux 0.83 0.004 0.01 1.9
E. coli rCin 0.44 0.001 0.19 3.6
E. coli rRpa 0.63 0.003 0.99 1.2
E. coli rPhl 0.67 0.003 1.30 1.9
a. The parameters were obtained through a fit to Equation 2. The response functions are shown in Supplementary
Figure 7. The receiver devices were used for all communication experiments.
81

## Page 83

Supplementary Table 6: Response function parameters for sender-to-receiver cell communication
Parametersa
Sender Reciever Signal y
max
(RNAP/s) y
min
(RNAP/s) K
D
(RNAP/s) n
E. coli sLux E. coli rLux OC6 0.75 0.006 0.10 1.9
E. coli sCin E. coli rCin OHC14 0.34 0.002 0.30 3.9
E. coli sRpab E. coli rRpa pC-HSL 0.60 0.002 0.20 2.0
E. coli sPhl E. coli rPhl DAPG 0.34 0.003 0.15 4.0
a. The parameters were obtained through a fit to Equation 2. The response functions are shown in Figure 2g and Supplementary Figure 8.
b. p-Coumarate (100 nM) was added to the media.
82

## Page 84

Supplementary Table 7: Sensor data used by Cello
Parametersa
Inducer y (RNAP/s) y (RNAP/s) Promoter Sequence
min max
pC-HSL 0.006 0.72 GCTTAACGATCGTTGGCTGACCTGTCCGATCGGACAATATTACGCAAGAAAATGGTTTGTTACTTT
CGAATAAA
OC6 0.003 0.72 ACCTGTAGGATCGTACAGGTTTACGCAAGAAAATGGTTTGTTACAGTCGAATAAA
OHC14 0.0006 0.34 GAATCGCACCAAGACAGGTTTGTCCACCCTTTGTGCGTCCAAACGGACGCACGGCGCTCTAAAGCG
GGTCGCGATCTTTCAGATTCGCTCCTCGCGCTTTCAGTCTTTGTTTTGGCGCATGTCGTTATCGCA
AAACCGCTGCACACTTTTGCGCGACATGCTCTGATCCCCCTCATCTGGGGGGGCCTATCTGAGGGA
ATTTCCGATCCGGCTCGCCTGAACCATTCTGCTTTCCACGAACTTGAAAACGCT
DAPG 0.0009 0.32 AACGATCGTTGGCTGCGACGTACGGTGGAATCTGATTCGTTACCAATTGACATGATACGAAACGTA
CCGTATCGTTAAGGT
Cuma 0.0004 0.32 AACAAACAGACAATCTGGTCTGTTTGTATTATGGAAAATTTTTCTGTATAATAGATTCAACAAACA
GACAATCTGGTCTGTTTGTATTAT
Van 0.002 0.41 ATTGGATCCAATTGACAGCTAGCTCAGTCCTAGGTACCATTGGATCCAAT
IPTG 0.003 0.42 AACGATCGTTGGCTGTGTTGACAATTAATCATCGGCTCGTATAATGTGTGGAATTGTGAGCGCTCA
CAATT
aTc 0.002 0.63 TACTCCACCGTTGGCTTTTTTCCCTATCAGTGATAGAGATTGACATCCCTATCAGTGATAGAGATA
ATGAGCAC
Ara 0.0002 0.23 AGAAACCAATTGTCCATATTGCATCAGACATTGCCGTCACTGCGTCTTTTACTGGCTCTTCTCGCT
AACCAAACCGGTAACCCCGCTTATTAAAAGCATTCTGTAACAAAGCGGGACCAAAGCCATGACAAA
AACGCGTAACAAAAGTGTCTATAATCACGGCAGAAAAGTCCACATTGATTATTTGCACGGCGTCAC
ACTTTGCTATGCCATAGCATTTTTATCCATAAGATTAGCGGATCCTACCTGACGCTTTTTATCGCA
ACTCTCTACTGTTTCTCCAT
Sal 0.001 0.33 GGGGCCTCGCTTGGGTTATTGCTGGTGCCCGGCCGGGCGCAATATTCATGTTGATGATTTATTATA
TATCGAGTGGTGTATTTATTTATATTGTTTGCTCCGTTACCGTTATTAAC
a. Data corresponds to Figure 2e and Supplementary Figure 6.
83

## Page 85

Supplementary Table 8: List of strains encoding gates
Gatea Strainb attB2 plasmid attB7 plasmid attB5 plasmid
JR1-3 E. coli JAI_MKC201 plJAI_276 plYJP064-Sensor
JR1-4 E. coli JAI_MKC202 plJAI_277 plYJP064-Sensor
JR2-1 E. coli JAI_MKC89 plJAI_217 plYJP064-Sensor
JR3-1 E. coli JAI_MKC172 plJAI_330 plYJP064-Sensor
JR4-1 E. coli JAI_MKC92 plJAI_220 plYJP064-Sensor
JR5-1 E. coli JAI_MKC198 plJAI_359 plYJP064-Sensor
JR6-1 E. coli JAI_MKC103 plJAI_231 plYJP064-Sensor
JR7-1 E. coli JAI_MKC104 plJAI_232 plYJP064-Sensor
JR7-2 E. coli JAI_MKC105 plJAI_233 plYJP064-Sensor
JR8-1 E. coli JAI_MKC109 plJAI_237 plYJP064-Sensor
JR9-1 E. coli JAI_MKC110 plJAI_238 plYJP064-Sensor
JR9-2 E. coli JAI_MKC196 plJAI_357 plYJP064-Sensor
JR9-3 E. coli JAI_MKC197 plJAI_358 plYJP064-Sensor
JR10-1 E. coli JAI_MKC113 plJAI_241 plYJP064-Sensor
JR11-1 E. coli JAI_MKC114 plJAI_242 plYJP064-Sensor
JR12-1 E. coli JAI_MKC107 plJAI_235 plYJP064-Sensor
a. Strains used to collect data for Figure 2c and the Supplementary Gate Datasheets. Sequences are available in
Supplementary Table 11.
b. All strains were cloned into E. coli YJP_MKC17428
84

## Page 86

Supplementary Table 9: List of strains containing subcircuits
Straina attB2 plasmid attB7 plasmid attB5 plasmid Replicating
plasmidb
E. coli sc1 plJAI_242 plJAI_543
E. coli sc2 plJAI_477 plJAI_478 plJAI_515 plJAI_544
E. coli sc3 plJAI_563 plJAI_564 plJAI_532
E. coli sc4 plJAI_545 plJAI_546 plJAI_535
E. coli sc5 plJAI_531c plJAI_492 plJAI_667 plJAI_614
E. coli sc6 plJAI_615
E. coli sc7 plJAI_611 plJAI_612 plJAI_650
E. coli sc8 plJAI_563 plJAI_565 plJAI_515 plJAI_544
E. coli sc9 plJAI_545 plJAI_547 plJAI_525
E. coli sc10 plJAI_508 plJAI_512 plJAI_516
E. coli sc11 plJAI_509 plJAI_513 plJAI_514
E. coli sc12 plJAI_508 plJAI_511 plJAI_516
E. coli sc13 plJAI_548 plJAI_478 plJAI_515
E. coli sc14 plJAI_568 plJAI_573
E. coli sc15 plJAI_558 plJAI_616
E. coli sc16 plJAI_569 plJAI_573
E. coli sc17 plJAI_549 plJAI_478 plJAI_515
E. coli sc18 plJAI_509 plJAI_512 plJAI_514
E. coli sc19 plJAI_508 plJAI_512 plJAI_515
E. coli sc20 plJAI_510 plJAI_513 plJAI_515
E. coli sc21 plJAI_550 plJAI_652 plJAI_543
E. coli sc22 plJAI_508 plJAI_511 plJAI_543
E. coli sc23 plJAI_569 plJAI_571
E. coli sc24 plJAI_570 plJAI_572
E. coli sc25 plJAI_627 plJAI_628 plJAI_532
E. coli sc26 plJAI_483 plJAI_484 plJAI_514 plJAI_544
E. coli sc27 plJAI_485 plJAI_486 plJAI_614
E. coli sc28 plJAI_487 plJAI_488 plJAI_533
E. coli sc29 plJAI_546 plJAI_516
E. coli sc30 plJAI_508 plJAI_513 plJAI_515
E. coli sc31 plJAI_509 plJAI_513 plJAI_543
E. coli sc32 plJAI_509 plJAI_512 plJAI_516
E. coli sc33 plJAI_561 plJAI_562 plJAI_536
E. coli sc34 plJAI_551 plJAI_543
E. coli sc35 plJAI_493 plJAI_494 plJAI_538 plJAI_543
E. coli sc36 plJAI_550 plJAI_652 plJAI_543
E. coli sc37 plJAI_508 plJAI_513 plJAI_543
E. coli sc38 plJAI_495 plJAI_496 plJAI_538
E. coli sc39 plJAI_603 plJAI_605 plJAI_539
E. coli sc40 plJAI_603 plJAI_604 plJAI_543
E. coli sc41 plJAI_501 plJAI_502
a. Strains were cloned into E. coli JAI_MKC300. Strains were used to collect data for Figure 3, Figure 4b,
Supplementary Figures 11, 12, 13, and the Supplementary Subcircuit Datasheets. Part sequences are provided in
Supplementary Table 11 and full constructs as GenBank files in 10.5281/zenodo.13247698.
b. The plasmid present during subcircuit characterization. See Supplementary Subcircuit Datasheets for complete
plasmid maps, including antibiotic resistances.
c. Note plJAI_531 was assembled directly onto the genome using plasmids plJAI_505, plJAI_506, and plJAI_530
(Supplementary Figure 17) (Supplementary Methods). As such, the fully assembled plasmid is not available as
unintegrated construct.
85

## Page 87

Supplementary Table 10: Other strains used in this work
Straina attB2 plasmid attB7 plasmid attB5 plasmid Replicating plasmid Resistance
Sensor strainsg
E. coli JAI_MKC269b plJAI_434 plYJP064-Sensor Kanamycin
E. coli JAI_MKC322 plJAI_463 Kanamycin
E. coli JAI_MKC323 plJAI_433 Kanamycin
E. coli JAI_MKC334 plJAI_464 Kanamycin
E. coli JAI_MKC335 plJAI_469 Kanamycin
E. coli JAI_MKC336 plJAI_470 Kanamycin
E. coli JAI_MKC337 plJAI_471 Kanamycin
E. coli JAI_MKC338 plJAI_472 Kanamycin
E. coli JAI_MKC340 plJAI_474 Kanamycin
E. coli JAI_MKC341 plJAI_475 Kanamycin
E. coli JAI_MKC342 plJAI_476 Kanamycin
Sender strainsc
E. coli sLux plJAI_426 Gentamicin
E. coli sCin plJAI_428 Gentamicin
E. coli sRpa plJAI_429 Gentamicin
E. coli sPhl plJAI_617 Gentamicin
Receiver strainsc, d
E. coli rLux plJAI_555 Gentamicin
E. coli rCin plJAI_556 Gentamicin
E. coli rRpa plJAI_558 Gentamicin
E. coli rPhl plJAI_557 Gentamicin
Reference strains for RNAP/s conversionc
E. coli YJP_MKC254b
E. coli JAI_MKC399 plJAI_541 Kanamycin
E. coli JAI_MKC400 plJAI_542 Kanamycin
E. coli JAI_MKC148b plJAI_261 plYJP064-Sensor Kanamycin
Various strainsc
E. coli YJP_MKC174 plYJP064-Sensor
E. coli JAI_MKC148b plJAI_261 plYJP064-Sensor Kanamycin
E. coli JAI_MKC299b
E. coli JAI_MKC300 Chloramphenicol
a. Strains derived from E. coli JAI_MKC300 unless otherwise noted. Part sequences are provided in Supplementary Table 11.
b. Strain derived from E. coli YJP_MKC17428.
c. Genome schematics presented in Supplementary Figure 4.
d. Plasmids plJAI_555, plJAI_556, plJAI_558, and plJAI_557 are identical to plJAI_463, plJAI_433, plJAI_434, and plJAI_464 except
for the antibiotic marker.
86

## Page 88

87

## Page 89

Supplementary Table 11: Genetic parts and sequences
Name Sequence
Promotersa
P TTCTTTCAGGCCGGGTAACACCGTGCGTGTTGACTATTTTACCTCTGGCGGTGATAATAGCT
JR1
P GATGAGGCGGTCAGGAATAAACTTGACTAAAGATTCCTTTAGTAGATAATTTAAGTGTTCTTTAATTTC
JR2
P b G CCACAAGCTCGAAAAGTTCATGAAACGTGAACTTGACAGCTAGCTCAGTCCTAGGTATAAAGTTCATGAAACGTGAACT
JR3
P b GAAAGAAGTTCATGAAACGTGAACTACAGTTCATGAAACGTGAACTTGACAGCTAGCTCAGTCCTAGGTATAAAGTTCATGAAACGTGAACTGTTAGTTCATGAAACGTGAACTAGCT
JR3-2
P GAGAGCTAACTTTATAACTTGACAAATTGGATAGTTTTAGGTATAATAACTTGACAAATTGGATAGTT
JR4
P AGTCTGGGAGGTACTTTTCTTGACAAACCACGAAAAGTGGACTATAATTAAG
JR5
P TTGTTACCCATACTGTTTCGATAAAACCTATTTACTATCTCTCAATTGGGAGATATATTTTGGCTAAACCCA
JR6
P ATTGTCAGAAATGGCACTTGCAAAAACTTTCAGTTCAACCATAATACGTACTGAAAGTACGAAAAAGG
JR7
P AACTACTACGCAAAATTCAACTTCTCCGAAACGTCTATTGACATAATTACTCCGATTGCGTAATTTCTTG
JR8
P c ATGATTGGCGACTCGGTTTAGATCTCATTGACATGGTGTTTAGATCTCAAGTACTGTTAGTTTAGATGTACAATTTTGTTAGTTTAGAT
JR9
P GGTGCAGTTTTGTGCGATTGCAAAATTTGCATTTACTTTTATTATCTTTTTTGATAAAAACT
JR10
P TCCTATAAGGACACGCATTTGACAGTAACCTATTGGTGACTTATATTCCCGTCAAAAGGTTGTGTATTGGTGACCTT
JR11
P c TGTTAATGTAATCTGCTTGACAGCCACCTCAGTCCTAGGTACTGTGCTAGCTTGACAGCCACC
JR12
P AAAAAAATTCATATTTCGTGAACTTTTTTGTTGACAAAGATAAAAACACATGATATACTAATTTCATAAAGTTCATGAAACGTGAACTGAAAGA
TP901
P TTAACTTGACAAATTGGATAGTTAAGGTTATAATT
r1t
P TTGACATGGTGTTTAGATCTCAATAGTATTTAGTTTAGATGTA
P2
P CTTGACAGCCACCCGGCCAGTAGTGCATTCTTGT
L5
P AACGATCGTTGGCTGTGTTGACAATTAATCATCGGCTCGTATAATGTGTGGAATTGTGAGCGCTCACAATT
Tac
P TACTCCACCGTTGGCTTTTTTCCCTATCAGTGATAGAGATTGACATCCCTATCAGTGATAGAGATAATGAGCAC
Tet
P AACAAACAGACAATCTGGTCTGTTTGTATTATGGAAAATTTTTCTGTATAATAGATTCAACAAACAGACAATCTGGTCTGTTTGTATTAT
CymRC
P AGAAACCAATTGTCCATATTGCATCAGACATTGCCGTCACTGCGTCTTTTACTGGCTCTTCTCGCTAACCAAACCGGTAACCCCGCTTATTAAAAGCATTCTGTAACAAAGCGGGACCAAAGCCATGACAAAAACGCGTAACAAAAGTGTCTATAATCACGGCAGAAAAGTCCACATTGAT
Bad TATTTGCACGGCGTCACACTTTGCTATGCCATAGCATTTTTATCCATAAGATTAGCGGATCCTACCTGACGCTTTTTATCGCAACTCTCTACTGTTTCTCCAT
P ATTGGATCCAATTGACAGCTAGCTCAGTCCTAGGTACCATTGGATCCAAT
VanCC
P ACCTGTAGGATCGTACAGGTTTACGCAAGAAAATGGTTTGTTACAGTCGAATAAA
LuxB
P ACCTGTAGGATCTTACAAGTTTACGCAAGAAAATGGTTTGTTACTTTCGAATAAA
Lux*TA
P GAATCGCACCAAGACAGGTTTGTCCACCCTTTGTGCGTCCAAACGGACGCACGGCGCTCTAAAGCGGGTCGCGATCTTTCAGATTCGCTCCTCGCGCTTTCAGTCTTTGTTTTGGCGCATGTCGTTATCGCAAAACCGCTGCACACTTTTGCGCGACATGCTCTGATCCCCCTCATCTGGG
Cin GGGGCCTATCTGAGGGAATTTCCGATCCGGCTCGCCTGAACCATTCTGCTTTCCACGAACTTGAAAACGCT
P GCTTAACGATCGTTGGCTGACCTGTCCGATCGGACAATATTACGCAAGAAAATGGTTTGTTACTTTCGAATAAA
Rpa*A
P AACGATCGTTGGCTGCGACGTACGGTGGAATCTGATTCGTTACCAATTGACATGATACGAAACGTACCGTATCGTTAAGGT
PhlF
P CACCCAGCAGTATTTACAAACAACCATGAATGTAAGTATATTCCTTAGCAA
Ttg
P GGGGCCTCGCTTGGGTTATTGCTGGTGCCCGGCCGGGCGCAATATTCATGTTGATGATTTATTATATATCGAGTGGTGTATTTATTTATATTGTTTGCTCCGTTACCGTTATTAAC
SalTTC
P TTGACGGCTAGCTCAGTCCTAGGTACAGTGCTAGC
J23100
P GGCGCGCCTTTACAGCTAGCTCAGTCCTAGGTATTATGCTAGCCAGTT
bfJ23101
P GGCGCGCCTTTACAGCTAGCTCAGTCCTAGGGACTATGCTAGCTACT
bfJ23116’
P GGCGGTGTTGACATAAATACCACTGGCGGTGATACTGAGCACATCAGCAGG
L
a. -35 and -10 box are underlined. Operators are shown in bold. Promoters sequences not annotated here are from Meyer 20191.
b. -35 box, -10 box, and sequence in between from promoter BBa_J23119.
c. -10 box from promoter BBa_J23102.
Ribozymes
RiboJ AGCTGTCACCGGATGTGCTTTCCGGTCTGATGAGTCCGTGAGGACGAAACAGCCTCTACAAATAATTTTGTTTAA
RiboJ54 AGGGGTCAGTTGATGTGCTTTCAACTCTGATGAGTCAGTGATGACGAAACCCCCTCTACAAATAATTTTGTTTAA
RiboJ71 AGTTGTCAGCCACTGTGCTTGTGGCTCTGATGAGACGGTGACGTCGAAACAACCTCTACAAATAATTTTGTTTAA
RiboJ69 AGCTGTCAAGGCGTGTGCTTCGCCTTCTGATGAGCCCGTGAGGGCGAAACAGCCTCTACAAATAATTTTGTTTAA
BydvJ AGGGTGTCTCAAGGTGCGTACCTTGACTGATGAGTCCGAAAGGACGAAACACCCCTCTACAAATAATTTTGTTTAA
ElvJ AGCCCCATAGGGTGGTGTGTACCACCCCTGATGAGTCCAAAAGGACGAAATGGGGCCTCTACAAATAATTTTGTTTAA
RiboJ10 AGCGCTCAACGGGTGTGCTTCCCGTTCTGATGAGTCCGTGAGGACGAAAGCGCCTCTACAAATAATTTTGTTTAA
PlmJ AGTCATAAGTCTGGGCTAAGCCCACTGATGAGTCGCTGAAATGCGACGAAACTTATGACCTCTACAAATAATTTTGTTTAA
RiboJ64 AGGAGTCAATTAATGTGCTTTTAATTCTGATGAGACGGTGACGTCGAAACTCCCTCTACAAATAATTTTGTTTAA
SarJ GACTGTCGCCGGATGTGTATCCGACCTGACGATGGCCCAAAAGGGCCGAAACAGTCCTCTACAAATAATTTTGTTTAA
88

## Page 90

RiboJ60 CTGAAGTCGTCAAGTGCTGTGCTTGCACTTCTGATGAGGCAGTGATGCCGAAACGACCTCTACAAATAATTTTGTTTAA
RiboJ53 AGCGGTCAACGCATGTGCTTTGCGTTCTGATGAGACAGTGATGTCGAAACCGCCTCTACAAATAATTTTGTTTAA
SccJ AGATGCTGTAGTGGGATGTGTGTCTCACCTGAAGAGTACAAAAGTCCGAAACGGTATCCTCTACAAATAATTTTGTTTAA
Rj13 AACATCACACGTTAGCCTCTAC
Rj14 AACATCCCTCGTTAGCCTCTTC
Rj11 CAGGTTTTGAGGCGTGTATTGGCAGGCTACTAG
Rj12 CAGGTTTTGAGCCGTGTATCGTCAGGCTACTAG
Rj21 ACTTTTAGCTAAAGGAATGATTG
Rj22 GTTCGGGATTAGTCGTCTTTGGAA
Rj31 GCTGGTACTGCTCGAGTATCTT
Rj32 GAGCGATACGCGTCTACTGAGTTT
Rj41 TATTTTTAATAAATAGGGTT
Rj42 TTCATCACTTCGCCGTTGATCG
Rj51 AGAATATTATTGAAGATAATAGGA
Rj61 AAGAGGCGACGTAACATCCTGGAGGCAAGTAATAACT
Rj71 GCACTACGGAATTAAGCGCTCAA
Rj72 GCACTACGGCATTAAGCGCTCAA
Rj73 ACTTCGGCGCACCGGCTAGGACTAC
Rj81 TTATCTTAGGTACAGGGCACATAA
Rj82 TGGCGGCAACACAAATACTTG
Rj91 CAGGTTATAAGGCCTGCAGCGT
Rj92 TTTTTCTCCACTACGATGGTAAT
Rj93 TTTGTCCCTTCCACTAGGCTGGTAAT
Rj94 AAGCACGCGCGTATTTGTCCTT
Rj101 CGGATCTAGTAGGTACAGTGCAATC
Rj111 TGCCACTTACATTAGCGTTTTTGA
Rj112 AATTATCTAATTCCTTTCTGAATCCGCC
Rj121 CAATTATAAGGCCTGACGCGT
Rj122 ATCGCACAATAACTCATTTTAA
CHRBS3t TGGTTCCAAAGCCAGATACTAAGGAGGTCCCA
CHRBS3c CGGTTCCAAAGCCAGATACTAAGGAGGTCCCAC
RBS640 AAGCGATACTTAGGGTAACAGTA
B0034 TACTAGAGAAAGAGGAGAAATACTAG
B0032 TCACACAGGAAAGTACTAG
B0064 TACTAGAGAAAGAGGGGAAATACTAG
Terminators
Ret0 GCAGACAAAAAAAATGGCGCACAATGTGCGCCATTTTTCACTTCACAGGTACTATTGTTTTGAATTGAAAAGGGCGCTTCGGCGCCCTTTTTGCATTTGTTGACGGCATATATTTGTATATCGAAGCGCCCTGATGGGCGCTTTTTTTATTTAATCGATAACCAGA
ilvGEDA T AGAGATCAAGCCTTAACGAACTAAGACCCCCGCACCGAAAGGTCCGGGGGTTTTTTTTGACCTTAAAAACATAACCGAGGAGCAGACA
rpoC G TAATCGTTAATCCGCAAATAACGTAAAAACCCGCTTCGGCGGGTTTTTTTATGGGGGGAGTTTAGGGAAAGAGCATTTGTCA
ECK120029600 T TCAGCCAAAAAACTTAAGACCGCCGGTCTTGTCCACTACCTTGCAGTAATGCGGTGGACAGGATCGGCGGTTTTCTTTTCTCTTCTCAA
DT183 A GCGTCAAAAGGCCGGATTTTCCGGCCTTTTTTATTAGGCAGCATGCTGCCAGGTGATCCCCCTGGCCACCTCTTTT
DT36 GATCTAACTAAAAAGGCCGCTCTGCGGCCTTTTTTCTTTTCACTGTAACAACGGAAACCGGCCATTGCGCCGGTTTTTTTTGGCCT
DT56 TACCACCGTCAAAAAAAACGGCGCTTTTTAGCGCCGTTTTTATTTTTCAACCTTCCAGGCATCAAATAAAACGAAAGGCTCAGTCGAAAGACTGGGCCTTTCGTTTTATCTGTTGTTTGTCGGTGAACGCTCTC
DT86 TAATCATTCTTAGCGTGACCGGGAAGTCGGTCACGCTACCTCTTCTGAAGAAACAGCAAACAATCCAAAACGCCGCGTTCAGCGGCGTTTTTTCTGCTTTTCT
DT19 TTCAGCCAAAAAACTTAAGACCGCCGGTCTTGTCCACTACCTTGCAGTAATGCGGTGGACAGGATCGGCGGTTTTCTTTTCTCTTCTCAACTCGGTACCAAAGACGAACAATAAGACGCTGAAAAGCGTCTTTTTTCGTTTTGGTCC
DT65 TGCTCGTACCAGGCCCCTGCAATTTCAACAGGGGCCTTTTTTTATCCAATTCCATCGGGTCCGAATTTTCGGACCTTTTCTCCGC
L3S2P11 CTCGGTACCAAATTCCAGAAAAGAGACGCTTTCGAGCGTCTTTTTTCGTTTTGGTCC
M13 GGCTCCTTTTGGAGCCTTTTTTTTT
B0015 CCAGGCATCAAATAAAACGAAAGGCTCAGTCGAAAGACTGGGCCTTTCGTTTTATCTGTTGTTTGTCGGTGAACGCTCTCTACTAGAGTCACACTGGCTCACCTTCGGGTGGGCCTTTCTGCGTTTATA
89

## Page 91

ECK120010850 AGTTAACCAAAAAGGGGGGATTTTATCTCCCCTTTAATTTTTCCT
ECK120017009 GATCTAACTAAAAAGGCCGCTCTGCGGCCTTTTTTCTTTTCACT
ECK120033737 GGAAACACAGAAAAAAGCCCGCACCTGACAGTGCGGGCTTTTTTTTTCGACCAAAGG
B1006 TAAAAAAAAAAACCCCGCCCCTGACAGGGCGGGGTTTTTTTTTT
tR3 CCGTTACAAAGCGAGGCTGGGTATTTCCCGGCCTTTCTGTTATCCGAAATCCACTGAAAGCACAGCGG
rrnB CAAATAAAACGAAAGGCTCAGTCGAAAGACTGGGCCTTTCGTTTTAT
Genes
jr1 ATGAGCACAAAAAAGAAACCATTAACACAAGAGCAGCTTGAGGACGCACGTCGCCTTAAAGCAATTTATGAAAAAAAGAAAAATGAACTTGGCTTATCCCAGGAATCTGTCGCAGACAAGATGGGGATGGGGCAGTCAGGCGTTGGTGCTTTATTTAATGGCATCAATGCATTAAATGCTT
ATAACGCCGCATTGCTTGCAAAAATTCTCAAAGTTAGCGTTGAAGAATTTAGCCCTTCAATCGCCAGAGAAATCTACGAGATGTATGAAGCGGTTAGTATGCAGCCGTCACTTAGAAGTGAGTATGAGTACCCTGTTTTTTCTCATGTTCAGGCAGGGATGTTCTCACCTGAGCTTAGAAC
CTTTACCAAAGGTGATGCGGAGAGATGGGTAAGCACAACCAAAAAAGCCAGTGATTCTGCATTCTGGCTTGAGGTTGAAGGTAATTCCATGACCGCACCAACAGGCTCCAAGCCAAGCTTTCCTGACGGAATGTTAATTCTCGTTGACCCTGAGCAGGCTGTTGAGCCAGGTGATTTCTGC
A TAGCCAGACTTGGGGGTGATGAGTTTACCTTCAAGAAACTGATCAGGGATAGCGGTCAGGTGTTTTTACAACCACTAAACCCACAGTACCCAATGATCCCATGCAATGAGAGTTGTTCCGTTGTGGGGAAAGTTATCGCTAGTCAGTGGCCTGAAGAGACGTTTGGCTGA
jr2 ATGGGAGAGCGTATCCGTGCGCGCCGTAAAAAATTAAAAATCCGCCAGGCAGCGTTAGGCAAGATGGTCGGTGTTTCGAATGTAGCGATCTCTCAGTGGGAGCGTAGCGAAACTGAACCGAATGGAGAAAATTTATTGGCTTTATCTAAGGCACTGCAGTGTAGTCCGGACTACTTGTTGA
AAGGTGATCTGAGTCAAACAAACGTCGCGTACCATTCTCGCCATGAACCACGTGGCTCTTATCCTCTGATTAGCTGGGTGTCTGCGGGGCAGTGGATGGAGGCGGTCGAACCGTATCACAAGCGTGCAATCGAGAATTGGCATGATACGACTGTAGACTGTAGCGAGGATTCGTTCTGGTT
GGATGTTCAAGGGGATAGCATGACCGCACCCGCCGGATTAAGCATCCCCGAAGGCATGATTATTTTGGTCGATCCGGAAGTGGAGCCTCGCAACGGCAAACTTGTCGTGGCTAAGTTGGAAGGCGAGAATGAGGCGACGTTTAAGAAACTTGTCATGGATGCCGGACGTAAGTTTTTGAAA
C CCTTAAATCCGCAATATCCGATGATCGAGATCAATGGAAACTGCAAAATTATCGGTGTAGTAGTTGATGCCAAGCTGGCTAACTTACCGTAG
jr3 ATGAAGACTGACACATCAAATCGCTTAAAGCAGATCATGGCTGAGCGCAACCTTAAACAAGTGGATATCCTGAATCTTAGCATCCCTTTTCAAAAAAAATTCGGGATCAAATTGAGCAAGTCCACCCTTTCGCAATACGTCAACTCGGTACAATCCCCAGACCAGAACCGTATTTACCTGT
TAGCCAAGACCTTGGGGGTAAGTGAAGCATGGTTGATGGGATTCGACGTTCCAATGGTGGAATCCTCGAAGATTGAGAATGATTCAGAGAACATTGAGGAGACGATCACCGTCATGAAGAAGCTGGAAGAGCCGCGTCAGAAAGTGGTCTTGGATACAGCAAAAATTCAGTTAAAGGAGCA
GGATGAACAGAATAAGGTAAAGCAGATCGAGGACTATCGCTTATCCGACGAATATTTGGAGGAGCAGATCAGCAAGGCGTCGGCTTACGGAGGGGGGCAACTTAACGATAATGATAAGGAATTTTTCAAACGTCTGCTGAAAAACACCCTTAAGGAGAAAATTGACAAAGGCGATCTTTGA
jr4 ATGAAGAAGATTCGCCTTCCCGAAATGATTGACTACTTCCGTAAGGAAAACGGCTGGACTATGAAAGAGTTTGGTGAAAAATTAGGGAAGAGTGAGAGCGCTATTAGCAAGTGGATCAAGGGGGTACGCTCCCCTATGGTAGAGGATTTTGACAAGATGGTGAATTTATTTAACACTGACC
CAGAAACCCTGATGTATGGTGCGTCAGATTTATCTACGACGTTGAGCGAAATCAATAAGATTTCGAGCCAACTTGAGGAACCGCGCCAGAAGGTTGTACTGAATACGGCAAATAATCAGCTTGACGAACAAAATCAGGAAAAGAAAAAGGAATCTAAAGTCATCCCTATTAACAAAATCCC
AGATGACTTACCACCCTACATTAGTCGCAAAATTCTGGAAAATTTTGTAATGCCGACTAACACTATGGAATACGAAGCTGATGAAGATATGGTGGACGTACCCATCCTTGGGCGCATCGCGGCGGGCCTTCCGCTTGACGCGGTAGAAAACTTTGATGGAACGCGCCCAGTCCCTGCACAT
TTCCTTTCGAGTGCCCGTGATTACTATTGGCTTATGGTGGACGGCCATTCTATGGAACCTAAGATTCCGTACGGAGCATACGTCTTGATCGAAGCCGTCCCCGATGTGAGCGATGGGACCATTGGTGCCGTCTTATTCCATGATGATTGTCAGGCGACGCTGAAAAAGGTATATCACGAGA
TCGACTGTTTGCGCTTAGTCTCAATTAACAAAGAATTTAAGGACCAATTCGCCACGCAAGATAATCCAGCTGCAGTGATTGGTCAAGCAGTTAAGGTTGAAATCGACTTGTAA
jr5 ATGGTTATCGAACAAATCAACAAGTACGTTGGAAGCAAGATTAAGGATTATCGTAAATCATTTGGACTTTCCCAGGAAGAATTGGCTAAAAAAATTGGAGTCGGCAAAACCACTATCTCTAATTATGAAGTAGGGATCCGCTCACCAAAAAAGCCTCAGCTTATTAAATTATCCGAGGTGT
TCGATGTAGCAATTGATGATTTTTTTCCTCAGACTGATAGTACACGCATGAACGTGTCTAGCATCCTGTCCGAAATCAACAAGATTTCCTCCCAGCTTGAAGAACCGCGCCAAAAGATCGTGCTTAATACCGCTACCAACCAACTTGATGAGCAGAATCAAGAAAAGAAAAAGGAAAGTAA
GGTCATTCCTATCAATAAGATCCCTGACGATCTTCCACCTTACATTTCCCGCAAAATTTTAGAGAATTTTATTATGCCTTCCAATACGATGGAATATGAACCCGACGAGGACATGGTAGACGTTCCGATTTTGGGGCGTATTGCCGCCGGGTTACCACTGGATGCGGTCGAAAACTTCGAT
GGAACCCGTCCCGTACCAGCCCATTTCTTATCAAGTGCCCGTGATTACTACTGGTTAATGGTAGACGGTCACAGTATGGAACCGAAGATTCCTTATGGAGCCTACGTGCTGATTGAGGCGGTTCCCGATGTGTCAGACGGTACTATTGGTGCTGTACTTTTCCAAGATGACTGCCAGGCCA
CGTTAAAGAAGGTATATCACGAGATCGACTGTTTACGCCTGGTGTCCATTAACAAAGAGTTTAAGGATCAGTTTGCCACGCAAGACAATCCTGCTGCTGTTATCGGGCAGGCAGTGAAAGTAGAAATCGATTTGTAA
jr6 ATGAGAATAGATTCTTTAGGATGGAGCAACGTGGATGTACTTGACCGCATCTGCGAGGCGTACGGATTTTCGCAGAAAATTCAATTAGCTAACCACTTCGATATCGCGTCCAGCTCATTGTCAAACAGGTACACCCGAGGCGCTATCTCCTATGACTTTGCGGCTCACTGTGCCCTTGAAA
CAGGTGCTAATCTCCAGTGGTTACTTACCGGAGAAGGAGAAGCATTTGTAAATAACAGAGAATCGAGCGACGCAAAAAGGATTGAGGGATTCACATTAAGTGAAGAAATCCTCAAATCCGATAAACAATTGAGTGTTGATGCCCAATTTTTCACAAAACCGCTCACAGATGGGATGGCTAT
CCGTTCCGAGGGGAAAATTTATTTTGTGGACAAGCAAGCATCATTGTCTGACGGCTTATGGCTAGTCGACATTGAGGGAGCAATAAGCATTCGAGAGTTAACAAAACTACCGGGTAGAAAACTACATGTTGCAGGCGGGAAGGTTCCTTTCGAATGCGGCATTGATGATATTAAAACGTTG
GGGCGTGTGGTGGGTGTATACAGCGAGGTTAACTAA
jr7 ATGGTTCAGAATGAAAAAGTGCGCAAAGAATTCGCCCAGCGGCTAGCGCAAGCCTGTAAAGAAGCTGGTCTTGATGAACATGGTAGGGGAATGGCTATAGCCCGTGCCCTTTCTCTTTCGTCCAAAGGCGTTAGCAAATGGTTTAATGCTGAGTCTTTACCGCGTCAGGAAAAAATGAATG
CGCTTGCGAAATTTCTAAACGTTGATGTTGTTTGGCTTCAGCACGGCACTTCGTTAAATGGAGCGAATGATGAAGATACTCTTTCATTTGTTGGCAAATTAAAAAAAGGGTTAGTGCGCGTGGTTGGTGAGGCAATTCTTGGTGTTGATGGTGCCATCGAGATGACCGAAGAACGCGATGG
GTGGCTCAAAATTTATAGCGATGATCCAGATGCCTTTGGTCTGCGTGTGAAAGGAGACAGCATGTGGCCCAGAATAAAATCAGGAGAATATGTACTCATTGAGCCTAACACCAAAGTATTCCCGGGTGATGAGGTGTTTGTCAGAACCGTTGAAGGACACAACATGATTAAGGTTCTTGGC
TATGACAGAGATGGAGAATACCAATTTACAAGCATTAACCAGGATCACAGGCCTATAACGTTGCCTTATCATCAAGTAGCAAAGGTGGAGTATGTAGCTGGTATTCTGAAGCAATCTCGCCATCTGGATGACATCGAGGCAAGGGAGTGGCTGAAAAGTTCGTGA
jr8 ATGTCAATAGACGTTTCGGAGAAGTTGAAGCTAATCCGTGAATCTGAAAGGTTAAACCGTAAAGAATTCAGTGAATTAACTGGTGTAGCCTACAGCTCACTTTCGAGCTATGAGAGCCGGTCAAAAAACGCTGGAGTTGAAGCCATAATGAAGGTCTTACAACATCCTAGATTTACTAAAT
ATACTTTGTGGTTCATGACTGATCAGGTAGCTCCAGAAGCCGGGCAAATTGCGCCCGCTCTCGCACACTTTGGGCAAAACGAAACAACGTCGCCCCACTCCGGTCAAAAGACTGGTTAA
jr9 ATGTCAAACACGATAAGCGAGAAGATAGTCTTAATGCGAAAATCAGAGTATTTGAGCAGACAACAACTTGCTGATTTAACAGGGGTTCCGTATGGCACGCTGAGTTACTATGAAAGTGGTCGTTCAACACCTCCAACAGATGTCATGATGAACATCCTGCAGACCCCACAATTCACCAAAT
ACACTTTATGGTTCATGACCAATCAGATCGCTCCTGAGTCCGGGCAAATTGCGCCCGCTCTCGCACACTTTGGGCAAAACGAAACAACGTCGCCCCACTCCGGTCAAAAGACTGGTTAA
jr10 ATGAAGGAAAATAAGAGGATGATAGAAATAGATATTGGCCCGGTATTAAAGCGCATCCGTTATGAGCGAGGGCTAACGCTACAAAAGCTGTCACGGCTTACGGATGACAAAGTGCTACCAAGCAACATTTCCCGCATCGAGAGTGCGGGCGCTGGCGCTACGCTTAAAACCTTGACCACCT
TGGCGAATGCGCTGGGGACTTCTCCTTCTGACATTCTTCGTGAAGCTGAGGGCGGTGATAAGGTGATCACCAAGCCGCAGCAAGTCCTTTATGTACCTGTTTTGTCTTGGGTTCAGGCTGGCACCTGGACTGAATCACCAGAGCAGCCTGCCGATGGTGACTATGATGAATGGGTAGAGGC
ACCAAGAGGCGCATCCAGGAAGGCTTTCGGCCTTCGAGTTCAAGGGGATAGTATGCAAGCCCCTATCGGCAAGTCGTTCCCGGAAGGATGCTGCATAGTTGTTGACCCAACCAAACAAGCAGATAACCGCTCGTTTGTTGTTGCTCGCCTGGCAGACACAGGAGAGCACACGTTCAAGCAG
CTGATCATTGACGGGCCGCACCAATATCTAAAGCCGCTAAACCCAAGTTACCGAACCATAGAAGTGAACAGCGAAGTACACGTCTGCGGGGTCGTTTTAGCATGGGGTGAAGGGTACACGGTGAACGGTATTTAA
jr11 ATGCAGACATTCGAAAAACTGAAAGCGATTAGGAAAGCAGAAGGCTTAACACAGGCGAAATTCAGCGAAATTAGCGGGATAGCTCTAGGAACAGTCAAAAATTACGAAAGTGGGCATAAAGACCCTGGTCTGAGCATCGTTATGCGAGTCACAAATACGCCTTTATTTAAAAAATATACGC
TCTGGTTAATGACTGGTGATACGTCACCACAAGCTGGTCAGATCGCGCCGGCTCTCGCACACATTGGGCAAAAACCAACAGAATCAGACCACTCCGAAAAACAGACTGGTTAA
jr12 ATGAGCGGCAAAATCCAACACAAAGCAGTGGTTCCGGCCCCTAGCCGAATACCACTCACTCTCAGCGAGATCGAAGATCTTCGCAGGAAGGGGTTTAATCAGACCGAAATCGCAGAGCTGTATGGCGTGACTCGACAAGCGGTGTCGTGGCACAAGAAAACCTACGGAGGACGGTTGACCA
CCAGGCAGATCGTCCAGCAGAACTGGCCGTGGGACACGCGGAAACCTCACGATAAGTCGAAGGCTTTTCAGAGGCTCCGGGATCACGGCGAGTACATGCGAGTGGGTAGCTTCCGCACGATGTCCGAAGATAAGAAGAAGCGCCTATTGTCGTGGTGGAAGATGCTCCGCGACGACGACTT
AGTGCTCGAGTTCGACCCATCCATCGAGCCCTACGAAGGTATGGCCGGCGGCGGGTTCAGGTACGTCCCCCGAGGCATCGAGGATGACGATCTCCTGATCCGGGTGAACGAGCACACCAACCTCACCGCCGAGGGTGAACTCCTCTGGTCGTGGCCAGACGACATCGAGGAGCTTCTCTCG
GAGCCCTAA
rpaRAM ATGATTGTGGGTGAAGATCAGCTGTGGGGTCGTCGTACACTGGAATTTGTTGATAGCGTTGAACGTCTGGAAGCACCGGCACTGATTAGCCGTTTTGAAAGCCTGATTGCAAGCTGTGGTTTTACCGCCTATATCATGGCAGGTCTGCCGAGCCGTAATGCCGGTCTGCCGGAACTGACCC
TGGCAAATGGTTGGCCTCGTGATTGGTTTGATCTGTATGTTAGCGAAAACTTTAGCGCAGTTGATCCGGTTCCGCGTTATGGTGCAACCACTGTTCATCCGTTTGTTTGGAGTGATGCACCGTATGATCGTGACCGTGATCAGGCAGCACATCGTGTTATGACCCGTGCAGCAGAATTTGG
TCTGGTTGAAGGTTATTGTATTCCGCTGCATTACGATGATGGTAGCGCAGCAATTAGTATGGCAGGTGAAGATCCTGATCTGAGTCCGGCAGCCCGTGGTGTAATGCAGCTGGTTAGCATTTATGCACATAGCCGTCTGCGTGTACTGAGCCGTCCGAAACCGATTCGTCGTAATCGTCTG
ACACCGCGTGAATGTGAAATTCTGCAGTGGGCAGCACAGGGTAAAACCGCATGGGAAATTAGCGTTATTCTGTGTATTACCGAACGCACCGTTAAATTTCATCTGATTGAAGCAGCACGTAAACTGGATGCAGCAAATCGTACCGCAGCAGTTGCAAAAGCACTGACACTGGGTCTGATTC
GTCTGTAA
luxI ATGACTATAATGATAAAAAAATCGGATTTTTTGGCAATTCCATCGGAGGAGTATAAAGGTATTCTAAGCCTTCGTTATCAAGTGTTTAAGCAAAGACTTGAGTGGGACTTAGTTGTAGAAAATAACCTTGAATCAGATGAGTATGATAACTCAAATGCAGAATATATTTATGCTTGTGATG
ATACTGAAAATGTAAGTGGATGCTGGCGTTTATTACCTACAACAGGTGATTATATGCTGAAAAGTGTTTTTCCTGAATTGCTTGGTCAACAGAGTGCTCCCAAAGATCCTAATATAGTCGAATTAAGTCGTTTTGCTGTAGGTAAAAATAGCTCAAAGATAAATAACTCTGCTAGTGAAAT
TACAATGAAACTATTTGAAGCTATATATAAACACGCTGTTAGTCAAGGTATTACAGAATATGTAACAGTAACATCAACAGCAATAGAGCGATTTTTAAAGCGTATTAAAGTTCCTTGTCATCGTATTGGAGACAAAGAAATTCATGTATTAGGTGATACTAAATCGGTTGTATTGTCTATG
CCTATTAATGAACAGTTTAAAAAAGCAGTCTTAAATTAA
cinI ATGTTCGTTATCATCCAGGCTCACGAATACCAGAAATACGCTGCTGTTCTGGACCAGATGTTCCGTCTGCGTAAAAAAGTTTTCGCTGACACCCTGTGCTGGGACGTTCCGGTTATCGGTCCGTACGAACGTGACTCCTACGACTCCCTGGCTCCGGCTTACCTGGTTTGGTGCAACGACT
CCCGTACCCGTCTGTACGGTGGTATGCGTCTGATGCCGACCACCGGTCCGACCCTGCTGTACGACGTTTTCCGTGAAACCTTCCCGGACGCTGCTGACCTGATCGCTCCGGGTATCTGGGAAGGTACCCGTATGTGCATCGACGAAGAAGCTATCGCTAAAGACTTCCCGGAAATCGACGC
TGGTCGTGCTTTCTCCATGATGCTGCTGGCTCTGTGCGAATGCGCTCTGGACCACGGTATCCACACCATGATCTCCAACTACGAACCGTACCTGAAACGTGTTTACAAACGTGCTGGTGCTGAAGTTGAAGAACTGGGTCGTGCTGACGGTTACGGTAAATACCCGGTTTGCTGCGGTGCT
TTCGAAGTTTCCGACCGTGTTCTGCGTAAAATGCGTGCTGCTCTGGGTCTGACCCTGCCGCTGTACGTTCGTCACGTTCCGGCTCGTTCCGTTGTTACCCAGTTCCTGGAAATGGCTGCTTAA
rpaI ATGCAGGTTCATGTTATTCGTCGTGAAAATCGTGCACTGTATGCAGGTCTGCTGGAAAAATACTTTCGTATTCGCCATCAGATCTATGTTGTTGAACGTGGTTGGAAAGAACTGGATCGTCCGGATGGTCGTGAAATTGATCAGTTTGATACCGAAGATGCAGTTTATCTGCTGGGTGTTG
ATAACGATGATATTGTTGCAGGTATGCGTATGGTTCCGACCACCAGTCCGACCCTGCTGAGTGATGTTTTTCCGCAGCTGGCACTGGCAGGTCCGGTTCGTCGTCCTGATGCATATGAACTGAGCCGTATTTTTGTTGTTCCGCGTAAACGTGGTGAACATGGTGGTCCGCGTGCAGAAGC
AGTTATTCAGGCAGCAGCAATGGAATATGGTCTGAGCATTGGTCTGAGTGCATTTACCATTGTTCTGGAAACCTGGTGGCTGCCTCGTCTGGTTGATCAGGGCTGGAAAGCAAAACCGCTGGGTCTGCCGCAGGATATTAATGGTTTTAGCACCACCGCAGTTATTGTGGATGTTGATGAT
GATGCATGGGTGGGTATTTGTAATCGTCGTAGCGTTCCGGGTCCGACACTGGAATGGCGTGGTCTGGAAGCAATTCGTCGTCATAGCCTGCCGGAATTTCAGGTTATTAGCTAA
rpaL ATGGAGAAGGACACGAAACAAGTCGACATCATTTTTCGTTCGAAGCTCCCCGACATTTACATCCCCAACCATCTTCCGCTTCACTCGTACTGTTTTGAAAACATTTCCGAATTCAGCAGCCGGCCCTGTCTCATTAACGGCGCAAATAAGCAGATTTACACCTACGCGGATGTTGAACTTA
ATTCGCGCAAAGTCGCCGCCGGCCTCCATAAGCAGGGTATCCAGCCCAAAGATACGATCATGATCCTGCTTCCCAACTCGCCCGAATTCGTTTTCGCGTTTATTGGCGCGTCGTACCTGGGCGCAATCAGCACGATGGCCAACCCCCTTTTTACCCCCGCCGAGGTGGTTAAGCAAGCCAA
GGCGAGCTCCGCCAAGATTATTGTCACGCAGGCATGCCACGTCAATAAAGTTAAGGATTACGCATTTGAAAATGATGTGAAGATTATCTGCATCGACAGCGCCCCCGAGGGCTGCCTGCACTTCTCGGTCCTTACGCAGGCCAATGAGCACGACATTCCCGAGGTGGAGATTCAGCCCGAT
GACGTCGTCGCGCTCCCCTATAGCAGCGGCACCACGGGTCTGCCCAAAGGTGTCATGCTCACCCACAAAGGCCTCGTGACCAGCGTGGCACAACAGGTGGACGGCGAAAACCCCAACCTTTACATCCATTCCGAGGACGTTATGCTGTGTGTGCTCCCCCTGTTTCACATTTACTCCCTTA
ACTCGGTCCTTCTTTGCGGCCTCCGTGTTGGCGCAGCAATCCTTATTATGCAAAAGTTCGATATTGTCAGCTTCCTGGAGCTCATTCAACGCTACAAAGTCACGATTGGCCCCTTCGTCCCCCCGATTGTGCTCGCGATTGCGAAGTCCCCCATGGTGGATGACTACGATCTCAGCAGCGT
CCGTACGGTCATGTCCGGCGCGGCACCGCTCGGTAAAGAACTGGAGGATACGGTCCGGGCCAAATTCCCGAATGCGAAGCTGGGTCAGGGTTACGGCATGACCGAGGCAGGTCCCGTGCTCGCCATGTGCCTGGCATTCGCGAAGGAGCCCTTCGAGATCAAGAGCGGTGCGTGCGGCACG
GTCGTTCGGAACGCGGAAATGAAAATCGTGGACCCCAAAACCGGCAATTCCCTTCCCCGCAACCAATCCGGCGAAATTTGCATCCGGGGTGACCAGATTATGAAGGGCTATCTTAATGACCCGGAAGCCACGGCGCGGACGATTGACAAAGAAGGTTGGCTGTATACCGGTGACATTGGTT
ACATCGACGATGACGACGAGCTTTTTATTGTGGACCGGCTCAAAGAACTCATCAAATATAAAGGCTTTCAAGTTGCGCCCGCGGAGCTGGAGGCACTGCTTCTTAACCATCCCAACATCTCGGATGCCGCGGTCGTGCCGATGAAGGATGAACAAGCGGGTGAAGTGCCGGTCGCGTTTGT
GGTTCGGAGCAACGGCTCCACGATTACGGAGGATGAGGTTAAGGATTTTATTTCCAAGCAGGTTATCTTTTATAAACGGATTAAACGCGTTTTCTTCGTCGATGCCATCCCCAAATCCCCCAGCGGCAAGATCCTTCGGAAAGATCTTCGTGCGAAACTGGCAGCAGGCCTTCCGAATTAA
talS ATGCTGGCCATGAGCCCGCCGAAACCGGCAGTGGAACTGGATCGTCATATTGATCTGGACCAGGCACACGCTGTTGCAAGCGGCGGTGCACGTATCGTCCTGGCACCTCCGGCCCGTGATCGCTGCCGTGCATCCGAAGCTCGTCTGGGTGCAGTCATTCGTGAAGCTCGCCATGTGTATG
GCCTGACCACGGGTTTTGGTCCGCTGGCAAACCGTCTGATCAGCGGTGAAAATGTGCGCACCCTGCAAGCTAACCTGGTTCATCACCTGGCCAGCGGCGTGGGTCCGGTTCTGGATTGGACCACGGCACGTGCAATGGTCCTGGCACGCCTGGTGAGCATTGCACAAGGTGCCAGCGGTGC
ATCCGAAGGCACCATTGCGCGTCTGATCGATCTGCTGAACAGCGAACTGGCTCCTGCGGTGCCGAGCCGCGGTACCGTTGGTGCAAGCGGCGACCTGACGCCGCTGGCACATATGGTGCTGTGTCTGCAAGGCCGCGGTGATTTCCTGGATCGTGACGGTACCCGCCTGGACGGTGCAGAA
GGCCTGCGTCGCGGCCGTCTGCAACCGCTGGATCTGAGCCACCGCGACGCCCTGGCACTGGTGAACGGTACCAGCGCGATGACGGGCATCGCCCTGGTTAATGCTCATGCGTGCCGTCACCTGGGTAACTGGGCAGTTGCACTGACCGCTCTGCTGGCAGAATGTCTGCGTGGTCGTACGG
AAGCATGGGCGGCCGCACTGAGCGATCTGCGCCCGCATCCGGGTCAGAAAGACGCTGCGGCCCGCCTGCGTGCACGTGTTGATGGCTCCGCTCGTGTGGTTCGCCACGTCATTGCGGAACGTCGCCTGGATGCCGGTGACATCGGCACCGAACCGGAAGCCGGTCAGGATGCATACAGCCT
GCGTTGCGCACCGCAAGTGCTGGGTGCTGGTTTTGATACCCTGGCGTGGCATGACCGCGTTCTGACCATTGAACTGAACGCGGTTACGGATAATCCGGTCTTTCCGCCGGACGGTAGCGTCCCGGCACTGCATGGCGGTAATTTCATGGGCCAGCACGTTGCACTGACCTCGGATGCTCTG
GCAACCGCCGTTACGGTCCTGGCAGGTCTGGCAGAACGTCAAATCGCGCGCCTGACGGACGAACGTCTGAATCGCGGCCTGCCGCCGTTTCTGCATCGTGGTCCGGCGGGCCTGAACAGCGGTTTCATGGGTGCACAGGTGACCGCAACGGCTCTGCTGGCTGAAATGCGTGCAACCGGTC
CGGCAAGCATTCACAGCATCAGCACGAACGCAGCTAATCAAGATGTCGTGTCGCTGGGCACCATTGCGGCCCGTCTGTGTCGCGAAAAAATCGACCGTTGGGCAGAAATTCTGGCTATCCTGGCACTGTGCCTGGCACAGGCAGCTGAACTGCGCTGTGGCAGCGGTCTGGATGGTGTCTC
GCCGGCAGGCAAAAAACTGGTGCAGGCGCTGCGTGAACAATTCCCGCCGCTGGAAACCGATCGTCCGCTGGGTCAGGAAATTGCAGCACTGGCGACGCATCTGCTGCAACAAAGCCCGGTGTAA
phlA ATGAATAAGGTAGGAATTGTGAGCTATGGCGCGGGTATCCCGGTCTGCCGGCTCAAGGTGGACGACGTGATCCAGGTGTGGAAAAACACCGATCTGAGTTTGGTAAAGGGCCAATTGGGCGTTATTGAAAGGGCCGTCCTGCAACCCGACGAAGATGTCATAACCTTGGGTGTCCTCGCCG
CCCAACGCGCGCTGGACAAGGCACCACCTTGTTCCCTCGAAGCGCTTTATCTCGGCACCTGCACCAATCCTTATGACTCCCGGGCCTCGGCCGCAATCATCCTGGAAATGCTCGGCTGCGGCTATGACGCCTTTTGCGCAGACGTGCAGTTTGCCGGCAAATCAGGCACCAGCGCCCTCCA
GATCGCATACGCCTTGGTAGCGTCGGGCATGGTGGGCAACGCTTTGGCGGTGGGTGCCGATACGATCAACCGCAACACCGCCCCCGGTGACTTGACGGAGTCCTATGCCGGAGCCGGGGCCGCGGCCTTGCTGTTGGGGACAGAAAATGTGATCGCGCATTTTGACGCAAGTTTTTCTTGC
GCGGCGGATGTCGCTGACAACATCAGGCCTCAAGGGGACCGCTATATCCGCTCGGGAATGGGATTGGGCTCGGACAAGAACAGTATCGGCCTCGAGGACCAGACTCGCCGCGCCGCCTCGGGATTGATGGCCAAGATCCATGCGCAAGCCGATGATTTCGATTACGTCGTTTTCCAACAAA
ACCTGGTGTCGACCCCCTACTCTCTCGGCAAGCACCTGGGATTCACGAAGGCCCAAATCGAACCTGGCATCTACGCCCAGAGTGTCGGCGATGCTGGAGCCGCGAGTCCTTTACTGGGCTTGGTCAACGTACTCGATCAAGCGCGTCCTGGCGAAAGAATCCTGGTGGTTTCCTATGGCTT
CGGTGCGGGCAGCGATGCCATCGCCTTGACCGTCACCGATGCCATCGAAGCCTATCAAAAGACCAACGTTCCGCTGCGCACGCAGCTGGAGGATAAGTACTACGTGGATTACGGGACGTCGATCAAGTACGAGTTCAAATACTTGCGGCCCGACTATGCCCTGACGGCCTATCTCTGA
phlC ATGTGCGCACGACGCGTTGCTATCGTTTCGGCTGCCTATACCCCTAAACCTGGCAGTTCCAGAGTTCGCCAGACTTTCAAGGAGATGATCGTCGAGTCCGCCTACCAGGCACTCAACGCCATCAAGATGCACCCTCGCGAACTTCAGGCAGTTGCCTATGGGTACCATGGTGAAGGTATTT
CTGAATACGGAGGTCTGGGCCCAACCATCTCCGATGCCTTGGGGATCAGCCCTGCCCCCACGTTCATGAGTACGGCCAACTGCACCAGCAGTTCGGTGTCTTTCCAGATGGCTCACCAAATGGTCGCCTCAGGTGAATACGACATCGTTCTGTGTGGCGGCTTTGAAAAAATGACCGATCA
CTTCAACTATGCCGAGTACATTGGCTCGAGCACTGAATGTGAATACGATTATTTTCTAGGCATCTCTCACACAGACGCCTTCGCCCTGGCGACCGCCGAATATTTTGAAAAGTACGGCTATGCAGGACGCGAAGCGGATGTATTGGCCACTTTCGGGCGGCAGATGCGCATTTATGCCCAT
AACACTCCCACGGCTACCCGTTATGGCGTGCCGATCCCGTCTCTCGAAACACTCAAAAGCAGCGAAGCATGCGGCTCCATGCTGGCCTGGGGTGAAGCCAGCGGTTGCGCCATCCTGGTTGCCGAACACCTTGTGCACCGCTACACGACCCAACCGGTATTTGTCCGTGGCTGTGCCTACA
CCGGTGTGTCGCATTATTTCGGCACGCGCTATCACAACCCGACGTTGCAATTTCCGGGGCTGCCAAAAGATGTCGGCATGGCGGTTTCCGCCAACTCGCTGGCCTGCGCCGAAATCGCCTACAAAAAAGCCGGTATCACCGCAAAGGATATCGATGTGGCGCAAGTCTACGACTTGCTGGG
CGCCGGGTTGATTCAAATGGAGTCCATGGGCGTATGTGGTCCAGGCCAGGCAGGCGACTTTGTATTGGAAGGCGGCATAGCCCTTGATGGGCAACTTCCCCTGAACACTGACGGCGGCAACATCGGACGCGGCCACGCTTCCGGTTGCGATGGGATTTTGCACATTACTGAATTGTTCCGG
CAGCTTCGCGGCGAGTCCAACAATCAAGTCAAAGGCGCGCGTATTGGCGTCTCGCAAAACCTGGGCGGTTACGCCGCGCACAACAGCGTCATTGTGCTTTCCAACGATTAA
phlB ATGTCCCTTTACCCTGAACAAATTCACCGCATGACCACCGCCAGCATGTTGCGCGAATGGCGCGAACACGGTGGCAAATACCGCCTCGAAGGCAGCCGATGCCAGGACTGCGAAGAAATCTTCTTCCCTCGGCGCACAGTTTGCGGTGCGTGCAACTCGTTGAATGTAGAACCGTATCGCT
GCGCGCGCACCGGCACTATCCAGGTCAGCGCACACGCCGAGAACCCCATTCTTGCGGCCATGGGCTACGGCGAAACCGTGCCCCGCTTCATGGCGATGGTGCGCCTGGATGATGGTCTGGTGATTGCCTCGGAAATAGTTGACGTCATCGATCCGCGACAAGTCGTCAGCGGTGCGCCCGT
GCGCATGGTCATTCGAAAACATGTCCGGGAAAGTAACTTGGCCTGGCAATATGCCTATAAGTTTGTATTGGTGAAATAA
phlD ATGTTTCTAACTTTATTGGCTTTTAGCCGAGGACTTGTCATGTCTACTCTTTGCAAACCCAGTCTGCTGTTCCCGCAATATAAGATCACCCAGCAACAAATGATCGAGCATCTAGAGCAGTTGCATGATGATCACCCGAGAATGGCTCTTGCCAAACGCATGATTCAAAACACACAGGTGA
ACGAACGATACTTGGTCCTGCCCATTGATGAACTGGCGGTGCATACCGGCTTCACCCATCGCAGCATTGTTTATGAGCGCGAGGCCCGCCGCATGTCATCCATCGCGGCGCGCCAAGCCATCGAGAATGCCGGGCTGACCACCGACGACATTCGAATGGTCGCTGTGACATCGTGCACGGG
TTTCATGATGCCTTCGCTGACGGCCCACTTGATCAACGACCTGGGCCTGCGAACATCGACCGTACAACTGCCTATCGCTCAATTGGGATGCGTGGCAGGCGCTGCGGCGATCAATCGAGCCAATGACTTCGCCAGCCTGGCGCCGGACAACCATGTGCTCATCGTCTCCCTGGAGTTCTCG
TCGCTCTGCTATCAACCCCAGGACACCAAGTTGCACGCATTCATCTCAGCGGCATTATTCGGCGATGCGGTATCAGCCTGCGTAATGCGAGCCGACGATCAGGCGTCTGGTTTCAAGATCGCCAAGACGGGGTCTTACTTCCTGCCTGATAGCGAGCACTATATTAAATACGACGTCAAAG
ACAGTGGCTTTCACTTCACCCTGGACAAGGCGGTCATGAACTCCATTAAAGATGTCGCACCCATGATGGAGGAATTGAACTACGAAACCTTCAATCAACATTGCGCTCAAAATGACTTTTTCATCTTCCATACAGGCGGACGGAAAATTCTTGATGAACTGGTCCTGCAATTGGACTTGGA
ACCCGGCAGGGTCGCGCAATCCCGCGACAGTTTGAGCGAAGCCGGGAACATCGCCAGCGTGGTGGTTTTCGATGTGCTCAAGCGCCAGTTCGACAGCGGACCTGTCAATGGCGCGACGGGCATGTTGGCGGCCTTCGGCCCGGGTTTCACCGCTGAAATGGCCGTGGGCAAGTGGGTCGCC
TGA
yfp ATGGTGAGCAAGGGCGAGGAGCTGTTCACCGGGGTGGTGCCCATCCTGGTCGAGCTGGACGGCGACGTAAACGGCCACAAGTTCAGCGTGTCCGGCGAGGGCGAGGGCGATGCCACCTACGGCAAGCTGACCCTGAAGTTCATCTGCACCACAGGCAAGCTGCCCGTGCCCTGGCCCACCC
TCGTGACCACCTTCGGCTACGGCCTGCAATGCTTCGCCCGCTACCCCGACCACATGAAGCTGCACGACTTCTTCAAGTCCGCCATGCCCGAAGGCTACGTCCAGGAGCGCACCATCTTCTTCAAGGACGACGGCAACTACAAGACCCGCGCCGAGGTGAAGTTCGAGGGCGACACCCTGGT
GAACCGCATCGAGCTGAAGGGCATCGACTTCAAGGAGGACGGCAACATCCTGGGGCACAAGCTGGAGTACAACTACAACAGCCACAACGTCTATATCATGGCCGACAAGCAGAAGAACGGCATCAAGGTGAACTTCAAGATCCGCCACAACATCGAGGACGGCAGCGTGCAGCTCGCCGAC
CACTACCAGCAGAACACCCCAATCGGCGACGGCCCCGTGCTGCTGCCCGACAACCACTACCTTAGCTACCAGTCCGCCCTGAGCAAAGACCCCAACGAGAAGCGCGATCACATGGTCCTGCTGGAGTTCGTGACCGCCGCCGGGATCACTCTCGGCATGGACGAGCTGTACAAGTAA
rfp ATGGCTTCCTCCGAAGACGTTATCAAAGAGTTCATGCGTTTCAAAGTTCGTATGGAAGGTTCCGTTAACGGTCACGAGTTCGAAATCGAAGGTGAAGGTGAAGGTCGTCCGTACGAAGGTACCCAGACCGCTAAACTGAAAGTTACCAAAGGTGGTCCGCTGCCGTTCGCTTGGGACATCC
TGTCCCCGCAGTTCCAGTACGGTTCCAAAGCTTACGTTAAACACCCGGCTGACATCCCGGACTACCTGAAACTGTCCTTCCCGGAAGGTTTCAAATGGGAACGTGTTATGAACTTCGAAGACGGTGGTGTTGTTACCGTTACCCAGGACTCCTCCCTGCAAGACGGTGAGTTCATCTACAA
AGTTAAACTGCGTGGTACCAACTTCCCGTCCGACGGTCCGGTTATGCAGAAAAAAACCATGGGTTGGGAAGCTTCCACCGAACGTATGTACCCGGAAGACGGTGCTCTGAAAGGTGAAATCAAAATGCGTCTGAAACTGAAAGACGGTGGTCACTACGACGCTGAAGTTAAAACCACCTAC
ATGGCTAAAAAACCGGTTCAGCTGCCGGGTGCTTACAAAACCGACATCAAACTGGACATCACCTCCCACAACGAAGACTACACCATCGTTGAACAGTACGAACGTGCTGAAGGTCGTCACTCCACCGGTGCTTAA
bfp ATGGTGTCTAAGGGCGAAGAGCTGATTAAGGAGAACATGCACATGAAGCTGTACATGGAGGGCACCGTGGACAACCATCACTTCAAGTGCACATCCGAGGGCGAAGGCAAGCCCTACGAGGGCACCCAGACCATGCGCATCAAGGTGGTCGAGGGCGGCCCTCTCCCCTTCGCCTTCGACA
TCCTGGCTACTAGCTTCCTCTACGGCAGCAAGACCTTCATCAACCACACCCAGGGCATCCCCGACTTCTTCAAGCAGTCCTTCCCTGAGGGCTTCACATGGGAGCGCGTCACCACATACGAGGACGGGGGCGTGCTGACCGCTACCCAGGACACCAGCCTCCAGGACGGCTGCCTCATCTA
CAACGTCAAGATCCGGGGGGTGAACTTCACATCCAACGGCCCTGTGATGCAGAAGAAAACACTCGGCTGGGAGGCCTTCACCGAAACCCTGTACCCCGCTGACGGCGGCCTGGAAGGCCGTAACGACATGGCCCTGAAGCTCGTGGGCGGGAGCCATCTGATCGCAAACGCCAAGACCACA
TATCGTTCCAAGAAACCCGCTAAGAACCTCAAGATGCCTGGCGTCTACTATGTGGACTACCGCCTGGAACGTATCAAGGAGGCCAACAACGAAACGTACGTCGAGCAGCACGAGGTGGCAGTGGCCCGGTACTGCGACCTCCCTAGCAAACTGGGGCACAAGCTTAATTAA
cas9 ATGGATAAGAAATACTCAATAGGCTTAGATATCGGCACAAATAGCGTCGGATGGGCGGTGATCACTGATGAATATAAGGTTCCGTCTAAAAAGTTCAAGGTTCTGGGAAATACAGACCGCCACAGTATCAAAAAAAATCTTATAGGGGCTCTTTTATTTGACAGTGGAGAGACAGCGGAAG
CGACTCGTCTCAAACGGACAGCTCGTAGAAGGTATACACGTCGGAAGAATCGTATTTGTTATCTACAGGAGATTTTTTCAAATGAGATGGCGAAAGTAGATGATAGTTTCTTTCATCGACTTGAAGAGTCTTTTTTGGTGGAAGAAGACAAGAAGCATGAACGTCATCCTATTTTTGGAAA
TATAGTAGATGAAGTTGCTTATCATGAGAAATATCCAACTATCTATCATCTGCGAAAAAAATTGGTAGATTCTACTGATAAAGCGGATTTGCGCTTAATCTATTTGGCCTTAGCGCATATGATTAAGTTTCGTGGTCATTTTTTGATTGAGGGAGATTTAAATCCTGATAATAGTGATGTG
90

## Page 92

GACAAACTATTTATCCAGTTGGTACAAACCTACAATCAATTATTTGAAGAAAACCCTATTAACGCAAGTGGAGTAGATGCTAAAGCGATTCTTTCTGCACGATTGAGTAAATCAAGACGATTAGAAAATCTCATTGCTCAGCTCCCCGGTGAGAAGAAAAATGGCTTATTTGGGAATCTCA
TTGCTTTGTCATTGGGTTTGACCCCTAATTTTAAATCAAATTTTGATTTGGCAGAAGATGCTAAATTACAGCTTTCAAAAGATACTTACGATGATGATTTAGATAATTTATTGGCGCAAATTGGAGATCAATATGCTGATTTGTTTTTGGCAGCTAAGAATTTATCAGATGCTATTTTACT
TTCAGATATCCTAAGAGTAAATACTGAAATAACTAAGGCTCCCCTATCAGCTTCAATGATTAAACGCTACGATGAACATCATCAAGACTTGACTCTTTTAAAAGCTTTAGTTCGACAACAACTTCCAGAAAAGTATAAAGAAATCTTTTTTGATCAATCAAAAAACGGATATGCAGGTTAT
ATTGATGGGGGAGCTAGCCAAGAAGAATTTTATAAATTTATCAAACCAATTTTAGAAAAAATGGATGGTACTGAGGAATTATTGGTGAAACTAAATCGTGAAGATTTGCTGCGCAAGCAACGGACCTTTGACAACGGCTCTATTCCCCATCAAATTCACTTGGGTGAGCTGCATGCTATTT
TGAGAAGACAAGAAGACTTTTATCCATTTTTAAAAGACAATCGTGAGAAGATTGAAAAAATCTTGACTTTTCGAATTCCTTATTATGTTGGTCCATTGGCGCGTGGCAATAGTCGTTTTGCATGGATGACTCGGAAGTCTGAAGAAACAATTACCCCATGGAATTTTGAAGAAGTTGTCGA
TAAAGGTGCTTCAGCTCAATCATTTATTGAACGCATGACAAACTTTGATAAAAATCTTCCAAATGAAAAAGTACTACCAAAACATAGTTTGCTTTATGAGTATTTTACGGTTTATAACGAATTGACAAAGGTCAAATATGTTACTGAAGGAATGCGAAAACCAGCATTTCTTTCAGGTGAA
CAGAAGAAAGCCATTGTTGATTTACTCTTCAAAACAAATCGAAAAGTAACCGTTAAGCAATTAAAAGAAGATTATTTCAAAAAAATAGAATGTTTTGATAGTGTTGAAATTTCAGGAGTTGAAGATAGATTTAATGCTTCATTAGGTACCTACCATGATTTGCTAAAAATTATTAAAGATA
AAGATTTTTTGGATAATGAAGAAAATGAAGATATCTTAGAGGATATTGTTTTAACATTGACCTTATTTGAAGATAGGGAGATGATTGAGGAAAGACTTAAAACATATGCTCACCTCTTTGATGATAAGGTGATGAAACAGCTTAAACGTCGCCGTTATACTGGTTGGGGACGTTTGTCTCG
AAAATTGATTAATGGTATTAGGGATAAGCAATCTGGCAAAACAATATTAGATTTTTTGAAATCAGATGGTTTTGCCAATCGCAATTTTATGCAGCTGATCCATGATGATAGTTTGACATTTAAAGAAGACATTCAAAAAGCACAAGTGTCTGGACAAGGCGATAGTTTACATGAACATATT
GCAAATTTAGCTGGTAGCCCTGCTATTAAAAAAGGTATTTTACAGACTGTAAAAGTTGTTGATGAATTGGTCAAAGTAATGGGGCGGCATAAGCCAGAAAATATCGTTATTGAAATGGCACGTGAAAATCAGACAACTCAAAAGGGCCAGAAAAATTCGCGAGAGCGTATGAAACGAATCG
AAGAAGGTATCAAAGAATTAGGAAGTCAGATTCTTAAAGAGCATCCTGTTGAAAATACTCAATTGCAAAATGAAAAGCTCTATCTCTATTATCTCCAAAATGGAAGAGACATGTATGTGGACCAAGAATTAGATATTAATCGTTTAAGTGATTATGATGTCGATCACATTGTTCCACAAAG
TTTCCTTAAAGACGATTCAATAGACAATAAGGTCTTAACGCGTTCTGATAAAAATCGTGGTAAATCGGATAACGTTCCAAGTGAAGAAGTAGTCAAAAAGATGAAAAACTATTGGAGACAACTTCTAAACGCCAAGTTAATCACTCAACGTAAGTTTGATAATTTAACGAAAGCTGAACGT
GGAGGTTTGAGTGAACTTGATAAAGCTGGTTTTATCAAACGCCAATTGGTTGAAACTCGCCAAATCACTAAGCATGTGGCACAAATTTTGGATAGTCGCATGAATACTAAATACGATGAAAATGATAAACTTATTCGAGAGGTTAAAGTGATTACCTTAAAATCTAAATTAGTTTCTGACT
TCCGAAAAGATTTCCAATTCTATAAAGTACGTGAGATTAACAATTACCATCATGCCCATGATGCGTATCTAAATGCCGTCGTTGGAACTGCTTTGATTAAGAAATATCCAAAACTTGAATCGGAGTTTGTCTATGGTGATTATAAAGTTTATGATGTTCGTAAAATGATTGCTAAGTCTGA
GCAAGAAATAGGCAAAGCAACCGCAAAATATTTCTTTTACTCTAATATCATGAACTTCTTCAAAACAGAAATTACACTTGCAAATGGAGAGATTCGCAAACGCCCTCTAATCGAAACTAATGGGGAAACTGGAGAAATTGTCTGGGATAAAGGGCGAGATTTTGCCACAGTGCGCAAAGTA
TTGTCCATGCCCCAAGTCAATATTGTCAAGAAAACAGAAGTACAGACAGGCGGATTCTCCAAGGAGTCAATTTTACCAAAAAGAAATTCGGACAAGCTTATTGCTCGTAAAAAAGACTGGGATCCAAAAAAATATGGTGGTTTTGATAGTCCAACGGTAGCTTATTCAGTCCTAGTGGTTG
CTAAGGTGGAAAAAGGGAAATCGAAGAAGTTAAAATCCGTTAAAGAGTTACTAGGGATCACAATTATGGAAAGAAGTTCCTTTGAAAAAAATCCGATTGACTTTTTAGAAGCTAAAGGATATAAGGAAGTTAAAAAAGACTTAATCATTAAACTACCTAAATATAGTCTTTTTGAGTTAGA
AAACGGTCGTAAACGGATGCTGGCTAGTGCCGGAGAATTACAAAAAGGAAATGAGCTGGCTCTGCCAAGCAAATATGTGAATTTTTTATATTTAGCTAGTCATTATGAAAAGTTGAAGGGTAGTCCAGAAGATAACGAACAAAAACAATTGTTTGTGGAGCAGCATAAGCATTATTTAGAT
GAGATTATTGAGCAAATCAGTGAATTTTCTAAGCGTGTTATTTTAGCAGATGCCAATTTAGATAAAGTTCTTAGTGCATATAACAAACATAGAGACAAACCAATACGTGAACAAGCAGAAAATATTATTCATTTATTTACGTTGACGAATCTTGGAGCTCCCGCTGCTTTTAAATATTTTG
ATACAACAATTGATCGTAAACGATATACGTCTACAAAAGAAGTTTTAGATGCCACTCTTATCCATCAATCCATCACTGGTCTTTATGAAACACGCATTGATTTGAGTCAGCTAGGAGGTGACTGA
gam CTAATCAGCCCGGCATTTCGCGGGCGATATTTTCACAGCTATTTCAGGAGTTCAGCCATGAACGCTTATTACATTCAGGATCGTCTTGAGGCTCAGAGCTGGGCGCGTCACTACCAGCAGCTCGCCCGTGAAGAGAAAGAGGCAGAACTGGCAGACGACATGGAAAAAGGCCTGCCCCAGC
ACCTGTTTGAATCGCTATGCATCGATCATTTGCAACGCCACGGGGCCAGCAAAAAATCCATTACCCGTGCGTTTGATGACGATGTTGAGTTTCAGGAGCGCATGGCAGAACACATCCGGTACATGGTTGAAACCATTGCTCACCACCAGGTTGATATTGATTCAGAGGTATAA
beta ATGAGTACTGCACTCGCAACGCTGGCTGGGAAGCTGGCTGAACGTGTCGGCATGGATTCTGTCGACCCACAGGAACTGATCACCACTCTTCGCCAGACGGCATTTAAAGGTGATGCCAGCGATGCGCAGTTCATCGCATTACTGATCGTTGCCAACCAGTACGGCCTTAATCCGTGGACGA
AAGAAATTTACGCCTTTCCTGATAAGCAGAATGGCATCGTTCCGGTGGTGGGCGTTGATGGCTGGTCCCGCATCATCAATGAAAACCAGCAGTTTGATGGCATGGACTTTGAGCAGGACAATGAATCCTGTACATGCCGGATTTACCGCAAGGACCGTAATCATCCGATCTGCGTTACCGA
ATGGATGGATGAATGCCGCCGCGAACCATTCAAAACTCGCGAAGGCAGAGAAATCACGGGGCCGTGGCAGTCGCATCCCAAACGGATGTTACGTCATAAAGCCATGATTCAGTGTGCCCGTCTGGCCTTCGGATTTGCTGGTATCTATGACAAGGATGAAGCCGAGCGCATTGTCGAAAAT
ACTGCATACACTGCAGAACGTCAGCCGGAACGCGACATCACTCCGGTTAACGATGAAACCATGCAGGAGATTAACACTCTGCTGATCGCCCTGGATAAAACATGGGATGACGACTTATTGCCGCTCTGTTCCCAGATATTTCGCCGCGACATTCGTGCATCGTCAGAACTGACACAGGCCG
AAGCAGTAAAAGCTCTTGGATTCCTGAAACAGAAAGCCGCAGAGCAGAAGGTGGCAGCATGA
exo ATGACACCGGACATTATCCTGCAGCGTACCGGGATCGATGTGAGAGCTGTCGAACAGGGGGAAGATGCGTGGCACAAATTACGGCTCGGCGTCATCACCGCTTCAGAAGTTCACAACGTGATAGCAAAACCCCGCTCCGGAAAGAAGTGGCCTGACATGAAAATGTCCTACTTCCACACCC
TGCTTGCTGAGGTTTGCACCGGTGTGGCTCCGGAAGTTAACGCTAAAGCACTGGCCTGGGGAAAACAGTACGAGAACGACGCCAGAACCCTGTTTGAATTTACTTCCGGCGTGAATGTTACTGAATCCCCGATCATCTATCGCGACGAAAGTATGCGTACCGCCTGCTCTCCCGATGGTTT
ATGCAGTGACGGCAACGGCCTTGAACTGAAATGCCCGTTTACCTCCCGGGATTTCATGAAGTTCCGGCTCGGTGGTTTCGAGGCCATAAAGTCAGCTTACATGGCCCAGGTGCAGTACAGCATGTGGGTGACGCGAAAAAATGCCTGGTACTTTGCCAACTATGACCCGCGTATGAAGCGT
GAAGGCCTGCATTATGTCGTGATTGAGCGGGATGAAAAGTACATGGCGAGTTTTGACGAGATCGTGCCGGAGTTCATCGAAAAAATGGACGAGGCACTGGCTGAAATTGGTTTTGTATTTGGGGAGCAATGGCGATGA
hsv(tk) ATGGCGAGCTATCCGTGTCACCAGCATGCATCTGCTTTCGATCAGGCAGCGCGCAGCCGTGGTCATTCTAATCGTCGTACCGCACTGCGTCCGCGTCGTCAGCAGGAGGCCACTGAGGTTCGTCTGGAGCAAAAGATGCCGACCCTGTTACGCGTATACATTGATGGGCCGCATGGTATGG
GTAAAACCACCACGACCCAATTACTGGTTGCGCTGGGCAGCCGTGATGATATTGTTTATGTGCCTGAACCGATGACGTATTGGCAGGTGCTGGGCGCGAGTGAAACTATTGCTAATATCTATACGACCCAGCATCGTCTGGACCAAGGGGAAATCAGCGCCGGTGATGCAGCCGTAGTGAT
GACCAGTGCGCAAATCACGATGGGTATGCCTTACGCAGTAACCGATGCGGTTCTGGCGCCGCATATTGGTGGTGAAGCCGGCAGTAGCCATGCGCCGCCGCCTGCCCTGACCCTGATTTTTGATCGTCACCCGATTGCGGCTCTGCTGTGCTATCCTGCTGCACGTTATCTGATGGGTTCT
ATGACCCCACAGGCCGTCCTGGCATTCGTTGCACTGATTCCGCCTACTCTGCCTGGGACCAATATCGTGCTGGGGGCGCTGCCAGAAGATCGTCATATCGACCGTCTGGCGAAACGTCAACGTCCTGGTGAACGCCTGGATCTGGCGATGCTGGCAGCGATTCGTCGTGTATATGGCCTGC
TGGCGAACACTGTCCGTTACCTGCAAGGCGGTGGCAGTTGGCGTGAAGATTGGGGTCAACTGAGCGGTACGGCAGTTCCTCCGCAGGGTGCGGAACCTCAGTCTAACGCAGGTCCGCGTCCGCACATTGGTGATACCCTGTTCACCCTGTTCCGTGCGCCGGAGCTGCTGGCACCAAATGG
GGATCTGTACAATGTTTTCGCGTGGGCGCTGGATGTTCTGGCTAAGCGTCTGCGCCCGATGCATGTTTTTATTCTGGATTATGATCAAAGCCCAGCAGGCTGTCGTGATGCGCTGCTTCAACTGACTAGCGGCATGGTGCAAACGCATGTGACGACGCCTGGGAGTATCCCGACCATCTGT
GATCTTGCCCGTACCTTCGCACGTGAAATGGGTGAAGCGAATTAA
kanR ATGAGCCATATTCAACGGGAAACGTCTTGCTCTAGGCCGCGATTAAATTCCAACATGGATGCTGATTTATATGGGTATAAATGGGCTCGCGATAATGTCGGGCAATCAGGTGCGACAATCTATCGATTGTATGGGAAGCCCGATGCGCCAGAGTTGTTTCTGAAACATGGCAAAGGTAGCG
TTGCCAATGATGTTACAGATGAGATGGTCAGACTAAACTGGCTGACGGAATTTATGCCTCTTCCGACCATCAAGCATTTTATCCGTACTCCTGATGATGCATGGTTACTCACCACTGCGATCCCCGGGAAAACAGCATTCCAGGTATTAGAAGAATATCCTGATTCAGGTGAAAATATTGT
TGATGCGCTGGCAGTGTTCCTGCGCCGGTTGCATTCGATTCCTGTTTGTAATTGTCCTTTTAACAGCGACCGCGTATTTCGTCTCGCTCAGGCGCAATCACGAATGAATAACGGTTTGGTTGATGCGAGTGATTTTGATGACGAGCGTAATGGCTGGCCTGTTGAACAAGTCTGGAAAGAA
ATGCATAAACTTTTGCCATTCTCACCGGATTCAGTCGTCACTCATGGTGATTTCTCACTTGATAACCTTATTTTTGACGAGGGGAAATTAATAGGTTGTATTGATGTTGGACGAGTCGGAATCGCAGACCGATACCAGGATCTTGCCATCCTATGGAACTGCCTCGGTGAGTTTTCTCCTT
CATTACAGAAACGGCTTTTTCAAAAATATGGTATTGATAATCCTGATATGAATAAATTGCAGTTTCATTTGATGCTCGATGAGTTTTTCTAA
ampR ATGAGTATTCAACATTTCCGTGTCGCCCTTATTCCCTTTTTTGCGGCATTTTGCCTTCCTGTTTTTGCTCACCCAGAAACGCTGGTGAAAGTAAAAGATGCTGAAGATCAGTTGGGTGCACGAGTGGGTTATATCGAACTGGATCTCAACAGCGGTAAGATCCTTGAGAGTTTTCGCCCCG
AAGAACGTTTTCCAATGATGAGCACTTTTAAAGTTCTGCTATGTGGCGCGGTATTATCCCGTATTGACGCCGGGCAAGAGCAACTCGGTCGCCGCATACACTATTCTCAGAATGACTTGGTTGAGTACTCACCAGTCACAGAAAAGCATCTTACGGATGGCATGACAGTAAGAGAATTATG
CAGTGCTGCCATAACCATGAGTGATAACACTGCGGCCAACTTACTTCTGACAACGATCGGAGGACCGAAGGAGCTAACCGCTTTTTTGCACAACATGGGGGATCATGTAACTCGCCTTGATCGTTGGGAACCGGAGCTGAATGAAGCCATACCAAACGACGAGCGTGACACCACGATGCCT
GTAGCAATGGCAACAACGTTGCGCAAACTATTAACTGGCGAACTACTTACTCTAGCTTCCCGGCAACAATTAATAGACTGGATGGAGGCGGATAAAGTTGCAGGACCACTTCTGCGCTCGGCCCTTCCGGCTGGCTGGTTTATTGCTGATAAATCTGGAGCCGGTGAGCGTGGTTCTCGCG
GTATCATTGCAGCACTGGGGCCAGATGGTAAGCCCTCCCGTATCGTAGTTATCTACACGACGGGGAGTCAGGCAACTATGGATGAACGAAATAGACAGATCGCTGAGATAGGTGCCTCACTGATTAAGCATTGGTAA
tetA ATGAAATCTAACAATGCGCTCATCGTCATCCTCGGCACCGTCACCCTGGATGCTGTAGGCATAGGCTTGGTTATGCCGGTACTGCCGGGCCTCTTGCGGGATATCGTCCATTCCGACAGCATCGCCAGTCACTATGGCGTGCTGCTAGCGCTATATGCGTTGATGCAATTTCTATGCGCAC
CCGTTCTCGGAGCACTGTCCGACCGCTTTGGCCGCCGCCCAGTCCTGCTCGCTTCGCTACTTGGAGCCACTATCGACTACGCGATCATGGCGACCACACCCGTCCTGTGGATTCTCTACGCCGGACGCATCGTGGCCGGCATCACCGGCGCCACAGGTGCGGTTGCTGGCGCCTATATCGC
CGACATCACCGATGGGGAAGATCGGGCTCGCCACTTCGGGCTCATGAGCGCTTGTTTCGGCGTGGGTATGGTGGCAGGCCCCGTGGCCGGGGGACTGTTGGGCGCCATCTCCCTGCACGCACCATTCCTTGCGGCGGCGGTGCTCAACGGCCTCAACCTACTACTGGGCTGCTTCCTAATG
CAGGAGTCGCATAAGGGAGAGCGCCGTCCGATGCCCTTGAGAGCCTTCAACCCAGTCAGCTCCTTCCGGTGGGCGCGGGGCATGACCATTGTGGCCGCACTTATGACTGTCTTCTTTATCATGCAACTCGTAGGACAGGTGCCGGCAGCGCTCTGGGTCATTTTCGGCGAGGACCGCTTTC
GCTGGAGCGCGACGATGATCGGCCTGTCGCTTGCGGTATTCGGAATCTTGCACGCCCTCGCTCAAGCCTTCGTCACTGGTCCCGCCACCAAACGTTTCGGCGAGAAGCAGGCCATTATCGCCGGCATGGCGGCCGACGCGCTGGGCTACGTCTTGCTGGCGTTCGCGACGCGAGGCTGGAT
GGCCTTCCCCATTATGATTCTTCTCGCTTCCGGCGGCATCGGGATGCCCGCGTTGCAGGCCATGCTGTCCAGGCAGGTAGATGACGACCATCAGGGACAGCTTCAAGGATCGCTCGCGGCTCTTACCAGCCTAACTTCGATCACTGGACCGCTGATCGTCACGGCGATTTATGCCGCCTCG
GCGAGCACATGGAACGGGTTGGCATGGATTGTAGGCGCCGCCCTATACCTTGTCTGCCTCCCCGCGTTGCGTCGCGGTGCATGGAGCCGGGCCACCTCGACCTGA
gmR ATGTTACGCAGCAGCAACGATGTTACGCAGCAGGGCAGTCGCCCTAAAACAAAGTTAGGTGGCTCAAGTATGGGCATCATTCGCACATGTAGGCTCGGCCCTGACCAAGTCAAATCCATGCGGACTGCTCTTGATCTTTTCGGTCGTGAGTTCGGAGACGTAGCCACCTACTCCCAACATC
AGCCGGACTCCGATTACCTCGGGAACTTGCTCCGTAGTAAGACATTCATCGCGCTTGCTGCCTTCGACCAAGAAGCGGTTGTTGGCGCTCTCGCGGCTTACGTTCTGCCCAAGTTTGAGCAGCCGCGTAGTGAGATCTATATCTATGATCTCGCAGTCTCCGGCGAGCACCGGAGGCAGGG
CATTGCCACCGCGCTCATCAATCTCCTCAAGCATGAGGCCAACGCGCTTGGTGCTTATGTGATCTACGTGCAAGCAGATTACGGTGACGATCCCGCAGTGGCTCTCTATACAAAGTTGGGCATACGGGAAGAAGTGATGCACTTTGATATCGACCCAAGTACCGCCACCTAA
specR ATGAGGGAAGCGGTGATCGCCGAAGTATCGACTCAACTATCAGAGGTAGTTGGCGTCATCGAGCGCCATCTCGAACCGACGTTGCTGGCCGTACATTTGTACGGCTCCGCAGTGGATGGCGGCCTGAAGCCACACAGTGATATTGATTTGCTGGTTACGGTGACCGTAAGGCTTGATGAAA
CAACGCGGCGAGCTTTGATCAACGACCTTTTGGAAACTTCGGCTTCCCCTGGAGAGAGCGAGATTCTCCGCGCTGTAGAAGTCACCATTGTTGTGCACGACGACATCATTCCGTGGCGTTATCCAGCTAAGCGCGAACTGCAATTTGGAGAATGGCAGCGCAATGACATTCTTGCAGGTAT
CTTCGAGCCAGCCACGATCGACATTGATCTGGCTATCTTGCTGACAAAAGCAAGAGAACATAGCGTTGCCTTGGTAGGTCCAGCGGCGGAGGAACTCTTTGATCCGGTTCCTGAACAGGATCTATTTGAGGCGCTAAATGAAACCTTAACGCTATGGAACTCGCCGCCCGACTGGGCTGGC
GATGAGCGAAATGTAGTGCTTACGTTGTCCCGCATTTGGTACAGCGCAGTAACCGGCAAAATCGCGCCGAAGGATGTCGCTGCCGACTGGGCAATGGAGCGCCTGCCGGCCCAGTATCAGCCCGTCATACTTGAAGCTAGACAGGCTTATCTTGGACAAGAAGAAGATCGCTTGGCCTCGC
GCACAGATCAGTTGGAAGAATTTGTCCACTACGTGAAAGGCGAGATCACCAAGGTAGTCGGCAAATAA
Origins
R6K TGATTCGCACGGGCCCATGGCTAATTCCCATGTCAGCCGTTAAGTGTTCCTGTGTCACTCAAAATTGCTTTGAGAGGCTCTAAGGGCTTCTCAGTGCGTTACATCCCTGGCTTGTTGTCCACAACCGTTAAACCTTAAAAGCTTTAAAAGCCTTATATATTCTTTTTTTTCTTATAAAACT
TAAAACCTTAGAGGCTATTTAAGTTGCTGATTTATATTAATTTTATTGTTCAAACATGAGAGCTTAGTACGTGAAACATGAGAGCTTAGTACGTTAGCCATGAGAGCTTAGTACGTTAGCCATGAGGGTTTAGTTCGTTAAACATGAGAGCTTAGTACGTTAAACATGAGAGCTTAGTACG
TGAAACATGAGAGCTTAGTACGTACTATCAACAGGTTGAACTGCTGATCTTCAGATCCTCTACGCCGGACGCATCGTGGCCGGATCTT
p15a GACCTCAGCGCTAGCGGAGTGTATACTGGCTTACTATGTTGGCACTGATGAGGGTGTCAGTGAAGTGCTTCATGTGGCAGGAGAAAAAAGGCTGCACCGGTGCGTCAGCAGAATATGTGATACAGGATATATTCCGCTTCCTCGCTCACTGACTCGCTACGCTCGGTCGTTCGACTGCGGC
GAGCGGAAATGGCTTACGAACGGGGCGGAGATTTCCTGGAAGATGCCAGGAAGATACTTAACAGGGAAGTGAGAGGGCCGCGGCAAAGCCGTTTTTCCATAGGCTCCGCCCCCCTGACAAGCATCACGAAATCTGACGCTCAAATCAGTGGTGGCGAAACCCGACAGGACTATAAAGATAC
CAGGCGTTTCCCCCTGGCGGCTCCCTCGTGCGCTCTCCTGTTCCTGCCTTTCGGTTTACCGGTGTCATTCCGCTGTTATGGCCGCGTTTGTCTCATTCCACGCCTGACACTCAGTTCCGGGTAGGCAGTTCGCTCCAAGCTGGACTGTATGCACGAACCCCCCGTTCAGTCCGACCGCTGC
GCCTTATCCGGTAACTATCGTCTTGAGTCCAACCCGGAAAGACATGCAAAAGCACCACTGGCAGCAGCCACTGGTAATTGATTTAGAGGAGTTAGTCTTGAAGTCATGCGCCGGTTAAGGCTAAACTGAAAGGACAAGTTTTGGTGACTGCGCTCCTCCAAGCCAGTTACCTCGGTTCAAA
GAGTTGGTAGCTCAGAGAACCTTCGAAAAACCGCCCTGCAAGGCGGTTTTTTCGTTTTCAGAGCAAGAGATTACGCGCAGACCAAAACGATCTCAAGAAGATCATCTTATTAA
pSC101 AGTAAGACGGGTAAGCCTGTTGATGATACCGCTGCCTTACTGGGTGCATTAGCCAGTCTGAATGACCTGTCACGGGATAATCCGAAGTGGTCAGACTGGAAAATCAGAGGGCAGGAACTGCTGAACAGCAAAAAGTCAGATAGCACCACATAGCAGACCCGCCATAAAACGCCCTGAGAAG
CCCGTGACGGGCTTTTCTTGTATTATGGGTAGTTTCCTTGCATGAATCCATAAAAGGCGCCTGTAGTGCCATTTACCCCCATTCACTGCCAGAGCCGTGAGCGCAGCGAACTGAATGTCACGAAAAAGACAGCGACTCAGGTGCCTGATGGTCGGAGACAAAAGGAATATTCAGCGATTTG
CCCGAGCTTGCGAGGGTGCTACTTAAGCCTTTAGGGTTTTAAGGTCTGTTTTGTAGAGGAGCAAACAGCGTTTGCGACATCCTTTTGTAATACTGCGGAACTGACTAAAGTAGTGAGTTATACACAGGGCTGGGATCTATTCTTTTTATCTTTTTTTATTCTTTCTTTATTCTATAAATTA
TAACCACTTGAATATAAACAAAAAAAACACACAAAGGTCTAGCGGAATTTACAGAGGGTCTAGCAGAATTTACAAGTTTTCCAGCAAAGGTCTAGCAGAATTTACAGATACCCACAACTCAAAGGAAAAGGACTAGTAATTATCATTGACTAGCCCATCTCAATTGGTATAGTGATTAAAA
TCACCTAGACCAATTGAGATGTATGTCTGAATTAGTTGTTTTCAAAGCAAATGAACTAGCGATTAGTCGCTATGACTTAACGGAGCATGAAACCAAGCTAATTTTATGCTGTGTGGCACTACTCAACCCCACGATTGAAAACCCTACAAGGAAAGAACGGACGGTATCGTTCACTTATAAC
CAATACGCTCAGATGATGAACATCAGTAGGGAAAATGCTTATGGTGTATTAGCTAAAGCAACCAGAGAGCTGATGACGAGAACTGTGGAAATCAGGAATCCTTTGGTTAAAGGCTTTGAGATTTTCCAGTGGACAAACTATGCCAAGTTCTCAAGCGAAAAATTAGAATTAGTTTTTAGTG
AAGAGATATTGCCTTATCTTTTCCAGTTAAAAAAATTCATAAAATATAATCTGGAACATGTTAAGTCTTTTGAAAACAAATACTCTATGAGGATTTATGAGTGGTTATTAAAAGAACTAACACAAAAGAAAACTCACAAGGCAAATATAGAGATTAGCCTTGATGAATTTAAGTTCATGTT
AATGCTTGAAAATAACTACCATGAGTTTAAAAGGCTTAACCAATGGGTTTTGAAACCAATAAGTAAAGATTTAAACACTTACAGCAATATGAAATTGGTGGTTGATAAGCGAGGCCGCCCGACTGATACGTTGATTTTCCAAGTTGAACTAGATAGACAAATGGATCTCGTAACCGAACTT
GAGAACAACCAGATAAAAATGAATGGTGACAAAATACCAACAACCATTACATCAGATTCCTACCTACATAACGGACTAAGAAAAACACTACACGATGCTTTAACTGCAAAAATTCAGCTCACCAGTTTTGAGGCAAAATTTTTGAGTGACATGCAAAGTAAGTATGATCTCAATGGTTCGT
TCTCATGGCTCACGCAAAAACAACGAACCACACTAGAGAACATACTGGCTAAATACGGAAGGATCTGAGGTTCTTATGGCTCTTGTATCTATCAGTGAAGCATCAAGACTAACAAACAAAAGTAGAACAACTGTTCACCGTTACATATCAAAGGGAAAACTGTCCATATGCACAGATGAAA
ACGGTGTAAAAAAGATAGATACATCAGAGCTTTTACGAGTTTTTGGTGCATTCAAAGCTGTTCACCATGAACAGATCGACAATGTAACAGATGAACAGCATGTAACACCTAATAGAACAGGTGAAACCAGTAAAACAAAGCAACTAGAACATGAAATTGAACACCTGAGACAACTTGTTAC
AGCTCAACAGTCACACATAGACAGCCTGAAACAGGCGATGCTGCTTATCGAATCAAAGCTGCCGACAACACGGGAGCCAGTGACGCCTCCCGTGGGGAAAAAATCATGGCAATTCTGGAAGAAATAGCGCTTTCAGCCGGCAAACCGGCTGAAGCCGGATCTGCGATTCTGATAACAAACT
AGCAACACCAGAACAGCCCGTTTGCGGGCAGCAAAACCCGTAC
pSC101(ts) AGTAAGACGGGTAAGCCTGTTGATGATACCGCTGCCTTACTGGGTGCATTAGCCAGTCTGAATGACCTGTCACGGGATAATCCGAAGTGGTCAGACTGGAAAATCAGAGGGCAGGAACTGCTGAACAGCAAAAAGTCAGATAGCACCACATAGCAGACCCGCCATAAAACGCCCTGAGAAG
CCCGTGACGGGCTTTTCTTGTATTATGGGTAGTTTCCTTGCATGAATCCATAAAAGGCGCCTGTAGTGCCATTTACCCCCATTCACTGCCAGAGCCGTGAGCGCAGCGAACTGAATGTCACGAAAAAGACAGCGACTCAGGTGCCTGATGGTCGGAGACAAAAGGAATATTCAGCGATTTG
CCCGAGCTTGCGAGGGTGCTACTTAAGCCTTTAGGGTTTTAAGGTCTGTTTTGTAGAGGAGCAAACAGCGTTTGCGACATCCTTTTGTAATACTGCGGAACTGACTAAAGTAGTGAGTTATACACAGGGCTGGGATCTATTCTTTTTATCTTTTTTTATTCTTTCTTTATTCTATAAATTA
TAACCACTTGAATATAAACAAAAAAAACACACAAAGGTCTAGCGGAATTTACAGAGGGTCTAGCAGAATTTACAAGTTTTCCAGCAAAGGTCTAGCAGAATTTACAGATACCCACAACTCAAAGGAAAAGGACTAGTAATTATCATTGACTAGCCCATCTCAATTGGTATAGTGATTAAAA
TCACCTAGACCAATTGAGATGTATGTCTGAATTAGTTGTTTTCAAAGCAAATGAACTAGCGATTAGTCGCTATGACTTAACGGAGCATGAAACCAAGCTAATTTTATGCTGTGTGGCACTACTCAACCCCACGATTGAAAACCCTACAAGGAAAGAACGGACGGTATCGTTCACTTATAAC
CAATACGtTCAGATGATGAACATCAGTAGGGAAAATGCTTATGGTGTATTAGCTAAAGCAACCAGAGAGCTGATGACGAGAACTGTGGAAATCAGGAATCCTTTGGTTAAAGGCTTTGAGATTTTCCAGTGGACAAACTATGCCAAGTTCTCAAGCGAAAAATTAGAATTAGTTTTTAGTG
AAGAGATATTGCCTTATCTTTTCCAGTTAAAAAAATTCATAAAATATAATCTGGAACATGTTAAGTCTTTTGAAAACAAATACTCTATGAGGATTTATGAGTGGTTATTAAAAGAACTAACACAAAAGAAAACTCACAAGGCAAATATAGAGATTAGCCTTGATGAATTTAAGTTCATGTT
AATGCTTGAAAATAACTACCATGAGTTTAAAAGGCTTAACCAATGGGTTTTGAAACCAATAAGTAAAGATTTAAACACTTACAGCAATATGAAATTGGTGGTTGATAAGCGAGGCCGCCCGACTGATACGTTGATTTTCCAAGTTGAACTAGATAGACAAATGGATCTCGTAACCGAACTT
GAGAACAACCAGATAAAAATGAATGGTGACAAAATACCAACAACCATTACATCAGATTCCTACCTACATAACGGACTAAGAAAAACACTACACGATGCTTTAACTGCAAAAATTCAGCTCACCAGTTTTGAGGCAAAATTTTTGAGTGACATGCAAAGTAAGTATGATCTCAATGGTTCGT
TCTCATGGCTCACGCAAAAACAACGAACCACACTAGAGAACATACTGGCTAAATACGGAAGGATCTGAGGTTCTTATGGCTCTTG
colE1 TTTCCACAGGCTCCGCCCCCCTGACGAGCATCACAAAAATCGACGCTCAAGTCAGAGGTGGCGAAACCCGACAGGACTATAAAGATACCAGGCGTTTCCCCCTGGAAGCTCCCTCGTGCGCTCTCCTGTTCCGACCCTGCCGCTTACCGGATACCTGTCCGCCTTTCTCCCTTCGGGAAGC
GTGGCGCTTTCTCATAGCTCACGCTGTAGGTATCTCAGTTCGGTGTAGGTCGTTCGCTCCAAGCTGGGCTGTGTGCACGAACCCCCCGTTCAGCCCGACCGCTGCGCCTTATCCGGTAACTATCGTCTTGAGTCCAACCCGGTAAGACACGACTTATCGCCACTGGCAGCAGCCACTGGTA
ACAGGATTAGCAGAGCGAGGTATGTAGGCGGTGCTACAGAGTTCTTGAAGTGGTGGCCTAACTACGGCTACACTAGAAGAACAGTATTTGGTATCTGCGCTCTGCTGAAGCCAGTTACCTTCGGAAAAAGAGTTGGTAGCTCTTGATCCGGCAAACAAACCACCGCTGGTAGCGGTGGTTT
TTTTGTTTGCAAGCAGCAGATTACGCGCAGAAAAAAAGGATCTCAA
Miscellaneous parts
attP2 GCTCATGTATGTGTCTACGCGAGATTCTCGCCCGAGAACTTCTGCAAGGCACTGCTCTTGGCT
attP7 GTGTTATAAACCTGTGTGAGAGTTAAGTTTACATGCCTAACCTTAACTTTTACGCAGGTTCAGCTT
attP5 CCCTAATACGCAAGTCGATAACTCTCCTGGGAGCGTTGACAACTTGCGCACCCTGATCTG
oriT AGCTTATCGGCCAGCCTCGCAGAGCAGGATTCCCGTTGAGCACCGCCAGGTGCGAATAAGGGACAGTGAAGAAGGAACACCCGCTCGCGGGTGGGCCTACTTCACCTATCCTGCCCGGCTGACGCCGTTGGATACACCAAGGAAAGTCTACACGAACCCTTTGGCAAAATCCTGTATATCG
TGCGAAAAAGGATGGATATACCGAAAAAATCGCTATAATGACCCCGAAGCAGGGTTATGCAGCGGAAAGTATACCTTAA
Gatesa
JR1-3 AGGGGTCAGTTGATGTGCTTTCAACTCTGATGAGTCAGTGATGACGAAACCCCCTCTACAAATAATTTTGTTTAAAACATCACACGTTAGCCTCTACATGAGCACAAAAAAGAAACCATTAACACAAGAGCAGCTTGAGGACGCACGTCGCCTTAAAGCAATTTATGAAAAAAAGAAAAAT
GAACTTGGCTTATCCCAGGAATCTGTCGCAGACAAGATGGGGATGGGGCAGTCAGGCGTTGGTGCTTTATTTAATGGCATCAATGCATTAAATGCTTATAACGCCGCATTGCTTGCAAAAATTCTCAAAGTTAGCGTTGAAGAATTTAGCCCTTCAATCGCCAGAGAAATCTACGAGATGT
ATGAAGCGGTTAGTATGCAGCCGTCACTTAGAAGTGAGTATGAGTACCCTGTTTTTTCTCATGTTCAGGCAGGGATGTTCTCACCTGAGCTTAGAACCTTTACCAAAGGTGATGCGGAGAGATGGGTAAGCACAACCAAAAAAGCCAGTGATTCTGCATTCTGGCTTGAGGTTGAAGGTAA
TTCCATGACCGCACCAACAGGCTCCAAGCCAAGCTTTCCTGACGGAATGTTAATTCTCGTTGACCCTGAGCAGGCTGTTGAGCCAGGTGATTTCTGCATAGCCAGACTTGGGGGTGATGAGTTTACCTTCAAGAAACTGATCAGGGATAGCGGTCAGGTGTTTTTACAACCACTAAACCCA
CAGTACCCAATGATCCCATGCAATGAGAGTTGTTCCGTTGTGGGGAAAGTTATCGCTAGTCAGTGGCCTGAAGAGACGTTTGGCTGAGCAGACAAAAAAAATGGCGCACAATGTGCGCCATTTTTCACTTCACAGGTACTATTGTTTTGAATTGAAAAGGGCGCTTCGGCGCCCTTTTTGC
ATTTGTTGACGGCATATATTTGTATATCGAAGCGCCCTGATGGGCGCTTTTTTTATTTAATCGATAACCAGA
JR1-4 aggggtcagttgatgtgctttcaactctgatgagtcagtgatgacgaaaccccctctacaaataattttgtttaaAACATCCCTCGTTAGCCTCTTCatgagcacaaaaaagaaaccattaacacaagagcagcttgaggacgcacgtcgccttaaagcaatttatgaaaaaaagaaaaat
gaacttggcttatcccaggaatctgtcgcagacaagatggggatggggcagtcaggcgttggtgctttatttaatggcatcaatgcattaaatgcttataacgccgcattgcttgcaaaaattctcaaagttagcgttgaagaatttagcccttcaatcgccagagaaatctacgagatgt
atgaagcggttagtatgcagccgtcacttagaagtgagtatgagtaccctgttttttctcatgttcaggcagggatgttctcacctgagcttagaacctttaccaaaggtgatgcggagagatgggtaagcacaaccaaaaaagccagtgattctgcattctggcttgaggttgaaggtaa
ttccatgaccgcaccaacaggctccaagccaagctttcctgacggaatgttaattctcgttgaccctgagcaggctgttgagccaggtgatttctgcatagccagacttgggggtgatgagtttaccttcaagaaactgatcagggatagcggtcaggtgtttttacaaccactaaaccca
cagtacccaatgatcccatgcaatgagagttgttccgttgtggggaaagttatcgctagtcagtggcctgaagagacgtttggcTGAGCAGACAAAAAAAATGGCGCACAATGTGCGCCATTTTTCACTTCACAGGTACTATTGTTTTGAATTGAAAAGGGCGCTTCGGCGCCCTTTTTGC
ATTTGTTGACGGCATATATTTGTATATCGAAGCGCCCTGATGGGCGCTTTTTTTATTTAATCGATAACCAGA
JR1-1 AGCGGTCAACGCATGTGCTTTGCGTTCTGATGAGACAGTGATGTCGAAACCGCCTCTACAAATAATTTTGTTTAACAGGTTTTGAGGCGTGTATTGGCAGGCTACTAGatgagcacaaaaaagaaaccattaacacaagagcagcttgaggacgcacgtcgccttaaagcaatttatgaaa
aaaagaaaaatgaacttggcttatcccaggaatctgtcgcagacaagatggggatggggcagtcaggcgttggtgctttatttaatggcatcaatgcattaaatgcttataacgccgcattgcttgcaaaaattctcaaagttagcgttgaagaatttagcccttcaatcgccagagaaat
ctacgagatgtatgaagcggttagtatgcagccgtcacttagaagtgagtatgagtaccctgttttttctcatgttcaggcagggatgttctcacctgagcttagaacctttaccaaaggtgatgcggagagatgggtaagcacaaccaaaaaagccagtgattctgcattctggcttgag
gttgaaggtaattccatgaccgcaccaacaggctccaagccaagctttcctgacggaatgttaattctcgttgaccctgagcaggctgttgagccaggtgatttctgcatagccagacttgggggtgatgagtttaccttcaagaaactgatcagggatagcggtcaggtgtttttacaac
cactaaacccacagtacccaatgatcccatgcaatgagagttgttccgttgtggggaaagttatcgctagtcagtggcctgaagagacgtttggcTGAggaaacacagAAAAAAGCCCGCACCTGACAGTGCGGGCTTTTTTTTTcgaccaaagg
JR1-2 AGCGGTCAACGCATGTGCTTTGCGTTCTGATGAGACAGTGATGTCGAAACCGCCTCTACAAATAATTTTGTTTAACAGGTTTTGAGCCGTGTATCGTCAGGCTACTAGatgagcacaaaaaagaaaccattaacacaagagcagcttgaggacgcacgtcgccttaaagcaatttatgaaa
aaaagaaaaatgaacttggcttatcccaggaatctgtcgcagacaagatggggatggggcagtcaggcgttggtgctttatttaatggcatcaatgcattaaatgcttataacgccgcattgcttgcaaaaattctcaaagttagcgttgaagaatttagcccttcaatcgccagagaaat
ctacgagatgtatgaagcggttagtatgcagccgtcacttagaagtgagtatgagtaccctgttttttctcatgttcaggcagggatgttctcacctgagcttagaacctttaccaaaggtgatgcggagagatgggtaagcacaaccaaaaaagccagtgattctgcattctggcttgag
91

## Page 93

gttgaaggtaattccatgaccgcaccaacaggctccaagccaagctttcctgacggaatgttaattctcgttgaccctgagcaggctgttgagccaggtgatttctgcatagccagacttgggggtgatgagtttaccttcaagaaactgatcagggatagcggtcaggtgtttttacaac
cactaaacccacagtacccaatgatcccatgcaatgagagttgttccgttgtggggaaagttatcgctagtcagtggcctgaagagacgtttggcTGAggaaacacagAAAAAAGCCCGCACCTGACAGTGCGGGCTTTTTTTTTcgaccaaagg
JR2-1 AGTTGTCAGCCACTGTGCTTGTGGCTCTGATGAGACGGTGACGTCGAAACAACCTCTACAAATAATTTTGTTTAAGACTTTTAGCTAAAGGAATGATTGATGGGAGAGCGTATCCGTGCGCGCCGTAAAAAATTAAAAATCCGCCAGGCAGCGTTAGGCAAGATGGTCGGTGTTTCGAATG
TAGCGATCTCTCAGTGGGAGCGTAGCGAAACTGAACCGAATGGAGAAAATTTATTGGCTTTATCTAAGGCACTGCAGTGTAGTCCGGACTACTTGTTGAAAGGTGATCTGAGTCAAACAAACGTCGCGTACCATTCTCGCCATGAACCACGTGGCTCTTATCCTCTGATTAGCTGGGTGTC
TGCGGGGCAGTGGATGGAGGCGGTCGAACCGTATCACAAGCGTGCAATCGAGAATTGGCATGATACGACTGTAGACTGTAGCGAGGATTCGTTCTGGTTGGATGTTCAAGGGGATAGCATGACCGCACCCGCCGGATTAAGCATCCCCGAAGGCATGATTATTTTGGTCGATCCGGAAGTG
GAGCCTCGCAACGGCAAACTTGTCGTGGCTAAGTTGGAAGGCGAGAATGAGGCGACGTTTAAGAAACTTGTCATGGATGCCGGACGTAAGTTTTTGAAACCCTTAAATCCGCAATATCCGATGATCGAGATCAATGGAAACTGCAAAATTATCGGTGTAGTAGTTGATGCCAAGCTGGCTA
ACTTACCGTAGTAGAGATCAAGCCTTAACGAACTAAGACCCCCGCACCGAAAGGTCCGGGGGTTTTTTTTGACCTTAAAAACATAACCGAGGAGCAGACA
JR2-2 A T G A T G T C G G T A C T A C G T C C C T A C C A T G G T T G G G C G T A T G G C T G G T G A C G T C C G T A G A A A T C G T A G G A A A C C G C G G T A G A A T C G G G T A C G G A A A A A A A C T A T A T C A C T T T C G T G A C C T A T A T A A T T A C A T T A T A T G T G G C T A T C T T A G A CA G G T T T G C T G A G G G T A C T C T G A G G A T C C T G A T C C T T T T G T T G T G G A A A A A A T G G G G T G G A A G T A C G T C G G A T G A T T C C A C A G A T C G A C A G A C C G G C T C C GT G A C A G A T A A A C A C T A T T A T A C A T A C A G T C C C C A G T C G C A A A G C G C C A A C G G C T G G T G T C A T G C G T C T A A A T G C A C T T G C G T T G C A G T G T T A G G T C T T T G C G G G A T A G T T G C
TGCGGGGCAGTGGATGGAGGCGGTCGAACCGTATCACAAGCGTGCAATCGAGAATTGGCATGATACGACTGTAGACTGTAGCGAGGATTCGTTCTGGTTGGATGTTCAAGGGGATAGCATGACCGCACCCGCCGGATTAAGCATCCCCGAAGGCATGATTATTTTGGTCGATCCGGAAGTG
GAGCCTCGCAACGGCAAACTTGTCGTGGCTAAGTTGGAAGGCGAGAATGAGGCGACGTTTAAGAAACTTGTCATGGATGCCGGACGTAAGTTTTTGAAACCCTTAAATCCGCAATATCCGATGATCGAGATCAATGGAAACTGCAAAATTATCGGTGTAGTAGTTGATGCCAAGCTGGCTA
ACTTACCGTAGTAGAGATCAAGCCTTAACGAACTAAGACCCCCGCACCGAAAGGTCCGGGGGTTTTTTTTGACCTTAAAAACATAACCGAGGAGCAGACA
JR3-1 AGCTGTCAAGGCGTGTGCTTCGCCTTCTGATGAGCCCGTGAGGGCGAAACAGCCTCTACAAATAATTTTGTTTAAGCTGGTACTGCTCGAGTATCTTATGAAGACTGACACATCAAATCGCTTAAAGCAGATCATGGCTGAGCGCAACCTTAAACAAGTGGATATCCTGAATCTTAGCATC
CCTTTTCAAAAAAAATTCGGGATCAAATTGAGCAAGTCCACCCTTTCGCAATACGTCAACTCGGTACAATCCCCAGACCAGAACCGTATTTACCTGTTAGCCAAGACCTTGGGGGTAAGTGAAGCATGGTTGATGGGATTCGACGTTCCAATGGTGGAATCCTCGAAGATTGAGAATGATT
CAGAGAACATTGAGGAGACGATCACCGTCATGAAGAAGCTGGAAGAGCCGCGTCAGAAAGTGGTCTTGGATACAGCAAAAATTCAGTTAAAGGAGCAGGATGAACAGAATAAGGTAAAGCAGATCGAGGACTATCGCTTATCCGACGAATATTTGGAGGAGCAGATCAGCAAGGCGTCGGC
TTACGGAGGGGGGCAACTTAACGATAATGATAAGGAATTTTTCAAACGTCTGCTGAAAAACACCCTTAAGGAGAAAATTGACAAAGGCGATCTTTGAGTAATCGTTAATCCGCAAATAACGTAAAAACCCGCTTCGGCGGGTTTTTTTATGGGGGGAGTTTAGGGAAAGAGCATTTGTCA
JR3-2 AGCTGTCAAGGCGTGTGCTTCGCCTTCTGATGAGCCCGTGAGGGCGAAACAGCCTCTACAAATAATTTTGTTTAAGAGCGATACGCGTCTACTGAGTTTATGAAGACTGACACATCAAATCGCTTAAAGCAGATCATGGCTGAGCGCAACCTTAAACAAGTGGATATCCTGAATCTTAGCA
TCCCTTTTCAAAAAAAATTCGGGATCAAATTGAGCAAGTCCACCCTTTCGCAATACGTCAACTCGGTACAATCCCCAGACCAGAACCGTATTTACCTGTTAGCCAAGACCTTGGGGGTAAGTGAAGCATGGTTGATGGGATTCGACGTTCCAATGGTGGAATCCTCGAAGATTGAGAATGA
TTCAGAGAACATTGAGGAGACGATCACCGTCATGAAGAAGCTGGAAGAGCCGCGTCAGAAAGTGGTCTTGGATACAGCAAAAATTCAGTTAAAGGAGCAGGATGAACAGAATAAGGTAAAGCAGATCGAGGACTATCGCTTATCCGACGAATATTTGGAGGAGCAGATCAGCAAGGCGTCG
GCTTACGGAGGGGGGCAACTTAACGATAATGATAAGGAATTTTTCAAACGTCTGCTGAAAAACACCCTTAAGGAGAAAATTGACAAAGGCGATCTTTGAGTAATCGTTAATCCGCAAATAACGTAAAAACCCGCTTCGGCGGGTTTTTTTATGGGGGGAGTTTAGGGAAAGAGCATTTGTC
A
JR4-1 agggtgtctcaaggtgcgtaccttgactgatgagtccgaaaggacgaaacacccctctacaaataattttgtttaaTATTTTTAATAAATAGGGTTATGAAGAAGATTCGCCTTCCCGAAATGATTGACTACTTCCGTAAGGAAAACGGCTGGACTATGAAAGAGTTTGGTGAAAAATTAG
GGAAGAGTGAGAGCGCTATTAGCAAGTGGATCAAGGGGGTACGCTCCCCTATGGTAGAGGATTTTGACAAGATGGTGAATTTATTTAACACTGACCCAGAAACCCTGATGTATGGTGCGTCAGATTTATCTACGACGTTGAGCGAAATCAATAAGATTTCGAGCCAACTTGAGGAACCGCG
CCAGAAGGTTGTACTGAATACGGCAAATAATCAGCTTGACGAACAAAATCAGGAAAAGAAAAAGGAATCTAAAGTCATCCCTATTAACAAAATCCCAGATGACTTACCACCCTACATTAGTCGCAAAATTCTGGAAAATTTTGTAATGCCGACTAACACTATGGAATACGAAGCTGATGAA
GATATGGTGGACGTACCCATCCTTGGGCGCATCGCGGCGGGCCTTCCGCTTGACGCGGTAGAAAACTTTGATGGAACGCGCCCAGTCCCTGCACATTTCCTTTCGAGTGCCCGTGATTACTATTGGCTTATGGTGGACGGCCATTCTATGGAACCTAAGATTCCGTACGGAGCATACGTCT
TGATCGAAGCCGTCCCCGATGTGAGCGATGGGACCATTGGTGCCGTCTTATTCCATGATGATTGTCAGGCGACGCTGAAAAAGGTATATCACGAGATCGACTGTTTGCGCTTAGTCTCAATTAACAAAGAATTTAAGGACCAATTCGCCACGCAAGATAATCCAGCTGCAGTGATTGGTCA
AGCAGTTAAGGTTGAAATCGACTTGTAATTCAGCCAAAAAACTTAAGACCGCCGGTCTTGTCCACTACCTTGCAGTAATGCGGTGGACAGGATCGGCGGTTTTCTTTTCTCTTCTCAA
JR4-2 agggtgtctcaaggtgcgtaccttgactgatgagtccgaaaggacgaaacacccctctacaaataattttgtttaaTTCATCACTTCGCCGTTGATCGATGAAGAAGATTCGCCTTCCCGAAATGATTGACTACTTCCGTAAGGAAAACGGCTGGACTATGAAAGAGTTTGGTGAAAAATT
AGGGAAGAGTGAGAGCGCTATTAGCAAGTGGATCAAGGGGGTACGCTCCCCTATGGTAGAGGATTTTGACAAGATGGTGAATTTATTTAACACTGACCCAGAAACCCTGATGTATGGTGCGTCAGATTTATCTACGACGTTGAGCGAAATCAATAAGATTTCGAGCCAACTTGAGGAACCG
CGCCAGAAGGTTGTACTGAATACGGCAAATAATCAGCTTGACGAACAAAATCAGGAAAAGAAAAAGGAATCTAAAGTCATCCCTATTAACAAAATCCCAGATGACTTACCACCCTACATTAGTCGCAAAATTCTGGAAAATTTTGTAATGCCGACTAACACTATGGAATACGAAGCTGATG
AAGATATGGTGGACGTACCCATCCTTGGGCGCATCGCGGCGGGCCTTCCGCTTGACGCGGTAGAAAACTTTGATGGAACGCGCCCAGTCCCTGCACATTTCCTTTCGAGTGCCCGTGATTACTATTGGCTTATGGTGGACGGCCATTCTATGGAACCTAAGATTCCGTACGGAGCATACGT
CTTGATCGAAGCCGTCCCCGATGTGAGCGATGGGACCATTGGTGCCGTCTTATTCCATGATGATTGTCAGGCGACGCTGAAAAAGGTATATCACGAGATCGACTGTTTGCGCTTAGTCTCAATTAACAAAGAATTTAAGGACCAATTCGCCACGCAAGATAATCCAGCTGCAGTGATTGGT
CAAGCAGTTAAGGTTGAAATCGACTTGTAATTCAGCCAAAAAACTTAAGACCGCCGGTCTTGTCCACTACCTTGCAGTAATGCGGTGGACAGGATCGGCGGTTTTCTTTTCTCTTCTCAA
JR5-1 agccccatagggtggtgtgtaccacccctgatgagtccaaaaggacgaaatggggcctctacaaataattttgtttaaAGAATATTATTGAAGATAATAGGAATGGTTATCGAACAAATCAACAAGTACGTTGGAAGCAAGATTAAGGATTATCGTAAATCATTTGGACTTTCCCAGGAAG
AATTGGCTAAAAAAATTGGAGTCGGCAAAACCACTATCTCTAATTATGAAGTAGGGATCCGCTCACCAAAAAAGCCTCAGCTTATTAAATTATCCGAGGTGTTCGATGTAGCAATTGATGATTTTTTTCCTCAGACTGATAGTACACGCATGAACGTGTCTAGCATCCTGTCCGAAATCAA
CAAGATTTCCTCCCAGCTTGAAGAACCGCGCCAAAAGATCGTGCTTAATACCGCTACCAACCAACTTGATGAGCAGAATCAAGAAAAGAAAAAGGAAAGTAAGGTCATTCCTATCAATAAGATCCCTGACGATCTTCCACCTTACATTTCCCGCAAAATTTTAGAGAATTTTATTATGCCT
TCCAATACGATGGAATATGAACCCGACGAGGACATGGTAGACGTTCCGATTTTGGGGCGTATTGCCGCCGGGTTACCACTGGATGCGGTCGAAAACTTCGATGGAACCCGTCCCGTACCAGCCCATTTCTTATCAAGTGCCCGTGATTACTACTGGTTAATGGTAGACGGTCACAGTATGG
AACCGAAGATTCCTTATGGAGCCTACGTGCTGATTGAGGCGGTTCCCGATGTGTCAGACGGTACTATTGGTGCTGTACTTTTCCAAGATGACTGCCAGGCCACGTTAAAGAAGGTATATCACGAGATCGACTGTTTACGCCTGGTGTCCATTAACAAAGAGTTTAAGGATCAGTTTGCCAC
GCAAGACAATCCTGCTGCTGTTATCGGGCAGGCAGTGAAAGTAGAAATCGATTTGTAATTCAGCCAAAAAACTTAAGACCGCCGGTCTTGTCCACTACCTTGCAGTAATGCGGTGGACAGGATCGGCGGTTTTCTTTTCTCTTCTCAA
JR6-1 agcgctcaacgggtgtgcttcccgttctgatgagtccgtgaggacgaaagcgcctctacaaataattttgtttaaAAGAGGCGACGTAACATCCTGGAGGCAAGTAATAACTatgagaatagattctttaggatggagcaacgtggatgtacttgaccgcatctgcgaggcgtacggattt
tcgcagaaaattcaattagctaaccacttcgatatcgcgtccagctcattgtcaaacaggtacacccgaggcgctatctcctatgactttgcggctcactgtgcccttgaaacaggtgctaatctccagtggttacttaccggagaaggagaagcatttgtaaataacagagaatcgagcg
acgcaaaaaggattgagggattcacattaagtgaagaaatcctcaaatccgataaacaattgagtgttgatgcccaatttttcacaaaaccgctcacagatgggatggctatccgttccgaggggaaaatttattttgtggacaagcaagcatcattgtctgacggcttatggctagtcga
cattgagggagcaataagcattcgagagttaacaaaactaccgggtagaaaactacatgttgcaggcgggaaggttcctttcgaatgcggcattgatgatattaaaacgttggggcgtgtggtgggtgtatacagcgaggttaactaaAGCGTCAAAAGGCCGGATTTTCCGGCCTTTTTT
ATTAGGCAGCATGCTGCCAGGTGATCCCCCTGGCCACCTCTTTT
JR7-1 agtcataagtctgggctaagcccactgatgagtcgctgaaatgcgacgaaacttatgacctctacaaataattttgtttaaGCACTACGGAATTAAGCGCTCAAatggttcagaatgaaaaagtgcgcaaagaattcgcccagcggctagcgcaagcctgtaaagaagctggtcttgatga
acatggtaggggaatggctatagcccgtgccctttctctttcgtccaaaggcgttagcaaatggtttaatgctgagtctttaccgcgtcaggaaaaaatgaatgcgcttgcgaaatttctaaacgttgatgttgtttggcttcagcacggcacttcgttaaatggagcgaatgatgaagat
actctttcatttgttggcaaattaaaaaaagggttagtgcgcgtggttggtgaggcaattcttggtgttgatggtgccatcgagatgaccgaagaacgcgatgggtggctcaaaatttatagcgatgatccagatgcctttggtctgcgtgtgaaaggagacagcatgtggcccagaataa
aatcaggagaatatgtactcattgagcctaacaccaaagtattcccgggtgatgaggtgtttgtcagaaccgttgaaggacacaacatgattaaggttcttggctatgacagagatggagaataccaatttacaagcattaaccaggatcacaggcctataacgttgccttatcatcaagt
agcaaaggtggagtatgtagctggtattctgaagcaatctcgccatctggatgacatcgaggcaagggagtggctgaaaagttcgtgaGATCTAACTAAAAAGGCCGCTCTGCGGCCTTTTTTCTTTTCACTGTAACAACGGAAACCGGCCATTGCGCCGGTTTTTTTTGGCCT
JR7-2 agtcataagtctgggctaagcccactgatgagtcgctgaaatgcgacgaaacttatgacctctacaaataattttgtttaaGCACTACGGCATTAAGCGCTCAAatggttcagaatgaaaaagtgcgcaaagaattcgcccagcggctagcgcaagcctgtaaagaagctggtcttgatga
acatggtaggggaatggctatagcccgtgccctttctctttcgtccaaaggcgttagcaaatggtttaatgctgagtctttaccgcgtcaggaaaaaatgaatgcgcttgcgaaatttctaaacgttgatgttgtttggcttcagcacggcacttcgttaaatggagcgaatgatgaagat
actctttcatttgttggcaaattaaaaaaagggttagtgcgcgtggttggtgaggcaattcttggtgttgatggtgccatcgagatgaccgaagaacgcgatgggtggctcaaaatttatagcgatgatccagatgcctttggtctgcgtgtgaaaggagacagcatgtggcccagaataa
aatcaggagaatatgtactcattgagcctaacaccaaagtattcccgggtgatgaggtgtttgtcagaaccgttgaaggacacaacatgattaaggttcttggctatgacagagatggagaataccaatttacaagcattaaccaggatcacaggcctataacgttgccttatcatcaagt
agcaaaggtggagtatgtagctggtattctgaagcaatctcgccatctggatgacatcgaggcaagggagtggctgaaaagttcgtgaGATCTAACTAAAAAGGCCGCTCTGCGGCCTTTTTTCTTTTCACTGTAACAACGGAAACCGGCCATTGCGCCGGTTTTTTTTGGCCT
JR7-3 agtcataagtctgggctaagcccactgatgagtcgctgaaatgcgacgaaacttatgacctctacaaataattttgtttaaACTTCGGCGCACCGGCTAGGACTACatggttcagaatgaaaaagtgcgcaaagaattcgcccagcggctagcgcaagcctgtaaagaagctggtcttgat
gaacatggtaggggaatggctatagcccgtgccctttctctttcgtccaaaggcgttagcaaatggtttaatgctgagtctttaccgcgtcaggaaaaaatgaatgcgcttgcgaaatttctaaacgttgatgttgtttggcttcagcacggcacttcgttaaatggagcgaatgatgaag
atactctttcatttgttggcaaattaaaaaaagggttagtgcgcgtggttggtgaggcaattcttggtgttgatggtgccatcgagatgaccgaagaacgcgatgggtggctcaaaatttatagcgatgatccagatgcctttggtctgcgtgtgaaaggagacagcatgtggcccagaat
aaaatcaggagaatatgtactcattgagcctaacaccaaagtattcccgggtgatgaggtgtttgtcagaaccgttgaaggacacaacatgattaaggttcttggctatgacagagatggagaataccaatttacaagcattaaccaggatcacaggcctataacgttgccttatcatcaa
gtagcaaaggtggagtatgtagctggtattctgaagcaatctcgccatctggatgacatcgaggcaagggagtggctgaaaagttcgtgaGATCTAACTAAAAAGGCCGCTCTGCGGCCTTTTTTCTTTTCACTGTAACAACGGAAACCGGCCATTGCGCCGGTTTTTTTTGGCCT
JR8-1 ctgaagtcgtcaagtgctgtgcttgcacttctgatgaggcagtgatgccgaaacgacctctacaaataattttgtttaaTTATCTTAGGTACAGGGCACATAAatgtcaatagacgtttcggagaagttgaagctaatccgtgaatctgaaaggttaaaccgtaaagaattcagtgaatta
actggtgtagcctacagctcactttcgagctatgagagccggtcaaaaaacgctggagttgaagccataatgaaggtcttacaacatcctagatttactaaatatactttgtggttcatgactgatcaggtagctccagaagccgggcaaattgcgcccgctctcgcacactttgggcaaa
acgaaacaacgtcgccccactccggtcaaaagactggttaaTACCACCGTCAAAAAAAACGGCGCTTTTTAGCGCCGTTTTTATTTTTCAACCTTCCAGGCATCAAATAAAACGAAAGGCTCAGTCGAAAGACTGGGCCTTTCGTTTTATCTGTTGTTTGTCGGTGAACGCTCTC
JR8-2 ctgaagtcgtcaagtgctgtgcttgcacttctgatgaggcagtgatgccgaaacgacctctacaaataattttgtttaaTGGCGGCAACACAAATACTTGatgtcaatagacgtttcggagaagttgaagctaatccgtgaatctgaaaggttaaaccgtaaagaattcagtgaattaact
ggtgtagcctacagctcactttcgagctatgagagccggtcaaaaaacgctggagttgaagccataatgaaggtcttacaacatcctagatttactaaatatactttgtggttcatgactgatcaggtagctccagaagccgggcaaattgcgcccgctctcgcacactttgggcaaaacg
aaacaacgtcgccccactccggtcaaaagactggttaaTACCACCGTCAAAAAAAACGGCGCTTTTTAGCGCCGTTTTTATTTTTCAACCTTCCAGGCATCAAATAAAACGAAAGGCTCAGTCGAAAGACTGGGCCTTTCGTTTTATCTGTTGTTTGTCGGTGAACGCTCTC
JR9-1 aggagtcaattaatgtgcttttaattctgatgagacggtgacgtcgaaactccctctacaaataattttgtttaaCAGGTTATAAGGCCTGCAGCGTatgtcaaacacgataagcgagaagatagtcttaatgcgaaaatcagagtatttgagcagacaacaacttgctgatttaacaggg
gttccgtatggcacgctgagttactatgaaagtggtcgttcaacacctccaacagatgtcatgatgaacatcctgcagaccccacaattcaccaaatacactttatggttcatgaccaatcagatcgctcctgagtccgggcaaattgcgcccgctctcgcacactttgggcaaaacgaaa
caacgtcgccccactccggtcaaaagactggttaaTAATCATTCTTAGCGTGACCGGGAAGTCGGTCACGCTACCTCTTCTGAAGAAACAGCAAACAATCCAAAACGCCGCGTTCAGCGGCGTTTTTTCTGCTTTTCT
JR9-2 aggagtcaattaatgtgcttttaattctgatgagacggtgacgtcgaaactccctctacaaataattttgtttaaTTTTTCTCCACTACGATGGTAATatgtcaaacacgataagcgagaagatagtcttaatgcgaaaatcagagtatttgagcagacaacaacttgctgatttaacagg
ggttccgtatggcacgctgagttactatgaaagtggtcgttcaacacctccaacagatgtcatgatgaacatcctgcagaccccacaattcaccaaatacactttatggttcatgaccaatcagatcgctcctgagtccgggcaaattgcgcccgctctcgcacactttgggcaaaacgaa
acaacgtcgccccactccggtcaaaagactggttaaTAATCATTCTTAGCGTGACCGGGAAGTCGGTCACGCTACCTCTTCTGAAGAAACAGCAAACAATCCAAAACGCCGCGTTCAGCGGCGTTTTTTCTGCTTTTCT
JR9-3 aggagtcaattaatgtgcttttaattctgatgagacggtgacgtcgaaactccctctacaaataattttgtttaaTTTGTCCCTTCCACTAGGCTGGTAATatgtcaaacacgataagcgagaagatagtcttaatgcgaaaatcagagtatttgagcagacaacaacttgctgatttaac
aggggttccgtatggcacgctgagttactatgaaagtggtcgttcaacacctccaacagatgtcatgatgaacatcctgcagaccccacaattcaccaaatacactttatggttcatgaccaatcagatcgctcctgagtccgggcaaattgcgcccgctctcgcacactttgggcaaaac
gaaacaacgtcgccccactccggtcaaaagactggttaaTAATCATTCTTAGCGTGACCGGGAAGTCGGTCACGCTACCTCTTCTGAAGAAACAGCAAACAATCCAAAACGCCGCGTTCAGCGGCGTTTTTTCTGCTTTTCT
JR9-4 aggagtcaattaatgtgcttttaattctgatgagacggtgacgtcgaaactccctctacaaataattttgtttaaAAGCACGCGCGTATTTGTCCTTatgtcaaacacgataagcgagaagatagtcttaatgcgaaaatcagagtatttgagcagacaacaacttgctgatttaacaggg
gttccgtatggcacgctgagttactatgaaagtggtcgttcaacacctccaacagatgtcatgatgaacatcctgcagaccccacaattcaccaaatacactttatggttcatgaccaatcagatcgctcctgagtccgggcaaattgcgcccgctctcgcacactttgggcaaaacgaaa
caacgtcgccccactccggtcaaaagactggttaaTAATCATTCTTAGCGTGACCGGGAAGTCGGTCACGCTACCTCTTCTGAAGAAACAGCAAACAATCCAAAACGCCGCGTTCAGCGGCGTTTTTTCTGCTTTTCT
JR10-1 gactgtcgccggatgtgtatccgacctgacgatggcccaaaagggccgaaacagtcctctacaaataattttgtttaaCGGATCTAGTAGGTACAGTGCAATCatgaaggaaaataagaggatgatagaaatagatattggcccggtattaaagcgcatccgttatgagcgagggctaacg
ctacaaaagctgtcacggcttacggatgacaaagtgctaccaagcaacatttcccgcatcgagagtgcgggcgctggcgctacgcttaaaaccttgaccaccttggcgaatgcgctggggacttctccttctgacattcttcgtgaagctgagggcggtgataaggtgatcaccaagccgc
agcaagtcctttatgtacctgttttgtcttgggttcaggctggcacctggactgaatcaccagagcagcctgccgatggtgactatgatgaatgggtagaggcaccaagaggcgcatccaggaaggctttcggccttcgagttcaaggggatagtatgcaagcccctatcggcaagtcgtt
cccggaaggatgctgcatagttgttgacccaaccaaacaagcagataaccgctcgtttgttgttgctcgcctggcagacacaggagagcacacgttcaagcagctgatcattgacgggccgcaccaatatctaaagccgctaaacccaagttaccgaaccatagaagtgaacagcgaagta
cacgtctgcggggtcgttttagcatggggtgaagggtacacggtgaacggtatttaaTTCAGCCAAAAAACTTAAGACCGCCGGTCTTGTCCACTACCTTGCAGTAATGCGGTGGACAGGATCGGCGGTTTTCTTTTCTCTTCTCAACTCGGTACCAAAGACGAACAATAAGACGCTGAAA
AGCGTCTTTTTTCGTTTTGGTCC
JR11-1 gactgtcgccggatgtgtatccgacctgacgatggcccaaaagggccgaaacagtcctctacaaataattttgtttaaTGCCACTTACATTAGCGTTTTTGAatgcagacattcgaaaaactgaaagcgattaggaaagcagaaggcttaacacaggcgaaattcagcgaaattagcggga
tagctctaggaacagtcaaaaattacgaaagtgggcataaagaccctggtctgagcatcgttatgcgagtcacaaatacgcctttatttaaaaaatatacgctctggttaatgactggtgatacgtcaccacaagctggtcagatcgcgccggctctcgcacacattgggcaaaaaccaac
agaatcagaccactccgaaaaacagactggttaaTTCAGCCAAAAAACTTAAGACCGCCGGTCTTGTCCACTACCTTGCAGTAATGCGGTGGACAGGATCGGCGGTTTTCTTTTCTCTTCTCAACTCGGTACCAAAGACGAACAATAAGACGCTGAAAAGCGTCTTTTTTCGTTTTGGTCC
JR11-2 gactgtcgccggatgtgtatccgacctgacgatggcccaaaagggccgaaacagtcctctacaaataattttgtttaaAATTATCTAATTCCTTTCTGAATCCGCCatgcagacattcgaaaaactgaaagcgattaggaaagcagaaggcttaacacaggcgaaattcagcgaaattagc
gggatagctctaggaacagtcaaaaattacgaaagtgggcataaagaccctggtctgagcatcgttatgcgagtcacaaatacgcctttatttaaaaaatatacgctctggttaatgactggtgatacgtcaccacaagctggtcagatcgcgccggctctcgcacacattgggcaaaaac
caacagaatcagaccactccgaaaaacagactggttaaTTCAGCCAAAAAACTTAAGACCGCCGGTCTTGTCCACTACCTTGCAGTAATGCGGTGGACAGGATCGGCGGTTTTCTTTTCTCTTCTCAACTCGGTACCAAAGACGAACAATAAGACGCTGAAAAGCGTCTTTTTTCGTTTTG
GTCC
JR12-1 ctgaagtcgtcaagtgctgtgcttgcacttctgatgaggcagtgatgccgaaacgacctctacaaataattttgtttaaCAATTATAAGGCCTGACGCGTatgagcggcaaaatccaacacaaagcagtggttccggcccctagccgaataccactcactctcagcgagatcgaagatctt
cgcaggaaggggtttaatcagaccgaaatcgcagagctgtatggcgtgactcgacaagcggtgtcgtggcacaagaaaacctacggaggacggttgaccaccaggcagatcgtccagcagaactggccgtgggacacgcggaaacctcacgataagtcgaaggcttttcagaggctccggg
atcacggcgagtacatgcgagtgggtagcttccgcacgatgtccgaagataagaagaagcgcctattgtcgtggtggaagatgctccgcgacgacgacttagtgctcgagttcgacccatccatcgagccctacgaaggtatggccggcggcgggttcaggtacgtcccccgaggcatcga
ggatgacgatctcctgatccgggtgaacgagcacaccaacctcaccgccgagggtgaactcctctggtcgtggccagacgacatcgaggagcttctctcggagccctaactcggtaccaaattccagaaaagagacgctttcgagcgtcttttttcgttttggtcc
JR12-2 ctgaagtcgtcaagtgctgtgcttgcacttctgatgaggcagtgatgccgaaacgacctctacaaataattttgtttaaATCGCACAATAACTCATTTTAAatgagcggcaaaatccaacacaaagcagtggttccggcccctagccgaataccactcactctcagcgagatcgaagatct
tcgcaggaaggggtttaatcagaccgaaatcgcagagctgtatggcgtgactcgacaagcggtgtcgtggcacaagaaaacctacggaggacggttgaccaccaggcagatcgtccagcagaactggccgtgggacacgcggaaacctcacgataagtcgaaggcttttcagaggctccgg
gatcacggcgagtacatgcgagtgggtagcttccgcacgatgtccgaagataagaagaagcgcctattgtcgtggtggaagatgctccgcgacgacgacttagtgctcgagttcgacccatccatcgagccctacgaaggtatggccggcggcgggttcaggtacgtcccccgaggcatcg
aggatgacgatctcctgatccgggtgaacgagcacaccaacctcaccgccgagggtgaactcctctggtcgtggccagacgacatcgaggagcttctctcggagccctaactcggtaccaaattccagaaaagagacgctttcgagcgtcttttttcgttttggtcc
YFP output AGCTGTCACCGGATGTGCTTTCCGGTCTGATGAGTCCGTGAGGACGAAACAGCCTCTACAAATAATTTTGTTTAATACTAGAGaaagaggagaaaTACTAGatggtgagcaagggcgaggagctgttcaccggggtggtgcccatcctggtcgagctggacggcgacgtaaacggccacaa
gttcagcgtgtccggcgagggcgagggcgatgccacctacggcaagctgaccctgaagttcatctgcaccacaggcaagctgcccgtgccctggcccaccctcgtgaccaccttcggctacggcctgcaatgcttcgcccgctaccccgaccacatgaagctgcacgacttcttcaagtcc
gccatgcccgaaggctacgtccaggagcgcaccatcttcttcaaggacgacggcaactacaagacccgcgccgaggtgaagttcgagggcgacaccctggtgaaccgcatcgagctgaagggcatcgacttcaaggaggacggcaacatcctggggcacaagctggagtacaactacaaca
(genome) gccacaacgtctatatcatggccgacaagcagaagaacggcatcaaggtgaacttcaagatccgccacaacatcgaggacggcagcgtgcagctcgccgaccactaccagcagaacaccccaatcggcgacggccccgtgctgctgcccgacaaccactaccttagctaccagtccgccct
gagcaaagaccccaacgagaagcgcgatcacatggtcctgctggagttcgtgaccgccgccgggatcactctcggcatggacgagctgtacaagtaaTGCTCGTACCAGGCCCCTGCAATTTCAACAGGGGCCTTTTTTTATCCAATTCCATCGGGTCCGAATTTTCGGACCTTTTCTCCG
C
YFP output AGCTGTCACCGGATGTGCTTTCCGGTCTGATGAGTCCGTGAGGACGAAACAGCCTCTACAAATAATTTTGTTTAATACTAGAGAAAGAGGGGAAATACTAGatggtgagcaagggcgaggagctgttcaccggggtggtgcccatcctggtcgagctggacggcgacgtaaacggccacaa
gttcagcgtgtccggcgagggcgagggcgatgccacctacggcaagctgaccctgaagttcatctgcaccacaggcaagctgcccgtgccctggcccaccctcgtgaccaccttcggctacggcctgcaatgcttcgcccgctaccccgaccacatgaagctgcacgacttcttcaagtcc
gccatgcccgaaggctacgtccaggagcgcaccatcttcttcaaggacgacggcaactacaagacccgcgccgaggtgaagttcgagggcgacaccctggtgaaccgcatcgagctgaagggcatcgacttcaaggaggacggcaacatcctggggcacaagctggagtacaactacaaca
(plasmid) gccacaacgtctatatcatggccgacaagcagaagaacggcatcaaggtgaacttcaagatccgccacaacatcgaggacggcagcgtgcagctcgccgaccactaccagcagaacaccccaatcggcgacggccccgtgctgctgcccgacaaccactaccttagctaccagtccgccct
gagcaaagaccccaacgagaagcgcgatcacatggtcctgctggagttcgtgaccgccgccgggatcactctcggcatggacgagctgtacaagtaaCTCGGTACCAAATTCCAGAAAAGAGGCCTCCCGAAAGGGGGGCCTTTTTTCGTTTTGGTCC
RFP output agaagtcaattaatgtgcttttaattctgatgagtcggtgacgacgaaacttcctctacaaataattttgtttaaTACTAGAGAAAGAGGGGAAATACTAGATGGCTTCCTCCGAAGACGTTATCAAAGAGTTCATGCGTTTCAAAGTTCGTATGGAAGGTTCCGTTAACGGTCACGAGTT
CGAAATCGAAGGTGAAGGTGAAGGTCGTCCGTACGAAGGTACCCAGACCGCTAAACTGAAAGTTACCAAAGGTGGTCCGCTGCCGTTCGCTTGGGACATCCTGTCCCCGCAGTTCCAGTACGGTTCCAAAGCTTACGTTAAACACCCGGCTGACATCCCGGACTACCTGAAACTGTCCTTC
CCGGAAGGTTTCAAATGGGAACGTGTTATGAACTTCGAAGACGGTGGTGTTGTTACCGTTACCCAGGACTCCTCCCTGCAAGACGGTGAGTTCATCTACAAAGTTAAACTGCGTGGTACCAACTTCCCGTCCGACGGTCCGGTTATGCAGAAAAAAACCATGGGTTGGGAAGCTTCCACCG
AACGTATGTACCCGGAAGACGGTGCTCTGAAAGGTGAAATCAAAATGCGTCTGAAACTGAAAGACGGTGGTCACTACGACGCTGAAGTTAAAACCACCTACATGGCTAAAAAACCGGTTCAGCTGCCGGGTGCTTACAAAACCGACATCAAACTGGACATCACCTCCCACAACGAAGACTA
CACCATCGTTGAACAGTACGAACGTGCTGAAGGTCGTCACTCCACCGGTGCTTAAGATGTGGGGTCCGATCTAACTAAAAAGGCCgctCTGCGGCCTTTTTTCTTTTCACT
BFP output AGCTGTCACCGGATGTGCTTTCCGGTCTGATGAGTCCGTGAGGACGAAACAGCCTCTACAAATAATTTTGTTTAATACTAGAGaaagaggagaaaTACTAGATGGTGTCTAAGGGCGAAGAGCTGATTAAGGAGAACATGCACATGAAGCTGTACATGGAGGGCACCGTGGACAACCATCA
CTTCAAGTGCACATCCGAGGGCGAAGGCAAGCCCTACGAGGGCACCCAGACCATGCGCATCAAGGTGGTCGAGGGCGGCCCTCTCCCCTTCGCCTTCGACATCCTGGCTACTAGCTTCCTCTACGGCAGCAAGACCTTCATCAACCACACCCAGGGCATCCCCGACTTCTTCAAGCAGTCC
TTCCCTGAGGGCTTCACATGGGAGCGCGTCACCACATACGAGGACGGGGGCGTGCTGACCGCTACCCAGGACACCAGCCTCCAGGACGGCTGCCTCATCTACAACGTCAAGATCCGGGGGGTGAACTTCACATCCAACGGCCCTGTGATGCAGAAGAAAACACTCGGCTGGGAGGCCTTCA
CCGAAACCCTGTACCCCGCTGACGGCGGCCTGGAAGGCCGTAACGACATGGCCCTGAAGCTCGTGGGCGGGAGCCATCTGATCGCAAACGCCAAGACCACATATCGTTCCAAGAAACCCGCTAAGAACCTCAAGATGCCTGGCGTCTACTATGTGGACTACCGCCTGGAACGTATCAAGGA
GGCCAACAACGAAACGTACGTCGAGCAGCACGAGGTGGCAGTGGCCCGGTACTGCGACCTCCCTAGCAAACTGGGGCACAAGCTTAATTAAAGGAAACACAGAAAAAAGCCCGCACCTGACAGTGCGGGCTTTTTTTTTCGACCAAAGG
a. Parts are colored as follows: Ribozyme, RBS, CDS, Terminator
Sender devicesa
sLux A g G t C t T a G t T c C a A a C g C t G g G t A t T t G a T a G g C c T a T a T a C g C a G c G t T t C g T a G g A t T g G g A g G a T c C t C t G a T g G t A t G g G t A a C g G a A a A a A a C t A a G a C c C c T t C t T g A a C a A t A c A a T g A a A t T g T a T g T t G a T t T g T a A t A aa c c g t g c t a t a c a c t a g a c a a g g c a c a a t g a a t t a a t c t t t a a a t g g g c a t g t g g t t c g c a c t A g c a A t T a G c a t c g t a a a t a a a a t t g g t a a t a a g a t aa g a g a a a t t g c c g t g g a g t c t g t t t t t t t a g t g t c a a c a c t t t a c c c a a a t c c a g g g g a t g g g a a t g t t a a t t a a t a g a c g t g g t a a a t a t a c g t t a g a t g t c t c t t t t c c c
tgaattgcttggtcaacagagtgctcccaaagatcctaatatagtcgaattaagtcgttttgctgtaggtaaaaatagctcaaagataaataactctgctagtgaaattacaatgaaactatttgaagctatatataaacacgctgttagtcaaggtattacagaatatgtaacagtaaca
tcaacagcaatagagcgatttttaaagcgtattaaagttccttgtcatcgtattggagacaaagaaattcatgtattaggtgatactaaatcggttgtattgtctatgcctattaatgaacagtttaaaaaagcagtcttaaattaatagccaggcatcaaataaaacgaaaggctcagtc
gaaagactgggcctttcgttttatctgttgtttgtcggtgaacgctctctactagagtcacactggctcaccttcgggtgggcctttctgcgtttata
sCin AGCTGTCACCGGATGTGCTTTCCGGTCTGATGAGTCCGTGAGGACGAAACAGCCTCTACAAATAATTTTGTTTAAtggttccaaagccagatactaaggaggtcccaATGttcgttatcatccaggctcacgaataccagaaatacgctgctgttctggaccagatgttccgtctgcgtaa
aaaagttttcgctgacaccctgtgctgggacgttccggttatcggtccgtacgaacgtgactcctacgactccctggctccggcttacctggtttggtgcaacgactcccgtacccgtctgtacggtggtatgcgtctgatgccgaccaccggtccgaccctgctgtacgacgttttccgt
gaaaccttcccggacgctgctgacctgatcgctccgggtatctgggaaggtacccgtatgtgcatcgacgaagaagctatcgctaaagacttcccggaaatcgacgctggtcgtgctttctccatgatgctgctggctctgtgcgaatgcgctctggaccacggtatccacaccatgatct
ccaactacgaaccgtacctgaaacgtgtttacaaacgtgctggtgctgaagttgaagaactgggtcgtgctgacggttacggtaaatacccggtttgctgcggtgctttcgaagtttccgaccgtgttctgcgtaaaatgcgtgctgctctgggtctgaccctgccgctgtacgttcgtca
cgttccggctcgttccgttgttacccagttcctggaaatggctgcttaatagccaggcatcaaataaaacgaaaggctcagtcgaaagactgggcctttcgttttatctgttgtttgtcggtgaacgctctctactagagtcacactggctcaccttcgggtgggcctttctgcgtttata
92

## Page 94

sRpa AGCTGTCACCGGATGTGCTTTCCGGTCTGATGAGTCCGTGAGGACGAAACAGCCTCTACAAATAATTTTGTTTAAtggttccaaagccagatactaaggaggtcccaATGcaggttcatgttattcgtcgtgaaaatcgtgcactgtatgcaggtctgctggaaaaatactttcgtattcg
ccatcagatctatgttgttgaacgtggttggaaagaactggatcgtccggatggtcgtgaaattgatcagtttgataccgaagatgcagtttatctgctgggtgttgataacgatgatattgttgcaggtatgcgtatggttccgaccaccagtccgaccctgctgagtgatgtttttccg
cagctggcactggcaggtccggttcgtcgtcctgatgcatatgaactgagccgtatttttgttgttccgcgtaaacgtggtgaacatggtggtccgcgtgcagaagcagttattcaggcagcagcaatggaatatggtctgagcattggtctgagtgcatttaccattgttctggaaacct
ggtggctgcctcgtctggttgatcagggctggaaagcaaaaccgctgggtctgccgcaggatattaatggttttagcaccaccgcagttattgtggatgttgatgatgatgcatgggtgggtatttgtaatcgtcgtagcgttccgggtccgacactggaatggcgtggtctggaagcaat
tcgtcgtcatagcctgccggaatttcaggttattagcTAAAGTCGCGGCAGCAGCACAAGAAGATGGAGAAGGACACGAAACAAGTCGACATCATTTTTCGTTCGAAGCTCCCCGACATTTACATCCCCAACCATCTTCCGCTTCACTCGTACTGTTTTGAAAACATTTCCGAATTCAGCA
GCCGGCCCTGTCTCATTAACGGCGCAAATAAGCAGATTTACACCTACGCGGATGTTGAACTTAATTCGCGCAAAGTCGCCGCCGGCCTCCATAAGCAGGGTATCCAGCCCAAAGATACGATCATGATCCTGCTTCCCAACTCGCCCGAATTCGTTTTCGCGTTTATTGGCGCGTCGTACCT
GGGCGCAATCAGCACGATGGCCAACCCCCTTTTTACCCCCGCCGAGGTGGTTAAGCAAGCCAAGGCGAGCTCCGCCAAGATTATTGTCACGCAGGCATGCCACGTCAATAAAGTTAAGGATTACGCATTTGAAAATGATGTGAAGATTATCTGCATCGACAGCGCCCCCGAGGGCTGCCTG
CACTTCTCGGTCCTTACGCAGGCCAATGAGCACGACATTCCCGAGGTGGAGATTCAGCCCGATGACGTCGTCGCGCTCCCCTATAGCAGCGGCACCACGGGTCTGCCCAAAGGTGTCATGCTCACCCACAAAGGCCTCGTGACCAGCGTGGCACAACAGGTGGACGGCGAAAACCCCAACC
TTTACATCCATTCCGAGGACGTTATGCTGTGTGTGCTCCCCCTGTTTCACATTTACTCCCTTAACTCGGTCCTTCTTTGCGGCCTCCGTGTTGGCGCAGCAATCCTTATTATGCAAAAGTTCGATATTGTCAGCTTCCTGGAGCTCATTCAACGCTACAAAGTCACGATTGGCCCCTTCGT
CCCCCCGATTGTGCTCGCGATTGCGAAGTCCCCCATGGTGGATGACTACGATCTCAGCAGCGTCCGTACGGTCATGTCCGGCGCGGCACCGCTCGGTAAAGAACTGGAGGATACGGTCCGGGCCAAATTCCCGAATGCGAAGCTGGGTCAGGGTTACGGCATGACCGAGGCAGGTCCCGTG
CTCGCCATGTGCCTGGCATTCGCGAAGGAGCCCTTCGAGATCAAGAGCGGTGCGTGCGGCACGGTCGTTCGGAACGCGGAAATGAAAATCGTGGACCCCAAAACCGGCAATTCCCTTCCCCGCAACCAATCCGGCGAAATTTGCATCCGGGGTGACCAGATTATGAAGGGCTATCTTAATG
ACCCGGAAGCCACGGCGCGGACGATTGACAAAGAAGGTTGGCTGTATACCGGTGACATTGGTTACATCGACGATGACGACGAGCTTTTTATTGTGGACCGGCTCAAAGAACTCATCAAATATAAAGGCTTTCAAGTTGCGCCCGCGGAGCTGGAGGCACTGCTTCTTAACCATCCCAACAT
CTCGGATGCCGCGGTCGTGCCGATGAAGGATGAACAAGCGGGTGAAGTGCCGGTCGCGTTTGTGGTTCGGAGCAACGGCTCCACGATTACGGAGGATGAGGTTAAGGATTTTATTTCCAAGCAGGTTATCTTTTATAAACGGATTAAACGCGTTTTCTTCGTCGATGCCATCCCCAAATCC
CCCAGCGGCAAGATCCTTCGGAAAGATCTTCGTGCGAAACTGGCAGCAGGcCTTCCGAATTAAAAGAGGAGAAAGGTACCATGCTGGCCATGAGCCCGCCGAAACCGGCAGTGGAACTGGATCGTCATATTGATCTGGACCAGGCACACGCTGTTGCAAGCGGCGGTGCACGTATCGTCCT
GGCACCTCCGGCCCGTGATCGCTGCCGTGCATCCGAAGCTCGTCTGGGTGCAGTCATTCGTGAAGCTCGCCATGTGTATGGCCTGACCACGGGTTTTGGTCCGCTGGCAAACCGTCTGATCAGCGGTGAAAATGTGCGCACCCTGCAAGCTAACCTGGTTCATCACCTGGCCAGCGGCGTG
GGTCCGGTTCTGGATTGGACCACGGCACGTGCAATGGTCCTGGCACGCCTGGTGAGCATTGCACAAGGTGCCAGCGGTGCATCCGAAGGCACCATTGCGCGTCTGATCGATCTGCTGAACAGCGAACTGGCTCCTGCGGTGCCGAGCCGCGGTACCGTTGGTGCAAGCGGCGACCTGACGC
CGCTGGCACATATGGTGCTGTGTCTGCAAGGCCGCGGTGATTTCCTGGATCGTGACGGTACCCGCCTGGACGGTGCAGAAGGCCTGCGTCGCGGCCGTCTGCAACCGCTGGATCTGAGCCACCGCGACGCCCTGGCACTGGTGAACGGTACCAGCGCGATGACGGGCATCGCCCTGGTTAA
TGCTCATGCGTGCCGTCACCTGGGTAACTGGGCAGTTGCACTGACCGCTCTGCTGGCAGAATGTCTGCGTGGTCGTACGGAAGCATGGGCGGCCGCACTGAGCGATCTGCGCCCGCATCCGGGTCAGAAAGACGCTGCGGCCCGCCTGCGTGCACGTGTTGATGGCTCCGCTCGTGTGGTT
CGCCACGTCATTGCGGAACGTCGCCTGGATGCCGGTGACATCGGCACCGAACCGGAAGCCGGTCAGGATGCATACAGCCTGCGTTGCGCACCGCAAGTGCTGGGTGCTGGTTTTGATACCCTGGCGTGGCATGACCGCGTTCTGACCATTGAACTGAACGCGGTTACGGATAATCCGGTCT
TTCCGCCGGACGGTAGCGTCCCGGCACTGCATGGCGGTAATTTCATGGGCCAGCACGTTGCACTGACCTCGGATGCTCTGGCAACCGCCGTTACGGTCCTGGCAGGTCTGGCAGAACGTCAAATCGCGCGCCTGACGGACGAACGTCTGAATCGCGGCCTGCCGCCGTTTCTGCATCGTGG
TCCGGCGGGCCTGAACAGCGGTTTCATGGGTGCACAGGTGACCGCAACGGCTCTGCTGGCTGAAATGCGTGCAACCGGTCCGGCAAGCATTCACAGCATCAGCACGAACGCAGCTAATCAAGATGTCGTGTCGCTGGGCACCATTGCGGCCCGTCTGTGTCGCGAAAAAATCGACCGTTGG
GCAGAAATTCTGGCTATCCTGGCACTGTGCCTGGCACAGGCAGCTGAACTGCGCTGTGGCAGCGGTCTGGATGGTGTCTCGCCGGCAGGCAAAAAACTGGTGCAGGCGCTGCGTGAACAATTCCCGCCGCTGGAAACCGATCGTCCGCTGGGTCAGGAAATTGCAGCACTGGCGACGCATC
TGCTGCAACAAAGCCCGGTGTAatagccaggcatcaaataaaacgaaaggctcagtcgaaagactgggcctttcgttttatctgttgtttgtcggtgaacgctctctactagagtcacactggctcaccttcgggtgggcctttctgcgtttata
sPhl AGCTGTCACCGGATGTGCTTTCCGGTCTGATGAGTCCGTGAGGACGAAACAGCCTCTACAAATAATTTTGTTTAAGTGAAAGAACGGAATCTGGAGGATGTACACATGAATAAGGTAGGAATTGTGAGCTATGGCGCGGGTATCCCGGTCTGCCGGCTCAAGGTGGACGACGTGATCCAGG
TGTGGAAAAACACCGATCTGAGTTTGGTAAAGGGCCAATTGGGCGTTATTGAAAGGGCCGTCCTGCAACCCGACGAAGATGTCATAACCTTGGGTGTCCTCGCCGCCCAACGCGCGCTGGACAAGGCACCACCTTGTTCCCTCGAAGCGCTTTATCTCGGCACCTGCACCAATCCTTATGA
CTCCCGGGCCTCGGCCGCAATCATCCTGGAAATGCTCGGCTGCGGCTATGACGCCTTTTGCGCAGACGTGCAGTTTGCCGGCAAATCAGGCACCAGCGCCCTCCAGATCGCATACGCCTTGGTAGCGTCGGGCATGGTGGGCAACGCTTTGGCGGTGGGTGCCGATACGATCAACCGCAAC
ACCGCCCCCGGTGACTTGACGGAGTCCTATGCCGGAGCCGGGGCCGCGGCCTTGCTGTTGGGGACAGAAAATGTGATCGCGCATTTTGACGCAAGTTTTTCTTGCGCGGCGGATGTCGCTGACAACATCAGGCCTCAAGGGGACCGCTATATCCGCTCGGGAATGGGATTGGGCTCGGACA
AGAACAGTATCGGCCTCGAGGACCAGACTCGCCGCGCCGCCTCGGGATTGATGGCCAAGATCCATGCGCAAGCCGATGATTTCGATTACGTCGTTTTCCAACAAAACCTGGTGTCGACCCCCTACTCTCTCGGCAAGCACCTGGGATTCACGAAGGCCCAAATCGAACCTGGCATCTACGC
CCAGAGTGTCGGCGATGCTGGAGCCGCGAGTCCTTTACTGGGCTTGGTCAACGTACTCGATCAAGCGCGTCCTGGCGAAAGAATCCTGGTGGTTTCCTATGGCTTCGGTGCGGGCAGCGATGCCATCGCCTTGACCGTCACCGATGCCATCGAAGCCTATCAAAAGACCAACGTTCCGCTG
CGCACGCAGCTGGAGGATAAGTACTACGTGGATTACGGGACGTCGATCAAGTACGAGTTCAAATACTTGCGGCCCGACTATGCCCTGACGGCCTATCTCTGATTCCAATCATCCAGCAAGGAGCACCTTTTTATGTGCGCACGACGCGTTGCTATCGTTTCGGCTGCCTATACCCCTAAAC
CTGGCAGTTCCAGAGTTCGCCAGACTTTCAAGGAGATGATCGTCGAGTCCGCCTACCAGGCACTCAACGCCATCAAGATGCACCCTCGCGAACTTCAGGCAGTTGCCTATGGGTACCATGGTGAAGGTATTTCTGAATACGGAGGTCTGGGCCCAACCATCTCCGATGCCTTGGGGATCAG
CCCTGCCCCCACGTTCATGAGTACGGCCAACTGCACCAGCAGTTCGGTGTCTTTCCAGATGGCTCACCAAATGGTCGCCTCAGGTGAATACGACATCGTTCTGTGTGGCGGCTTTGAAAAAATGACCGATCACTTCAACTATGCCGAGTACATTGGCTCGAGCACTGAATGTGAATACGAT
TATTTTCTAGGCATCTCTCACACAGACGCCTTCGCCCTGGCGACCGCCGAATATTTTGAAAAGTACGGCTATGCAGGACGCGAAGCGGATGTATTGGCCACTTTCGGGCGGCAGATGCGCATTTATGCCCATAACACTCCCACGGCTACCCGTTATGGCGTGCCGATCCCGTCTCTCGAAA
CACTCAAAAGCAGCGAAGCATGCGGCTCCATGCTGGCCTGGGGTGAAGCCAGCGGTTGCGCCATCCTGGTTGCCGAACACCTTGTGCACCGCTACACGACCCAACCGGTATTTGTCCGTGGCTGTGCCTACACCGGTGTGTCGCATTATTTCGGCACGCGCTATCACAACCCGACGTTGCA
ATTTCCGGGGCTGCCAAAAGATGTCGGCATGGCGGTTTCCGCCAACTCGCTGGCCTGCGCCGAAATCGCCTACAAAAAAGCCGGTATCACCGCAAAGGATATCGATGTGGCGCAAGTCTACGACTTGCTGGGCGCCGGGTTGATTCAAATGGAGTCCATGGGCGTATGTGGTCCAGGCCAG
GCAGGCGACTTTGTATTGGAAGGCGGCATAGCCCTTGATGGGCAACTTCCCCTGAACACTGACGGCGGCAACATCGGACGCGGCCACGCTTCCGGTTGCGATGGGATTTTGCACATTACTGAATTGTTCCGGCAGCTTCGCGGCGAGTCCAACAATCAAGTCAAAGGCGCGCGTATTGGCG
TCTCGCAAAACCTGGGCGGTTACGCCGCGCACAACAGCGTCATTGTGCTTTCCAACGATTAAGGAGCCGACCATGTCCCTTTACCCTGAACAAATTCACCGCATGACCACCGCCAGCATGTTGCGCGAATGGCGCGAACACGGTGGCAAATACCGCCTCGAAGGCAGCCGATGCCAGGACT
GCGAAGAAATCTTCTTCCCTCGGCGCACAGTTTGCGGTGCGTGCAACTCGTTGAATGTAGAACCGTATCGCTGCGCGCGCACCGGCACTATCCAGGTCAGCGCACACGCCGAGAACCCCATTCTTGCGGCCATGGGCTACGGCGAAACCGTGCCCCGCTTCATGGCGATGGTGCGCCTGGA
TGATGGTCTGGTGATTGCCTCGGAAATAGTTGACGTCATCGATCCGCGACAAGTCGTCAGCGGTGCGCCCGTGCGCATGGTCATTCGAAAACATGTCCGGGAAAGTAACTTGGCCTGGCAATATGCCTATAAGTTTGTATTGGTGAAATAACAAACTTAGACGCCGCCATACCCCGCGTTA
TCGATAACAACAGTCAAGTTTTTGGCCTCCAAGCCCGTTGCTTTGATTCTGTCTTTCAGAGTCCAGCTTTGCTGTTATTGCCTTAAACATGTTTCTAACTTTATTGGCTTTTAGCCGAGGACTTGTCATGTCTACTCTTTGCAAACCCAGTCTGCTGTTCCCGCAATATAAGATCACCCAG
CAACAAATGATCGAGCATCTAGAGCAGTTGCATGATGATCACCCGAGAATGGCTCTTGCCAAACGCATGATTCAAAACACACAGGTGAACGAACGATACTTGGTCCTGCCCATTGATGAACTGGCGGTGCATACCGGCTTCACCCATCGCAGCATTGTTTATGAGCGCGAGGCCCGCCGCA
TGTCATCCATCGCGGCGCGCCAAGCCATCGAGAATGCCGGGCTGACCACCGACGACATTCGAATGGTCGCTGTGACATCGTGCACGGGTTTCATGATGCCTTCGCTGACGGCCCACTTGATCAACGACCTGGGCCTGCGAACATCGACCGTACAACTGCCTATCGCTCAATTGGGATGCGT
GGCAGGCGCTGCGGCGATCAATCGAGCCAATGACTTCGCCAGCCTGGCGCCGGACAACCATGTGCTCATCGTCTCCCTGGAGTTCTCGTCGCTCTGCTATCAACCCCAGGACACCAAGTTGCACGCATTCATCTCAGCGGCATTATTCGGCGATGCGGTATCAGCCTGCGTAATGCGAGCC
GACGATCAGGCGTCTGGTTTCAAGATCGCCAAGACGGGGTCTTACTTCCTGCCTGATAGCGAGCACTATATTAAATACGACGTCAAAGACAGTGGCTTTCACTTCACCCTGGACAAGGCGGTCATGAACTCCATTAAAGATGTCGCACCCATGATGGAGGAATTGAACTACGAAACCTTCA
ATCAACATTGCGCTCAAAATGACTTTTTCATCTTCCATACAGGCGGACGGAAAATTCTTGATGAACTGGTCCTGCAATTGGACTTGGAACCCGGCAGGGTCGCGCAATCCCGCGACAGTTTGAGCGAAGCCGGGAACATCGCCAGCGTGGTGGTTTTCGATGTGCTCAAGCGCCAGTTCGA
CAGCGGACCTGTCAATGGCGCGACGGGCATGTTGGCGGCCTTCGGCCCGGGTTTCACCGCTGAAATGGCCGTGGGCAAGTGGGTCGCCTGAcaaataaaacgaaaggctcagtcgaaagactgggcctttcgttttatctgttgtttgtcggtgaacgctctctactagagtcacactggc
tcaccttcgggtgggcctttctgcgtttata
a. Parts are colored as follows: Ribozyme, RBS, CDS, Terminator
Genome integration plasmid backbonesa
attB2 NNNNNNNNNNTCGAGCTCATGTATGTGTCTACGCGAGATTCTCGCCCGAGAACTTCTGCAAGGCACTGCTCTTGGCTAGGCGGTAATACGGTTATCCACAGAATCAGGGGATAACGCAGGAAAGAACATGTGAGCAAAAGGCCAGCAAAAGGCCAGGAACCGTAAAAATGATTCGCACGGG
CCCATGGCTAATTCCCATGTCAGCCGTTAAGTGTTCCTGTGTCACTCAAAATTGCTTTGAGAGGCTCTAAGGGCTTCTCAGTGCGTTACATCCCTGGCTTGTTGTCCACAACCGTTAAACCTTAAAAGCTTTAAAAGCCTTATATATTCTTTTTTTTCTTATAAAACTTAAAACCTTAGAG
GCTATTTAAGTTGCTGATTTATATTAATTTTATTGTTCAAACATGAGAGCTTAGTACGTGAAACATGAGAGCTTAGTACGTTAGCCATGAGAGCTTAGTACGTTAGCCATGAGGGTTTAGTTCGTTAAACATGAGAGCTTAGTACGTTAAACATGAGAGCTTAGTACGTGAAACATGAGAG
integration CTTAGTACGTACTATCAACAGGTTGAACTGCTGATCTTCAGATCCTCTACGCCGGACGCATCGTGGCCGGATCTTCTTGTAGCTTATCGGCCAGCCTCGCAGAGCAGGATTCCCGTTGAGCACCGCCAGGTGCGAATAAGGGACAGTGAAGAAGGAACACCCGCTCGCGGGTGGGCCTACT
TCACCTATCCTGCCCGGCTGACGCCGTTGGATACACCAAGGAAAGTCTACACGAACCCTTTGGCAAAATCCTGTATATCGTGCGAAAAAGGATGGATATACCGAAAAAATCGCTATAATGACCCCGAAGCAGGGTTATGCAGCGGAAAGTATACCTTAAGCTTGGATTCTCACCAATAAAA
backbone AACGCCCGGCGGCAACCGAGCGTTCTGAACAAATCCAGATGGAGTTCTGAGGTCATTACTGGATCTATCAACAGGAGTCCAAGCGAGCTTTAGAAAAACTCATCGAGCATCAAATGAAACTGCAATTTATTCATATCAGGATTATCAATACCATATTTTTGAAAAAGCCGTTTCTGTAATG
AAGGAGAAAACTCACCGAGGCAGTTCCATAGGATGGCAAGATCCTGGTATCGGTCTGCGATTCCGACTCGTCCAACATCAATACAACCTATTAATTTCCCCTCGTCAAAAATAAGGTTATCAAGTGAGAAATCACCATGAGTGACGACTGAATCCGGTGAGAATGGCAAAAGTTTATGCAT
TTCTTTCCAGACTTGTTCAACAGGCCAGCCATTACGCTCGTCATCAAAATCACTCGCATCAACCAAACCGTTATTCATTCGTGATTGCGCCTGAGCGAGACGAAATACGCGGTCGCTGTTAAAAGGACAATTACAAACAGGAATCGAATGCAACCGGCGCAGGAACACTGCCAGCGCATCA
ACAATATTTTCACCTGAATCAGGATATTCTTCTAATACCTGGAATGCTGTTTTCCCGGGGATCGCAGTGGTGAGTAACCATGCATCATCAGGAGTACGGATAAAATGCTTGATGGTCGGAAGAGGCATAAATTCCGTCAGCCAGTTTAGTCTGACCATCTCATCTGTAACATCATTGGCAA
CGCTACCTTTGCCATGTTTCAGAAACAACTCTGGCGCATCGGGCTTCCCATACAATCGATAGATTGTCGCACCTGATTGCCCGACATTATCGCGAGCCCATTTATACCCATATAAATCAGCATCCATGTTGGAATTTAATCGCGGCCTAGAGCAAGACGTTTCCCGTTGAATATGGCTCAT
ACTCTTCCTTTTTCAATATTATTGAAGCATTTATCAGGGTTATTGTCTCATGAGCGGATACATATTTGAATGTATTTAGAAAAATAAACAAATAGGCATGGTCTAAGAAACCATTATTATCATGACATTAACCTATAAAAATAGAAGTTCCTATTCCGAAGTTCCTATTCTCTAGAAAGTA
TAGGAACTTCGGATCCGAATTCGAGCTCCGTCGACACTAGTGCGGCCGCACTCGAGGGCATCAGAGCAGATTGTACTGGTAC
attB7 NNNNNNNNNNTCGAGTGTTATAAACCTGTGTGAGAGTTAAGTTTACATGCCTAACCTTAACTTTTACGCAGGTTCAGCTTAGGCGGTAATACGGTTATCCACAGAATCAGGGGATAACGCAGGAAAGAACATGTGAGCAAAAGGCCAGCAAAAGGCCAGGAACCGTAAAAATGATTCGCAC
GGGCCCATGGCTAATTCCCATGTCAGCCGTTAAGTGTTCCTGTGTCACTCAAAATTGCTTTGAGAGGCTCTAAGGGCTTCTCAGTGCGTTACATCCCTGGCTTGTTGTCCACAACCGTTAAACCTTAAAAGCTTTAAAAGCCTTATATATTCTTTTTTTTCTTATAAAACTTAAAACCTTA
GAGGCTATTTAAGTTGCTGATTTATATTAATTTTATTGTTCAAACATGAGAGCTTAGTACGTGAAACATGAGAGCTTAGTACGTTAGCCATGAGAGCTTAGTACGTTAGCCATGAGGGTTTAGTTCGTTAAACATGAGAGCTTAGTACGTTAAACATGAGAGCTTAGTACGTGAAACATGA
integration GAGCTTAGTACGTACTATCAACAGGTTGAACTGCTGATCTTCAGATCCTCTACGCCGGACGCATCGTGGCCGGATCTTCTTGTAGCTTATCGGCCAGCCTCGCAGAGCAGGATTCCCGTTGAGCACCGCCAGGTGCGAATAAGGGACAGTGAAGAAGGAACACCCGCTCGCGGGTGGGCCT
ACTTCACCTATCCTGCCCGGCTGACGCCGTTGGATACACCAAGGAAAGTCTACACGAACCCTTTGGCAAAATCCTGTATATCGTGCGAAAAAGGATGGATATACCGAAAAAATCGCTATAATGACCCCGAAGCAGGGTTATGCAGCGGAAAGTATACCTTAAGCTTGGATTCTCACCAATA
backbone AAAAACGCCCGGCGGCAACCGAGCGTTCTGAACAAATCCAGATGGAGTTCTGAGGTCATTACTGGATCTATCAACAGGAGTCTTACCAATGCTTAATCAGTGAGGCACCTATCTCAGCGATCTGTCTATTTCGTTCATCCATAGTTGCCTGACTCCCCGTCGTGTAGATAACTACGATACG
GGAGGGCTTACCATCTGGCCCCAGTGCTGCAATGATACCGCGAGAACCACGCTCACCGGCTCCAGATTTATCAGCAATAAACCAGCCAGCCGGAAGGGCCGAGCGCAGAAGTGGTCCTGCAACTTTATCCGCCTCCATCCAGTCTATTAATTGTTGCCGGGAAGCTAGAGTAAGTAGTTCG
CCAGTTAATAGTTTGCGCAACGTTGTTGCCATTGCTACAGGCATCGTGGTGTCACGCTCGTCGTTTGGTATGGCTTCATTCAGCTCCGGTTCCCAACGATCAAGGCGAGTTACATGATCCCCCATGTTGTGCAAAAAAGCGGTTAGCTCCTTCGGTCCTCCGATCGTTGTCAGAAGTAAGT
TGGCCGCAGTGTTATCACTCATGGTTATGGCAGCACTGCATAATTCTCTTACTGTCATGCCATCCGTAAGATGCTTTTCTGTGACTGGTGAGTACTCAACCAAGTCATTCTGAGAATAGTGTATGCGGCGACCGAGTTGCTCTTGCCCGGCGTCAATACGGGATAATACCGCGCCACATAG
CAGAACTTTAAAAGTGCTCATCATTGGAAAACGTTCTTCGGGGCGAAAACTCTCAAGGATCTTACCGCTGTTGAGATCCAGTTCGATATAACCCACTCGTGCACCCAACTGATCTTCAGCATCTTTTACTTTCACCAGCGTTTCTGGGTGAGCAAAAACAGGAAGGCAAAATGCCGCAAAA
AAGGGAATAAGGGCGACACGGAAATGTTGAATACTCATACTCTTCCTTTTTCAATATTATTGAAGCATTTATCAGGGTTATTGTCTCATGAGCGGATACATATTTGAATGTATTTAGAAAAATAAACAAATAGGCATGGTCTAAGAAACCATTATTATCATGACATTAACCTATAAAAATA
GAAGTTCCTATTCCGAAGTTCCTATTCTCTAGAAAGTATAGGAACTTCGGATCCGAATTCGAGCTCCGTCGACACTAGTGCGGCCGCACTCGAGGGCATCAGAGCAGATTGTACTGGTAC
attB5 NNNNNNNNNNTCGACCCTAATACGCAAGTCGATAACTCTCCTGGGAGCGTTGACAACTTGCGCACCCTGATCTGAGGCGGTAATACGGTTATCCACAGAATCAGGGGATAACGCAGGAAAGAACATGTGAGCAAAAGGCCAGCAAAAGGCCAGGAACCGTAAAAATGATTCGCACGGGCCC
ATGGCTAATTCCCATGTCAGCCGTTAAGTGTTCCTGTGTCACTCAAAATTGCTTTGAGAGGCTCTAAGGGCTTCTCAGTGCGTTACATCCCTGGCTTGTTGTCCACAACCGTTAAACCTTAAAAGCTTTAAAAGCCTTATATATTCTTTTTTTTCTTATAAAACTTAAAACCTTAGAGGCT
ATTTAAGTTGCTGATTTATATTAATTTTATTGTTCAAACATGAGAGCTTAGTACGTGAAACATGAGAGCTTAGTACGTTAGCCATGAGAGCTTAGTACGTTAGCCATGAGGGTTTAGTTCGTTAAACATGAGAGCTTAGTACGTTAAACATGAGAGCTTAGTACGTGAAACATGAGAGCTT
integration AGTACGTACTATCAACAGGTTGAACTGCTGATCTTCAGATCCTCTACGCCGGACGCATCGTGGCCGGATCTTCTTGTAGCTTATCGGCCAGCCTCGCAGAGCAGGATTCCCGTTGAGCACCGCCAGGTGCGAATAAGGGACAGTGAAGAAGGAACACCCGCTCGCGGGTGGGCCTACTTCA
CCTATCCTGCCCGGCTGACGCCGTTGGATACACCAAGGAAAGTCTACACGAACCCTTTGGCAAAATCCTGTATATCGTGCGAAAAAGGATGGATATACCGAAAAAATCGCTATAATGACCCCGAAGCAGGGTTATGCAGCGGAAAGTATACCTTAAGCTTGGATTCTCACCAATAAAAAAC
backbone GCCCGGCGGCAACCGAGCGTTCTGAACAAATCCAGATGGAGTTCTGAGGTCATTACTGGATCTATCAACAGGAGTCTCAGGTCGAGGTGGCCCGGCTCCATGCACCGCGACGCAACGCGGGGAGGCAGACAAGGTATAGGGCGGCGCCTACAATCCATGCCAACCCGTTCCATGTGCTCGC
CGAGGCGGCATAAATCGCCGTGACGATCAGCGGTCCAGTGATCGAAGTTAGGCTGGTAAGAGCCGCGAGCGATCCTTGAAGCTGTCCCTGATGGTCGTCATCTACCTGCCTGGACAGCATGGCCTGCAACGCGGGCATCCCGATGCCGCCGGAAGCGAGAAGAATCATAATGGGGAAGGCC
ATCCAGCCTCGCGTCGCGAACGCCAGCAAGACGTAGCCCAGCGCGTCGGCCGCCATGCCGGCGATAATGGCCTGCTTCTCGCCGAAACGTTTGGTGGCGGGACCAGTGACGAAGGCTTGAGCGAGGGCGTGCAAGATTCCGAATACCGCAAGCGACAGGCCGCTCATCGTCGCGCTCCAGC
GAAAGCGGTCCTCGCCGAAAATGACCCAGAGCGCTGCCGGCACCTGTCCTACGAGTTGCATGATAAAGAAGACAGTCATAAGTGCGGCCACAATGGTCATGCCCCGCGCCCACCGGAAGGAGCTGACTGGGTTGAAGGCTCTCAAGGGCATCGGACGGCGCTCTCCCTTATGCGACTCCTG
CATTAGGAAGCAGCCCAGTAGTAGGTTGAGGCCGTTGAGCACCGCCGCCGCAAGGAATGGTGCGTGCAGGGAGATGGCGCCCAACAGTCCCCCGGCCACGGGGCCTGCCACCATACCCACGCCGAAACAAGCGCTCATGAGCCCGAAGTGGCGAGCCCGATCTTCCCCATCGGTGATGTCG
GCGATATAGGCGCCAGCAACCGCACCTGTGGCGCCGGTGATGCCGGCCACGATGCGTCCGGCGTAGAGAATCCACAGGACGGGTGTGGTCGCCATGATCGCGTAGTCGATAGTGGCTCCAAGTAGCGAAGCGAGCAGGACTGGGCGGCGGCCAAAGCGGTCGGACAGTGCTCCGAGAACGG
GTGCGCATAGAAATTGCATCAACGCATATAGCGCTAGCAGCACGCCATAGTGACTGGCGATGCTGTCGGAATGGACGATATCCCGCAAGAGGCCCGGCAGTACCGGCATAACCAAGCCTATGCCTACAGCATCCAGGGTGACGGTGCCGAGGATGACGATGAGCGCATTGTTAGATTTCAT
ACACGGTGCCTGACTGCGTTAGCAATTTAACTGTGATAAACTACCGCATTACAGTTTATCGATGATAAGCTGTCAATAGGCATGGTCTAAGAAACCATTATTATCATGACATTAACCTATAAAAATAGAAGTTCCTATTCCGAAGTTCCTATTCTCTAGAAAGTATAGGAACTTCGGATCC
GAATTCGAGCTCCGTCGACACTAGTGCGGCCGCACTCGAGGGCATCAGAGCAGATTGTACTGGTAC
a.Parts are colored as follows: attP site, Origin, oriT, antibiotic resistance cassette, FRT site
Complete plasmid maps
plJAI_69 GAGATTTTGAGACACAAGGTCTCGCGCTGTACATCCTGCCCGCGTTTCTCTAGAGGGCGCGCCTTTACAGCTAGCTCAGTCCTAGGTATTATGCTAGCCAGTTAGCTGTCACCGGATGTGCTTTCCGGTCTGATGAGTCCGTGAGGACGAAACAGCCTCTACAAATAATTTTGTTTAATCA
CACAGGAAAGTACTAGATGCCGATTGCACCGGAATTTCTGAGCCTGGCATATCCGGGTCAAGAATTTCCGGCATATCTGTATGGTCGTGCAAGCCGTGATCCGAAACGTAAAGGTCGTAGCGTTCAGAGCCAGCTGGATGAAGGTCGTGCCACCTGTCTGGATGCAGGTTGGCCGATTGCC
GGTGAATTTAAAGATGTTGATCGTAGCGCAAGCGCATATGCACGTCGTACCCGTGATGAATTTGAAGAAATGATTGCAGGTATTCAGGCAGGCGAATGTCGTATTCTGGTTGCATTTGAAGCAAGCCGTTATTATCGTGATCTGGAAGCATATGTTCGTCTGCGTCGTGTTTGTCGTGAAG
CCGGTGTTCTGCTGTGTTATAATGGTCAGGTTTATGATCTGAGCAAAAGCGCAGATCGTAAAGCAACCGCACAGGATGCAGTTAATGCCGAAGGTGAAGCAGATGATATTCGTGAACGTAATCTGCGTACCACCCGTCTGAATGCAAAACGTGGTGGTGCACATGGTCCGGTTCCGGATGG
TTATAAACGTCGTTATGATCCGGATAGCGGTGATCTGGTTGATCAGATTCCGCATCCTGATCGTGCAGGTCTGATTACCGAAATTTTTCGTCGTGCAGCAGCAGCCGAACCGCTGGCAGCAATTTGCCGTGATCTGAATGAACGTGGTGAAACCACCCATCGTGGTAAAGCATGGCAGCGT
CATCATCTGCATGCAATTCTGCGTAATCCTGCATATATTGGTCATCGTCGTCATCTGGGTGTTGATACCGGTAAAGGTATGTGGGCACCGATTTGTGATGATGAAGATTTTGCAGAAACCTTTCAGGCCGTTCAAGAAATTCTGAGTCTGCCTGGTCGTCAGCTGAGTCCGGGTCCGGAAG
CACAGCATCTGCAGACCGGTATTGCACTGTGTGGTGAACATCCTGATGAACCGCCTCTGCGTAGCGTTACCGTTCGTGGTCGTACCAATTATAACTGTAGCACCCGTTATGATGTTGCCATGCGTGAAGATCGTATGGATGCATTTGTTGAAGAAAGCGTGATTACCTGGCTGGCAAGTGA
TGAAGCAGTTGCAGCCTTTGAAGATAACACCGATGATGAACGTACCCGTAAAGCACGTATTCGTCTGAAAGTTCTGGAAGAACAGCTGGAAGCAGCACAGAAACAGGCACGTACCCTGCGTCCGGATGGCATGGGTATGCTGCTGAGCATTGATAGCCTGGCAGGTCTGGAAGCCGAACTG
ACACCGCAGATTGATAAAGCCCGTCAAGAAAGCCGTAGCCTGCATGTTCCGGCACTGCTGCGTGATCTGCTGGGTAAACCGCGTGCAGATGTGGATCGTGCATGGAATGAAGCACTGACCCTGCCGCAGCGTCGCATGATTCTGCGCATGGTTGTTACCATTCGTCTGTTTAAAGCAGGTA
GCCGTGGTGTTCGTGCAATTGAACCGGGTCGTATTACCCTGAGCTATGTTGGCGAACCGGGTTTTAAACCGGTTGGTGGTAATCGTGCAAAACAGTAACGCATCCTCACGATAATATCCGGGTAGGCGCAATCACTTTCGTCTACTCCGTTACAAAGCGAGGCTGGGTATTTCCCGGCCTT
TCTGTTATCCGAAATCCACTGAAAGCACAGCGGAGATGTGTATAAGAGACAGCTGGACAGTAAGACGGGTAAGCCTGTTGATGATACCGCTGCCTTACTGGGTGCATTAGCCAGTCTGAATGACCTGTCACGGGATAATCCGAAGTGGTCAGACTGGAAAATCAGAGGGCAGGAACTGCTG
AACAGCAAAAAGTCAGATAGCACCACATAGCAGACCCGCCATAAAACGCCCTGAGAAGCCCGTGACGGGCTTTTCTTGTATTATGGGTAGTTTCCTTGCATGAATCCATAAAAGGCGCCTGTAGTGCCATTTACCCCCATTCACTGCCAGAGCCGTGAGCGCAGCGAACTGAATGTCACGA
AAAAGACAGCGACTCAGGTGCCTGATGGTCGGAGACAAAAGGAATATTCAGCGATTTGCCCGAGCTTGCGAGGGTGCTACTTAAGCCTTTAGGGTTTTAAGGTCTGTTTTGTAGAGGAGCAAACAGCGTTTGCGACATCCTTTTGTAATACTGCGGAACTGACTAAAGTAGTGAGTTATAC
ACAGGGCTGGGATCTATTCTTTTTATCTTTTTTTATTCTTTCTTTATTCTATAAATTATAACCACTTGAATATAAACAAAAAAAACACACAAAGGTCTAGCGGAATTTACAGAGGGTCTAGCAGAATTTACAAGTTTTCCAGCAAAGGTCTAGCAGAATTTACAGATACCCACAACTCAAA
GGAAAAGGACTAGTAATTATCATTGACTAGCCCATCTCAATTGGTATAGTGATTAAAATCACCTAGACCAATTGAGATGTATGTCTGAATTAGTTGTTTTCAAAGCAAATGAACTAGCGATTAGTCGCTATGACTTAACGGAGCATGAAACCAAGCTAATTTTATGCTGTGTGGCACTACT
CAACCCCACGATTGAAAACCCTACAAGGAAAGAACGGACGGTATCGTTCACTTATAACCAATACGCTCAGATGATGAACATCAGTAGGGAAAATGCTTATGGTGTATTAGCTAAAGCAACCAGAGAGCTGATGACGAGAACTGTGGAAATCAGGAATCCTTTGGTTAAAGGCTTTGAGATT
TTCCAGTGGACAAACTATGCCAAGTTCTCAAGCGAAAAATTAGAATTAGTTTTTAGTGAAGAGATATTGCCTTATCTTTTCCAGTTAAAAAAATTCATAAAATATAATCTGGAACATGTTAAGTCTTTTGAAAACAAATACTCTATGAGGATTTATGAGTGGTTATTAAAAGAACTAACAC
AAAAGAAAACTCACAAGGCAAATATAGAGATTAGCCTTGATGAATTTAAGTTCATGTTAATGCTTGAAAATAACTACCATGAGTTTAAAAGGCTTAACCAATGGGTTTTGAAACCAATAAGTAAAGATTTAAACACTTACAGCAATATGAAATTGGTGGTTGATAAGCGAGGCCGCCCGAC
TGATACGTTGATTTTCCAAGTTGAACTAGATAGACAAATGGATCTCGTAACCGAACTTGAGAACAACCAGATAAAAATGAATGGTGACAAAATACCAACAACCATTACATCAGATTCCTACCTACATAACGGACTAAGAAAAACACTACACGATGCTTTAACTGCAAAAATTCAGCTCACC
AGTTTTGAGGCAAAATTTTTGAGTGACATGCAAAGTAAGTATGATCTCAATGGTTCGTTCTCATGGCTCACGCAAAAACAACGAACCACACTAGAGAACATACTGGCTAAATACGGAAGGATCTGAGGTTCTTATGGCTCTTGGAATTCGCTTGGATTCTCACCAATAAAAAACGCCCGGC
GGCAACCGAGCGTTCTGAACAAATCCAGATTATCAAAAAGGATCTTCACCTAGATCCTTTTAAATTAAAATGAAGTTTCGGGCACGTAAGAGGTTCCAACTTTCACCATAATGAAATAAGATCACTACCGGGCGTATTTTTTGAGTTATCGAGATTTTCAGGAGCTAAGGAAGCTAAAATG
AGGGAAGCGGTGATCGCCGAAGTATCGACTCAACTATCAGAGGTAGTTGGCGTCATCGAGCGCCATCTCGAACCGACGTTGCTGGCCGTACATTTGTACGGCTCCGCAGTGGATGGCGGCCTGAAGCCACACAGTGATATTGATTTGCTGGTTACGGTGACCGTAAGGCTTGATGAAACAA
CGCGGCGAGCTTTGATCAACGACCTTTTGGAAACTTCGGCTTCCCCTGGAGAGAGCGAGATTCTCCGCGCTGTAGAAGTCACCATTGTTGTGCACGACGACATCATTCCGTGGCGTTATCCAGCTAAGCGCGAACTGCAATTTGGAGAATGGCAGCGCAATGACATTCTTGCAGGTATCTT
CGAGCCAGCCACGATCGACATTGATCTGGCTATCTTGCTGACAAAAGCAAGAGAACATAGCGTTGCCTTGGTAGGTCCAGCGGCGGAGGAACTCTTTGATCCGGTTCCTGAACAGGATCTATTTGAGGCGCTAAATGAAACCTTAACGCTATGGAACTCGCCGCCCGACTGGGCTGGCGAT
GAGCGAAATGTAGTGCTTACGTTGTCCCGCATTTGGTACAGCGCAGTAACCGGCAAAATCGCGCCGAAGGATGTCGCTGCCGACTGGGCAATGGAGCGCCTGCCGGCCCAGTATCAGCCCGTCATACTTGAAGCTAGACAGGCTTATCTTGGACAAGAAGAAGATCGCTTGGCCTCGCGCA
CAGATCAGTTGGAAGAATTTGTCCACTACGTGAAAGGCGAGATCACCAAGGTAGTCGGCAAATAATACTAGCTCCGGCAAAAAAACGGGCAAGGTGTCACCACCCTGCCCTTTTTCTTTAAAACCGAAAAGATTACTTCGCGTT
plJAI_163 TAGGCATGGTCTAAGAAACCATTATTATCATGACATTAACCTATAAAAATAGAAGTTCCTATTCCGAAGTTCCTATTCTCTAGAAAGTATAGGAACTTCGGATCCGAATTCGAGCTCCGTCGACACTAGTGCGGCCGCACTCGAGGGCATCAGAGCAGATTGTACTGGTACTGGTAGCACA
AAAGTCCCTTTGTGCGTCCAAACGGACGCACGGCGCTCTAAAGCGGGTCGCGATCTTTCAGATTCGCTCCTCGCGCTTTCAGTCTTTGTTTTGGCGCATGTCGTTATCGCAAAACCGCTGCACACTTTTGCGCGACATGCTCTGATCCCCCTCATCTGGGGGGGCCTATCTGAGGGAATTT
CCGATCCGGCTCGCCTGAACCATTCTGCTAGCGGTCAACGCATGTGCTTTGCGTTCTGATGAGACAGTGATGTCGAAACCGCCTCTACAAATAATTTTGTTTAATACTATGTTCTTACCGCTTGCAATGACAATGAATGAAACCGATCCTGATCTGGAACTGCTGAAACGTATTGGTAATA
ATGATGCACAGGCCGTTAAAGAAATGGTTACCCGTAAACTGCCTCGTCTGCTGGCACTGGCAAGTCGCCTGCTGGGTGATGCAGATGAAGCACGTGATATTGCACAAGAAAGTTTTCTGCGCATTTGGAAACAGGCAGCAAGCTGGCGTAGCGAACAGGCACGTTTTGATACCTGGCTGCA
TCGTGTTGCACTGAATCTGTGTTATGATCGTCTGCGTCGTCGTAAAGAACATGTGCCGGTTGATAGCGAACATGCCTGTGAAGCACTGGATACCCGTCCGGCACCGGATGAACAGCTGGAAGCAAGCGCACAGAGCCGTCGTATGGCACAGGCACTGGATCAGCTGCCGGATCGTCAGCGT
GAAGCAATTGTTCTGCAGTATTATCAAGAACTGAGCAATACCGAAGCAGCAGCACTGATGCAAATTAGCGTTGAAGCCCTGGAAAGCCTGCTGAGCCGTGCACGTCGTAATCTGCGTAGCCATCTGGCCGAAGCACCGGGTGCAGATCTGAGCGGTCGTCGCAAACCGTAATAAAAAAAAA
AACCCCGCCCCTGACAGGGCGGGGTTTTTTTTTTTCGAGTGTTATAAACCTGTGTGAGAGTTAAGTTTACATGCCTAACCTTAACTTTTACGCAGGTTCAGCTTAGGCGGTAATACGGTTATCCACAGAATCAGGGGATAACGCAGGAAAGAACATGTGAGCAAAAGGCCAGCAAAAGGCC
AGGAACCGTAAAAATGATTCGCACGGGCCCATGGCTAATTCCCATGTCAGCCGTTAAGTGTTCCTGTGTCACTCAAAATTGCTTTGAGAGGCTCTAAGGGCTTCTCAGTGCGTTACATCCCTGGCTTGTTGTCCACAACCGTTAAACCTTAAAAGCTTTAAAAGCCTTATATATTCTTTTT
TTTCTTATAAAACTTAAAACCTTAGAGGCTATTTAAGTTGCTGATTTATATTAATTTTATTGTTCAAACATGAGAGCTTAGTACGTGAAACATGAGAGCTTAGTACGTTAGCCATGAGAGCTTAGTACGTTAGCCATGAGGGTTTAGTTCGTTAAACATGAGAGCTTAGTACGTTAAACAT
GAGAGCTTAGTACGTGAAACATGAGAGCTTAGTACGTACTATCAACAGGTTGAACTGCTGATCTTCAGATCCTCTACGCCGGACGCATCGTGGCCGGATCTTCTTGTAGCTTATCGGCCAGCCTCGCAGAGCAGGATTCCCGTTGAGCACCGCCAGGTGCGAATAAGGGACAGTGAAGAAG
GAACACCCGCTCGCGGGTGGGCCTACTTCACCTATCCTGCCCGGCTGACGCCGTTGGATACACCAAGGAAAGTCTACACGAACCCTTTGGCAAAATCCTGTATATCGTGCGAAAAAGGATGGATATACCGAAAAAATCGCTATAATGACCCCGAAGCAGGGTTATGCAGCGGAAAGTATAC
CTTAAGCTTGGATTCTCACCAATAAAAAACGCCCGGCGGCAACCGAGCGTTCTGAACAAATCCAGATGGAGTTCTGAGGTCATTACTGGATCTATCAACAGGAGTCTTACCAATGCTTAATCAGTGAGGCACCTATCTCAGCGATCTGTCTATTTCGTTCATCCATAGTTGCCTGACTCCC
CGTCGTGTAGATAACTACGATACGGGAGGGCTTACCATCTGGCCCCAGTGCTGCAATGATACCGCGAGAACCACGCTCACCGGCTCCAGATTTATCAGCAATAAACCAGCCAGCCGGAAGGGCCGAGCGCAGAAGTGGTCCTGCAACTTTATCCGCCTCCATCCAGTCTATTAATTGTTGC
CGGGAAGCTAGAGTAAGTAGTTCGCCAGTTAATAGTTTGCGCAACGTTGTTGCCATTGCTACAGGCATCGTGGTGTCACGCTCGTCGTTTGGTATGGCTTCATTCAGCTCCGGTTCCCAACGATCAAGGCGAGTTACATGATCCCCCATGTTGTGCAAAAAAGCGGTTAGCTCCTTCGGTC
CTCCGATCGTTGTCAGAAGTAAGTTGGCCGCAGTGTTATCACTCATGGTTATGGCAGCACTGCATAATTCTCTTACTGTCATGCCATCCGTAAGATGCTTTTCTGTGACTGGTGAGTACTCAACCAAGTCATTCTGAGAATAGTGTATGCGGCGACCGAGTTGCTCTTGCCCGGCGTCAAT
ACGGGATAATACCGCGCCACATAGCAGAACTTTAAAAGTGCTCATCATTGGAAAACGTTCTTCGGGGCGAAAACTCTCAAGGATCTTACCGCTGTTGAGATCCAGTTCGATATAACCCACTCGTGCACCCAACTGATCTTCAGCATCTTTTACTTTCACCAGCGTTTCTGGGTGAGCAAAA
ACAGGAAGGCAAAATGCCGCAAAAAAGGGAATAAGGGCGACACGGAAATGTTGAATACTCATACTCTTCCTTTTTCAATATTATTGAAGCATTTATCAGGGTTATTGTCTCATGAGCGGATACATATTTGAATGTATTTAGAAAAATAAACAAA
93

## Page 95

plJAI_261 TAGGCATGGTCTAAGAAACCATTATTATCATGACATTAACCTATAAAAATAGAAGTTCCTATTCCGAAGTTCCTATTCTCTAGAAAGTATAGGAACTTCGGATCCGAATTCGAGCTCCGTCGACACTAGTGCGGCCGCACTCGAGGGCATCAGAGCAGATTGTACTGGTACTACTCCACCG
TTGGCTTTTTTCCCTATCAGTGATAGAGATTGACATCCCTATCAGTGATAGAGATAATGAGCACAACGATCGTTGGCTGTGTTGACAATTAATCATCGGCTCGTATAATGTGTGGAATTGTGAGCGCTCACAATTAGCTGTCACCGGATGTGCTTTCCGGTCTGATGAGTCCGTGAGGACG
AAACAGCCTCTACAAATAATTTTGTTTAATACTAGAGAAAGAGGAGAAATACTAGATGGTGAGCAAGGGCGAGGAGCTGTTCACCGGGGTGGTGCCCATCCTGGTCGAGCTGGACGGCGACGTAAACGGCCACAAGTTCAGCGTGTCCGGCGAGGGCGAGGGCGATGCCACCTACGGCAAG
CTGACCCTGAAGTTCATCTGCACCACAGGCAAGCTGCCCGTGCCCTGGCCCACCCTCGTGACCACCTTCGGCTACGGCCTGCAATGCTTCGCCCGCTACCCCGACCACATGAAGCTGCACGACTTCTTCAAGTCCGCCATGCCCGAAGGCTACGTCCAGGAGCGCACCATCTTCTTCAAGG
ACGACGGCAACTACAAGACCCGCGCCGAGGTGAAGTTCGAGGGCGACACCCTGGTGAACCGCATCGAGCTGAAGGGCATCGACTTCAAGGAGGACGGCAACATCCTGGGGCACAAGCTGGAGTACAACTACAACAGCCACAACGTCTATATCATGGCCGACAAGCAGAAGAACGGCATCAA
GGTGAACTTCAAGATCCGCCACAACATCGAGGACGGCAGCGTGCAGCTCGCCGACCACTACCAGCAGAACACCCCAATCGGCGACGGCCCCGTGCTGCTGCCCGACAACCACTACCTTAGCTACCAGTCCGCCCTGAGCAAAGACCCCAACGAGAAGCGCGATCACATGGTCCTGCTGGAG
TTCGTGACCGCCGCCGGGATCACTCTCGGCATGGACGAGCTGTACAAGTAATGCTCGTACCAGGCCCCTGCAATTTCAACAGGGGCCTTTTTTTATCCAATTCCATCGGGTCCGAATTTTCGGACCTTTTCTCCGCTCGAGCTCATGTATGTGTCTACGCGAGATTCTCGCCCGAGAACTT
CTGCAAGGCACTGCTCTTGGCTAGGCGGTAATACGGTTATCCACAGAATCAGGGGATAACGCAGGAAAGAACATGTGAGCAAAAGGCCAGCAAAAGGCCAGGAACCGTAAAAATGATTCGCACGGGCCCATGGCTAATTCCCATGTCAGCCGTTAAGTGTTCCTGTGTCACTCAAAATTGC
TTTGAGAGGCTCTAAGGGCTTCTCAGTGCGTTACATCCCTGGCTTGTTGTCCACAACCGTTAAACCTTAAAAGCTTTAAAAGCCTTATATATTCTTTTTTTTCTTATAAAACTTAAAACCTTAGAGGCTATTTAAGTTGCTGATTTATATTAATTTTATTGTTCAAACATGAGAGCTTAGT
ACGTGAAACATGAGAGCTTAGTACGTTAGCCATGAGAGCTTAGTACGTTAGCCATGAGGGTTTAGTTCGTTAAACATGAGAGCTTAGTACGTTAAACATGAGAGCTTAGTACGTGAAACATGAGAGCTTAGTACGTACTATCAACAGGTTGAACTGCTGATCTTCAGATCCTCTACGCCGG
ACGCATCGTGGCCGGATCTTCTTGTAGCTTATCGGCCAGCCTCGCAGAGCAGGATTCCCGTTGAGCACCGCCAGGTGCGAATAAGGGACAGTGAAGAAGGAACACCCGCTCGCGGGTGGGCCTACTTCACCTATCCTGCCCGGCTGACGCCGTTGGATACACCAAGGAAAGTCTACACGAA
CCCTTTGGCAAAATCCTGTATATCGTGCGAAAAAGGATGGATATACCGAAAAAATCGCTATAATGACCCCGAAGCAGGGTTATGCAGCGGAAAGTATACCTTAAGCTTGGATTCTCACCAATAAAAAACGCCCGGCGGCAACCGAGCGTTCTGAACAAATCCAGATGGAGTTCTGAGGTCA
TTACTGGATCTATCAACAGGAGTCCAAGCGAGCTTTAGAAAAACTCATCGAGCATCAAATGAAACTGCAATTTATTCATATCAGGATTATCAATACCATATTTTTGAAAAAGCCGTTTCTGTAATGAAGGAGAAAACTCACCGAGGCAGTTCCATAGGATGGCAAGATCCTGGTATCGGTC
TGCGATTCCGACTCGTCCAACATCAATACAACCTATTAATTTCCCCTCGTCAAAAATAAGGTTATCAAGTGAGAAATCACCATGAGTGACGACTGAATCCGGTGAGAATGGCAAAAGTTTATGCATTTCTTTCCAGACTTGTTCAACAGGCCAGCCATTACGCTCGTCATCAAAATCACTC
GCATCAACCAAACCGTTATTCATTCGTGATTGCGCCTGAGCGAGACGAAATACGCGGTCGCTGTTAAAAGGACAATTACAAACAGGAATCGAATGCAACCGGCGCAGGAACACTGCCAGCGCATCAACAATATTTTCACCTGAATCAGGATATTCTTCTAATACCTGGAATGCTGTTTTCC
CGGGGATCGCAGTGGTGAGTAACCATGCATCATCAGGAGTACGGATAAAATGCTTGATGGTCGGAAGAGGCATAAATTCCGTCAGCCAGTTTAGTCTGACCATCTCATCTGTAACATCATTGGCAACGCTACCTTTGCCATGTTTCAGAAACAACTCTGGCGCATCGGGCTTCCCATACAA
TCGATAGATTGTCGCACCTGATTGCCCGACATTATCGCGAGCCCATTTATACCCATATAAATCAGCATCCATGTTGGAATTTAATCGCGGCCTAGAGCAAGACGTTTCCCGTTGAATATGGCTCATACTCTTCCTTTTTCAATATTATTGAAGCATTTATCAGGGTTATTGTCTCATGAGC
GGATACATATTTGAATGTATTTAGAAAAATAAACAAA
plJAI_365 GAGATTTTGAGACACAAGGTCTCGCGCTGTACATCCTGCCCGCGTTTCTCTAGAGGGCGCGCCTTTACAGCTAGCTCAGTCCTAGGTATTATGCTAGCCAGTTAGCTGTCACCGGATGTGCTTTCCGGTCTGATGAGTCCGTGAGGACGAAACAGCCTCTACAAATAATTTTGTTTAATCA
CACAGGAAAGTACTAGATGCCGATTGCACCGGAATTTCTGAGCCTGGCATATCCGGGTCAAGAATTTCCGGCATATCTGTATGGTCGTGCAAGCCGTGATCCGAAACGTAAAGGTCGTAGCGTTCAGAGCCAGCTGGATGAAGGTCGTGCCACCTGTCTGGATGCAGGTTGGCCGATTGCC
GGTGAATTTAAAGATGTTGATCGTAGCGCAAGCGCATATGCACGTCGTACCCGTGATGAATTTGAAGAAATGATTGCAGGTATTCAGGCAGGCGAATGTCGTATTCTGGTTGCATTTGAAGCAAGCCGTTATTATCGTGATCTGGAAGCATATGTTCGTCTGCGTCGTGTTTGTCGTGAAG
CCGGTGTTCTGCTGTGTTATAATGGTCAGGTTTATGATCTGAGCAAAAGCGCAGATCGTAAAGCAACCGCACAGGATGCAGTTAATGCCGAAGGTGAAGCAGATGATATTCGTGAACGTAATCTGCGTACCACCCGTCTGAATGCAAAACGTGGTGGTGCACATGGTCCGGTTCCGGATGG
TTATAAACGTCGTTATGATCCGGATAGCGGTGATCTGGTTGATCAGATTCCGCATCCTGATCGTGCAGGTCTGATTACCGAAATTTTTCGTCGTGCAGCAGCAGCCGAACCGCTGGCAGCAATTTGCCGTGATCTGAATGAACGTGGTGAAACCACCCATCGTGGTAAAGCATGGCAGCGT
CATCATCTGCATGCAATTCTGCGTAATCCTGCATATATTGGTCATCGTCGTCATCTGGGTGTTGATACCGGTAAAGGTATGTGGGCACCGATTTGTGATGATGAAGATTTTGCAGAAACCTTTCAGGCCGTTCAAGAAATTCTGAGTCTGCCTGGTCGTCAGCTGAGTCCGGGTCCGGAAG
CACAGCATCTGCAGACCGGTATTGCACTGTGTGGTGAACATCCTGATGAACCGCCTCTGCGTAGCGTTACCGTTCGTGGTCGTACCAATTATAACTGTAGCACCCGTTATGATGTTGCCATGCGTGAAGATCGTATGGATGCATTTGTTGAAGAAAGCGTGATTACCTGGCTGGCAAGTGA
TGAAGCAGTTGCAGCCTTTGAAGATAACACCGATGATGAACGTACCCGTAAAGCACGTATTCGTCTGAAAGTTCTGGAAGAACAGCTGGAAGCAGCACAGAAACAGGCACGTACCCTGCGTCCGGATGGCATGGGTATGCTGCTGAGCATTGATAGCCTGGCAGGTCTGGAAGCCGAACTG
ACACCGCAGATTGATAAAGCCCGTCAAGAAAGCCGTAGCCTGCATGTTCCGGCACTGCTGCGTGATCTGCTGGGTAAACCGCGTGCAGATGTGGATCGTGCATGGAATGAAGCACTGACCCTGCCGCAGCGTCGCATGATTCTGCGCATGGTTGTTACCATTCGTCTGTTTAAAGCAGGTA
GCCGTGGTGTTCGTGCAATTGAACCGGGTCGTATTACCCTGAGCTATGTTGGCGAACCGGGTTTTAAACCGGTTGGTGGTAATCGTGCAAAACAGTAACGCATCCTCACGATAATATCCGGGTAGGCGCAATCACTTTCGTCTACTCCGTTACAAAGCGAGGCTGGGTATTTCCCGGCCTT
TCTGTTATCCGAAATCCACTGAAAGCACAGCGGGGCGCGCCTTTACAGCTAGCTCAGTCCTAGGGACTATGCTAGCTACTAGCGCTCAACGGGTGTGCTTCCCGTTCTGATGAGTCCGTGAGGACGAAAGCGCCTCTACAAATAATTTTGTTTAATCACACAGGAAAGTACTAGATGAAAG
TGGCCATTTATGTTCGTGTTAGCACCGATGAACAGGCCAAAGAAGGTTTTAGCATTCCGGCACAGCGTGAACGTCTGCGTGCATTTTGTGCAAGCCAGGGTTGGGAAATTGTGCAAGAATATATTGAAGAAGGTTGGAGCGCAAAAGATCTGGATCGTCCGCAGATGCAGCGTCTGCTGAA
AGATATCAAAAAAGGCAACATTGATATTGTGCTGGTGTATCGTCTGGATCGCCTGACCCGTAGCGTTCTGGATCTGTATCTGCTGCTGCAGACCTTTGAAAAATACAATGTGGCATTTCGTAGCGCCACCGAAGTTTATGATACCAGCACCGCAATGGGTCGTCTGTTTATTACCCTGGTT
GCAGCACTGGCACAGTGGGAACGTGAAAATCTGGCAGAACGTGTTAAATTTGGTATCGAGCAGATGATCGATGAAGGTAAAAAACCGGGTGGTCATAGCCCGTATGGTTACAAATTTGATAAAGACTTCAATTGCACCATTATTGAGGAAGAAGCAGACGTTGTTCGTATGATCTATCGCA
TGTATTGTGATGGTTATGGCTATCGTAGCATTGCAGATCGTCTGAATGAACTGATGGTTAAACCGCGTATTGCCAAAGAATGGAATCATAATAGCGTGCGTGATATCCTGACCAACGATATCTATATTGGCACCTATCGTTGGGGTGATAAAGTTGTTCCGAATAATCATCCGCCTATTAT
TAGCGAAACCCTGTTCAAAAAAGCCCAGAAAGAAAAAGAAAAACGTGGCGTTGATCGTAAACGCGTTGGTAAATTTCTGTTTACCGGTCTGCTGCAGTGTGGTAATTGTGGTGGCCATAAAATGCAGGGCCATTTTGATAAACGTGAGCAGAAAACCTATTACCGTTGTACCAAATGTCAC
CGCATTACCAACGAAAAAAACATTCTGGAACCGCTGCTGGATGAAATTCAGCTGCTGATTACCAGCAAAGAATACTTTATGAGCAAATTCAGCGACCGCTATGATCAGCAAGAGGTTGTTGATGTTAGCGCACTGACAAAAGAACTGGAAAAAATCAAACGCCAGAAAGAGAAATGGTACG
ATCTGTATATGGATGATCGTAACCCGATTCCGAAAGAAGAACTGTTTGCCAAAATTAACGAACTGAACAAAAAAGAAGAAGAAATCTATAGCAAGCTGAGCGAAGTGGAAGAAGATAAAGAACCGGTTGAAGAGAAATATAACCGCCTGAGCAAAATGATCGATTTTAAACAGCAGTTTGA
GCAGGCCAACGACTTTACCAAAAAAGAGCTGCTGTTCAGCATCTTCGAAAAGATTGTGATTTATCGCGAGAAAGGCAAGCTGAAAAAAATCACCCTGGATTACACCCTGAAATAAGGCTCCTTTTGGAGCCTTTTTTTTTAGATGTGTATAAGAGACAGCTGGACAGTAAGACGGGTAAGC
CTGTTGATGATACCGCTGCCTTACTGGGTGCATTAGCCAGTCTGAATGACCTGTCACGGGATAATCCGAAGTGGTCAGACTGGAAAATCAGAGGGCAGGAACTGCTGAACAGCAAAAAGTCAGATAGCACCACATAGCAGACCCGCCATAAAACGCCCTGAGAAGCCCGTGACGGGCTTTT
CTTGTATTATGGGTAGTTTCCTTGCATGAATCCATAAAAGGCGCCTGTAGTGCCATTTACCCCCATTCACTGCCAGAGCCGTGAGCGCAGCGAACTGAATGTCACGAAAAAGACAGCGACTCAGGTGCCTGATGGTCGGAGACAAAAGGAATATTCAGCGATTTGCCCGAGCTTGCGAGGG
TGCTACTTAAGCCTTTAGGGTTTTAAGGTCTGTTTTGTAGAGGAGCAAACAGCGTTTGCGACATCCTTTTGTAATACTGCGGAACTGACTAAAGTAGTGAGTTATACACAGGGCTGGGATCTATTCTTTTTATCTTTTTTTATTCTTTCTTTATTCTATAAATTATAACCACTTGAATATA
AACAAAAAAAACACACAAAGGTCTAGCGGAATTTACAGAGGGTCTAGCAGAATTTACAAGTTTTCCAGCAAAGGTCTAGCAGAATTTACAGATACCCACAACTCAAAGGAAAAGGACTAGTAATTATCATTGACTAGCCCATCTCAATTGGTATAGTGATTAAAATCACCTAGACCAATTG
AGATGTATGTCTGAATTAGTTGTTTTCAAAGCAAATGAACTAGCGATTAGTCGCTATGACTTAACGGAGCATGAAACCAAGCTAATTTTATGCTGTGTGGCACTACTCAACCCCACGATTGAAAACCCTACAAGGAAAGAACGGACGGTATCGTTCACTTATAACCAATACGCTCAGATGA
TGAACATCAGTAGGGAAAATGCTTATGGTGTATTAGCTAAAGCAACCAGAGAGCTGATGACGAGAACTGTGGAAATCAGGAATCCTTTGGTTAAAGGCTTTGAGATTTTCCAGTGGACAAACTATGCCAAGTTCTCAAGCGAAAAATTAGAATTAGTTTTTAGTGAAGAGATATTGCCTTA
TCTTTTCCAGTTAAAAAAATTCATAAAATATAATCTGGAACATGTTAAGTCTTTTGAAAACAAATACTCTATGAGGATTTATGAGTGGTTATTAAAAGAACTAACACAAAAGAAAACTCACAAGGCAAATATAGAGATTAGCCTTGATGAATTTAAGTTCATGTTAATGCTTGAAAATAAC
TACCATGAGTTTAAAAGGCTTAACCAATGGGTTTTGAAACCAATAAGTAAAGATTTAAACACTTACAGCAATATGAAATTGGTGGTTGATAAGCGAGGCCGCCCGACTGATACGTTGATTTTCCAAGTTGAACTAGATAGACAAATGGATCTCGTAACCGAACTTGAGAACAACCAGATAA
AAATGAATGGTGACAAAATACCAACAACCATTACATCAGATTCCTACCTACATAACGGACTAAGAAAAACACTACACGATGCTTTAACTGCAAAAATTCAGCTCACCAGTTTTGAGGCAAAATTTTTGAGTGACATGCAAAGTAAGTATGATCTCAATGGTTCGTTCTCATGGCTCACGCA
AAAACAACGAACCACACTAGAGAACATACTGGCTAAATACGGAAGGATCTGAGGTTCTTATGGCTCTTGGAATTCGCTTGGATTCTCACCAATAAAAAACGCCCGGCGGCAACCGAGCGTTCTGAACAAATCCAGATTATCAAAAAGGATCTTCACCTAGATCCTTTTAAATTAAAATGAA
GTTTCGGGCACGTAAGAGGTTCCAACTTTCACCATAATGAAATAAGATCACTACCGGGCGTATTTTTTGAGTTATCGAGATTTTCAGGAGCTAAGGAAGCTAAAATGAGGGAAGCGGTGATCGCCGAAGTATCGACTCAACTATCAGAGGTAGTTGGCGTCATCGAGCGCCATCTCGAACC
GACGTTGCTGGCCGTACATTTGTACGGCTCCGCAGTGGATGGCGGCCTGAAGCCACACAGTGATATTGATTTGCTGGTTACGGTGACCGTAAGGCTTGATGAAACAACGCGGCGAGCTTTGATCAACGACCTTTTGGAAACTTCGGCTTCCCCTGGAGAGAGCGAGATTCTCCGCGCTGTA
GAAGTCACCATTGTTGTGCACGACGACATCATTCCGTGGCGTTATCCAGCTAAGCGCGAACTGCAATTTGGAGAATGGCAGCGCAATGACATTCTTGCAGGTATCTTCGAGCCAGCCACGATCGACATTGATCTGGCTATCTTGCTGACAAAAGCAAGAGAACATAGCGTTGCCTTGGTAG
GTCCAGCGGCGGAGGAACTCTTTGATCCGGTTCCTGAACAGGATCTATTTGAGGCGCTAAATGAAACCTTAACGCTATGGAACTCGCCGCCCGACTGGGCTGGCGATGAGCGAAATGTAGTGCTTACGTTGTCCCGCATTTGGTACAGCGCAGTAACCGGCAAAATCGCGCCGAAGGATGT
CGCTGCCGACTGGGCAATGGAGCGCCTGCCGGCCCAGTATCAGCCCGTCATACTTGAAGCTAGACAGGCTTATCTTGGACAAGAAGAAGATCGCTTGGCCTCGCGCACAGATCAGTTGGAAGAATTTGTCCACTACGTGAAAGGCGAGATCACCAAGGTAGTCGGCAAATAATACTAGCTC
CGGCAAAAAAACGGGCAAGGTGTCACCACCCTGCCCTTTTTCTTTAAAACCGAAAAGATTACTTCGCGTT
plAF_1013 GGAATTCTAAAGATCTTTGACAGCTAGCTCAGTCCTAGGTATAATACTAGTCGAGGACCAACGCATTAGTCGTTTTAGAGCTAGAAATAGCAAGTTAAAATAAGGCTAGTCCGTTATCAACTTGAAAAAGTGGCACCGAGTCGGTGCTTTTTTTGAAGCTTGGGCCCGAACAAAAACTCAT
CTCAGAAGAGGATCTGAATAGCGCCGTCGACCATCATCATCATCATCATTGAGTTTAAACGGTCTCCAGCTTGGCTGTTTTGGCGGATGAGAGAAGATTTTCAGCCTGATACAGATTAAATCAGAACGCAGAAGCGGTCTGATAAAACAGAATTTGCCTGGCGGCAGTAGCGCGGTGGTCC
CACCTGACCCCATGCCGAACTCAGAAGTGAAACGCCGTAGCGCCGATGGTAGTGTGGGGTCTCCCCATGCGAGAGTAGGGAACTGCCAGGCATCAAATAAAACGAAAGGCTCAGTCGAAAGACTGGGCCTTTCGTTTTATCTGTTGTTTGTCGGTGAACTGGATCCTTACTCGAGTCTAGA
CTGCAGGCTTCCTCGCTCACTGACTCGCTGCGCTCGGTCGTTCGGCTGCGGCGAGCGGTATCAGCTCACTCAAAGGCGGTAATACGGTTATCCACAGAATCAGGGGATAACGCAGGAAAGAACATGTGAGCAAAAGGCCAGCAAAAGGCCAGGAACCGTAAAAAGGCCGCGTTGCTGGCGT
TTTTCCACAGGCTCCGCCCCCCTGACGAGCATCACAAAAATCGACGCTCAAGTCAGAGGTGGCGAAACCCGACAGGACTATAAAGATACCAGGCGTTTCCCCCTGGAAGCTCCCTCGTGCGCTCTCCTGTTCCGACCCTGCCGCTTACCGGATACCTGTCCGCCTTTCTCCCTTCGGGAAG
CGTGGCGCTTTCTCATAGCTCACGCTGTAGGTATCTCAGTTCGGTGTAGGTCGTTCGCTCCAAGCTGGGCTGTGTGCACGAACCCCCCGTTCAGCCCGACCGCTGCGCCTTATCCGGTAACTATCGTCTTGAGTCCAACCCGGTAAGACACGACTTATCGCCACTGGCAGCAGCCACTGGT
AACAGGATTAGCAGAGCGAGGTATGTAGGCGGTGCTACAGAGTTCTTGAAGTGGTGGCCTAACTACGGCTACACTAGAAGAACAGTATTTGGTATCTGCGCTCTGCTGAAGCCAGTTACCTTCGGAAAAAGAGTTGGTAGCTCTTGATCCGGCAAACAAACCACCGCTGGTAGCGGTGGTT
TTTTTGTTTGCAAGCAGCAGATTACGCGCAGAAAAAAAGGATCTCAAGAAGATCCTTTGATCTTTTCTACGGGGTCTGACGCTCAGTGGAACGAAAACTCACGTTAAGGGATTTTGGTCATGAGATTATCAAAAAGGATCTTCACCTAGATCCTTTTAAATTAAAAATGAAGTTTTAAATC
AATCTAAAGTATATATGAGTAAACTTGGTCTGACAGTTAATTCGCTTCACCCATTTCACGTGCGAAGGTACGGGCAAGATCACAGATGGTCGGGATACTCCCAGGCGTCGTCACATGCGTTTGCACCATGCCGCTAGTCAGTTGAAGCAGCGCATCACGACAGCCTGCTGGGCTTTGATCA
TAATCCAGAATAAAAACATGCATCGGGCGCAGACGCTTAGCCAGAACATCCAGCGCCCACGCGAAAACATTGTACAGATCCCCATTTGGTGCCAGCAGCTCCGGCGCACGGAACAGGGTGAACAGGGTATCACCAATGTGCGGACGCGGACCTGCGTTAGACTGAGGTTCCGCACCCTGCG
GAGGAACTGCCGTACCGCTCAGTTGACCCCAATCTTCACGCCAACTGCCACCGCCTTGCAGGTAACGGACAGTGTTCGCCAGCAGGCCATATACACGACGAATCGCTGCCAGCATCGCCAGATCCAGGCGTTCACCAGGACGTTGACGTTTCGCCAGACGGTCGATATGACGATCTTCTGG
CAGCGCCCCCAGCACGATATTGGTCCCAGGCAGAGTAGGCGGAATCAGTGCAACGAATGCCAGGACGGCCTGTGGGGTCATAGAACCCATCAGATAACGTGCAGCAGGATAGCACAGCAGAGCCGCAATCGGGTGACGATCAAAAATCAGGGTCAGGGCAGGCGGCGGCGCATGGCTACTG
CCGGCTTCACCACCAATATGCGGCGCCAGAACCGCATCGGTTACTGCGTAAGGCATACCCATCGTGATTTGCGCACTGGTCATCACTACGGCTGCATCACCGGCGCTGATTTCCCCTTGGTCCAGACGATGCTGGGTCGTATAGATATTAGCAATAGTTTCACTCGCGCCCAGCACCTGCC
AATACGTCATCGGTTCAGGCACATAAACAATATCATCACGGCTGCCCAGCGCAACCAGTAATTGGGTCGTGGTGGTTTTACCCATACCATGCGGCCCATCAATGTATACGCGTAACAGGGTCGGCATCTTTTGCTCCAGACGAACCTCAGTGGCCTCCTGCTGACGACGCGGACGCAGTGC
GGTACGACGATTAGAATGACCACGGCTGCGCGCTGCCTGATCGAAAGCAGATGCATGCTGGTGACACGGATAGCTCGCCATAAAAAAAAACCTCCTTATAATATTTTTTGCGATCGATGTGCCAATAGGCGTTTGTAGTGCTCGTTACCAATGCTTAATCAGTGAGGCACCTATCTCAGCG
ATCTGTCTATTTCGTTCATCCATAGTTGCCTGACTCCCCGTCGTGTAGATAACTACGATACGGGAGGGCTTACCATCTGGCCCCAGTGCTGCAATGATACCGCGAGACCCACGCTCACCGGCTCCAGATTTATCAGCAATAAACCAGCCAGCCGGAAGGGCCGAGCGCAGAAGTGGTCCTG
CAACTTTATCCGCCTCCATCCAGTCTATTAATTGTTGCCGGGAAGCTAGAGTAAGTAGTTCGCCAGTTAATAGTTTGCGCAACGTTGTTGCCATTGCTACAGGCATCGTGGTGTCACGCTCGTCGTTTGGTATGGCTTCATTCAGCTCCGGTTCCCAACGATCAAGGCGAGTTACATGATC
CCCCATGTTGTGCAAAAAAGCGGTTAGCTCCTTCGGTCCTCCGATCGTTGTCAGAAGTAAGTTGGCCGCAGTGTTATCACTCATGGTTATGGCAGCACTGCATAATTCTCTTACTGTCATGCCATCCGTAAGATGCTTTTCTGTGACTGGTGAGTACTCAACCAAGTCATTCTGAGAATAG
TGTATGCGGCGACCGAGTTGCTCTTGCCCGGCGTCAATACGGGATAATACCGCGCCACATAGCAGAACTTTAAAAGTGCTCATCATTGGAAAACGTTCTTCGGGGCGAAAACTCTCAAGGATCTTACCGCTGTTGAGATCCAGTTCGATGTAACCCACTCGTGCACCCAACTGATCTTCAG
CATCTTTTACTTTCACCAGCGTTTCTGGGTGAGCAAAAACAGGAAGGCAAAATGCCGCAAAAAAGGGAATAAGGGCGACACGGAAATGTTGAATACTCATACTCTTCCTTTTTCAATATTATTGAAGCATTTATCAGGGTTATTGTCTCATGAGCGGATACATATTTGAATGTATTTAGAA
AAATAAACAAATAGGGGTTCCGCGCACATTTCCCCGAAAAGTGCCACCTGACGTCTAAGAAACCATTATTATCATGACATTAACCTATAAAAATAGGCGTATCACGAGGCAGAATTTCAGATAAAAAAAATCCTTAGCTTTCGCTAAGGATGATTTCT
pCHR_1013 ACGTAAGAGGTTCCAACTTTCACCATAATGAAATAAGATCACTACCGGGCGTATTTTTTGAGTTATCGAGATTTTCAGGAGCTAAGGAAGCTAAAATGAGCCATATTCAACGGGAAACGTCTTGCTCGAGGCCGCGATTAAATTCCAACATGGATGCTGATTTATATGGGTATAAATGGGC
TCGCGATAATGTCGGGCAATCAGGTGCGACAATCTATCGATTGTATGGGAAGCCCGATGCGCCAGAGTTGTTTCTGAAACATGGCAAAGGTAGCGTTGCCAATGATGTTACAGATGAGATGGTCAGGCTAAACTGGCTGACGGAATTTATGCCTCTTCCGACCATCAAGCATTTTATCCGT
ACTCCTGATGATGCATGGTTACTCACCACTGCGATCCCAGGGAAAACAGCATTCCAGGTATTAGAAGAATATCCTGATTCAGGTGAAAATATTGTTGATGCGCTGGCAGTGTTCCTGCGCCGGTTGCATTCGATTCCTGTTTGTAATTGTCCTTTTAACGGCGATCGCGTATTTCGTCTCG
CTCAGGCGCAATCACGAATGAATAACGGTTTGGTTGGTGCGAGTGATTTTGATGACGAGCGTAATGGCTGGCCTGTTGAACAAGTCTGGAAAGAAATGCATAAGCTTTTGCCATTCTCACCGGATTCAGTCGTCACTCATGGTGATTTCTCACTTGATAACCTTATTTTTGACGAGGGGAA
ATTAATAGGTTGTATTGATGTTGGACGAGTCGGAATCGCAGACCGATACCAGGATCTTGCCATCCTATGGAACTGCCTCGGTGAGTTTTCTCCTTCATTACAGAAACGGCTTTTTCAAAAATATGGTATTGATAATCCTGATATGAATAAATTGCAGTTTCACTTGATGCTCGATGAGTTT
TTCTGAGGGCGGATCCCCCTCAAGTCAAAAGCCTCCGGTCGGAGGTTTTTGACTTTCTGCTATGGAGGTCAGGTATGATTTTTATGACAACTTGACGGCTACATCATTCACTTTTTCTTCACAACCGGCACGGAACTCGCTCGGGCTGGCCCCGGTGCATTTTTTAAATACCCGCGAGAAA
TAGAGTTGATCGTCAAAACCAACATTGCGACCGACGGTGGCGATAGGCATCCGGGTGGTGCTCAAAAGCAGCTTCGCCTGGCTGATACGTTGGTCCTCGCGCCAGCTTAAGACGCTAATCCCTAACTGCTGGCGGAAAAGATGTGACAGACGCGACGGCGACAAGCAAACATGCTGTGCGA
CGCTGGCGATATCAAAATTGCTGTCTGCCAGGTGATCGCTGATGTACTGACAAGCCTCGCGTACCCGATTATCCATCGGTGGATGGAGCGACTCGTTAATCGCTTCCATGCGCCGCAGTAACAATTGCTCAAGCAGATTTATCGCCAGCAGCTCCGAATAGCGCCCTTCCCCTTGCCCGGC
GTTAATGATTTGCCCAAACAGGTCGCTGAAATGCGGCTGGTGCGCTTCATCCGGGCGAAAGAACCCCGTATTGGCAAATATTGACGGCCAGTTAAGCCATTCATGCCAGTAGGCGCGCGGACGAAAGTAAACCCACTGGTGATACCATTCGCGAGCCTCCGGATGACGACCGTAGTGATGA
ATCTCTCCTGGCGGGAACAGCAAAATATCACCCGGTCGGCAAACAAATTCTCGTCCCTGATTTTTCACCACCCCCTGACCGCGAATGGTGAGATTGAGAATATAACCTTTCATTCCCAGCGGTCGGTCGATAAAAAAATCGAGATAACCGTTGGCCTCAATCGGCGTTAAACCCGCCACCA
GATGGGCATTAAACGAGTATCCCGGCAGCAGGGGATCATTTTGCGCTTCAGCCATACTTTTCATACTCCCGCCATTCAGAGAAGAAACCAATTGTCCATATTGCATCAGACATTGCCGTCACTGCGTCTTTTACTGGCTCTTCTCGCTAACCAAACCGGTAACCCCGCTTATTAAAAGCAT
TCTGTAACAAAGCGGGACCAAAGCCATGACAAAAACGCGTAACAAAAGTGTCTATAATCACGGCAGAAAAGTCCACATTGATTATTTGCACGGCGTCACACTTTGCTATGCCATAACATTTTTATCCATAAGATTAGCGGATCCTACCTGACGCTTTTTATCGCAACTCTCTACTGTTTCT
CCATACCCGTTTTTTTGGGCTAGCACCGCCTATCTCGTGTGAGATAGGCGGAGATACGAACTTTAAGAAGGAGATATACCATGGATAAGAAATACTCAATAGGCTTAGATATCGGCACAAATAGCGTCGGATGGGCGGTGATCACTGATGAATATAAGGTTCCGTCTAAAAAGTTCAAGGT
TCTGGGAAATACAGACCGCCACAGTATCAAAAAAAATCTTATAGGGGCTCTTTTATTTGACAGTGGAGAGACAGCGGAAGCGACTCGTCTCAAACGGACAGCTCGTAGAAGGTATACACGTCGGAAGAATCGTATTTGTTATCTACAGGAGATTTTTTCAAATGAGATGGCGAAAGTAGAT
GATAGTTTCTTTCATCGACTTGAAGAGTCTTTTTTGGTGGAAGAAGACAAGAAGCATGAACGTCATCCTATTTTTGGAAATATAGTAGATGAAGTTGCTTATCATGAGAAATATCCAACTATCTATCATCTGCGAAAAAAATTGGTAGATTCTACTGATAAAGCGGATTTGCGCTTAATCT
ATTTGGCCTTAGCGCATATGATTAAGTTTCGTGGTCATTTTTTGATTGAGGGAGATTTAAATCCTGATAATAGTGATGTGGACAAACTATTTATCCAGTTGGTACAAACCTACAATCAATTATTTGAAGAAAACCCTATTAACGCAAGTGGAGTAGATGCTAAAGCGATTCTTTCTGCACG
ATTGAGTAAATCAAGACGATTAGAAAATCTCATTGCTCAGCTCCCCGGTGAGAAGAAAAATGGCTTATTTGGGAATCTCATTGCTTTGTCATTGGGTTTGACCCCTAATTTTAAATCAAATTTTGATTTGGCAGAAGATGCTAAATTACAGCTTTCAAAAGATACTTACGATGATGATTTA
GATAATTTATTGGCGCAAATTGGAGATCAATATGCTGATTTGTTTTTGGCAGCTAAGAATTTATCAGATGCTATTTTACTTTCAGATATCCTAAGAGTAAATACTGAAATAACTAAGGCTCCCCTATCAGCTTCAATGATTAAACGCTACGATGAACATCATCAAGACTTGACTCTTTTAA
AAGCTTTAGTTCGACAACAACTTCCAGAAAAGTATAAAGAAATCTTTTTTGATCAATCAAAAAACGGATATGCAGGTTATATTGATGGGGGAGCTAGCCAAGAAGAATTTTATAAATTTATCAAACCAATTTTAGAAAAAATGGATGGTACTGAGGAATTATTGGTGAAACTAAATCGTGA
AGATTTGCTGCGCAAGCAACGGACCTTTGACAACGGCTCTATTCCCCATCAAATTCACTTGGGTGAGCTGCATGCTATTTTGAGAAGACAAGAAGACTTTTATCCATTTTTAAAAGACAATCGTGAGAAGATTGAAAAAATCTTGACTTTTCGAATTCCTTATTATGTTGGTCCATTGGCG
CGTGGCAATAGTCGTTTTGCATGGATGACTCGGAAGTCTGAAGAAACAATTACCCCATGGAATTTTGAAGAAGTTGTCGATAAAGGTGCTTCAGCTCAATCATTTATTGAACGCATGACAAACTTTGATAAAAATCTTCCAAATGAAAAAGTACTACCAAAACATAGTTTGCTTTATGAGT
ATTTTACGGTTTATAACGAATTGACAAAGGTCAAATATGTTACTGAAGGAATGCGAAAACCAGCATTTCTTTCAGGTGAACAGAAGAAAGCCATTGTTGATTTACTCTTCAAAACAAATCGAAAAGTAACCGTTAAGCAATTAAAAGAAGATTATTTCAAAAAAATAGAATGTTTTGATAG
TGTTGAAATTTCAGGAGTTGAAGATAGATTTAATGCTTCATTAGGTACCTACCATGATTTGCTAAAAATTATTAAAGATAAAGATTTTTTGGATAATGAAGAAAATGAAGATATCTTAGAGGATATTGTTTTAACATTGACCTTATTTGAAGATAGGGAGATGATTGAGGAAAGACTTAAA
ACATATGCTCACCTCTTTGATGATAAGGTGATGAAACAGCTTAAACGTCGCCGTTATACTGGTTGGGGACGTTTGTCTCGAAAATTGATTAATGGTATTAGGGATAAGCAATCTGGCAAAACAATATTAGATTTTTTGAAATCAGATGGTTTTGCCAATCGCAATTTTATGCAGCTGATCC
ATGATGATAGTTTGACATTTAAAGAAGACATTCAAAAAGCACAAGTGTCTGGACAAGGCGATAGTTTACATGAACATATTGCAAATTTAGCTGGTAGCCCTGCTATTAAAAAAGGTATTTTACAGACTGTAAAAGTTGTTGATGAATTGGTCAAAGTAATGGGGCGGCATAAGCCAGAAAA
TATCGTTATTGAAATGGCACGTGAAAATCAGACAACTCAAAAGGGCCAGAAAAATTCGCGAGAGCGTATGAAACGAATCGAAGAAGGTATCAAAGAATTAGGAAGTCAGATTCTTAAAGAGCATCCTGTTGAAAATACTCAATTGCAAAATGAAAAGCTCTATCTCTATTATCTCCAAAAT
GGAAGAGACATGTATGTGGACCAAGAATTAGATATTAATCGTTTAAGTGATTATGATGTCGATCACATTGTTCCACAAAGTTTCCTTAAAGACGATTCAATAGACAATAAGGTCTTAACGCGTTCTGATAAAAATCGTGGTAAATCGGATAACGTTCCAAGTGAAGAAGTAGTCAAAAAGA
TGAAAAACTATTGGAGACAACTTCTAAACGCCAAGTTAATCACTCAACGTAAGTTTGATAATTTAACGAAAGCTGAACGTGGAGGTTTGAGTGAACTTGATAAAGCTGGTTTTATCAAACGCCAATTGGTTGAAACTCGCCAAATCACTAAGCATGTGGCACAAATTTTGGATAGTCGCAT
GAATACTAAATACGATGAAAATGATAAACTTATTCGAGAGGTTAAAGTGATTACCTTAAAATCTAAATTAGTTTCTGACTTCCGAAAAGATTTCCAATTCTATAAAGTACGTGAGATTAACAATTACCATCATGCCCATGATGCGTATCTAAATGCCGTCGTTGGAACTGCTTTGATTAAG
AAATATCCAAAACTTGAATCGGAGTTTGTCTATGGTGATTATAAAGTTTATGATGTTCGTAAAATGATTGCTAAGTCTGAGCAAGAAATAGGCAAAGCAACCGCAAAATATTTCTTTTACTCTAATATCATGAACTTCTTCAAAACAGAAATTACACTTGCAAATGGAGAGATTCGCAAAC
GCCCTCTAATCGAAACTAATGGGGAAACTGGAGAAATTGTCTGGGATAAAGGGCGAGATTTTGCCACAGTGCGCAAAGTATTGTCCATGCCCCAAGTCAATATTGTCAAGAAAACAGAAGTACAGACAGGCGGATTCTCCAAGGAGTCAATTTTACCAAAAAGAAATTCGGACAAGCTTAT
TGCTCGTAAAAAAGACTGGGATCCAAAAAAATATGGTGGTTTTGATAGTCCAACGGTAGCTTATTCAGTCCTAGTGGTTGCTAAGGTGGAAAAAGGGAAATCGAAGAAGTTAAAATCCGTTAAAGAGTTACTAGGGATCACAATTATGGAAAGAAGTTCCTTTGAAAAAAATCCGATTGAC
TTTTTAGAAGCTAAAGGATATAAGGAAGTTAAAAAAGACTTAATCATTAAACTACCTAAATATAGTCTTTTTGAGTTAGAAAACGGTCGTAAACGGATGCTGGCTAGTGCCGGAGAATTACAAAAAGGAAATGAGCTGGCTCTGCCAAGCAAATATGTGAATTTTTTATATTTAGCTAGTC
ATTATGAAAAGTTGAAGGGTAGTCCAGAAGATAACGAACAAAAACAATTGTTTGTGGAGCAGCATAAGCATTATTTAGATGAGATTATTGAGCAAATCAGTGAATTTTCTAAGCGTGTTATTTTAGCAGATGCCAATTTAGATAAAGTTCTTAGTGCATATAACAAACATAGAGACAAACC
AATACGTGAACAAGCAGAAAATATTATTCATTTATTTACGTTGACGAATCTTGGAGCTCCCGCTGCTTTTAAATATTTTGATACAACAATTGATCGTAAACGATATACGTCTACAAAAGAAGTTTTAGATGCCACTCTTATCCATCAATCCATCACTGGTCTTTATGAAACACGCATTGAT
TTGAGTCAGCTAGGAGGTGACTGATCCTAGACCGGGTTTTCTTTGCCTCACGATCGCCCCCAAAACACATAACCAATTGTATTTATTGAAAAATAAATAGATACAACTCACTAAACATAGCAATTCAGATCTCTCACCTACCAAACAATGCCCCCCTGCAAAAAATAAATTCATATAAAAA
ACATACAGATAACCATCTGCGGTGATAAATTATCTCTGGCGGTGTTGACATAAATACCACTGGCGGTGATACTGAGCACATCAGCAGGACGCACTGACCACCATGAAGGTGACGCTCTTAAAAATTAAGCCCTGAAGAAGGGCAGCATTCAAAGCAGAAGGCTTTGGGGTGTGTGATACGA
AACGAAGCATTGGCCGTAAGTGCGATTCCGGATTACTAATCAGCCCGGCATTTCGCGGGCGATATTTTCACAGCTATTTCAGGAGTTCAGCCATGAACGCTTATTACATTCAGGATCGTCTTGAGGCTCAGAGCTGGGCGCGTCACTACCAGCAGCTCGCCCGTGAAGAGAAAGAGGCAGA
ACTGGCAGACGACATGGAAAAAGGCCTGCCCCAGCACCTGTTTGAATCGCTATGCATCGATCATTTGCAACGCCACGGGGCCAGCAAAAAATCCATTACCCGTGCGTTTGATGACGATGTTGAGTTTCAGGAGCGCATGGCAGAACACATCCGGTACATGGTTGAAACCATTGCTCACCAC
CAGGTTGATATTGATTCAGAGGTATAAAACGAATGAGTACTGCACTCGCAACGCTGGCTGGGAAGCTGGCTGAACGTGTCGGCATGGATTCTGTCGACCCACAGGAACTGATCACCACTCTTCGCCAGACGGCATTTAAAGGTGATGCCAGCGATGCGCAGTTCATCGCATTACTGATCGT
TGCCAACCAGTACGGCCTTAATCCGTGGACGAAAGAAATTTACGCCTTTCCTGATAAGCAGAATGGCATCGTTCCGGTGGTGGGCGTTGATGGCTGGTCCCGCATCATCAATGAAAACCAGCAGTTTGATGGCATGGACTTTGAGCAGGACAATGAATCCTGTACATGCCGGATTTACCGC
AAGGACCGTAATCATCCGATCTGCGTTACCGAATGGATGGATGAATGCCGCCGCGAACCATTCAAAACTCGCGAAGGCAGAGAAATCACGGGGCCGTGGCAGTCGCATCCCAAACGGATGTTACGTCATAAAGCCATGATTCAGTGTGCCCGTCTGGCCTTCGGATTTGCTGGTATCTATG
ACAAGGATGAAGCCGAGCGCATTGTCGAAAATACTGCATACACTGCAGAACGTCAGCCGGAACGCGACATCACTCCGGTTAACGATGAAACCATGCAGGAGATTAACACTCTGCTGATCGCCCTGGATAAAACATGGGATGACGACTTATTGCCGCTCTGTTCCCAGATATTTCGCCGCGA
CATTCGTGCATCGTCAGAACTGACACAGGCCGAAGCAGTAAAAGCTCTTGGATTCCTGAAACAGAAAGCCGCAGAGCAGAAGGTGGCAGCATGACACCGGACATTATCCTGCAGCGTACCGGGATCGATGTGAGAGCTGTCGAACAGGGGGAAGATGCGTGGCACAAATTACGGCTCGGCG
TCATCACCGCTTCAGAAGTTCACAACGTGATAGCAAAACCCCGCTCCGGAAAGAAGTGGCCTGACATGAAAATGTCCTACTTCCACACCCTGCTTGCTGAGGTTTGCACCGGTGTGGCTCCGGAAGTTAACGCTAAAGCACTGGCCTGGGGAAAACAGTACGAGAACGACGCCAGAACCCT
GTTTGAATTTACTTCCGGCGTGAATGTTACTGAATCCCCGATCATCTATCGCGACGAAAGTATGCGTACCGCCTGCTCTCCCGATGGTTTATGCAGTGACGGCAACGGCCTTGAACTGAAATGCCCGTTTACCTCCCGGGATTTCATGAAGTTCCGGCTCGGTGGTTTCGAGGCCATAAAG
TCAGCTTACATGGCCCAGGTGCAGTACAGCATGTGGGTGACGCGAAAAAATGCCTGGTACTTTGCCAACTATGACCCGCGTATGAAGCGTGAAGGCCTGCATTATGTCGTGATTGAGCGGGATGAAAAGTACATGGCGAGTTTTGACGAGATCGTGCCGGAGTTCATCGAAAAAATGGACG
AGGCACTGGCTGAAATTGGTTTTGTATTTGGGGAGCAATGGCGATGACGCATCCTCACGATAATATCCGGGTAGGCGCAATCACTTTCGTCTACTCCGTTACAAAGCGAGGCTGGGTATTTCCCGGCCTTTCTGTTATCCGAAATCCACTGAAAGCACAGCGGAGATGTGTATAAGAGACA
GCTGGACAGTAAGACGGGTAAGCCTGTTGATGATACCGCTGCCTTACTGGGTGCATTAGCCAGTCTGAATGACCTGTCACGGGATAATCCGAAGTGGTCAGACTGGAAAATCAGAGGGCAGGAACTGCTGAACAGCAAAAAGTCAGATAGCACCACATAGCAGACCCGCCATAAAACGCCC
TGAGAAGCCCGTGACGGGCTTTTCTTGTATTATGGGTAGTTTCCTTGCATGAATCCATAAAAGGCGCCTGTAGTGCCATTTACCCCCATTCACTGCCAGAGCCGTGAGCGCAGCGAACTGAATGTCACGAAAAAGACAGCGACTCAGGTGCCTGATGGTCGGAGACAAAAGGAATATTCAG
CGATTTGCCCGAGCTTGCGAGGGTGCTACTTAAGCCTTTAGGGTTTTAAGGTCTGTTTTGTAGAGGAGCAAACAGCGTTTGCGACATCCTTTTGTAATACTGCGGAACTGACTAAAGTAGTGAGTTATACACAGGGCTGGGATCTATTCTTTTTATCTTTTTTTATTCTTTCTTTATTCTA
TAAATTATAACCACTTGAATATAAACAAAAAAAACACACAAAGGTCTAGCGGAATTTACAGAGGGTCTAGCAGAATTTACAAGTTTTCCAGCAAAGGTCTAGCAGAATTTACAGATACCCACAACTCAAAGGAAAAGGACTAGTAATTATCATTGACTAGCCCATCTCAATTGGTATAGTG
ATTAAAATCACCTAGACCAATTGAGATGTATGTCTGAATTAGTTGTTTTCAAAGCAAATGAACTAGCGATTAGTCGCTATGACTTAACGGAGCATGAAACCAAGCTAATTTTATGCTGTGTGGCACTACTCAACCCCACGATTGAAAACCCTACAAGGAAAGAACGGACGGTATCGTTCAC
TTATAACCAATACGTTCAGATGATGAACATCAGTAGGGAAAATGCTTATGGTGTATTAGCTAAAGCAACCAGAGAGCTGATGACGAGAACTGTGGAAATCAGGAATCCTTTGGTTAAAGGCTTTGAGATTTTCCAGTGGACAAACTATGCCAAGTTCTCAAGCGAAAAATTAGAATTAGTT
TTTAGTGAAGAGATATTGCCTTATCTTTTCCAGTTAAAAAAATTCATAAAATATAATCTGGAACATGTTAAGTCTTTTGAAAACAAATACTCTATGAGGATTTATGAGTGGTTATTAAAAGAACTAACACAAAAGAAAACTCACAAGGCAAATATAGAGATTAGCCTTGATGAATTTAAGT
TCATGTTAATGCTTGAAAATAACTACCATGAGTTTAAAAGGCTTAACCAATGGGTTTTGAAACCAATAAGTAAAGATTTAAACACTTACAGCAATATGAAATTGGTGGTTGATAAGCGAGGCCGCCCGACTGATACGTTGATTTTCCAAGTTGAACTAGATAGACAAATGGATCTCGTAAC
CGAACTTGAGAACAACCAGATAAAAATGAATGGTGACAAAATACCAACAACCATTACATCAGATTCCTACCTACATAACGGACTAAGAAAAACACTACACGATGCTTTAACTGCAAAAATTCAGCTCACCAGTTTTGAGGCAAAATTTTTGAGTGACATGCAAAGTAAGTATGATCTCAAT
GGTTCGTTCTCATGGCTCACGCAAAAACAACGAACCACACTAGAGAACATACTGGCTAAATACGGAAGGATCTGAGGTTCTTATGGCTCTTGTATCTATCAGTGAAGCATCAAGACTAACAAACAAAAGTAGAACAACTGTTCACCGTTACATATCAAAGGGAAAACTGTCCATATGCACA
GATGAAAACGGTGTAAAAAAGATAGATACATCAGAGCTTTTACGAGTTTTTGGTGCATTCAAAGCTGTTCACCATGAACAGATCGACAATGTAACAGATGAACAGCATGTAACACCTAATAGAACAGGTGAAACCAGTAAAACAAAGCAACTAGAACATGAAATTGAACACCTGAGACAAC
TTGTTACAGCTCAACAGTCACACATAGACAGCCTGAAACAGGCGATGCTGCTTATCGAATCAAAGCTGCCGACAACACGGGAGCCAGTGACGCCTCCCGTGGGGAAAAAATCATGGCAATTCTGGAAGAAATAGCGCTTTCAGCCGGCAAACCGGCTGAAGCCGGATCTGCGATTCTGATA
ACAAACTAGCAACACCAGAACAGCCCGTTTGCGGGCAGCAAAACCCGTCAGCTGTCTCTTATACACATCTCGTTGTTCCATACAACCTCCTTAGTACATGCAACCATTATCACCGCCAGAGGTAAAATAGTCAACACGCACGGTGTTAGATATTTATCCCTTGCGGTGATAGATTTAACGT
ATGAGCACAAAAAAGAAACCATTAACACAAGAGCAGCTTGAGGACGCACGTCGCCTTAAAGCAATTTATGAAAAAAAGAAAAATGAACTTGGCTTATCCCAGGAATCTGTCGCAGACAAGATGGGGATGGGGCAGTCAGGCGTTGGTGCTTTATTTAATGGCATCAATGCATTAAATGCTT
ATAACGCCGCATTGCTTACAAAAATTCTCAAAGTTAGCGTTGAAGAATTTAGCCCTTCAATCGCCAGAGAAATCTACGAGATGTATGAAGCGGTTAGTATGCAGCCGTCACTTAGAAGTGAGTATGAGTACCCTGTTTTTTCTCATGTTCAGGCAGGGATGTTCTCACCTGAGCTTAGAAC
CTTTACCAAAGGTGATGCGGAGAGATGGGTAAGCACAACCAAAAAAGCCAGTGATTCTGCATTCTGGCTTGAGGTTGAAGGTAATTCCATGACCGCACCAACAGGCTCCAAGCCAAGCTTTCCTGACGGAATGTTAATTCTCGTTGACCCTGAGCAGGCTGTTGAGCCAGGTGATTTCTGC
ATAGCCAGACTTGGGGGTGATGAGTTTACCTTCAAGAAACTGATCAGGGATAGCGGTCAGGTGTTTTTACAACCACTAAACCCACAGTACCCAATGATCCCATGCAATGAGAGTTGTTCCGTTGTGGGGAAAGTTATCGCTAGTCAGTGGCCTGAAGAGACGTTTGGCTGATCGGCAAGGT
GTTCTGGTCGGAATTGGTAGT
94

## Page 96

Supplementary Methods
Genetic circuit design automation. The UCF file (Eco2C1G5T1) was used as input to Cello 2.1. The UCF includes
rules to place: 1. gate JR3 on the 3’-end of the DNA sequence, 2. circuit constructs in the attB2 and attB7 landing
pads, and 3. outputs in the attB5 landing pad. Cello 2.1 source code is provided
(https://github.com/CIRDARLAB/Cello-v3-Core). Input sensor data from Supplementary Table 7, the communication
response function parameters from Supplementary Table 6, and the output fluorophore sequences were placed into
files as inputs for Cello 2.1 and can be found at https://github.com/CIDARLAB/Cello-v2-1-Core/tree/main/library. The
web app version and corresponding manual of Cello is available (https://www.cellocad/org, Supplemental File 1).
Note that the circuit design algorithms were developed separately during this project, and then combined to create
the new user-friendly software package prior to publication. The circuits described in the manuscript were designed
using custom Python code based on the algorithms used in Cello 2.029 (https://github.com/VoigtLab/MD5_circuit).
Gate assignment was performed using the same modified Monte Carlo simulated annealing algorithm described
previously30, except that the algorithm was set to run for 100,000 iterations. For subcircuits containing more than
one output, the "circuit score" was calculated across all outputs30 and worst score was used by the algorithm for
assignment.
Construction of strains to evaluate NOT gates. For genome-encoded gates: These strains were based on E. coli
YJP_MKC174. Schematics of the strains are provided in Supplementary Gate Datasheets. A temperature-sensitive
plasmid (plJAI_69) expressing the integrase int2 was inserted into this strain to enable integrations into the attB2
landing pad. E. coli YJP_MKC174 + plJAI69 was made chemically competent by culturing cells overnight in LB medium
with Spec at 30°C with shaking at 250 RPM (New Brunswick Scientific Innova 44). The manufacturer’s protocol was
followed for the Mix and Go Kit (Zymo Research, #T3001). Aliquots (100μL) were frozen at -80°C for later use. For
integrations, 100 ng of the plasmid containing the DNA to be inserted was used and cells were plated at 37°C
overnight with appropriate antibiotics. To cure pIJAI_69, a single colony was picked, re-streaked on LB-agar plates
with appropriate antibiotics and grown overnight at 37°C. Colonies were picked into LB medium with Spec and grown
overnight to test for Spec resistance. Strains were then confirmed with PCR and sequencing. For plasmid-encoded
gates: gates were assembled into a plasmid containing a p15a origin and transformed into commercially prepared
chemically competent E. coli NEB10β (NEB, #C3019I). Cells were plated on LB-agar plates with Kan and incubated
overnight at 30°C. The gate strains and plasmids integrated are shown in the Supplementary Gate Datasheets and
Supplementary Table 8.
Promoter optimization. Unique 15 bp spacer sequences were placed upstream of each promoter. Random sequences
95

## Page 97

for each spacer with 50% GC content were generated using the Non-Repetitive Parts calculator31. The wild-type
promoters from phages TP901, r1t, P2, and L5 (P , P , P , P ) were replaced with synthetic versions (P , P ,
TP901 r1t P2 L5 JR3-2 JR4
P , P ) to improve dynamic range (Supplementary Table 11). Gates carried on plasmids with a p15a origin
JR9 JR12
harboring these promoters (plJAI_184, plJAI_185, plJAI_285, and plJAI_330-2, Supplementary Gate Datasheets) were
transformed into E. coli NEB10β and their response functions characterized to confirm dynamic range improvement.
These promoters were then used in all genomic gates, except for P , where the promoter was further modified to
JR3-2
reduce the promoter size, yielding P .
JR3
Computational RBS design. For the initial RBSs used in the plasmid-encoded gates, we designed an RBS with a
translation initiation rate of 50 using the RBS calculator32. For a given gate, the sequence from the 6th bp of the
ribozyme (+1 site) to the end of the ribozyme was specified as the constant upstream sequence. The protein CDS was
defined as the entire repressor sequence and terminator. This RBS sequence was cloned into the plasmid-encoded
gate as a starting point from which any optimization was performed.
RBS optimization for plasmid-encoded gates. RBS libraries were designed using the RBS Library Calculator33 with a
minimum translation initiation rate of 100 and a maximum translation initiation rate of 2000 and a target library size
of 24. For a given gate, the sequence from the 6th bp of the ribozyme (+1 site) to the end of the ribozyme was specified
as the constant upstream sequence. The protein CDS was defined as the entire repressor sequence and terminator.
The calculator designs multiple degenerate RBS sequences encoding RBS libraries of different sizes. A single
degenerate RBS sequence encoding 24-48 RBS variants that spanned the desired range of translation rates was
chosen. The chosen degenerate RBS sequence was inserted into a gate by “‘Round-the-horn” PCR34, blunt end ligated
to re-circularize the plasmid, and transformed into chemically competent E. coli NEB10β (NEB, #C3019I). Colonies
were plated on LB-agar plates with Kan and incubated at 37 °C overnight. Single colonies were picked into 150 μL M9
medium with Kan and cultured at 37°C at 1000 RPM in shallow bottom NuncTM 96-well plates (Thermo Scientific,
#249662) using an ELMI plate shaker. Strains were then diluted 1:100 into 150 μL M9 medium with Kan and cultured
for 1.5 hr under the same conditions. Strains were then diluted again 1:625 into 150 μL M9 medium with Kan
containing either 0 or 100 μM IPTG and cultured for 5 hr under the same conditions. A 50 μL aliquot of each culture
was then diluted into 180 μL PBS containing 1 mg/mL Kan for flow cytometry analysis. The RBS yielding the highest
dynamic range was selected and sequenced.
NOT gate characterization for plasmid-encoded gates. Strains were streaked from glycerol stocks onto LB-agar plates
with Kan and grown overnight. Single colonies were picked and grown overnight in 150 μL M9 medium with Kan at
96

## Page 98

37 °C at 1000 RPM in shallow bottom NuncTM 96-well plates (Thermo Scientific, #249662) using an ELMI plate shaker.
Cells were diluted 1:100 in 150 μL M9 medium with Kan and grown for 1.5 hr, followed by a 1:625 dilution into M9
medium with Kan and the following inducer concentrations: 0 , 10, 20, 30, 40, 50, 70, 100, 150, 200, 1000 mM IPTG,
1000 mM IPTG + 200 nM aTc and grown for 5 hrs under the same conditions. A 50 μL aliquot of each culture was then
diluted into 180 μL PBS containing 1 mg/mL Kan for flow cytometry analysis. To obtain the response functions, the
data were fit to Equation 1 using the SciPy Python package scipy.optimize.curve_fit(). E. coli NEB10β carrying a
plasmid with a P -P fused to YFP (plJAI_inRPU, Supplementary Figure 16) was run in parallel under the same
Tet Tac
conditions to convert the x-axis into arbitrary units.
RBS library characterization for genome-encoded gates. RBS libraries were designed using the RBS Library
Calculator33 with a minimum translation initiation rate of 100 and a maximum translation initiation rate of 2000 and
a target library size of 24. For a given gate, the sequence from the 6th bp of the ribozyme (+1 site) to the end of the
ribozyme was specified as the constant upstream sequence. The protein CDS was defined as the entire repressor
sequence and terminator. The calculator designs multiple degenerate RBS sequences encoding RBS libraries of
different sizes. A single degenerate RBS sequence encoding 24-48 RBS variants that spanned the desired range of
translation rates was chosen. The chosen degenerate RBS sequence was inserted into a gate by “‘Round-the-horn”
PCR34, blunt end ligated to re-circularize the plasmid, and transformed into chemically competent E. coli YJP_MKC174
+ plJAI_69 for integration into the attB2 landing pad. Colonies were plated on LB-agar plates with Kan and incubated
at 37°C overnight. Single colonies were picked into 150 μL M9 medium with Kan and cultured at 37°C at 1000 RPM in
shallow bottom NuncTM 96-well plates (Thermo Scientific, #249662) using an ELMI plate shaker. Strains were then
diluted 1:100 into 150 μL M9 medium and cultured for 1.5 hr under the same conditions. Strains were then diluted
again 1:1000 into 150 μL M9 medium containing either 0 or 100 μM IPTG and cultured for 4 hr under the same
conditions. A 50 μL aliquot of each culture was then diluted into 180 μL PBS containing 1 mg/mL Kan for flow
cytometry analysis. The RBS yielding the highest dynamic range was selected and sequenced.
Construction of E. coli JAI_MKC299. This strain was based on E. coli YJP_MKC173, which contains three landing pads,
into which an additional araC knockout was made. This gene was removed using the CRISPR-Cas9 assisted λ-RED
recombineering plasmid plCHR_1013 (Supplementary Figure 16). An overnight culture of E. coli YJP_MKC173 was
diluted 1:100 in LB medium and cultured at 37˚C with shaking at 250 RPM (New Brunswick Scientific Innova 44 shaker)
until reaching OD = 0.4. Cells were made electrocompetent by washing three times with 50 mL of 10% glycerol
600
solution at 4˚C. Next, 200 ng of pCHR_1013 was mixed with the cells, electroporated (Eppendorf, #2510) at 2500V,
rescued at 30˚C for 1 hr in SOC medium, plated on LB-agar plates with Kan and incubated overnight at 30˚C. Next, the
97

## Page 99

cells were diluted 1:100 into LB medium with Kan, cultured at 30˚C to OD = 0.4, and heat shocked at 42˚C for 20
600
min, chilled on ice for 20 min and then made electrocompetent, following the protocol above. Then, 1 µg of linear
DNA containing 50 bp homology arms for the DNA regions flanking araC was dialyzed with 200 ng of gRNA encoding
plasmid targeted to the genomic araC (plAF_1013) for 1 hr and transformed into cells by electroporation. Cells were
rescued in Stable Outgrowth Medium (NEB, #B9035S) with 0.2% L-ara for 1 hr at 30˚C and plated on LB-agar with Kan
and Carb. The cells were incubated at 30˚C overnight. Removal of araC was confirmed with colony PCR. The plasmids
were cured by growing cultures in LB medium without antibiotics at 37˚C overnight, then adding a 1 µL aliquot of the
saturated cells to 1 µL of the nucleoside 6-(β-D-2-Deoxyribofuranosyl)-3,4-dihydro-8H-pyrimido-[4,5-c][1,2]oxazin-7-
one (dP, BioSearch Technologies, #PY7270-B050) to a final concentration of 1 µM dP into 100 µL of LB medium in a
PCR tube (USA Scientific, #1402-4700) and growing the cells for 8 hr at 37 ˚C. Cells were streaked on LB-agar plates,
a colony was picked, confirmed for susceptibility to Kan/Carb and glycerol stocked.
Construction of E. coli JAI_MKC300. This strain has the three landing pads, DaraC, and the “sensor array” from
the Marionette family of E. coli strains1. The transfer of the sensor array from E. coli sAJM.1506 (Marionette-Wild) to
E. coli JAI_MKC299 was accomplished by phage transduction to create strain E. coli JAI_MKC300. The sensor array
includes a chloramphenicol resistance marker, which was used for selection. Overnight cultures of the two strains
were grown in 1 mL of LB medium in 14 mL polypropylene round-bottom tubes (Falcon 352059). A 50 μL aliquot of
the E. coli sAJM.1506 overnight culture was added to 5 mL LB medium with 0.2% glucose and 5 mM CaCl and cultured
2
at 37 °C and 250 RPM for 30 min. A 100 μL aliquot of phage P1vir- lysate was added to the culture. The culture was
then incubated with shaking at 37°C and 250 RPM for 3 hr until cell lysis was observed. Chloroform (50 μL) was added
and the culture incubated again for 5 min under the same conditions. The culture was then pelleted at 18,000xg for
2 min and the supernatant was filter sterilized with a 0.2 μM filter (Pall Corporation, #4612). A 1.5 mL aliquot of the
E. coli JAI_MKC299 overnight culture was then pelleted at 4000xg for 3 min and resuspended in 750 μL of a 5 mM
MgSO + 10mM CaCl buffer. Aliquots of 1 μL, 10 μL, and 100 μL of the filtered E. coli sAJM.1506 supernatant was
4 2
then mixed with 100 μL of the resuspended culture of E. coli JAI_MKC299. This mixture was incubated at room
temperature for 30 min, after which 1 mL LB medium and 200 μL 1M sodium citrate (Fisher, #S279-500) were added
to the mix, and then it was incubated further for 1 hr at 37 °C and 250 RPM. Cells were then pelleted and resuspended
in 100 μL LB medium and spread on LB-agar plates with 5 mg/mL Cm and 5 mM sodium citrate and incubated
overnight. Single colonies were picked and streaked on plates containing 12.5 mg/mL Cm and 10 mM sodium citrate.
The strain was confirmed by PCR and sequencing. Note that while the genomic araC is knocked out, a copy araC is
still present in the sensor array.
98

## Page 100

Integration into the attB2 and attB7 landing pads of JAI_MKC300. This protocol was followed to perform all attB2
and attB7 integrations into E. coli JAI_MKC300. E. coli JAI_MKC300 was transformed with the temperature-sensitive
plJAI_365 plasmid from which the int2 and int7 integrases. Electrocompetent cells were prepared by first inoculating
cells from glycerol stocks into 1 mL LB medium with Spec and growing them at 30°C and 250 RPM until they reach an
OD >1. Cells were then pelleted at room temperature by spinning at 4000xg for 2-3 min, washed 3x in 1 mL H O,
600 2
and resuspended in 400 μL H O. A 200 μL aliquot was mixed with 100 ng of the appropriate plasmid(s) and
2
electroporated at 2500V in 2 mm cuvettes (VWR, #89047-208). Immediately following electroporation, 800 μL SOC
medium was added and cells were recovered for 1 hr at 30°C at 250 RPM (New Brunswick Scientific Innova 44). The
entire volume was plated on appropriate antibiotics and grown overnight at 37°C. The same protocol was used for
both single and simultaneous double plasmid integrations.
Characterization of receiver response functions. Receiver strains (E. coli rLux, rCin, rRpa, rPhl) were streaked from
glycerol stocks onto LB-agar plates with Gm. Single colonies of the sender cells were picked into 100 μL M9 medium
and grown for 8 hr in shallow bottom plates (Thermo Scientific, #249662) at 37°C and 1000 RPM (ELMI plate shaker).
Cells were then diluted 1:2500 into 150 μL M9 medium containing appropriate inducers and cultured for 16 hr under
the same conditions. Cells were then diluted 1:1000 into 1 mL of M9 medium with the same inducer concentrations
and cultured for 4 hr at 37 °C and 900 RPM (InforsHT Multitron Pro shaker incubator) in 2 mL deep well plates (USA
Scientific, #1896-2000) under the same induction conditions as before. Aliquots (50 μL) of the culture were then
diluted into 180 μL PBS with 1 mg/mL Kan, analyzed via flow cytometry, converted to RNAP/s, and fit to Equation 2
(Supplementary Figure 7).
Integration into the attB5 landing pad. Integrations into this site were performed by conjugation using triparental
mating. Note that the target strain always had Kan/Carb markers from prior integrations into the attB2/attB7 landing
pads to enable transconjugate selection. Overnight cultures of the helper plasmid pRK2013 (Cm), E. coli EC100D
carrying plYJP053 (Carb, R6K vector expressing int2, int7, int5, strain JAI_EC575), the target strain (Kan or Carb or
both), and an E. coli strain containing the attB5 plasmid-of-interest with the DNA payload (Tet) were inoculated from
glycerol stocks into individual culture tubes containing 1 mL LB medium with appropriate antibiotics. Strains were
cultured overnight at 30°C and 250 RPM (New Brunswick Scientific Innova 44 shaker). A 50 μL aliquot from each of
the four cultures was mixed together, pelleted at 4000xg for 3 min at room temperature, washed once with 500 μL
LB medium and resuspended in 10 μL LB medium. The resuspension was then spotted on an LB-agar plate and left at
room temperature for 8 hr. To select for transconjugants, the spot was then streaked onto LB-agar plates with
99

## Page 101

Tet/Kan (or if the target strain contained no kanamycin resistance, Tet/Carb) and grown overnight at 37°C.
Integration of plJAI_531 to construct E. coli sc5. Due to toxicity, plJAI_531 could not be carried on a plasmid. To
circumvent this, we divided the circuit across three plasmids with low copy pSC101 origins (plJAI_505, plJAI_506,
plJAI_530). These plasmids were assembled into the attB2 integration backbone via a four-piece Golden Gate
assembly reaction using 200 fmols of each plasmid in a final volume of 20 μL. The entire assembly was dialyzed and
electroporated into 200 μL of E. coli JAI_MKC324 at 2500V (Eppendorf). Immediately following this step, 800 μL of
NEB Stable Outgrowth Medium (NEB #B9035S) was added to the cuvette and the culture was incubated at 30˚C with
shaking at 250 RPM (New Brunswick Scientific Innova 44 shaker) for 1 hr. The entire volume was then plated on an
LB-agar plate with Kan and incubated overnight at 30˚C. Single colonies were then picked and sequence verified to
ensure integration of the correct sequence.
100

## Page 102

Supplementary References:
1 Meyer, A. J., Segall-Shapiro, T. H., Glassey, E., Zhang, J. & Voigt, C. A. Escherichia coli “Marionette”
strains with 12 highly optimized small-molecule sensors. Nature Chemical Biology 15, 196-204
(2019). https://doi.org:10.1038/s41589-018-0168-3
2 Kelly, J. R. et al. Measuring the activity of BioBrick promoters using an in vivo reference standard. J
Biol Eng 3, 4 (2009). https://doi.org:10.1186/1754-1611-3-4
3 Tamsir, A., Tabor, J. J. & Voigt, C. A. Robust multicellular computing using genetically encoded NOR
gates and chemical 'wires'. Nature 469, 212-215 (2011). https://doi.org:10.1038/nature09565
4 Hilchey, S. P., Wu, L. & Koudelka, G. B. Recognition of nonconserved bases in the P22 operator by
P22 repressor requires specific interactions between repressor and conserved bases. J Biol Chem
272, 19898-19905 (1997). https://doi.org:10.1074/jbc.272.32.19898
5 Poteete, A. R., Ptashne, M., Ballivet, M. & Eisen, H. Operator sequences of bacteriophages P22 and
21. J Mol Biol 137, 81-91 (1980). https://doi.org:10.1016/0022-2836(80)90158-8
6 Pedersen, M. & Hammer, K. The role of MOR and the CI operator sites on the genetic switch of the
temperate bacteriophage TP901-1. J Mol Biol 384, 577-589 (2008).
https://doi.org:10.1016/j.jmb.2008.09.071
7 Pedersen, M., Ligowska, M. & Hammer, K. Characterization of the CI Repressor Protein Encoded by
the Temperate Lactococcal Phage TP901-1. Journal of Bacteriology 192, 2102-2110 (2010).
https://doi.org:doi:10.1128/JB.01387-09
8 Zong, Y. et al. Insulated transcriptional elements enable precise design of genetic circuits. Nat
Commun 8, 52 (2017). https://doi.org:10.1038/s41467-017-00063-z
9 Kenny, J. G. et al. Characterization of the lytic-lysogenic switch of the lactococcal bacteriophage
Tuc2009. Virology 347, 434-446 (2006). https://doi.org:10.1016/j.virol.2005.11.041
10 Nauta, A. et al. Inducible gene expression mediated by a repressor-operator system isolated from
Lactococcus lactis bacteriophage r1t. Mol Microbiol 19, 1331-1341 (1996).
https://doi.org:10.1111/j.1365-2958.1996.tb02477.x
11 Shearwin, K. E., Dodd, I. B. & Egan, J. B. The helix-turn-helix motif of the coliphage 186 immunity
repressor binds to two distinct recognition sequences. J Biol Chem 277, 3186-3194 (2002).
https://doi.org:10.1074/jbc.M107740200
12 Bullwinkle, T. J., Samorodnitsky, D., Rosati, R. C. & Koudelka, G. B. Determinants of bacteriophage
933W repressor DNA binding specificity. PLoS One 7, e34563 (2012).
https://doi.org:10.1371/journal.pone.0034563
13 Tyler, J. S., Mills, M. J. & Friedman, D. I. The operator and early promoter region of the Shiga toxin
type 2-encoding bacteriophage 933W and control of toxin expression. J Bacteriol 186, 7670-7679
(2004). https://doi.org:10.1128/jb.186.22.7670-7679.2004
14 Renberg-Eriksson, S. K., Ahlgren-Berg, A., DeGrooth, J. & Haggård-Ljungquist, E. Characterization of
the developmental switch region of bacteriophage P2 Hy dis. Virology 290, 199-210 (2001).
https://doi.org:10.1006/viro.2001.1162
15 Henriksson-Peltola, P., Sehlén, W. & Haggård-Ljungquist, E. Determination of the DNA-binding
kinetics of three related but heteroimmune bacteriophage repressors using EMSA and SPR
analysis. Nucleic Acids Research 35, 3181-3191 (2007). https://doi.org:10.1093/nar/gkm172
16 Hammerl, J. A. et al. The diverse genetic switch of enterobacterial and marine telomere phages.
Bacteriophage 6, e1148805 (2016). https://doi.org:10.1080/21597081.2016.1148805
101

## Page 103

17 Liu, T. & Haggård-Ljungquist, E. The Transcriptional Switch of Bacteriophage WΦ, a P2-Related but
Heteroimmune Coliphage. Journal of Virology 73, 9816-9826 (1999).
https://doi.org:doi:10.1128/JVI.73.12.9816-9826.1999
18 Ganguly, T. et al. Repressor of temperate mycobacteriophage L1 harbors a stable C-terminal
domain and binds to different asymmetric operator DNAs with variable affinity. Virology Journal 4,
64 (2007). https://doi.org:10.1186/1743-422X-4-64
19 Jain, S. & Hatfull, G. F. Transcriptional regulation and immunity in mycobacteriophage Bxb1. Mol
Microbiol 38, 971-985 (2000). https://doi.org:10.1046/j.1365-2958.2000.02184.x
20 Nesbit, C. E., Levin, M. E., Donnelly-Wu, M. K. & Hatfull, G. F. Transcriptional regulation of
repressor synthesis in mycobacteriophage L5. Molecular Microbiology 17, 1045-1056 (1995).
https://doi.org:https://doi.org/10.1111/j.1365-2958.1995.mmi_17061045.x
21 Xu, J. & Koudelka, G. B. Mutually exclusive utilization of P(R) and P(RM) promoters in
bacteriophage 434 O(R). J Bacteriol 182, 3165-3174 (2000).
https://doi.org:10.1128/jb.182.11.3165-3174.2000
22 Ladero, V. et al. Identification of the Repressor-Encoding Gene of the <i>Lactobacillus</i>
Bacteriophage A2. Journal of Bacteriology 180, 3474-3476 (1998).
https://doi.org:doi:10.1128/JB.180.13.3474-3476.1998
23 Chung, I. Y., Bae, H. W., Jang, H. J., Kim, B. O. & Cho, Y. H. Superinfection exclusion reveals
heteroimmunity between Pseudomonas aeruginosa temperate phages. J Microbiol 52, 515-520
(2014). https://doi.org:10.1007/s12275-014-4012-5
24 Carlson, N. G. Characterization of the repressor from the lamboid phage HK022 Doctor of
Philosophy thesis, University of Arizona, (1992).
25 Lobocka, M. B., Svarchevsky, A. N., Rybchin, V. N. & Yarmolinsky, M. B. Characterization of the
primary immunity region of the Escherichia coli linear plasmid prophage N15. J Bacteriol 178,
2902-2910 (1996). https://doi.org:10.1128/jb.178.10.2902-2910.1996
26 Van Kaer, L., Van Montagu, M. & Dhaese, P. Purification and in vitro DNA-binding specificity of the
Bacillus subtilis phage phi 105 repressor. J Biol Chem 264, 14784-14791 (1989).
27 Blatny, J. M., Risøen, P. A., Lillehaug, D., Lunde, M. & Nes, I. F. Analysis of a regulator involved in
the genetic switch between lysis and lysogeny of the temperate Lactococcus lactis phage phi LC3.
Mol Genet Genomics 265, 189-197 (2001). https://doi.org:10.1007/s004380000407
28 Park, Y., Espah Borujeni, A., Gorochowski, T. E., Shin, J. & Voigt, C. A. Precision design of stable
genetic circuits carried in highly-insulated E. coli genomic landing pads. Mol Syst Biol 16, e9584
(2020). https://doi.org:10.15252/msb.20209584
29 Jones, T. S., Oliveira, S. M. D., Myers, C. J., Voigt, C. A. & Densmore, D. Genetic circuit design
automation with Cello 2.0. Nature Protocols 17, 1097-1113 (2022).
https://doi.org:10.1038/s41596-021-00675-2
30 Nielsen, A. A. et al. Genetic circuit design automation. Science 352, aac7341 (2016).
https://doi.org:10.1126/science.aac7341
31 Hossain, A. et al. Automated design of thousands of nonrepetitive parts for engineering stable
genetic systems. Nature Biotechnology 38, 1466-1475 (2020). https://doi.org:10.1038/s41587-
020-0584-2
102

## Page 104

32 Salis, H. M., Mirsky, E. A. & Voigt, C. A. Automated design of synthetic ribosome binding sites to
control protein expression. Nature Biotechnology 27, 946-950 (2009).
https://doi.org:10.1038/nbt.1568
33 Farasat, I. et al. Efficient search, mapping, and optimization of multi-protein genetic systems in
diverse bacteria. Molecular Systems Biology 10, 731 (2014).
https://doi.org:https://doi.org/10.15252/msb.20134955
34 OpenWetWare. 'Round-the-horn site-directed mutagenesis. (OpenWetWare, 2018).
103

## Page 105

Supplementary Cello 2.1 Manual for
“Partitioning of a 2-bit hash function across 65
communicating cells”
Contents
1. Overview ................................................................................................................................................... 2
2. Links to Cello 2.1 Website and Repositories ............................................................................................. 2
3. Cello 2.1 Core Algorithm - Flow Diagram .................................................................................................. 3
4. Input Files .................................................................................................................................................. 4
4.1 User Constraint Files (UCF) ................................................................................................................. 4
4.2 Input Sensor File ................................................................................................................................. 5
4.3 Output Device File ............................................................................................................................... 5
4.4 Verilog Files ......................................................................................................................................... 6
5. Algorithm Modules ................................................................................................................................... 7
5.1 Yosys, Netlist, Graph ........................................................................................................................... 7
5.2 Dual Annealing, Scoring ...................................................................................................................... 7
5.3 miniEugene, Part Orders ..................................................................................................................... 9
5.4 DNA-PlotLib, SBOL, Plot Generation ................................................................................................... 9
6. Cello 2.1 Console App ............................................................................................................................. 10
7. Cello 2.1 Web App - Operation Guide (Step-by-step) ............................................................................. 11
9. Detailed Example: sc5.v + Eco2C1G5T1.UCF........................................................................................... 17
9.1 Cello Scoring Procedure .................................................................................................................... 18
9.2 Cello Communication Molecule Outputs .......................................................................................... 18
9.3 Cello-Eugene Constraints for Part Placement ................................................................................... 21
10. References ............................................................................................................................................ 22
1

## Page 106

1. Overview
Cello is a synthetic biology tool for generating logic-based genetic circuits.1 The tool finds an optimal
biological circuit design based on the known interactions between genetic parts (i.e., promoters, repressor
proteins, and input molecules).
Cello is a program that takes in a logic circuit (in the form of a Verilog file)2,3 and genetic parts for a given
organism (in the form of a User Constraint File or UCF, in JSON, and associated Input/Output files), scores
a variety of possible genetic circuits made of the provided genetic parts based on how effectively that
circuit represents the logic circuit (i.e. avoiding conflation between On and Off signals), and then selects
the highest scored circuit, returning various tabular and graphical data on the selected circuit.
Cello 2.1 builds on the features previously developed for Cello 2.0. For a more in-depth explanation of
what the Cello program does and other details not covered here, please see the Cello 2.0 manual for the
original Cello 2.0 publication.4 While some specifics have changed, Cello's basic concept and purpose
remain the same.
In contrast to previous versions of Cello, written primarily in Java, Cello 2.1 has been rewritten in
(primarily) Python. This transition was made to simplify and improve the codebase's maintainability.
However, conceptually, most details are unchanged from 2.0 and will not be reiterated here as they have
already been covered in existing documentation.
Cello 2.1 has several new features that were absent in previous software iterations. Among other things,
these features include the ability to accommodate communication molecules (CM) (or actuators) that
transmit signals across cell boundaries and the ability to handle Verilog circuits with multiple output
nodes. These and other additional features are discussed further below. Cello continues to be actively
developed, with new features and improvements planned for future releases. If you have issues or
suggestions, please post them to the Cello GitHub repository linked below.
2. Links to Cello 2.1 Website and Repositories
The web app version of the application is currently deployed and accessible at:
• Cello 2.1 Website5: https://www.cellocad.org/
The Cello 2.1 codebase is divided into two separate repositories: the core algorithm (and console app)
and the web application (and associated API). The publicly available repositories can be found at:
• Cello 2.1 Core Algorithm Repository6: https://github.com/CIDARLAB/Cello-v3-Core
• Cello 2.1 Webapp Repository7: https://github.com/hanwj100/cello-2.1-webapp
2

## Page 107

3. Cello 2.1 Core Algorithm - Flow Diagram
The following diagram provides a general summary of the basic functionality of the Cello 2.1 program,
including file inputs, scoring process, and generated outputs. Further detail is provided in the sections
that follow.
Figure 1. Cello 2.1 Flow Diagram. The left panel shows the files the user provides, the middle panel
summarizes the basic functions Cello performs, and the right panel summarizes the key outputs that Cello
generates. In addition to being rewritten in Python, Cello 2.1 has been upgraded from 2.0 in several ways:
1) It can now handle multi-output circuits, and 2) it can now accommodate CMs.
The core algorithm performs several steps to process the provided circuit, score a variety of candidate
genetic circuits, and generate various results for the circuit with the highest score. At a high level, the
algorithm does the following (described in greater detail below):
1. Reads in the Verilog, UCF, Input, and Output files.
2. Calls Yosys to convert the Verilog circuit to an optimized netlist and graph.8,9
a. It generates a graphical ‘tech-map’ of the graph (and Graphviz .dot, .edif, and .json files).10
3. Checks compatibility of the netlist and genetic parts (ensuring sufficient inputs/gates/outputs).
4. Calls SciPy’s Dual Annealing algorithm to select a sample of possible circuit configurations.11,12
5. Calculates predicted output activity for each design using the Hill Response functions in the UCF.
6. Calculates a score for each output, taking the Lowest On/Highest Off.
7. Determines the final circuit score of each circuit by taking the minimum of these output scores.
3

## Page 108

8. Selects the circuit design with the best score among the sampled designs.
a. Generates a table of predicted activity levels.
b. Generates tables containing part details and associated regulatory and plotting info.
c. Generates plots of the predicated output activity levels.
9. Passes selected parts and associated placement constraints to the miniEugene Java program.13,14
a. Generates a Eugene .eug file containing the part placement constraints and other info.
10. Receives from miniEugene a set of valid part orders.
a. Generates SBOL diagrams (and a .nt XML RDF file) for these part orders with dnaplotlib.15
b. Generates lists of DNA sequences for each part order.
11. Creates a zip of all generated files:
• <Verilog>_<UCF>_activity-table.csv
 Contains predicted activity levels for all inputs, gates, and outputs in the circuit,
as well as the binary logic corresponding to each node.
• <Verilog>_<UCF>_circuit-score.csv
 Contains the final circuit score.
• <Verilog>_<UCF>_dna-sequences.csv
 Contains the DNA sequences for each part order (separated by landing pad).
• <Verilog>_<UCF>_dpl-dna-designs/part-information/plot-parameters/regulatory-info.csv
 Files used by Cello to generate the SBOL plot.16,17
• <Verilog>_<UCF>_dpl-sbol.pdf/.png
 SBOL diagrams corresponding to different part orders.
• <Verilog>_<UCF>_eugene.eug
 Eugene script that can be used by the Eugene program.
• <Verilog>_<UCF>_pySBOL3.nt
 XML RDF file corresponding to the SBOL diagram.
• <Verilog>_<UCF>_response-plots.pdf/.png
 Graphs of predicted activity levels for each output (along with CM hill functions).
• <Verilog>_<UCF>_tech-mapping.pdf/.png
 Wiring diagram representing the logical circuit contained in the Verilog file.
• <Verilog>_<UCF>_yosys/yosys.dot/.edif/.json
 Files generated by Yosys describing the circuit graph/netlist and diagram.
4. Input Files
Cello requires several input files: the User Constraint File (UCF), the Inputs file, the Outputs file, and the
Verilog file. Below is a brief overview of these files, which are discussed further in the Cello 2.0
documentation.
4.1 User Constraint Files (UCF)
A UCF contains essential information on the biological parts that are being used by Cello to construct the
genetic circuits. This includes general header information about the UCF and associated organisms, the
4

## Page 109

genetic locations (or landing pads) into which the various genetic parts can be placed, the parts that make
up the gates of the circuit, and the device/circuit rules (for Eugene) restricting the valid placement/order
of those parts, among other details.
UCFs are made of several types of sections (or ‘collections’): header, measurement_std, logic_constraints,
motif_library, genetic_locations, gates, models, structures, functions, parts, device_rules, and
circuit_rules.
Cello 2.1 primarily relies on the following sections to construct the genetic circuits…
• measurement_std: specifically, the signal_carrier_units parameter is used to label graphs
generated by Cello, if such a label is not provided in the Output file.
• genetic_locations: also called ‘landing pads’; used with the circuit and device rules to find valid
part placements and generate SBOL diagrams.
• gates: these collections list the various collections (i.e. ‘models’, ‘structures’, etc.) associated with
a given component.
• models: contains the parameters (most commonly ymax, ymin, K, and n) used in each
component’s hill function, which are essential to how the circuits are scored.
• structures: This section lists the specific genetic parts that make up each structure's outputs,
devices, and cassettes.
• device_rules: This file contains Eugene rules that constrain the placement of specific parts within
a device (most commonly, it contains a single ‘ALL_FORWARD’ rule).
• circuit_rules: This file contains Eugene rules that constrain the placement of structures
throughout the entire circuit (i.e., across devices).
• Parts: Lists the type (e.g., promoter, CDS, etc.) and the actual DNA sequence of each part.
4.2 Input Sensor File
Input files are similar to UCFs but contain information on the input sensors accompanying the gates
described in the UCF (and output device file).
Cello 2.1 can handle CMs that transmit signals across cell boundaries. These CMs consist of both an input
sensor and an output device. Cello scores CM devices no differently from regular input sensors.
Input files can also contain device and circuit rules that relate to the components in the input file.
4.3 Output Device File
Output files are also similar to UCFs but contain information on the output devices accompanying the
gates described in the UCF (and input sensor file).
Outputs generally have a unit conversion applied to them (with a value of ‘1’ to perform no conversion);
for example, if the units used in the gate parameters are RPUg, these values could be converted to RNAP/s
based on the conversion values contained in the Output file. In addition, CM outputs have a hill function
applied to them (different from the normal gate hill function; discussed further below); however,
5

## Page 110

fundamentally, Cello scores CMs no differently from standard outputs and may designate any (or none)
of the outputs or inputs as CMs to optimize the circuit score.
Output files can also contain device and circuit rules that relate to the components in the input file as well
as a ‘measurement_std’ label describing the units of the final predicted activity levels (after the unit
conversions in the output file have been applied), which is used to label the response plot axes.
Also, unlike Cello 2.0, Cello 2.1 can now handle multi-output circuits. As discussed further below, Cello
treats the output device with the lowest (i.e., worst) score as the score for the entire circuit.
NOTE: UCF, Input, and Output files tend to come as a set, though they can be mixed and matched.
However, note that each file generally only contains the Eugene placement constraints associated with
the parts of the corresponding files; if mixing files, ensure that all requisite constraints are specified.
4.4 Verilog Files
Verilog is a hardware description language that is used to describe circuit logic.2,3 Verilog code can be
written in either a behavioral or structural form. Structural Verilog describes the actual physical structure
of the circuit, solely containing references to the gates and their interconnections. Behavioral Verilog
describes the function of the circuit, using additional features like time delays, arithmetic expressions,
procedural assignments, and various other control flow mechanisms. Cello 2.1 can accommodate either
form of Verilog.
Example of the Structural form of an AND gate:
module and_gate (in_A, in_B, out);
input in_A;
input in_B;
output out;
and(out, in_A, in_B);
endmodule
Example of Behavioral form of an AND gate:
module and_gate (output reg out, input in_A, in_B);
always @ (in_A or in_B) begin
if (in_A == 1'b1 & in_B == 1'b1) begin
out = 1'b1;
end
else
out = 1'b0;
end
endmodule
For additional info on Verilog, see the references and the Cello 2.0 documentation.
NOTE: For additional questions, concerns, or suggestions about Cello 2.1, please get in touch with the
Cello supporters currently listed on GitHub: https://github.com/CIDARLAB/Cello-v3-Core.6
6

## Page 111

5. Algorithm Modules
5.1 Yosys, Netlist, Graph
The Cello core algorithm uses Yosys (https://yosyshq.readthedocs.io/en/latest/tools.html)–a framework
for RTL synthesis tools that can be configured to process both structural and behavioral Verilog.8,9 Yosys
generates an optimized netlist and associated graph from the logic circuit included in the Verilog file. Once
this is generated, Cello produces a graphical representation of the circuit, as shown in Figure 2.
Figure 2. Example ‘and gate’ wiring diagram generated by Cello. Each node represents a different Input,
Gate, or Output of the circuit. Each node includes 3 rows that correspond to: the Yosys identifier for the
gate (e.g. b or $81), the gate type (i.e. PRIMARY_INPUT, NOT, NOR, or PRIMARY_OUTPUT), and the name
of the gate provided in the constraint files (e.g. Q2_QacR or YFP_reporter). Note: YOSYS (and therefore
Cello 2.1) does not currently support SystemVerilog, though some tools exist to convert SystemVerilog to
Verilog (https://github.com/zachjs/sv2v).18
Note that during this step, the Yosys module will perform certain optimizations on the circuit, potentially
removing unnecessary nodes. If this process ends up removing a specific node that the user wants to
keep, one option is to add the (* keep *) option to the Verilog file gate declaration. For example, instead
of declaring a wire (i.e. gate) as ‘ ’ you would declare ‘ ’. This will
wire g1; (* keep *) wire g1;
prevent Yosys from removing that gate during optimization.
5.2 Dual Annealing, Scoring
Having processed the Verilog file, Cello imports data from the UCF, Input, and Output files. Cello extracts
lists of available genetic devices from this data and performs a ‘compatibility check’ to ensure sufficient
devices are available to mimic the provided Verilog circuit. If this check is passed, Cello will begin the
scoring procedure.
For the web app and the default option for the console app, Cello uses a Dual Annealing algorithm to
efficiently sample from the space of possible circuit designs. While this approach will not ensure a global
maximum, it is generally a good local maximum. The alternative mode available in the console app is an
exhaustive search that will ensure a global maximum but takes prohibitively long to complete for many
circuits.
7

## Page 112

The dual annealing algorithm is implemented in SciPy (as part of the ‘optimize’ package). It is optimized
by combining Classical Simulated Annealing, Fast Simulated Annealing, and other local search
techniques.11,12 Each circuit configuration has unique permutations of inputs, gates, and outputs. Each
gate in the logic circuit is assigned genetic devices to replicate the logic of the circuit. In Cello, these
genetic devices act as NOT gates or NOR gates, which are ‘functionally complete’.
In calculating the score for each circuit, Cello first uses the UCF-provided gate functions to predict the
output activity levels. The primary such function is a Hill Response function, which can act as a NOR gate
(or a NOT gate if only one input is provided):
(𝑦𝑦𝑚𝑚𝑚𝑚𝑚𝑚 −𝑦𝑦min)
𝑦𝑦𝑚𝑚𝑚𝑚𝑚𝑚 + 𝑚𝑚
𝑥𝑥
In this function, ymin and ymax are the minimum 1a.n0d+ m�a𝐾𝐾x�imum activity levels of the coding sequence,
respectively. K is the dissociation constant, n is the hill coefficient, and x is the sum of the inputs to a gate
(or the value of a single input). The estimated activities are propagated through the circuit graph for each
possible combination of input states (e.g., for a 2-input circuit: ‘Off, Off’; ‘Off, On’; ‘On, Off’; ‘On, On’).
The result is an activity table similar to the following Figure 3 and Figure 4:
Figure 3. The score table shows the predicted activity levels for the circuit's inputs, gates, and outputs.
Each row corresponds to an input combination; each column corresponds to an input, gate, or output.
Red highlights correspond to the output scores for each of the input combinations for which the digital
logic output is 0; Green highlights correspond to the output scores for each of the input combinations for
which the digital logic output is 1. The bolded values represent the highest ‘Off’ (i.e., red) value and lowest
‘On’ (i.e., green) value, which are used to calculate the final circuit score.
Figure 4. Binary table showing the binary representation of the digital logic from the Verilog circuit. Each
row corresponds to an input combination; each column corresponds to an input, gate, or output. Red
highlights correspond to the outputs with a logical Off state; Green highlights correspond to the outputs
with a logical On state.
8

## Page 113

The circuit scoring is then performed by the following:
′
𝐿𝐿𝑆𝑆𝐿𝐿𝑆𝑆𝐿𝐿𝑂𝑂 ′𝑶𝑶𝑵𝑵 𝑣𝑣𝑣𝑣𝑣𝑣𝑂𝑂𝑆𝑆
𝑂𝑂𝑂𝑂𝑂𝑂𝑂𝑂𝑂𝑂𝑂𝑂 𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆 = ′
𝐻𝐻𝐻𝐻𝐻𝐻ℎ𝑆𝑆𝐿𝐿𝑂𝑂 ′𝑶𝑶𝑶𝑶𝑶𝑶 𝑣𝑣𝑣𝑣𝑣𝑣𝑂𝑂𝑆𝑆
𝐶𝐶𝐻𝐻𝑆𝑆𝑆𝑆𝑂𝑂𝐻𝐻𝑂𝑂 𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆 = min (𝑂𝑂𝑂𝑂𝑂𝑂𝑂𝑂𝑂𝑂𝑂𝑂 𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝐿𝐿)
For the example 1-output AND ga𝐵𝐵t𝑆𝑆e𝐿𝐿 a𝑂𝑂b 𝐶𝐶o𝐻𝐻v𝑆𝑆e𝑆𝑆 𝑂𝑂(F𝐻𝐻i𝑂𝑂gu=rem 3a axn (d𝐶𝐶 F𝐻𝐻𝑆𝑆ig𝑆𝑆u𝑂𝑂r𝐻𝐻e𝑂𝑂 4𝑆𝑆)𝑆𝑆, 𝑆𝑆th𝑆𝑆𝑆𝑆e𝐿𝐿 s)core would be:
0.05163688
= 𝟑𝟑𝟑𝟑𝟑𝟑.𝟑𝟑𝟎𝟎 𝟎𝟎
A higher score is more favorable as the predicted output difference between an “on” and “off” state is at
0.00015644
its greatest, minimizing the potential for these signals to become conflated.
5.3 miniEugene, Part Orders
After Cello has selected the optimal circuit, it then uses miniEugene to identify valid orders for the selected
set of parts. The miniEugene program is a lightweight version of Eugene proper and takes in a flat list of
circuit parts and placement rules (captured in the UCF, Input, and Output files), using those rules to
determine valid part orders.13
Eugene rules specify device-level and circuit-level rules, such as constraints that certain genetic parts be
placed AFTER or BEFORE other parts within a device, that the entire circuit STARTSWITH a certain part,
etc. For additional information about Eugene and part placement, see an example of a .eug script
generated by Cello or visit the Eugene website/repository, which is linked here:
https://www.cidarlab.org/eugene.13,14
To communicate with the miniEugene Java program, Cello establishes a Py4J gateway
(https://www.py4j.org/) to relay information. For Cello, miniEugene generally returns five valid part
orders.19
5.4 DNA-PlotLib, SBOL, Plot Generation
Using the part orders returned by miniEugene, Cello then generates SBOL diagrams such as this:
Figure 5. The SBOL diagram corresponds to one of the part orders validated by miniEugene.
9

## Page 114

These plots are generated using the dnaplotlib Python library (https://github.com/VoigtLab/dnaplotlib).15
Additional information about SBOL can be found at https://sbolstandard.org/.16
The final plots generated by Cello are response plots with predicted activity levels, such as in Figure 6:
Figure 6. The left figure shows the response plot for the AND gate shown above, and the right figure shows
the response plots for a different, 3-output circuit. For the latter, the additional plots are generated for
outputs Phage186 and L5 because those outputs were assigned CMs (discussed further below). These
outputs are passed through a final hill function (after unit conversion) to produce the rightmost response
plots for the corresponding output promoters. YFP_reporter_2 is a standard output device that simply
performs the unit conversion and does not generate additional plots.
6. Cello 2.1 Console App
While the Web App (discussed further below) provides a simple, graphical interface and performs Cello’s
basic functions, the console app must be run locally in a terminal but offers additional information and
features that can be especially useful for troubleshooting and development (such as printing verbose logs
of the run) or for running large or batch jobs.
Users can clone the core algorithm from Github to run the program locally on a console:
https://github.com/CIDARLAB/Cello-v3-Core. Running Cello in this way offers a few different options and
utility scripts unavailable in the web-hosted version. For example, it contains scripts to convert data
between .csv and UCF (.json) formats and score a set of user-provided designs. For the latter, a list of
ordered arrays of genetic parts is provided instead of Verilog, and all such designs are scored. (Note: some
of these scripts are under development at the time of writing). These scripts and the console app are
explained further in the README.md for the repository.
10

## Page 115

7. Cello 2.1 Web App - Operation Guide (Step-by-step)
In addition to the console app, users can visit the Cello 2.1 Webapp for a simpler, graphical interface.
Here is a step-by-step guide for using the web app:
1. Log in via a Google account to the web app: https://prod.d3r5y6bmefpu6f.amplifyapp.com/
2. Upload your Verilog, UCF, Input, and Output files on the Parameters page or choose from various
standard options (by clicking the toggle buttons on the right side of the page).
3. Click Submit to have Cello begin processing your request. Although execution times can vary
substantially, most configurations should be completed in several minutes; however, your job may
be queued before execution can begin when servers are experiencing high loads.
4. Once a card pops up in the lower-right corner, it will either be Green (with a link to the Results tab)
to indicate a successful run or Red (with an error message) to indicate a failed run.
5. If the run was successful, go to the Results tab. The main program outputs include:
• Wiring diagram of the logic circuit (based on the Verilog file provided)
• Part assignments for validated design options (SBOL diagrams)
• Part sequences (DNA sequences for each design option separated by location/landing pad)
• Circuit scores (overall circuit score along with a table of estimated activity levels for each gate)
• Response plots (each row of the plot shows the predicted activity level for a given output)
6. (Recommended) Click the blue download icon in the upper-right of the Results screen to download
a zip of all files. (If you perform another run after this, it will override/overwrite these results;
downloading all results is recommended to ensure no data loss.)
Example screenshots of the program are shown in the following figures...
Figure 7. Cello home screen. Users can log in with a Google account.
11

## Page 116

Figure 8. Cello parameters screen. Users can specify the UCF, Input, Output, and Verilog files they want
to test. Clicking the toggle buttons on the right allows users to select from a list of preset options.
Figure 9. Cello option to download template files. To generate their own UCF, Input, Output, or Verilog
files, it is recommended that users download the existing example files as a starting point and modify
them as needed.
12

## Page 117

Figure 10. Cello indicator for the status of the run. The green card indicates a successful run with a link to
the Results; a red card indicates a failed run with some error code. NOTE: Cello may occasionally fail to
run due to configuration errors or service or connectivity problems. Users can try rerunning the
configuration (re-logging if necessary), and if the problem persists, they should investigate the input files
to ensure compliance with all requirements. If users are unable to resolve the problem, they can try
contacting supporters listed on the GitHub page.
Figure 11. First section of the Cello Results page. This section is the Wiring Diagram (or technology
mapping) section, which represents the logic described in the provided Verilog file. NOTE: The web app
will not save results from prior runs, so subsequently rerunning the program will overwrite the existing
results. It is recommended to always save the zip file of all results to avoid any unintended loss of data.
Click the blue download icon in the upper right to download a zip file of all results.
13

## Page 118

Figure 12. Part Assignment section of the Cello Results page. This section shows the SBOL diagrams for
different valid part orders.
Figure 13. The Part Sequence section of the Cello Results page shows the actual DNA sequences for the
different part orders. The part sequences are consolidated into each landing pad/genetic location. Users
can click the ‘Next’ and ‘Previous’ buttons to cycle through the available part orders or the clipboard icon
to copy the sequence to their clipboard.
14

## Page 119

Figure 14. Scores section of the Cello Results page. This table shows the predicted activity levels for each
input, output, and gate in the circuit, as well as the final score for this circuit, which was the circuit with
the best score that Cello was able to find.
Figure 15. Binary section of the Cello Results page. This table’s layout matches the Scores table above
and shows the binary representation of the digital logic from the circuit.
15

## Page 120

Figure 16. Response plots section of the Cello Results page. These plots show the predicted activity levels,
with each row corresponding to a different circuit output. For the left and right plots, vertical axes show
the predicted level (in the units shown), and horizontal axes show each input combination. The center
plots represent the communication molecule hill functions, with the horizontal axes showing the input
levels and the vertical axes showing the output levels. Outputs corresponding to communication
molecules have additional plots to represent the predicted activity of the output promoter after the hill
function was applied.
16

## Page 121

9. Detailed Example: sc5.v + Eco2C1G5T1.UCF
Below is an example of the output generated by Cello for the sc5 subcircuit. These results are comparable
to those shown in the Supplementary Subcircuit Datasheets. (Note that the stochasticity inherent in the
dual annealing search algorithm means that sequential runs with the same configuration may yield
different solutions). Here is the Verilog code that was used in this run, followed by graph representations.
module sc5(in1, in2, out1, out2, out3);
output out1, out2, out3;
input in1, in2;
assign g1 = ~in1;
assign g2 = ~in2;
assign g3 = in2 ~| g1;
assign g4 = g1 ~| g2;
assign g5 = g2 ~| in1;
assign g6 = ~g3;
assign g7 = ~g4;
assign g8 = ~g5;
assign out1 = g6;
assign out2 = g7;
assign out3 = g8;
endmodule
Figure 17. The top figure shows a standard circuit diagram representing the logic contained in the
provided Verilog file. The bottom figure shows the corresponding graph generated by Cello (and the Yosys
module), with genetic components assigned to each gate. Note that for this circuit, Cello assigned CMs
to all outputs. These CMs are discussed further below.
17

## Page 122

9.1 Cello Scoring Procedure
For this particular run with the sc5 circuit, Cello calculated a circuit score of 94.10548, corresponding to the output with
the lowest score: OC6. The summary of all calculations, and the predicted activity levels for each node, are shown in
Figure 18. This figure consolidates the relevant UCF/Input/Output values, the formulas that are used, the circuit graph,
and tables showing the calculated values (with rows representing an input combination and columns representing each
node/genetic component).
The following calculations are examples of how all nodes were scored for a given input combination. Specifically, for the
first input combination listed (with both inputs set to zero), the calculations for Cuma, TP901, P2, and OC6 were performed
as follows (with slight variations due to rounding):
Inputs:
𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆 ∗ (𝑦𝑦𝑦𝑦𝑣𝑣𝑥𝑥 − 𝑦𝑦𝑦𝑦𝐻𝐻𝑦𝑦) + 𝑦𝑦𝑦𝑦𝐻𝐻𝑦𝑦
Gates: 𝐶𝐶𝑂𝑂𝑦𝑦𝑣𝑣 = 0 ∗ (2.3900 – 0 .1900) + 0.1900 = 0.19
𝑦𝑦𝑦𝑦𝐻𝐻𝑦𝑦 + (𝑦𝑦𝑦𝑦𝑣𝑣𝑥𝑥 − 𝑦𝑦𝑦𝑦𝐻𝐻𝑦𝑦)/(1 + ((𝑥𝑥1 + 𝑥𝑥2)/𝐾𝐾)^𝑦𝑦)
3.2690 – 0.0311
𝑆𝑆𝑇𝑇901 (𝑁𝑁𝑂𝑂𝑆𝑆)= 0.0311+ 1.5298 ≈ 2.23
0.0200
1.0+� �
0.0325
1.8970 – 0.0314
𝑇𝑇2 (𝑁𝑁𝑂𝑂𝑁𝑁)= 0.0314+ 2.6591 ≈ 0.06
0.1900+2.2264
CM Outputs: 1.0+� 0.4818 �
𝑦𝑦𝑦𝑦𝐻𝐻𝑦𝑦 + (𝑦𝑦𝑦𝑦𝑣𝑣𝑥𝑥 − 𝑦𝑦𝑦𝑦𝐻𝐻𝑦𝑦)/(1.0 + (𝐾𝐾/(𝑆𝑆 ∗ 𝑥𝑥))^𝑦𝑦)
0.1425 –0.0011
𝑂𝑂𝐶𝐶6 = 0.0011+ 1.9000 ≈ 0.12
0.1000
1.0+� �
0.1020∗2.4379
For all inputs, the function is selecting either the ymax or ymin value dependent on the state (1 or 0) that was designated
for that input (in a given combination of inputs). If the state was designated as 1, the value for that input node will be its
ymax; if the state was designated as 0, its value will be ymin.
For all gates, Cello applies a hill response function, which acts as a NOR gate (or NOT gate if only one input is provided). A
low predicted input will result in a high predicted output (and vice-versa), effectively inverting the signal.
For all outputs, Cello applies a unit conversion factor. In this case, the values listed in the UCF are in RPUg, and we are
converting the estimates to RNAP/s at the final step. To allow for this conversion, an Output file generally contains
‘unit_conversion’ parameters and a related ‘measurement_std’ label (if no such label is present, Cello will instead default
to the label in the UCF). Cello will perform the unit conversion on each output and include the provided unit label in the
response plot axes.
If a given output is a CM, Cello also applies a hill response function to produce the final estimate for each output. Because
all of the selected outputs in this case are CMs, a hill response function is applied to all outputs.
9.2 Cello Communication Molecule Outputs
Figure 19 shows an example of the response plots that were generated by Cello for the sc5 circuit. A row of plots is
generated for each circuit output. Outputs corresponding to communication molecules have additional plots to represent
the hill response curves applied to those outputs and the resulting output predictions. The units of RNAP/s were specified
in the output file. In this case, we can see that applying the hill function preserves the large ratio between the ‘On’ and
‘Off’ signals for each output.
18

## Page 123

Figure 18. Figure shows the information used by Cello to score the circuit. The upper-left panel includes the values—
taken from the UCF, Input, and Output files—that are used in the calculations. The upper-right panel lists the formulas
that are used to calculate the predicted activity levels at each node. The center panel includes the graph representing
the circuit logic, with genetic components assigned to each node. The bottom panels show the predicted activity levels
for all of the components, as well as the binary representation of the circuit logic at the bottom. The ‘Output Scores’ are
calculated for each output, taking the lowest ‘ON’ value divided by the highest ‘OFF’ value, e.g. for OC6, 0.1212 / 0.0013
≈ 94.1055 (slight variation due to rounding). The final circuit score is then the lowest such score across all outputs.
19

## Page 124

Figure 19. Response plots section of the Cello Results page. These plots show the predicted activity levels, with each row
corresponding to a different circuit output. For the left and right plots, vertical axes show the predicted level (in RNAP/s),
and horizontal axes show each input combination. The center plots represent the communication molecule hill functions,
with the horizontal axes showing the input levels and the vertical axes showing the output levels.
20

## Page 125

9.3 Cello-Eugene Constraints for Part Placement
The following set of rules are included in Eco2C1G5T1.UCF.json. These rules (and additional, more
complex rules) can be used by Eugene to generate genetic circuits with valid part orders.
{
"collection": "circuit_rules",
"rules": {
"function": "AND",
"rules": [
"STARTSWITH attB2",
"TP901-1 NEXTTO L1",
"attB7 BEFORE attB5",
"R1_Lambda BEFORE attB5",
"R2_Lambda BEFORE attB5",
"R3_P22 BEFORE attB5",
"R4_TP901 BEFORE attB5",
"R5_R1t BEFORE attB5",
"R8_933W BEFORE attB5",
"R9_933W BEFORE attB5",
"R12_P2hd BEFORE attB5",
"R13_P2 BEFORE attB5",
"R14_P2 BEFORE attB5",
"R15_P2 BEFORE attB5",
"R17_Wphi BEFORE attB5",
"R6_Tuc2009 BEFORE attB5",
"R7_Phage186 BEFORE attB5",
"R10_L5 BEFORE attB5",
"R11_N15 BEFORE attB5",
"R16_VP585 BEFORE attB5",
"OC6_out AFTER attB5",
"pC-HSL_out AFTER attB5",
"DAPG_out AFTER attB5",
"OHC12_out AFTER attB5"
]
}
}
The first set of rules indicate that TP901-1 (JR3 in the manuscript) will be placed at the start of the
sequence in the first landing pad. The second set of rules indicate the gate constructs will be placed into
the first two landing pads: attB2 and attB7. The third set of rules indicate the outputs will be placed in
the final landing pad: attB5. A complete list of the available constraint rules can be found in the Eugene
documentation: https://www.cidarlab.org/eugene.13,14
21

## Page 126

10. References
1. Nielsen, A. A. K. et al. Genetic circuit design automation. Science 352, aac7341 (2016).
2. Patt, Y. N., Kim, H. & Qureshi, M. EE382N Verilog Manual.
https://users.ece.utexas.edu/~patt/04s.382N/tutorial/verilog_manual.html (2004).
3. Xilinx. Verilog Reference Guide.
https://in.ncu.edu.tw/ncume_ee/digilogi/vhdl/Verilog_Reference_Guide.pdf (1999).
4. Jones, T. S., Oliveira, S. M. D., Myers, C. J., Voigt, C. A. & Densmore, D. Genetic circuit design
automation with Cello 2.0. Nat. Protoc. 17, 1097–1113 (2022).
5. CELLO. Cello 2.1 https://prod.d3r5y6bmefpu6f.amplifyapp.com/ (2024).
6. CIDARLAB/Cello-v3-Core. https://github.com/CIDARLAB/Cello-v3-Core (2024).
7. hanwj100/cello-2.1-webapp. GitHub https://github.com/hanwj100/cello-2.1-webapp (2024).
8. YosysHQ. Yosys Tool Documentation. https://yosyshq.readthedocs.io/en/latest/tools.html (2021).
9. YosysHQ/yosys. https://github.com/YosysHQ/yosys (2024).
10. Graphviz. https://graphviz.org/ (2021).
11. Yuen, S. Y. & Chow, C. A Non-Revisiting Simulated Annealing Algorithm. in 1886–1892 (2008).
doi:10.1109/CEC.2008.4631046.
12. scipy.optimize.dual_annealing. scipy.org
https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.dual_annealing.html (2014).
13. Bilitchenko, L. et al. Eugene – A Domain Specific Language for Specifying and Constraining Synthetic
Biological Parts, Devices, and Systems. PLoS ONE 6, e18882 (2011).
14. Eugene. CIDAR Lab https://www.cidarlab.org/eugene (2021).
15. VoigtLab/dnaplotlib. GitHub https://github.com/VoigtLab/dnaplotlib (2024).
16. McLaughlin, J. A. et al. The Synthetic Biology Open Language (SBOL) Version 3: Simplified Data
Exchange for Bioengineering. Front. Bioeng. Biotechnol. 8, (2020).
17. Language, S. B. O. The Synthetic Biology Open Language. The Synthetic Biology Open Language
https://sbolstandard.org/ (2020).
18. Snow, Z. zachjs/sv2v. https://github.com/zachjs/sv2v (2024).
19. Welcome to Py4J — Py4J. Py4J - A Bridge between Python and Java https://www.py4j.org/ (2015).
22
