# paper.pdf

## Page 1

nature chemical biology
Article https://doi.org/10.1038/s41589-024-01730-1
Partitioning of a 2-bit hash function across
66 communicating cells
Received: 22 December 2023 Jai P. Padmakumar1,2,8, Jessica J. Sun 2,8, William Cho3, Yangruirui Zhou 4,
Christopher Krenz 4, Woo Zhong Han5, Douglas Densmore 4,6,
Accepted: 14 August 2024
Eduardo D. Sontag3,7 & Christopher A. Voigt 1,2
Published online: 24 September 2024
Check for updates Powerful distributed computing can be achieved by communicating
cells that individually perform simple operations. Here, we report
design software to divide a large genetic circuit across cells as well as the
genetic parts to implement the subcircuits in their genomes. These tools
were demonstrated using a 2-bit version of the MD5 hashing algorithm,
which is an early predecessor to the cryptographic functions underlying
cryptocurrency. One iteration requires 110 logic gates, which were
partitioned across 66 Escherichia coli strains, requiring the introduction of
a total of 1.1 Mb of recombinant DNA into their genomes. The strains were
individually experimentally verified to integrate their assigned input signals,
process this information correctly and propagate the result to the cell in
the next layer. This work demonstrates the potential to obtain programable
control of multicellular biological processes.
The complexity of the natural world, from the development of body are assigned. However, the size of a circuit that can be placed into one
plans to the computational power of the brain, arises from distri buted cell is limited because its function is performed by freely diffusing
computation performed by many communicating cells1–7. If the com- molecules that can cross-react15,16. In addition, the expression of many
putational power of a cell population were harnessed, it could solve regulators burdens individual cells, leading to growth defects, circuit
hard and energy-intensive problems, especially if they required repeti- failures and evolutionary breakage6,17–28. Methods to reduce burden
tive operations1,6,8,9. Cryptographic hash functions, which are used include integrating circuits into the genome and borrowing paradigms
in encryption and are well known from cryptocurrency, are one from control theory29–37. In practice, these constraints still limit the
such example. They secure data by mapping data of arbitrary size number of gates per cell to about ten18.
(‘a message’) to a fixed size value (the ‘hash’). Beyond solving compu- Transcriptional NOR gates are often used to construct circuits
tational problems, fully realizing the potential of engineered biology because they require a single repressor and are easily encoded in DNA38–43.
will require programming cell communities to coordinate their actions, They are easy to connect to build different circuits by changing the
such as by growing into a living structure. pattern of promoters in front of each repressor gene. Libraries based
Synthetic genetic circuits can be used to program a cell to execute on different repressor families have been built, but they have various
a desired computational operation10–12. Their construction requires problems restricting their use, such as sensitivity to ligands, large
the balancing of interacting regulators and the selection of many operators that must be inserted into promoters, repetitive domains
genetic parts. This process was simplified by Cello automation soft- and retroactivity16,19,43–54. The CI repressor from phage λ does not
ware, in which a user specifies the operation using a high-level textual exhibit these problems and was used in many early synthetic biology
language (Verilog) that is mapped to a DNA sequence13,14. Logic minimi- projects9,38–40,55–65. While few homologs have been characterized, evi-
zation algorithms deconstruct the circuit into gates to which regulators dence indicates their orthogonality and the number of sequenced
1MIT Microbiology Program, Massachusetts Institute of Technology, Cambridge, MA, USA. 2Department of Biological Engineering, Massachusetts Institute
of Technology, Cambridge, MA, USA. 3Department of Bioengineering, Northeastern University, Boston, MA, USA. 4Department of Electrical and Computer
Engineering, Boston University, Boston, MA, USA. 5Department of Computer Science, Boston University, Boston, MA, USA. 6Biological Design Center,
Boston University, Boston, MA, USA. 7Department of Electrical and Computer Engineering, Northeastern University, Boston, MA, USA. 8These authors
contributed equally: Jai P. Padmakumar, Jessica J. Sun. e-mail: cavoigt@gmail.com
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 268

## Page 2

Article https://doi.org/10.1038/s41589-024-01730-1
viral genomes is growing rapidly. Coding theory predicts that up to 80 synthesis tool Yosys (Fig. 1b and Methods). The logic synthesis initially
orthogonal CI repressor variants could be used in a cell66. resulted in a total of 131 NOT and NOR gates connecting the inputs to
Distributed computing is a powerful approach to problem-solving the outputs, which was later reduced to 110 gates (see below). The
in which multiple cells collaborate by communicating the states of their wiring diagram has 16 binary inputs and 2 binary outputs; each itera-
circuits42,67,68. Information is transmitted by a ‘sender device’ from one tion of the algorithm reuses this function with different input states.
cell that produces a diffusible chemical signal and a ‘receiver device’ in Each input and output variable has 2 bits, indicated by subscript 0
the next cell that responds to it5,69–74. The receiver can be connected to and 1. The 2-bit message chunk is represented by the inputs (m m).
0 1
an input of a cellular genetic circuit, whose output can be connected to Ultimately, the concatenation of the inputs (a a), (b b), (c c and
0 1 0 1 0 1)
a sender. Up to four orthogonal sender−receiver pairs have been used (d d) becomes the 8-bit hash; they are initialized as (00), (01), (10), (11)
0 1
together in a cell41,75,76. Distributed computing can be used to divide a and are updated after each iteration (Supplementary Fig. 1). The inputs
circuit too large for a single cell across multiple cells9,58,63,64,77–83. This (s s) and (t t) are predefined constants that are updated after each
0 1 0 1
strategy reduces the burden on any one cell and improves robustness iteration using a lookup table of 64 values. Each iteration involves a left
by requiring consensus. Communicating cells have been used to per- shift in the value determined by s and an addition step using the value
form two-input Boolean operations, solve a maze, implement memory from t that increases the security of the hash. Inputs (r r) represent
0 1
and function as a comparator, band-stop filter and adders39,42,43,84–88. the round number in binary. The MD5 wiring diagram integrates these
These multicellular circuits were small, so gate partitioning could be eight inputs into a 2-bit output (o o) that is used to update b for the
0 1
performed easily by hand. next iteration, while a, c and d are updated using the previous values
When designing electronic circuits, a common task is to divide of d, b and c, respectively.
a circuit into subcircuits, for example, to distribute circuits that are
too large for one chassis (module, chip or board) across multiple Circuit partitioning
chassis89–92. Partitioning algorithms convert the circuit into a graph and A partitioning algorithm was developed to divide a large circuit into
divide the nodes (gates) across a fixed number of chassis while mini- subcircuits carried by communicating cells (Fig. 1c and Methods). It
mizing the edges (wires) spanning chassis93. Many variations of these seeks to minimize the required number of cells while conforming to a
algorithms and corresponding software tools have been developed, set of constraints. One constraint is the maximum number of gates in
but a shared feature is that they keep the number of chassis fixed89. a subcircuit, which is set to avoid overburdening cells. The second con-
In contrast, when dividing a genetic circuit across cells, the number straint is the total number of available orthogonal cell−cell communica-
of gates per cell and number of signaling molecules are constraints, tion signals. At one extreme, if only one gate were allowed per cell, the
whereas the number of cells (chassis) is variable. solution would be to encode each gate in an independent cell, resulting
Here, we demonstrate the partitioning of a hash algorithm into sub- in 131 strains. At the other extreme, if all 131 gates were allowed in a single
circuits encoded within Escherichia coli genomes, show that all the sub- cell, only one strain would be required to encode the complete circuit.
circuits function as designed and provide examples of the propagation The partitioning algorithm is shown in Fig. 1c and is described in
of signals over two and three layers. The 128-bit MD5 (‘message digest’) more depth in Supplementary Fig. 2. It differs from graph partitioning
algorithm has various roles, such as verifying data integrity after transfer, algorithms that fix the number of cells and divide gates among cells to
and is a predecessor to the SH256 algorithm underl ying Bitcoin. Here, minimize wire crossing. Instead, we implemented a greedy algorithm
we used a 2-bit version of the MD5 function that was repeated to convert that seeks to group gates into cells without violating the constraints.
an input string (message) into an 8-bit hash. This MD5 function was con- Some steps are stochastic, so the process was repeated n times and
verted to a circuit consisting of 110 NOR or NOT gates. Then, an algorithm the partition with the lowest number of cells was selected; in practice,
was developed to partition the gates across strains while constraining the n = 1,000 was sufficient to identify good partitions for the MD5 circuit.
number of gates and communication channels per strain and allowing After partitioning, specific communication signals (‘colors’) must be
the total number of strains to vary. This algorithm partitioned the 110 assigned to wires (‘edges’) between partitions, a challenge known as
gates into 66 strains. The subcircuits were computationally designed the ‘edge coloring’ problem94. To simplify edge coloring, we mapped
using Cello13,14, a new library of phage repressors, inducible systems75 this task to a simpler ‘node coloring problem’ that we solved using the
and four sender−receiver devices41,75,76. The corresponding subcircuit Welsh−Powell algorithm95 (Supplementary Fig. 3). After the generic
DNA was introduced into the genome of each strain, requiring up to colors of the edges are computed, each color is randomly assigned to
41 genes (23 regulatory) and 31 kb. Collectively, this project required one of the available communication signals, which includes a specific
DNA construction on the scale of a small bacterial genome. The sub- device to send a signal and a specific device to receive the signal in the
circuit functions were experimentally verified individually for correct next cell (see below). The output of the partitioning algorithm was a
information propagation between pairs of strains and in an example set of Verilog files describing the logic operation and input/outputs
of a three-layer propagation culture between subcircuit strains. required for the subcircuit in each participating cell. These files can
be used by Cello to design the DNA sequences of all subcircuits to be
Results carried in the genomes of the participating strains.
Wiring diagram design for a 2-bit MD5 hashing algorithm The partitioning algorithm was run on the MD5 circuit while
The MD5 hashing algorithm was designed to run on a 32-bit computer, constraining the maximum number of gates per cell to eight and
where the input is a 512-bit message and the output is a 128-bit hash. the number of communication signals to four. A solution was found
Here, we implemented a version designed to run on a 2-bit computer, that partitioned the 131 gates across 66 subcircuits (Fig. 1b). Then, we
where the input is a 32-bit message and the output is an 8-bit hash. The reduced the number of gates per cell by rerunning logic minimization
Verilog implementation is shown in Fig. 1a. The input is a binary message (Yosys) while including the possibility that an OR gate could be used in
that is either padded to 32 bits (if shorter) or broken into 32-bit mes- the last layer. OR gates can be easily implemented at this position using
sages (if longer), after which the message is divided into 2-bit chunks. a tandem promoter. These changes reduced the total number of gates
A different chunk serves as an input to 64 iterations, divided into in the MD5 circuit to 110 (Methods).
four 16-iteration rounds, resulting in scrambling of the input message The constraints were set based on our previous experiences with
(Supplementary Fig. 1). The MD5 function calculations performed in circuit design and the number of orthogonal signals that we could use
each iteration are identical in the 32-bit and 2-bit implementations. simultaneously. However, the effect of changing these constraints on
The Verilog implementation of the MD5 function was converted the number of cells required could be systematically explored using
to a wiring diagram composed of NOT and NOR gates using the logic the partitioning algorithm. Interestingly, the benefit from adding
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 269

## Page 3

Article https://doi.org/10.1038/s41589-024-01730-1
a c
module md5Core(a_i, b_i, c_i, d_i, r_i, m_i, s_i, t_i, a_o); Verilog and Yosys Constraints
parameter WIDTH = 2;
i i n n p p u u t t [ [ 0 0 : : W 1 I ] D T r H o - u 1 n ] d _ a i _ ; i, b_i, c_i, d_i; • Max gates per cell
i i n n p p u u t t [ [ 0 0 : : W 1 I ] D T s H _ - i 1 ; ] m_i; • Total channels
input [0:WIDTH-1] t_i;
output [0:WIDTH-1] a_o;
wire [0:WIDTH-1] a_i, b_i, c_i, d_i;
wire [0:1] round_i;
wire [0:WIDTH-1] a_o, tmp;
reg [0:WIDTH-1] f;
function [0:WIDTH-1] F;
input [0:WIDTH-1] x, y, z;
begin
F = (x & y) | ((~x) & z);
end
endfunction
f i u n n p c u t t i o [ n 0 : [ W 0 I : D W T I H D - T 1 H ] - 1 x ] , G y ; , z; • Select gate with minimal
b egin G = (x & z) | ((~z) & y); intergate connections (gray)
end
endfunction • Add gates until max gates per
function [0:WIDTH-1] H;
input [0:WIDTH-1] x, y, z; cell violated
begin
H = (x ^ y ^ z);
end
e f n u d n f c u t n i c o t n i o [ n 0:WIDTH-1] I; Continue until all assigned
input [0:WIDTH-1] x, y, z;
begin
I = (y ^ (x | (~z)));
end
endfunction
assign tmp = a_i + f + m_i + t_i;
assign a_o = b_i + ((tmp << s_i) | (tmp >> (WIDTH - s_i)));
always @ (a_i, b_i, c_i, d_i, r_i, m_i, s_i, t_i)
begin
case (round_i)
`CORE_ROUND1:
begin
f = F(b_i, c_i, d_i);
end
`CORE_ROUND2:
begin
f = G(b_i, c_i, d_i);
end
` b C e O g R i E n _ROUND3: • Randomly select two subcircuits
f = H(b_i, c_i, d_i);
end
`CORE_ROUND4:
begin
f = I(b_i, c_i, d_i);
end
endcase
end
b
m b a
t1
1 1 1
•
v i
M
ol
e
a
r
t
g
e
e
d
cells if no constraints
d c r 1 1 1 o o 1 0 • u s C i o ng lo W r e e d ls g h e – s P c o r w os e s ll i n a g lg s o u r b it c h i m rcuits
r0
d0 Repeat n times
m b c a s t s 0 0 0 0 0 0 1 Logic Cello
Cell 1:
d DNA
Cell 2:
Cell 3:
Total channels
communication signals stopped at approximately eight, irrespective operator sequences (Fig. 2a)39. This set initially contained 20 pairs
of the maximum number of gates per cell (Fig. 1d). Similarly, the benefit of repressors and promoters (Supplementary Tables 1 and 2). Gates
from increasing the number of gates per cell plateaued at ten, which were constructed using these repressors. Initially, NOT gates were
is currently achievable but can lead to a higher probability of circuit characterized using plasmids (Supplementary Methods). Two input
failure (Fig. 1d). In this regime, the benefit from allowing more gates promoters (aTc-inducible P and IPTG-inducible P ) were placed
Tet Tac
in a cell is incremental. in tandem to drive expression of the repressor. The output promoter
was fused to the gene encoding yellow fluorescent protein (yfp).
Gates based on phage repressors Repressor expression was controlled using a weak computationally
We collated a set of phage repressors with the inclusion criteria of designed ribosome-binding site (RBS)96 (Supplementary Methods). The
known promoters (P from the lysis−lysogeny switch) and unique repressor gene cassette included insulators to reduce the impact of the
R
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 270
sllec
fo
.oN
60 Gates per cell: 8 12 120 Channels: 4 5
50 16 100 6
40 2 4 0 0 80 7 8
30 60
20 40
10 20
1
1
1 5 10 15 20 25 30 1 40 80 120
Max gates per cell
Fig. 1 | Multicellular implementation of the MD5 circuit. a, Verilog behavioral were determined, Cello was used to map the subcircuits to DNA sequences to be
code used to create the circuit performing the MD5 function116 (Methods). inserted into the cell genomes. The algorithm is described in more detail in the
b, The Verilog file was used with Yosys to create the initial 131-gate circuit Methods and Supplementary Figs. 2 and 3. d, Impact of changing the constraints
diagram comprising only NOR and NOT gates (Methods). The meanings of the on the number of cells required to encode the MD5 circuit. Effects are shown for
variables describing the 16 inputs and 2 outputs are provided in the main text increasing the number of total channels with various values for the maximum
and Supplementary Fig. 1. c, The circuit partitioning function. The constraints number of gates per cell (left) and gates per cell with various values for the total
used to divide the MD5 circuit were a maximum of five max gates per cell and four number of channels (right).
channels. Gray gates show the initial gate chosen for each group. After partitions

## Page 4

Article https://doi.org/10.1038/s41589-024-01730-1
b
JR1
Sensor array LacI JR2
attB2 IPTG JR3
oriC aTc TetR JR4 JR5
JR6 YJP E _ . M c K o C li 174 P Tet P Tac jr1 Ret0 P JR1 yfpDT65 JR7 JR8
Rj13 attL2 attR2 B0034 JR9
RiboJ54 RiboJ JR10
JR11
JR12
PJR1 PJR2 PJR3 PJR4 PJR5 PJR6 PJR7 PJR8 PJR9 PJR10 PJR11 PJR12
upstream promoter and to block transcriptional interference14,33,97,98. For simplicity, the final set of repressors and their cognate promoters
The response function of each gate was measured by inducing cells were renamed JR1−JR12 and P −P , respectively (for example, CI was
JR1 JR12
and measuring fluorescence using flow cytometry (Supplementary renamed JR1) (Fig. 2a and Supplementary Table 1).
Gate Datasheets and Supplementary Methods). Of the original set, The gates were then moved to the E. coli genome to measure their
four were found to not produce sufficient repression, two caused response functions in this context. The parent strain E. coli YJP_MKC174
growth defects and two exhibited crosstalk (Supplementary Table 2). contains three landing pads, each containing a phage integrase site
From these experiments, 12 orthogonal gates were identified that (attB2, attB7 and attB5) to simplify the insertion of large DNA pay-
yielded strong responses. In several cases, to improve the dynamic loads33. Their genomic loci were empirically determined to produce
range or to change the threshold, either RBS libraries or synthetic high expression levels and are flanked by strong bi-directional termina-
output promoters were designed (Supplementary Methods). tors to insulate against incoming or outgoing transcription. This strain
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 271
Fold
change
100
90
80
70 60
50 40
30
20
10
0
Promoters
srosserpeR
c
10–4 10–3 10–2 10–1 100
Input (RNAP/s)
d
)s/PANR(
tuptuO
100
10–1
10–2
10–3
10–4
f g
)s/PANR(
tuptuO
e
Sender cells Receiver cells
OC6
luxI luxR P LuxB
OHC14
cinI cinRAMP Cin
pC-HSL
rpaI rpaL talS rpaRAM P Rpa*A
DAPG
phlA phlC phlB phlD
phlFAMP
PhlF
–+
Inputs Outputs
OC6 OHC14pC-HSL DAPG Input (RNAP/s)
)s/PANR(
tuptuO
a
DNA binding Spacer –35 –10
JR1 P JR1
JR2 P JR2
JR3 P JR3
JR4 P JR4
JR5 P JR5
JR6 P JR6
JR7 P JR7
JR8 P JR8
JR9 P JR9
JR10 P JR10
JR11 P JR11
JR12 P JR12
0 50 100 150 200 250 300 –60 –40 –20 +1 +20
Amino acid no. Nucleotide no.
100
100
10–1
10–1
10–2
10–2
10–3
10–3
10–4 10–4
–+ –+ –+ 10–4 10–3 10–2 10–1 100
Fig. 2 | Logic gates and cell−cell communication used to build subcircuits. d, Orthogonality of the repressor−promoter pairs. All combinations of repressors
a, Library of phage repressors and their cognate promoters. The repressors are and output promoters were cloned to create 144 strains (Supplementary Fig. 4).
aligned by their DNA-binding domains; Pfam peptidase S24 domains are shown Fold change was calculated as the ratio of the fluorescence of induced and
as dashed rectangles and ɑ-helical regions were predicted computationally uninduced cells, subtracting autofluorescence (E. coli JAI_MKC300). e, The OFF
(Methods). The promoters are aligned by their transcription start site and and ON responses used by Cello to design subcircuits (Supplementary Table 6).
operator sequences are shown as colored boxes. Sequences and references The data points represent three replicates performed on different days and the
are provided in Supplementary Table 1. b, Genomic encoding of a NOT gate. bar heights are means. The strains used were E. coli rLux, rCin, rRpa and rPhl
Gate JR1-3 is shown as an example with the order of the repressor and output (Supplementary Fig. 4). f, Genetic diagrams of the sender and receiver cells.
promoter/reporter reversed for clarity. Genetic parts and sequences are Genetic parts are provided in Supplementary Table 11. g, The response functions
provided in Supplementary Table 11. c, NOT gate response functions. The line of the sender−receiver devices. The x axis represents activity of the sender input
colors reflect the repressor colors from a. The lines were fitted to equation (2) promoter (P ) and the y axis represents activity of the receiver output promoter.
Tac
using the parameters in Supplementary Table 3. Schematics of each gate, The response functions were obtained through fitting to equation (2) using three
replicate data and growth impact are provided in the Supplementary Gate replicates performed on different days and the parameters in Supplementary
Datasheets. The light gray lines are the average outputs of the gates in ON/OFF Table 7. The light gray lines show the average output of sender−receiver pairs
states and show that the gates are ‘impedance matched’ and can be connected. when they are OFF (left) and ON (right).

## Page 5

Article https://doi.org/10.1038/s41589-024-01730-1
also has the IPTG (LacI) and aTc (TetR) inducible systems in the attB5 were expressed from a contiguous ‘sensor array’ that we inserted into
landing pad. The gates were integrated into the attB2 landing pad and the landing pad strain to generate E. coli JAI_MKC300 (Supplementary
oriented with the output promoter first to avoid readthrough from Fig. 6 and Supplementary Methods). When needed, rpaRAM was encoded
strong input promoters (Fig. 2b). with the DNA containing the circuit.
When moving a gate from a plasmid to the genome, the strength of We measured the response functions of the four receiver devices.
the RBS usually needs to be increased, which was necessary for all but The output promoter P , P , P or P was fused to yfp and
LuxB Cin Rpa*A PhlF
one gate (JR6). To improve expression, we designed small RBS libraries inserted into the attB2 landing pad to create the E. coli rLux, rCin,
using the RBS Library Calculator96 and screened them in the attB2 land- rRpa and rPhl ‘receiver cells’, respectively (Supplementary Fig. 4). Each
ing pad (Supplementary Methods). From these libraries, we selected strain was grown at different concentrations of the exogenously added
variants that yielded similar response functions across the full set of communication signal (Supplementary Methods). The fluorescence
repressors. Uniform response functions simplify their connection by output was measured by cytometry and was converted to units of
design automation software to build larger circuits. RNAP/s. These data were fitted to the response function
The response functions of all the gates were then characterized.
Cells were grown with different concentrations of inducers in M9
cn
medium (Methods). These experiments produce response functions
y=ymin+(ymax−y
min
)
cn+Kn
(2)
whose y axes represent arbitrary units of fluorescence and x axes rep-
resent the inducer concentration. Two steps were taken to convert the where c is the concentration of the signaling molecule. The full response
axes to absolute units of promoter activity (flux of RNA polymerase functions of the four receivers are shown in Supplementary Fig. 7
exiting the promoter per second, or RNAP/s). First, the fluorescence with parameters provided in Supplementary Table 5. Because Cello
from the P −P tandem promoter was measured as a function of designs digital logic circuits, it requires only the activities of the receiver
Tet Tac
inducer concentration (E. coli JAI_MKC148), which could be used to output promoters in the OFF and ON states (Fig. 2e).
convert the x axis of the response functions to fluorescence. Second, The sender devices were then constructed. The input to a sender
both axes were converted to RNAP/s using the reference promoter device is defined as a promoter and the output is the expression of
BBa_J23101 (E. coli YJP_MKC254) (Supplementary Fig. 4)33,72,99. These the enzyme(s) that produce the communication signal72 (Supplemen-
data were then fitted to tary Subcircuit Datasheets). The biosynthetic enzymes comprising
the sender devices were as follows: LuxI (OC6), CinI (OHC14), RpaIL/
Kn TalS41 (pC-HSL) and PhlACBD41 (DAPG). To characterize the devices,
y=ymin+(ymax−y
min
)
xn+Kn
(1)
the IPTG-inducible P promoter was selected as the input. The first
Tac
three were inserted into the attB2 landing pad to create the following
where y is the activity of the output promoter, x is the activity of the ‘sender cells’: E. coli sLux, sCin and sRpa (Fig. 2f). The DAPG biosynthetic
input promoter, K is the threshold and n is the cooperativity. The pathway was carried on a plasmid to obtain higher production levels
response functions are shown in Fig. 2c with the parameters given in (plJAI_617), which was carried by the E. coli sPhl sender cell.
Supplementary Tables 3 and 4. The replicate information is given in The circuit design algorithm was modified to incorporate trans-
the Supplementary Gate Datasheets. The uniformity of these response mittal of the signal between cells. Previously, Cello predicted the acti-
functions makes them easier to connect using Cello than previous vity of a circuit output promoter only if it was fused to a fluorescent
TetR-family-based gates49. When the output of a gate switches from ON reporter gene. Instead, we sought to predict how its activity would
to OFF (horizontal lines in Fig. 2c), this crosses the range required to propagate and induce the receiver promoter in the next cell in the
turn the next gate from OFF to ON (vertical lines in Fig. 2c). The expres- multicellular circuit. Performing this calculation requires a response
sion of phage repressors from the genome had little impact on cell function whose x axis represents the activity of the output promoter
growth (Supplementary Gate Datasheets). To test for orthogonality, of the upstream cell and y axis represents the input promoter activity
144 strains were constructed by crossing the 12 repressors with the of the receiver in the downstream cell.
12 promoters in their genomes. No crosstalk was observed (Fig. 2d We empirically measured these functions using sender and
and Supplementary Figs. 4 and 5). receiver strains grown in liquid culture (Fig. 2g). Sender strains were
The gates and their response functions were used to build a user grown in M9 medium as previously described with different concen-
constraint file (UCF) for Cello that can be used for automated circuit trations of IPTG (Methods). The supernatants were collected, filtered
design (Eco2C1G5T1)13,14. Genome-encoded NOR gates use two copies and used to induce the receiver cells. The receiver cells were grown
of the same repressor gene, each of which is independently connected separately for 16 h and then cultured for 3 h in the sender’s supernatant
to an input promoter33. The UCF includes constraints that enforce sepa- (Methods). The data from these experiments were used to fit response
ration of the repressor genes for one gate across the attB2 and attB7 functions that capture transmission of the signal from the sender to
landing pads. This prevents problems associated with RNAP roadblock- receiver cells (equation (2)), where c was replaced by the promoter
ing that can occur with tandem promoters14 and avoids homologous activity x of the sender device). The response functions are shown in
recombination. For repressors JR1, JR7 and JR9, we included gates Fig. 2g, the parameters are provided in Supplementary Table 6 and
based on different RBSs that shifted the response function thresholds, replicate information is provided in Supplementary Fig. 8. Each com-
providing more flexibility in finding solutions for circuit designs munication channel had a similar 50-fold dynamic range with varying
(Supplementary Gate Datasheets). activities in the OFF state. The average outputs of the NOT and NOR
gates spanned the ranges required to turn on the sender device to
Characterization of cell−cell communication channels induce a response in the receiver cells (horizontal lines in Fig. 2g).
Each channel was based on a sender device that produces the chemi- Therefore, the subcircuit output(s) could be reliably connected to
cal signal and a receiver device that responds to it. We selected the sender devices to transmit the signal to the next layer of the multi-
four channels known to not cross-react with each other’s signals: cellular circuit.
3-oxohexanoyl-homoserine lactone (OC6), 3-hydroxytetra decanoyl-
homoserine lactone (OHC14), para-coumaroyl-homoserine lactone Subcircuit design
(pC-HSL) and 2,4-diacetylphloroglucinol (DAPG)41,75,76. First, we charac- Cello was modified to design the needed subcircuits (Supplementary
terized the receiver devices that respond to each of these small mole- Methods). First, the logic minimization and gate assignment algorithms
cules (based on LuxR, CinIAM, RpaRAM and PhlFAM)75,76. These regulators had to be changed to design circuits with multiple outputs. Second,
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 272

## Page 6

Article https://doi.org/10.1038/s41589-024-01730-1
the software was extended to automate the connection of outputs (Methods). Cells were induced for 16 h in M9 medium at 37 °C using
that are not fluorescent reporters. This change enabled the cell−cell multicolor flow cytometry (Methods). The activities of the output
communication devices to be connected and logic gates to be selected promoters were characterized in RNAP/s using reference strains
based on their response functions (Fig. 2g). Cello 2.1 software was containing the BBa_J23101 promoter fused to yfp, rfp or bfp (E. coli
used to design the DNA sequences for the subcircuits using the YJP_MKC274, JAI_MKC399, JAI_MKC400) (Supplementary Fig. 10). For
phage repressor library (Supplementary Methods). the largest subcircuit (sc5), the responses of the output promoters
The output of the partitioning algorithm specified 66 subc ircuits, to all input combinations are shown in Fig. 3d. The data for all cellular
but some were identical, so only 41 strains needed to be constructed circuits are compiled into Fig. 3e for all subcircuits and combinations
(for example, E. coli sc21 is used nine times) (Supplementary Fig. 9). of inputs (complete data are shown in the Supplementary Subcircuit
The 41 Verilog files produced by the partitioning algorithm were Datasheets). Cello accurately predicted whether the circuit would
provided to Cello along with the information defining the sensors be ON or OFF across all combinations of inputs, but the fine-tuned
and actuators (DNA sequences and responses) (Supplementary expression levels predicted in both states were more variable.
Table 7). There are 16 inputs to the MD5 circuit, the states of which Only 3 of the 41 subcircuits failed in the initial attempt and had
were reported to the subcircuits using the IPTG, Ara, Cuma, aTc and to be redesigned. Subcircuits E. coli sc39 and sc40 failed for the same
Van inducible systems present in the E. coli Marionette sensor array75. reason and were fixed with the same modification. They failed in two
The specific assignment of sensors to each MD5 input was based on states (−/−/+ and +/+/−), which we corrected by redefining an input to
their ability to connect to the subcircuit. Note that the same input to be the Cuma sensor (in place of the aTc sensor) and rerunning Cello
the MD5 circuit can be reported to subcircuits with different inducible to obtain new gate assignments. These changes improved the circuit
systems; for example, input d is reported by Ara in subcircuit sc2 by performance; however, while the +/+/− state was technically OFF, the
1
aTc in subcircuit sc3. Similarly, the same input to the MD5 circuit can signal was still too high for the sender device to work properly. We hypo-
be represented by different inducers for different subcircuits. The thesized that this problem was caused by the weak RpoC terminator,
outputs of the subcircuits were specified as sender devices, which were so we moved the JR3 gate to the 3′ end, which corrected the problem.
randomly assigned to each ‘color’ from the partitioning algorithm. This was added as a constraint to the UCF for future designs. The third
They consisted of the biosynthetic pathways for the communication failed subcircuit was E. coli sc21, which was OFF in the +/− state when it
signals as well as genes encoding YFP, red fluorescent protein (RFP), or should have been ON. Crosstalk has previously been observed between
blue fluorescent protein (BFP) so that their induction could be visual- RpaR and P and we suspected that this was also true for RpaRAM.
LuxB
ized. When the output of the subcircuit corresponded to an output Therefore, we replaced P with P , which corrected the problem76.
LuxB Lux*TA
of the MD5 circuit (o and o), only the fluorescent reporters were the Despite these minor failures, the extent to which this large design
0 1
outputs (E. coli sc39 and sc41). project could be automated and worked in the first pass is remarkable.
Cello 2.1 provided the subcircuit DNA sequences to be inserted into
the landing pads of the genome, as well as their predicted responses. Communication between MD5 subcircuits
The median number of regulator genes required in a cell was eight We characterized the ability of each cell carrying a subcircuit to
and the median DNA size was 25 kb (Fig. 3a). The largest subcircuit communicate its state to the next layer of cells in the MD5 circuit.
was sc5, which has two inputs, eight gates and three communication These experiments were performed independently by growing each
outputs, requiring 31 kb of DNA to encode the subcircuit alone (the subcircuit-containing cell with different combinations of inducers
total amount of recombinant DNA in E. coli sc5 is 43 kb) (Fig. 3b,c). and measuring propagation of the communication signals to the
Following the Cello specifications exactly, the DNA sequences for the receiver cells (E. coli rLux, rCin, rRpa and rPhl). First, cells containing
41 subcircuits were constructed and inserted into the attB2 and attB7 a subc ircuit were inoculated into M9 medium containing inducers and
landing pads of E. coli JAI_MKC300 to create strains E. coli sc1 to sc41 the supernatant was collected (Methods). The receiver cells were
(Supplementary Subcircuit Datasheets and Supplementary Methods). grown separately, diluted, added directly to the supernatant and
The sender devices were encoded in the genome in the attB5 landing cultured for 3 h. All cells communicated to the next layer as expected,
pad, except for the DAPG sender, which was carried on a p15a plasmid. producing the correct response. These data are shown for the largest
For subcircuits sc5, sc6, sc15 and sc27, we observed toxicity due to the subcircuit (sc5) in Fig. 3d. In all four states, the subcircuit could transmit
DAPG sender device, which was resolved by replacing the origin with its state to the next layer. Although E. coli sc5 carries up to 41 recombi-
that from a lower-copy pSC101 plasmid. Across the 41 strains, the total nant genes (23 regulatory genes), this had little impact on the growth
recombinant DNA required for introduction was 1.1 Mb, including the rate (Supplementary Fig. 12). This is in striking contrast to previous
DNA inserted into the landing pads, the sensor array and the plasmid. circuit designs, where we observed that smaller circuits decreased
First, we used fluorescent reporters to characterize the responses the growth rate by up to 30% over 8 h, causing evolutionary breakage
of the subcircuits carried by the 41 strains. Cells were induced with within a day18.
different combinations of their inputs, including exogenously added The partition of the MD5 circuit is shown in Fig. 4a, including the
communication signals if needed (DAPG, OC6, OHC14 or pC-HSL) small molecules used to communicate the subcircuit states between
Fig. 3 | Division of the 2-bit MD5 circuit into subcircuits. a, Distribution of promoters for all combinations of inputs (200 nM aTc and 100 μM Cuma); bars
subcircuit designs after running the partitioning algorithm and Cello. The total represent the computational values predicted by Cello and points represent
DNA encompasses the amount of recombinant DNA that must be added to three biological replicates performed on different days. Right, communication
the genome of each cell, as defined in the Methods. The number of regulatory of the subcircuit state of E. coli sc5 to the next layers of cells; bars represent
genes includes sensors and gates. The distributions are for 41 cells; datasheets the mean activities of the output promoters of the receiver devices and points
are provided in Supplementary Subcircuit Datasheets. b, The largest subcircuit represent three replicates performed on different days. The horizontal marks
carried by one cell. Gates are colored by the repressor assigned. c, Genetic at the top of the graph indicate the states where the receiver device should be
design of the largest subcircuit carried by E. coli sc5. The complete sensor ON. Cytometry distributions are provided in Supplementary Fig. 11. e, Measured
array is shown, but only two sensors serve as inputs to this subcircuit. Most versus Cello-predicted activities of the output promoters for all 41 strains
of these constructs are carried in the genome, but the DAPG sender device is containing subcircuits (E. coli sc1 to sc41). The points represent the outputs
carried on the pSC101 plasmid (Supplementary Fig. 4). Genetic part sequences for all combinations of inducers in all subcircuits. Details and replicate
are provided in Supplementary Table 11. d, Characterization of the largest information are provided in the Supplementary Subcircuit Datasheets.
subcircuit carried by E. coli sc5 (Methods). Left, activity of the sc5 output
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 273

## Page 7

Article https://doi.org/10.1038/s41589-024-01730-1
cells. The empirical responses of all 41 subcircuits are shown in Fig. 4b. performed as predicted, with those that should be in the ON state
Each graph shows the response of the subcircuit to exogenously added marked with an overbar in Fig. 4b. None of the cells containing the sub-
small molecules, which is representative of either the inputs to the MD5 circuits exhibited a statistically significant growth defect, in contrast to
circuit or the communication signals. The outputs were the transmit- our previous experiences10,18. The robustness of the MD5 subcircuits in
tal of the subcircuit state to the next layer of the multicellular circuit this work speaks to the careful design and screening of gates to avoid
and were read out using E. coli rLux, rCin, rRpa or rPhl. All subcircuits toxicity and the impact of incorporating the circuits into the genome.
a b e
Inputs Subcircuit sc5 Communication Downstream 100
pC-HSL E. s c c o 1 l 5 i )s /P A 10–1
sc16 N R ( tu 10–2
p r 1 (Cuma) tu
DAPG sc10 o d 10–3
sc14 e ru
r 0 (aTc) s a e 10–4 M
OC6 sc18 10–5
sc22 10–5 10–4 10–3 10–2 10–1 100
Predicted output (RNAP/s)
c
Sensor array
phlFAM cymRAM luxR vanRAM lacIAM tetR araCAM araE betIAM ttgRAM pcaUAM nahRAM cinRAM
glvC locus
Cuma
aTc
Circuit (attB2)
yfp jr3 jr4 jr8 jr2 jr9 rfp
P P P P P P P
JR1 Tet CymRC JR3 JR4 JR4 JR7
RiboJ RiboJ69 BydvJ RiboJ60 RiboJ71 RiboJ64 RiboJ57
B0034 Rj31 Rj41 Rj81 Rj21 Rj91 B0064
DT65 RpoC ECK120029600 DT56 ilv geda DT86 ECK120017009
Circuit (attB7)
jr8 jr2 jr9 jr1 jr11 jr7 bfp
P P P P P P
JR3 Tet JR8 JR2 JR9 JR11
RiboJ60 RiboJ71 RiboJ64 RiboJ54 SarJ PlmJ RiboJ
Rj81 Rj21 Rj91 Rj13 Rj111 Rj72 B0034
DT56 ilv geda DT86 Ret0 DT19 ECK120033737
Cell–cell communication (attB5)
luxI rpaI rpaL (4cI) talS phlA phlC phlB phlD
P P P
JR1 JR7 JR11
RiboJ10 AraJ RiboJ
CHRBS3b CHRBS3t
DT82 M13 central rrnB T1
plJAI_614
d
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 274
tnuoC
20 30 40
Total DNA (kb)
12
8 4
0
5 10 15 20
No. of regulatory genes
tnuoC
10
8
6 4
2 0
P
CymRC
Fluorescent reporters Communication from E. coli sc5 to reciever cells
100
tu
100
tu p tu O
)s
/P A N R (1 1
1
0 0
0
– –
–
3 2
1 p tu
o re v ie
c
)s
/P A N R (1 1
1
0 0
0
– –
–
3 2
1
10–4 e R 10–4
aTc – + – + – + – + – + – + aTc – + – + – + – + – + – +
Cuma – – + + – – + + – – + + Cuma – – + + – – + + – – + +
yfp rfp bfp E. coli: sc5 rLux sc5 rRpa sc5 rPhl

## Page 8

Article https://doi.org/10.1038/s41589-024-01730-1
10–1
10–3
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 275
tuptuo
reveiceR
)s/PANR(
a
t
1
m
1
a
1
b
1
d 1 o 1
c 1 o 0
r 1 Inputs
E. coli E. coli
r sc# OC6 rLux
0 In 1
In 2
d 0 rCin
c 0 rRpa
b
0
m 0 rPhl
t
0
a
0
s
1
s
0
b
t
1
m
1
E
a
1 C A F A
b 1 –+ – –+ –+ – + +
– –+ –+ – + + – –+ –+ – + + – – + –+ – + + – – + –+ –+ + – – + –+ –+ + – – + –+ –+ + – – –+– ++ + – – –+– ++ +
E C F H o 1
– – + –+ – – – – –+ –+ – + + – –+ –+ – + + – – + –+ – + + – –+ –+ – + + – –+ –+ – + + – ––+– + + + – ––+– + + + – – – + – – + – – + – – + + –+ + – + + – + + +
A
d 1 – – – + – – + – – + – –+ + – + + –+ + –+ + + – – – + – – + – – + – –+ + – + + –+ + – + + +
–
–+
–+
–
+
+ G
–+–+ –+–+
––++ ––++
D
c 1 – –+–+ –+ + – –+–+ –+ + – –+ –+ – + + – – + – – ++ +
– – + – – ++ + A
–+–+ –+–+
––++ ––++ o
0
F E D
r 1 – –+–+ –+ + – –+– – ++ + – –+– – + + +
–
–+
–+
–
+
+ H
––+–+ –+ + –+–+ – – + –+ –+ + – – + –+ –+ +
––++
F F F B
r 0 – – + –+ –+ + – – + –+ – + + D
E ––+–+ –+ + – – + –+ –+ + -+ – – + –+ –+ + – – + –+ –+ +
–+–+ A
––++
d 0 – – – + – – + – – + – –+ + – + + –+ + –+ + + – – – + – – + – – + – –+ + –+ + – + + –+ + + – – – + – – + – – + – –+ + –+ + – + + –+ + + ––+–+ –+ + – – + –+ –+ + G – – + –+ –+ + –+
C F –
–
+
–+
–
–
–+++
–+
–
+
+
c 0 – – – + – – + – – + – –+ + –+ + + + + – + + + – – – + – – + – – + – – + + – + + –+ + – + + + – – + –+ – D + + F – –+ –+ –+ + – – + –+ –+ + – – + –+ –+ + – – + –+ –+ + –– I –+–+++
b 0 – –+–+ – + + – –+–+ – + + – – – + + – + + – – + –+ – B + + ––+–+ –+ + – – + –+ –+ + – – – + – – + – – + – –++ –+ + – + + – + + +
D I
–––+
––++
m 0 – – + –+ –+ + – – + –+ –+ + – – – + – – + – – + – –++ –+ + – + + – + + +
t 0 F
–+–+ –+–+ –+–+
a ––++ ––++ ––++
s s 0 0 – – – + – – + – – + – –+ + –+ + + + + –+ + + – – – + – – + – – + – –+ + – + + –+ + –+ + + – – + –+ –+ +
1
Fig. 4 | Multicellular computation of the 2-bit MD5 circuit. a, Circuit diagram data, including replicates, are provided in the Supplementary Subcircuit
for the MD5 function (110 gates). The subcircuit partitions are shown by the Datasheets along with the concentrations of the inducers used. Representative
background colors and colored lines indicate the cell−cell communication signal cytometry distributions are provided in Supplementary Fig. 11. The lines between
(blue, OC6; purple, OHC14; green, pC-HSL; orange, DAPG). Supplementary Fig. 10 graphs mark the cell−cell communication channels. The chemicals used for
provides the subcircuit number for each partition. b, All MD5 subcircuits communication signals were exogenously added: 10 μM OC6, 10 μM OHC14,
communicating to the next layer of cells (legend). The graphs are organized 10 μM pC-HSL, 25 μM DAPG. The letters indicate cells that were repeated at
spatially to mimic 4a. The bars represent the means of three experiments different positions in the MD5 circuit because they are identical in inputs,
performed on different days and the horizontal marks indicate the states where outputs and logic function (A, E. coli sc19; B, E. coli sc20; C, E. coli sc11; D, E. coli
the output should be ON. The bar colors correspond to the cells used to measure sc18; E, E. coli sc10; F, E. coli sc22; G, E. coli sc23; H, E. coli sc24; I, E. coli sc38).
the activity of the receiver devices (E. coli rLux, rCin, rRpa or rPhl). Complete

## Page 9

Article https://doi.org/10.1038/s41589-024-01730-1
The complete set of strains containing subcircuits cannot be con- three-dimensional (3D) printed cells in hydrogels to arrange commu-
nected to each other to build the full MD5 circuit. This limitation was nicating cells11,39,41,42,76,79,80,88,106–109. However, these approaches require
due to the number of orthogonal cell−cell communication signals that encoding the circuit function in the physical device itself (for example,
were available. To demonstrate propagation of the signal through the molding liquid channels between cells) and are constrained in terms
three layers of the circuit in a co-culture, we selected two subcircuits of the potential connectivity between cells, particularly if a circuit
(E. coli sc2 and sc4) and receiver strains for the outputs (E. coli rCin and requires a wire that bypasses gate layers. Brains overcome this limita-
rRpa) (Supplementary Fig. 13). Cultures of E. coli sc2 and sc4 were grown tion through neurons extending their axons and dendrites to make
and then mixed in media with different concentrations of the inducers. contact with many distant cells. Fully realizing the computational
After growth in the co-culture, the supernatants were used to induce potential of a cell population will require the ability to grow or print
receiver cells. Using this protocol, E. coli sc2 correctly transmitted its ‘brain-like’ structures that can transmit information rapidly through
signals to E. coli sc4 followed by E. coli rRpa (and E. coli rCin) across all physical contacts110.
input and output states. Note that, even if more cell−cell communica- Cryptographic problems may be suitable for biological compu-
tion signals were available, it would remain difficult to connect the ters, particularly problems requiring repetitive independent calcula-
subcircuits because the cells would need to be synchronized and when tions. Cryptocurrencies use an estimated 1% of global electricity111.
a signal skips layers, this can lead to faults (transient incorrect outputs). Here, we have begun to show how cells could be programmed to
The full MD5 hash function was calculated using the empirical perform a simple MD5 hash function, and scaling the approach to
responses measured for all strains containing subcircuits (Supple- the SHA256 algorithm underlying Bitcoin is theoretically possible.
mentary Fig. 14). Each strain was treated individually as performing However, circuit design based on digital layered gates is not ideal for
the calculation and transmitting its signal to the next layer of the MD5 cellular regulatory networks. For one, our circuits are slow. Based on a
circuit. The data for the induction of a receiver cell by one cell contain- 6-h cell-to-cell transmission time and the longest path through the MD5
ing a subcircuit were used for these calculations. A simulation was per- circuit, we estimate that it would take 200 days to complete the ‘MIT’
formed in which the signal was propagated through the MD5 circuit for hash (Supplementary Fig. 14) if done one step at a time. If performed
64 iterations to complete the hash. These simulations performed the in culture, synchronization is also a problem where there is no intrinsic
correct hashing of ‘MIT’, indicating that the fuzzy logic implemented ‘clock’ in cellular regulatory networks. Rather, biological computation
by strains carrying individual subcircuits is sufficient for performing thrives on amorphous and asynchronous analog computing, for which
the binary 2-bit hash. few design automation tools are currently available112–115. There are doz-
ens of hash algorithms, in addition to MD5 and SH256, associated with
Discussion various cryptocurrencies, all of which have been designed for use with
This work demonstrates how a circuit function that is too large and electronic CPUs. One can imagine designing cryptography algorithms
complex to be performed by a single cell can be divided across a set specific for cell-based computers that use their highly parallelized,
of communicating cells. This feat required the development of new asynchronous and amorphous structure1.
design automation algorithms and genomically encoded gates. These
tools allowed us to increase both the scale of individual circuits—to our Online content
knowledge, subcircuit sc5 is the largest constructed to date and the Any methods, additional references, Nature Portfolio reporting sum-
number of cells that can be part of a larger design project. This MD5 maries, source data, extended data, supplementary information,
circuit design is a marked increase in complexity over earlier work, acknowledgements, peer review information; details of author contri-
in 2020 to encode an LCD calculator display chip (Texas Instruments butions and competing interests; and statements of data and code avail-
SN74LS49) across seven strains of E. coli (0.1 Mb)18, in 2011 to encode ability are available at https://doi.org/10.1038/s41589-024-01730-1.
an XOR gate across four strains (0.03 Mb)39 and in 2009 to encode an
edge detector in one strain (0.018 Mb)9. Note that the primary goal of References
genetic circuit design is to gain control over the capabilities of biology— 1. Abelson, H. et al. Amorphous computing. Commun. ACM 43,
evidenced in the natural world—not to beat electronics at computing 74–82 (2000).
tasks. However, there may be a point at which computing by living cells 2. Davidson, E. H. Genomic Regulatory Systems (Academic Press,
can outperform electronic circuits for some classes of problems1,8. 2001).
Building more powerful biological computers requires larger 3. Turing, A. M. The chemical basis of morphogenesis. Philos. Trans.
circuits in individual cells. Information theory limits the number of R. Soc. Lond., Ser. B 237, 37–72 (1952).
DNA-binding regulators to hundreds and, even with burden-mitigating 4. Wolfram, S. A New Kind of Science (Wolfram Media, 2002).
strategies, heterologous protein expression eventually overbur- 5. Barcena Menendez, D., Senthivel, V. R. & Isalan, M. Sender–
dens the cell23,24,66. However, it is possible to be more computation- receiver systems and applying information theory for quantitative
ally efficient with this capacity than with our two-input NOR gates. synthetic biology. Curr. Opin. Biotechnol. 31, 101–107 (2015).
The computational complexity of a single cell could be improved 6. Karkaria, B. D., Treloar, N. J., Barnes, C. P. & Fedorec, A. J. H. From
by using multi-input logic, gate compression and analog circuits microbial communities to distributed computing systems. Front.
to make orders-of-magnitude improvements in computational Bioeng. Biotechnol. 8, 834 (2020).
complexity6,52,100–104. 7. Zhang, Y. et al. A system hierarchy for brain-inspired computing.
The more difficult remaining challenge is to connect many cells Nature 586, 378–384 (2020).
to perform distributed computing collectively. The human brain has 8. Grozinger, L. et al. Pathways to cellular supremacy in
1015 connections between 1011 cells that passage information at the biocomputing. Nat. Commun. 10, 5250 (2019).
1-ms timescale, representing a frustratingly high water mark for what 9. Tabor, J. J. et al. A synthetic genetic edge detection program. Cell
is possible via biology105. The programable passage of information 137, 1272–1281 (2009).
quickly and specifically between cells remains limiting. Relying on 10. Brophy, J. A. & Voigt, C. A. Principles of genetic circuit design.
chemical signals to perform this function in liquid cultures or between Nat. Methods 11, 508–520 (2014).
colonies on a plate is slow (hours), requires a large cell density to make 11. Hasty, J., McMillen, D. & Collins, J. J. Engineered gene circuits.
sufficient titers and is limited by the number of orthogonal chan- Nature 420, 224–230 (2002).
nels, and it is difficult to remove signal once it has been produced. 12. McAdams, H. H. & Arkin, A. Gene regulation: towards a circuit
Various proposals have been made to use microfluidic devices or engineering discipline. Curr. Biol. 10, R318–R320 (2000).
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 276

## Page 10

Article https://doi.org/10.1038/s41589-024-01730-1
13. Jones, T. S., Oliveira, S. M. D., Myers, C. J., Voigt, C. A. & 35. Grob, A., Di Blasi, R. & Ceroni, F. Experimental tools to reduce the
Densmore, D. Genetic circuit design automation with Cello 2.0. burden of bacterial synthetic biology. Curr. Opin. Syst. Biol. 28,
Nat. Protoc. 17, 1097–1113 (2022). 100393 (2021).
14. Nielsen, A. A. et al. Genetic circuit design automation. Science 36. Son, H. I., Weiss, A. & You, L. Design patterns for engineering
352, aac7341 (2016). genetic stability. Curr. Opin. Biomed. Eng. 19, 100297 (2021).
15. Lucks, J. B., Qi, L., Whitaker, W. R. & Arkin, A. P. Toward scalable 37. Ceroni, F. et al. Burden-driven feedback control of gene
parts families for predictable design of biological circuits. Curr. expression. Nat. Methods 15, 387–393 (2018).
Opin. Microbiol. 11, 567–573 (2008). 38. Lou, C. et al. Synthesizing a novel genetic sequential logic circuit:
16. Nielsen, A. A., Segall-Shapiro, T. H. & Voigt, C. A. Advances in a push-on push-off switch. Mol. Syst. Biol. 6, 350 (2010).
genetic circuit design: novel biochemistries, deep part mining, 39. Tamsir, A., Tabor, J. J. & Voigt, C. A. Robust multicellular
and precision gene expression. Curr. Opin. Chem. Biol. 17, computing using genetically encoded NOR gates and chemical
878–892 (2013). ‘wires’. Nature 469, 212–215 (2011).
17. Fernandez-Rodriguez, J., Yang, L., Gorochowski, T. E., Gordon, D. B. & 40. Yokobayashi, Y., Weiss, R. & Arnold, F. H. Directed evolution of a
Voigt, C. A. Memory and combinatorial logic based on DNA genetic circuit. Proc. Natl Acad. Sci. USA 99, 16587–16591 (2002).
inversions: dynamics and evolutionary stability. ACS Synth. Biol. 4, 41. Du, P. et al. De novo design of an intercellular signaling toolbox
1361–1372 (2015). for multi-channel cell−cell communication and biological
18. Shin, J., Zhang, S., Der, B. S., Nielsen, A. A. & Voigt, C. A. computation. Nat. Commun. 11, 4226 (2020).
Programming Escherichia coli to function as a digital display. 42. Macia, J. et al. Implementation of complex biological logic
Mol. Syst. Biol. 16, e9401 (2020). circuits using spatially distributed multicellular consortia. PLoS
19. Bragdon, M. D. J. et al. Cooperative assembly confers regulatory Comput. Biol. 12, e1004685 (2016).
specificity and long-term genetic circuit stability. Cell 186, 43. Sexton, J. T. & Tabor, J. J. Multiplexing cell−cell communication.
3810–3825 (2023). Mol. Syst. Biol. 16, e9618 (2020).
20. Sleight, S. C., Bartley, B. A., Lieviant, J. A. & Sauro, H. M. Designing 44. Garg, A., Lohmueller, J. J., Silver, P. A. & Armel, T. Z. Engineering
and engineering evolutionary robust genetic circuits. J. Biol. Eng. synthetic TAL effectors with orthogonal target sites. Nucleic Acids
4, 12 (2010). Res. 40, 7584–7595 (2012).
21. Ceroni, F., Algar, R., Stan, G. B. & Ellis, T. Quantifying cellular 45. Green, A. A. et al. Complex cellular logic computation using
capacity identifies gene expression designs with reduced burden. ribocomputing devices. Nature 548, 117–121 (2017).
Nat. Methods 12, 415–418 (2015). 46. Hsia, J., Holtz, W. J., Maharbiz, M. M., Arcak, M. & Keasling, J. D.
22. Huang, H. H. et al. dCas9 regulator to neutralize competition in Modular synthetic inverters from zinc finger proteins and small
CRISPRi circuits. Nat. Commun. 12, 1692 (2021). RNAs. PLoS ONE 11, e0149483 (2016).
23. McBride, C. D., Grunberg, T. W. & Del Vecchio, D. Design of genetic 47. Jusiak, B., Cleto, S., Perez-Pinera, P. & Lu, T. K. Engineering
circuits that are robust to resource competition. Curr. Opin. synthetic gene circuits in living cells with CRISPR technology.
Syst. Biol. https://doi.org/10.1016/j.coisb.2021.100357 (2021). Trends Biotechnol. 34, 535–547 (2016).
24. Scott, M., Gunderson, C. W., Mateescu, E. M., Zhang, Z. & Hwa, T. 48. Nielsen, A. A. & Voigt, C. A. Multi-input CRISPR/Cas genetic
Interdependence of cell growth and gene expression: origins and circuits that interface host regulatory networks. Mol. Syst. Biol. 10,
consequences. Science 330, 1099–1102 (2010). 763 (2014).
25. Tan, C., Marguet, P. & You, L. Emergent bistability by a growth- 49. Stanton, B. C. et al. Genomic mining of prokaryotic repressors for
modulating positive feedback circuit. Nat. Chem. Biol. 5, 842–848 orthogonal logic gates. Nat. Chem. Biol. 10, 99–105 (2014).
(2009). 50. Taketani, M. et al. Genetic circuit design automation for the gut
26. Şimşek, E., Yao, Y., Lee, D. & You, L. Toward predictive resident species Bacteroides thetaiotaomicron. Nat. Biotechnol.
engineering of gene circuits. Trends Biotechnol. 41, 760–768 38, 962–969 (2020).
(2023). 51. Didovyk, A., Borek, B., Hasty, J. & Tsimring, L. Orthogonal modular
27. Zhang, R. et al. Topology-dependent interference of synthetic gene gene repression in Escherichia coli using engineered CRISPR/
circuit function by growth feedback. Nat. Chem. Biol. 16, 695–701 Cas9. ACS Synth. Biol. 5, 81–88 (2016).
(2020). 52. Rondon, R. E., Groseclose, T. M., Short, A. E. & Wilson, C. J.
28. Zhang, R. et al. Winner-takes-all resource competition redirects Transcriptional programming using engineered systems of
cascading cell fate transitions. Nat. Commun. https://doi.org/ transcription factors and genetic architectures. Nat. Commun. 10,
10.1038/s41467-021-21125-3 (2021). 4784 (2019).
29. Barajas, C., Huang, H. H., Gibson, J., Sandoval, L. & Del Vecchio, D. 53. Bonnet, J., Yin, P., Ortiz, M. E., Subsoontorn, P. & Endy, D. Amplifying
Feedforward growth rate control mitigates gene activation genetic logic gates. Science 340, 599–603 (2013).
burden. Nat. Commun. 13, 7054 (2022). 54. Zhang, S. & Voigt, C. A. Engineered dCas9 with reduced toxicity
30. Chen, Y. et al. Genetic circuit design automation for yeast. in bacteria: implications for genetic circuit design. Nucleic Acids
Nat. Microbiol. 5, 1349–1360 (2020). Res. 46, 11115–11125 (2018).
31. Guan, Y. et al. Mitigating host burden of genetic circuits by 55. Basu, S., Mehreja, R., Thiberge, S., Chen, M. T. & Weiss, R.
engineering autonegatively regulated parts and improving Spatiotemporal control of gene expression with pulse-generating
functional prediction. ACS Synth. Biol. 11, 2361–2371 (2022). networks. Proc. Natl Acad. Sci. USA 101, 6355–6360 (2004).
32. Liu, Q., Schumacher, J., Wan, X., Lou, C. & Wang, B. Orthogonality 56. Kobayashi, H. et al. Programmable cells: interfacing natural
and burdens of heterologous AND gate gene circuits in E. coli. and engineered gene networks. Proc. Natl Acad. Sci. USA 101,
ACS Synth. Biol. 7, 553–564 (2018). 8414–8419 (2004).
33. Park, Y., Espah Borujeni, A., Gorochowski, T. E., Shin, J. & Voigt, C. A. 57. Ackers, G. K., Johnson, A. D. & Shea, M. A. Quantitative model
Precision design of stable genetic circuits carried in highly- for gene regulation by lambda phage repressor. Proc. Natl Acad.
insulated E. coli genomic landing pads. Mol. Syst. Biol. 16, e9584 Sci. USA 79, 1129–1133 (1982).
(2020). 58. Basu, S., Gerchman, Y., Collins, C. H., Arnold, F. H. & Weiss, R.
34. Barajas, C. & Del Vecchio, D. Synthetic biology by controller A synthetic multicellular system for programmed pattern
design. Curr. Opin. Biotechnol. 78, 102837 (2022). formation. Nature 434, 1130–1134 (2005).
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 277

## Page 11

Article https://doi.org/10.1038/s41589-024-01730-1
59. Kotula, J. W. et al. Programmable bacteria detect and record an 84. Ausländer, D. et al. Programmable full-adder computations in
environmental signal in the mammalian gut. Proc. Natl Acad. communicating three-dimensional cell cultures. Nat. Methods 15,
Sci. USA 111, 4838–4843 (2014). 57–60 (2018).
60. Elowitz, M. B. & Leibler, S. A synthetic oscillatory network of 85. Regot, S. et al. Distributed biological computation with
transcriptional regulators. Nature 403, 335–338 (2000). multicellular engineered networks. Nature 469, 207–211
61. Hooshangi, S., Thiberge, S. & Weiss, R. Ultrasensitivity and noise (2011).
propagation in a synthetic transcriptional cascade. Proc. Natl 86. Sarkar, K., Chakraborty, S., Bonnerjee, D. & Bagh, S. Distributed
Acad. Sci. USA 102, 3581–3586 (2005). computing with engineered bacteria and its application in solving
62. Xiong, L. L., Garrett, M. A., Buss, M. T., Kornfield, J. A. & Shapiro, M. G. chemically generated 2 × 2 maze problems. ACS Synth. Biol. 10,
Tunable temperature-sensitive transcriptional activation based on 2456–2464 (2021).
lambda repressor. ACS Synth. Biol. 11, 2518–2522 (2022). 87. Carignano, A. et al. Modular, robust, and extendible multicellular
63. Karig, D. et al. Stochastic turing patterns in a synthetic bacterial circuit design in yeast. eLife 11, e74540 (2022).
population. Proc. Natl Acad. Sci. USA 115, 6572–6577 (2018). 88. Urrios, A. et al. A synthetic multicellular memory device.
64. Liu, C. et al. Sequential establishment of stripe patterns in an ACS Synth. Biol. 5, 862–873 (2016).
expanding cell population. Science 334, 238–241 (2011). 89. Buluç, A., Meyerhenke, H., Safro, I., Sanders, P. & Schulz, C.
65. Ptashne, M. A Genetic Switch: Phage Lambda Revisited. 3rd ed. Recent advances in graph partitioning. Algorithm Engineering
(Cold Spring Harbor Laboratory Press, 2004). (eds Kliemann, L. & Sanders, P.) 117–158 (Springer, 2016).
66. Itzkovitz, S., Tlusty, T. & Alon, U. Coding limits on the number of 90. Hendrickson, B. & Kolda, T. G. Graph partitioning models for
transcription factors. BMC Genomics 7, 239 (2006). parallel computing. Parallel Comput. 26, 1519–1534 (2000).
67. Payne, S. & You, L. Engineered cell−cell communication and its 91. Augeri, C. J. & Ali, H. H. New graph-based algorithms for
applications. Adv. Biochem Eng. Biotechnol. 146, 97–121 (2014). partitioning VLSI circuits. In 2004 IEEE International Symposium
68. Duncker, K. E., Holmes, Z. A. & You, L. Engineered microbial on Circuits and Systems (ISCAS) Vol. 4, 521−524 (IEEE, 2004).
consortia: strategies and applications. Microb. Cell Fact. 20, 211 92. Chen, Y. P., Wang, T. C. & Wong, D. F. A graph partitioning problem
(2021). for multi-chip design. In 1993 IEEE International Symposium on
69. Kylilis, N., Tuza, Z. A., Stan, G.-B. & Polizzi, K. M. Tools for Circuits and Systems (ISCAS) 1778−1781 (IEEE, 1993).
engineering coordinated system behaviour in synthetic microbial 93. Perl, Y. & Snir, M. Circuit partitioning with size and connection
consortia. Nat. Commun. 9, 2677 (2018). constraints. Networks 13, 365–375 (1983).
70. Weber, W., Daoud-El Baba, M. & Fussenegger, M. Synthetic 94. Diestel, R. Graph Theory 5th edn (Springer-Verlag, 2017).
ecosystems based on airborne inter- and intrakingdom communi- 95. Matula, D. W. & Beck, L. L. Smallest-last ordering and clustering
cation. Proc. Natl Acad. Sci. USA 104, 10435–10440 (2007). and graph coloring algorithms. J. ACM 30, 417–427 (1983).
71. Bacchus, W. & Fussenegger, M. Engineering of synthetic inter- 96. Salis, H. M., Mirsky, E. A. & Voigt, C. A. Automated design of
cellular communication systems. Metab. Eng. 16, 33–41 (2013). synthetic ribosome binding sites to control protein expression.
72. Canton, B., Labno, A. & Endy, D. Refinement and standardization Nat. Biotechnol. 27, 946–950 (2009).
of synthetic biological parts and devices. Nat. Biotechnol. 26, 97. Lou, C., Stanton, B., Chen, Y. J., Munsky, B. & Voigt, C. A.
787–793 (2008). Ribozyme-based insulator parts buffer synthetic circuits from
73. Weiss, R. & Knight, T. F. Engineered communications for microbial genetic context. Nat. Biotechnol. 30, 1137–1142 (2012).
robotics. In Revised Papers from the 6th International Workshop 98. Chen, Y.-J. et al. Characterization of 582 natural and synthetic
on DNA-Based Computers: DNA Computing (eds. Condon, A. & terminators and quantification of their design constraints. Nat.
Rozenberg, G.) 1−16 (Springer-Verlag, 2001). Methods 10, 659–664 (2013).
74. Kong, W., Celik, V., Liao, C., Hua, Q. & Lu, T. Programming the 99. Shao, B. et al. Single-cell measurement of plasmid copy number
group behaviors of bacterial communities with synthetic cellular and promoter activity. Nat. Commun. 12, 1475 (2021).
communication. Bioresour. Bioprocess. 1, 24 (2014). 100. Macia, J. & Sole, R. How to make a synthetic multicellular
75. Meyer, A. J., Segall-Shapiro, T. H., Glassey, E., Zhang, J. & Voigt, C. A. computer. PLoS ONE 9, e81248 (2014).
Escherichia coli ‘Marionette’ strains with 12 highly optimized 101. Ausländer, S., Ausländer, D., Lang, P. F., Kemi, M. & Fussenegger, M.
small-molecule sensors. Nat. Chem. Biol. 15, 196–204 (2019). Design of multipartite transcription factors for multiplexed logic
76. Vaiana, C. A. et al. Characterizing chemical signaling between genome integration control in mammalian cells. ACS Synth. Biol.
engineered ‘microbial sentinels’ in porous microplates. Mol. Syst. 9, 2964–2970 (2020).
Biol. 18, e10785 (2022). 102. Groseclose, T. M., Rondon, R. E., Herde, Z. D., Aldrete, C. A. &
77. Chen, T., Ali Al-Radhawi, M., Voigt, C. A. & Sontag, E. D. A synthetic Wilson, C. J. Engineered systems of inducible anti-repressors for
distributed genetic multi-bit counter. iScience 24, 103526 (2021). the next generation of biological programming. Nat. Commun. 11,
78. Al-Radhawi, M. A. et al. Distributed implementation of Boolean 4440 (2020).
functions by transcriptional synthetic circuits. ACS Synth. Biol. 9, 103. Groseclose, T. M. et al. Biomolecular systems engineering:
2172–2187 (2020). unlocking the potential of engineered allostery via the lactose
79. Balagaddé, F. K. et al. A synthetic Escherichia coli predator−prey repressor topology. Annu. Rev. Biophys. 50, 303–321 (2021).
ecosystem. Mol. Syst. Biol. 4, 187 (2008). 104. Daniel, R., Rubens, J. R., Sarpeshkar, R. & Lu, T. K. Synthetic analog
80. Danino, T., Mondragón-Palomino, O., Tsimring, L. & Hasty, J. computation in living cells. Nature 497, 619–623 (2013).
A synchronized quorum of genetic clocks. Nature 463, 326–330 105. DeWeerdt, S. How to map the brain. Nature 571, S6–S8 (2019).
(2010). 106. Prindle, A. et al. A sensing array of radically coupled genetic
81. Payne, S. et al. Temporal control of self-organized pattern ‘biopixels’. Nature 481, 39–44 (2011).
formation without morphogen gradients in bacteria. Mol. Syst. 107. Ben Said, S., Tecon, R., Borer, B. & Or, D. The engineering of
Biol. 9, 697 (2013). spatially linked microbial consortia—potential and perspectives.
82. Alnahhas, R. N. et al. Majority sensing in synthetic microbial Curr. Opin. Biotechnol. 62, 137–145 (2020).
consortia. Nat. Commun. 11, 3659 (2020). 108. Osmekhina, E. et al. Controlled communication between
83. Cao, Y. et al. Collective space-sensing coordinates pattern scaling physically separated bacterial populations in a microfluidic
in engineered bacteria. Cell 165, 620–630 (2016). device. Commun. Biol. 1, 97 (2018).
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 278

## Page 12

Article https://doi.org/10.1038/s41589-024-01730-1
109. Sardanyés, J., Bonforti, A., Conde, N., Solé, R. & Macia, J. Computa- 115. Naylor, J. et al. Simbiotics: a multiscale integrative platform for 3D
tional implementation of a tunable multicellular memory circuit modeling of bacterial populations. ACS Synth. Biol. 6, 1194–1210
for engineered eukaryotic consortia. Front. Physiol. 6, 281 (2015). (2017).
110. Toda, S., Blauch, L. R., Tang, S. K. Y., Morsut, L. & Lim, W. A. 116. Rivest, R. The MD5 message-digest algorithm. RFC 10.17487/
Programming self-organizing multicellular structures with RFC1321 (1992).
synthetic cell−cell signaling. Science 361, 156–162 (2018).
111. Shirriff, K. Mining Bitcoin with pencil and paper: 0.67 hashes Publisher’s note Springer Nature remains neutral with regard
per day. http://www.righto.com/2014/09/mining-bitcoin-with- to jurisdictional claims in published maps and institutional
pencil-and-paper.html Ken Shirriff's Blog (2014). affiliations.
112. Goñi-Moreno, A. & Amos, M. DiSCUS: a simulation platform for
conjugation computing. In Unconventional Computation and Springer Nature or its licensor (e.g. a society or other partner) holds
Natural Computation (eds. Calude, C. S. & Dinneen, M. J.) 181−191 exclusive rights to this article under a publishing agreement with
(Springer International Publishing, 2015). the author(s) or other rightsholder(s); author self-archiving of the
113. Gutiérrez, M. et al. A new improved and extended version of the accepted manuscript version of this article is solely governed by the
multicell bacterial simulator gro. ACS Synth. Biol. 6, 1496–1508 terms of such publishing agreement and applicable law.
(2017).
114. Gorochowski, T. E. Agent-based modelling in synthetic biology. © The Author(s), under exclusive licence to Springer Nature America,
Essays Biochem. 60, 325–336 (2016). Inc. 2024
Nature Chemical Biology | Volume 21 | February 2025 | 268–279 279

## Page 13

Article https://doi.org/10.1038/s41589-024-01730-1
Methods connected to the same subcircuit, these gates require unique colors;
Computational methods thus, the constructed graph transforms the edge coloring problem
All files are available at https://github.com/VoigtLab/MD5_circuit. into a node coloring problem. Node coloring was performed using the
The Verilog code for the MD5 algorithm was adapted from https:// Welsh−Powell algorithm95. The vertices were ordered by the number
github.com/stass/md5_core/blob/master/md5_core.v. The code was of edges and each node was assigned a unique color such that no two
modified to reduce the size of the inputs to 2-bits. Yosys117 was used to connected nodes were assigned the same color (Supplementary Fig. 3).
synthesize the circuit and minimize the number of NOT and NOR gates The algorithm sought to minimize the number of colors used. Once
using the control file ‘md5_opt.ys’. This version of the complete circuit the nodes were colored, they were mapped back to the original gates
diagram was used for partitioning. After partitioning, wiring diagrams and the edges were colored according to the node color. This process
for individual cells were generated by writing individual structural was repeated a minimum of n = 1,000 times and the partition with the
Verilog files for each subcircuit, which were further minimized using smallest number of subcircuits was chosen.
Yosys if possible. Verilog files can be found at https://github.com/
CIDARLAB/Cello-v2-1-Core/tree/main/library. Repressor secondary Strains, DNA constructs, media and chemicals
structures were annotated using Interpro118 to identify Pfam domains. Plasmid cloning was performed in E. coli NEB10β competent cells
Individual helices within the helix-turn-helix domain were mapped (NEB, C3019I). When the plasmid contained an R6K origin, cloning
using the Jpred 4 online web server119 and further validated visually by was performed using E. coli JTK164A or E. coli TransforMax EC100D
multiple-sequence alignment to confirm predictions using MUSCLE120 pir+ (Lucigen, CP09500). Strains modified to contain sensors or cir-
with the default parameters. cuits were based on E. coli MG1655: E. coli YJP_MKC174 (containing
plYJP064-Sensor) or E. coli JAI_MKC300 (a ΔaraC derivative of E. coli
Partitioning algorithm YJP_MKC173 containing the Marionette sensor array). Supplementary
The algorithm aims to minimize the total number of cells required Tables 8−10 list all strains used in this study. DNA sequences for all
to implement a given circuit under two user-specified constraints: constructs except those used to generate carrying E. coli strains are
the maximum number of gates per cell and the total number of com- provided in Supplementary Table 11. Subcircuit constructs are pro-
munication channels available. Circuit partitioning was done in two vided as GenBank files at https://doi.org/10.5281/zenodo.13247698.
stages: subcircuit assignment and merging (Supplementary Fig. 2). Plasmid maps are provided in Supplementary Fig. 16. LB medium
In the subcircuit assignment stage, each gate was partitioned into a (Difco, 244620) and LB medium + 2% Bacto-agar (Difco, 244620)
particular subcircuit. First, the number of intergate connections for plates were used for all routine cloning. Minimal M9 medium was
each gate was determined. An intergate connection was defined as the used for all assays (unless otherwise noted): 1× M9 salts (Difco, 248510),
total number of gates to which a given gate is connected. A subcircuit 2 mM MgSO (Affymetrix, 18651), 100 μM CaCl (Sigma, C1016), 0.2%
4 2
was initialized by randomly selecting a gate with the least number Casamino acids (BD, 223050), 0.4% glucose (Fisher Chemical, D16-1),
of intergate connections. Next, all gates connected to the current 0.34 mg ml−1 Vitamin B (Alfa Aesar, A19560). SOC recovery medium
1
subcircuit (defined as any gate connected to any gate in the current (NEB, B9020S) was used for recovery after transformation. Antibiot-
subcircuit) were identified to generate a list of ‘candidate’ gates. From ics were used at the following concentrations: 50 μg ml−1 kanamycin
this list, a gate was randomly selected and added to the subcircuit. If (Kan, GoldBio, K-120-10), 100 μg ml−1 carbenicillin (Carb, GoldBio,
adding the gate caused any of the initial constraints to be violated, this C-103-5), 5 μg ml−1 tetracycline (Tet, GoldBio, T-101-25), 50 μg ml−1
gate was removed from both the subcircuit and the list of candidate spectino mycin (Spec, GoldBio, S-140-5), 20 μg ml−1 gentamicin (Gm,
gates and another gate was randomly chosen from the list. This pro- Enzo Lifesciences, no. 380-003-G001) and 25 μg ml−1 chloramphenicol
cess was repeated until the subcircuit contained the user-specified (Cm, Alfa Aesar, B20841). Cells were induced with the following: isopro-
maximum number of gates per cell or no more candidate gates were pyl β-d-1-thiogalactopyranoside (IPTG, GoldBio, I2481C), anhydrotetra-
available to add to the subcircuit. This procedure was repeated until cycline (aTc, Sigma, 37919), cuminic acid (Cuma, Sigma, 268402),
all gates were assigned to a subcircuit. During the merging stage, the vanillic acid (Van, Sigma, 94770), l-arabinose (Ara, Sigma, A3256),
goal was to optimize partitioning by combining smaller subcircuits. The 3-oxohexanoyl-homoserine lactone (OC6, Millipore Sigma, K3007),
subcircuits were merged, if possible, by randomly combining pairs of 3-hydroxytetradecanoyl-homoserine lactone (OHC14, Sigma, 51481),
subcircuits while ensuring that the constraints were satisfied. First, a 2,4-diacetylphophloroglucinol (DAPG, Santa Cruz Biotechnology,
subcircuit was randomly chosen and all other subcircuits were placed sc-206518), p-coumaroyl-homoserine lactone (pC-HSL, Millipore
into a randomly ordered list. The chosen subcircuit was merged with Sigma, 07077) and p-coumarate (Sigma, C9008). For cytometry, cells
each subcircuit in the list until a merge that satisfied the constraints were diluted in PBS (EMD Millipore, 6505). The yfp, rfp and bfp genes
was found. If a merge was completed or no merge was found, another were eYFP, mRFP and mTagBFP2* (a derivative of mTagBFP2 with
subcircuit was randomly chosen and all other subcircuits were placed restriction sites removed).
into a randomly ordered list, with the process repeated. These itera-
tions were continued until no additional merges were found. After Flow cytometry
all gates were partitioned into subcircuits (nodes), the wires (edges) Fluorescence was measured using a BD LSRII Fortessa flow cytometer
between subcircuits were ‘colored’, where each color was abstractly with an HTS attachment running BD FACSDIVA v8.0 software. At least
associated with a chemical signal (undetermined at this point). Edges 30,000 events were recorded for each sample. The FITC, PE-Texas Red
were required to be colored such that all edges sharing a node had a and Pacific Blue channels were used to collect data for YFP, RFP and
unique color (an ‘edge coloring’ problem). From the partitioned circuit BFP, respectively. The Cytoflow Python package was used to process
diagram, a new graph was constructed to convert the task into a node FCS 3.0 files and gate cells. The FSC, SSC, FITC, PE-Texas Red and Pacific
coloring problem, where each node was colored such that connected Blue voltages were set to 750, 300, 450, 600 and 418 V, respectively. The
nodes were assigned different colors (Supplementary Fig. 3). First, all medians of the distributions are reported. Fluorescence in arbitrary
gates containing an output that moves from one subcircuit to another units was converted to RNAP/s as follows. First, E. coli YJP_MKC254
were numbered and a graph was constructed with each numbered gate (containing the reference promoter BBa_J23101 fused to yfp in the attB2
as a node. For each subcircuit, the gates that output a signal to the given landing pad) was cultured under the same conditions as the sample of
subcircuit and all gates that output a signal from the given subcircuit interest. Autofluorescence was measured using E. coli YJP_MKC174 (for
were identified. Edges were drawn between all such gates and this NOT gate strains) or E. coli JAI_MKC300 (for all other strains) grown
process was repeated for each subcircuit. Note that, because they are under the same conditions as the sample of interest. The BBa_J23101
Nature Chemical Biology

## Page 14

Article https://doi.org/10.1038/s41589-024-01730-1
promoter was measured previously to generate 0.029 RNAP/s/DNA99 (BioTek Instruments), from which the OD of the M9 medium alone
600
and the copy number of the attB2 landing pad was measured to be 3.5 was subtracted. To normalize these data, they were divided by the
under similar growth conditions33, yielding a total RNAP flux of 0.102 OD obtained when the repressor was not expressed (no inducer),
600
RNAP/s. Arbitrary units were converted using the following equation: also subtracting the OD of the M9 medium.
600
(0.102)((<YFP> ) − (<YFP> ))/((<YFP> ) − (<YFP> )),
measured blank BBa_J23101 blank
where (<YFP> ), (<YFP> ) and (<YFP> ) are the median Characterization of crosstalk between phage repressors and
measured BBa_J23101 blank
fluorescence values (in arbitrary units) obtained from the sample of promoters
interest, reference promoter and appropriate autofluorescence con- The 144 E. coli crosstalk strains (Supplementary Fig. 4) were streaked
trol, respectively. Two subcircuits (sc5 and sc7) had multiple outputs from glycerol stocks onto LB-agar plates with Kan and Carb and grown
that need to be characterized with reporters whose signals were distinct overnight. Each crosstalk strain contained a different combination
from YFP. To convert the fluorescence values (in arbitrary units) for RFP of repressor and output promoter (constructed using plasmids
and BFP to units of RNAP/s, the following protocol was used. The BBa_ plJAI_JR(1–12)-cross and plJAI_pJR(1–12); Supplementary Fig. 14).
J23101 promoter was fused to the rfp or bfp gene with the BBa_B0064 Individual colonies were picked, inoculated into 150 μl M9 medium
and BBa_B0034 RBSs and the ECK120017009 and ECK120033737 ter- in shallow-bottom 96-well plates (Thermo Scientific, 249662) and cul-
minators, respectively, to create expression cassettes. Note that the tured overnight at 37 °C and 1,000 rpm in an ELMI shaker. Aliquots were
RBS for the yfp cassette was BBa_B0034 and the terminator was DT3 then diluted 1:100 into 150 μl M9 medium and cultured for 1 h under
in E. coli strain YJP_MKC254. These were inserted into the attB2 land- the same conditions. Aliquots were then diluted 1:1,000 into 150 μl
ing pad of E. coli JAI_MKC300 to create E. coli JAI_MKC399 and E. coli M9 medium with and without 1 mM IPTG and grown for 4.5 h under
JAI_MKC400 (Supplementary Fig. 5). Autofluorescence was measured the same conditions. A 50-μl aliquot of the culture was then diluted
in the relevant channels. Fluorescence values (in arbitrary units) were into 180 μl PBS with 1 mg ml−1 Kan and fluorescence was measured by
then converted to RNAP/s using the equation described above except flow cytometry.
that <YFP> was replaced with the fluorescence of the corresponding
reporter. To convert plasmid-based NOT gates to RNAP/s, the same Calculation of total recombinant DNA and number of
protocol was used, except that the BBa_J23101 reference promoter was regulators
fused to yfp with BBa_B0064 as the RBS and L3S2P21 as the terminator The following counting methods were used to compute the distri-
and placed onto a p15a plasmid (pJSBS_RPU). The plasmid was carried in butions shown in Fig. 3a. For each cell, the ‘total DNA’ counts all the
E. coli NEB10β. The copy number of p15a in E. coli NEB10β was estimated synthetic DNA added to the cell, including the entire sensor array,
to be nine under similar growth conditions33. Multiplying this value plasmid backbones, etc. The number of regulator genes counts all syn-
by 0.029 RNAP/s/DNA99 yielded a total RNAP flux of 0.261 RNAP/s for thetic genes added to the cell, including two repressor genes for each
plasmid-borne BBa_J23101. Fluorescence (in a.u.) was then converted to NOR gate, the sensors required for the circuit and the genes that pro-
RNAP/s using the equation described above except that the 0.102 value duce communication signals. Antibiotic markers and the repA gene
was replaced with 0.261. Distributions were converted to RNAP/s using required for replication of the pSC101 origin were excluded from
the same protocol, except that unit conversion was performed on a the count. In the Supplementary Subcircuit Datasheets, ‘subcircuit
per-cell basis rather than using median values (Supplementary Fig. 10). DNA alone’ counts the DNA integrated into the attB2 and attB7
landing pads.
NOT gate characterization for genome-encoded gates
Strains were streaked from glycerol stocks onto LB-agar plates with Characterization of the ON/OFF states of sensors for genetic
Kan and grown overnight. Single colonies were picked and cultured circuit design
overnight in 400 μl M9 medium in 2-ml 96-deep-well plates (USA Sci- Sensor strains (E. coli JAI_MKC269, JAI_MKC322, JAI_MKC323,
entific, 1896-2000) covered with AeraSeal film (Excel Scientific) and JAI_MKC334, JAI_MKC335, JAI_MKC336, JAI_MKC337, JAI_MKC338,
grown at 37 °C and 900 rpm (InforsHT Multitron Pro shaker incubator). JAI_MKC340, JAI_MKC342) were streaked from glycerol stocks onto
The cultures were diluted 1:100 into 400 μl M9 medium and grown for LB-agar plates with Kan. Single colonies of each strain were inoculated
1.5 h under the same conditions. The cultures were diluted 1:1,000 into into 150 μl M9 medium and grown for 16 h in shallow-bottom plates
400 μl M9 medium containing 0, 10, 20, 30, 40, 50, 70, 100, 150, 200 (Thermo Scientific, 249662) at 37 °C and 1,000 rpm (ELMI plate shaker).
or 1,000 μM IPTG or 1,000 μM IPTG + 200 nM aTc and grown for 4.5 h Cells were then diluted 1:100 into 150 μl M9 medium and cultured for
under the same conditions. A 50-μl aliquot of each culture was then 1.5 h under the same conditions. Then, cells were diluted 1:2,000 in
diluted into 180 μl PBS containing 1 mg ml−1 Kan for flow cytometry M9 medium with and without inducer and cultured for 5 h under the
analysis. To obtain the response functions, the data were fitted to same conditions. Lastly, 50 μl aliquots were diluted into 180 μl PBS with
equation (1) using the SciPy Python package scipy.optimize.curve_fit(). 1 mg ml−1 Kan, analyzed via flow cytometry and converted to RNAP/s.
E. coli JAI_MKC148 carrying an integrated cassette (attB2 landing pad) Inducers and their concentrations were as follows: 25 μM DAPG,
with a P −P promoter fused to yfp was run in parallel under the same 100 μM Cuma, 10 μM OC6, 100 μM Van, 1,000 μM IPTG, 200 nM aTc,
Tet Tac
conditions to convert the x axis into arbitrary units. 4,000 μM Ara, 100 μM Sal, 10 μM pC-HSL and 10 μM OHC14. The sensor
strain diagrams are shown in Supplementary Fig. 4.
Growth impact of NOT gates carried in the genome
Strains were streaked from glycerol stocks onto LB-agar plates with Characterization of sender−receiver response functions
Kan and grown overnight. Single colonies were inoculated into 400 μl Sender strains (E. coli sLux, sCin, sRpa, sPhl, Kan or Gm as appropri-
M9 medium in 2-ml 96-deep-well plates (USA Scientific, 1896-2000), ate) and receiver strains (E. coli rLux, rCin, rRpa or rPhl) were streaked
covered with AeraSeal film and grown overnight at 37 °C and 900 rpm from glycerol stocks onto LB-agar plates. Single colonies of the sender
(InforsHT Multitron Pro shaker incubator). The cultures were then cells were picked into 100 μl M9 medium (with Gm for E. coli sPhl and
diluted 1:100 into 400 μl M9 medium and grown for 1.5 h. Cultures no antibiotics otherwise) and grown for 8 h in shallow-bottom plates
were then diluted 1:1,000 in M9 medium with appropriate inducer(s) (Thermo Scientific, 249662) at 37 °C and 1,000 rpm (ELMI plate shaker).
and grown under the same conditions for 5.5 h. The OD was meas- Cells were then diluted 1:2,500 into 150 μl M9 medium containing 0,
600
ured by taking a 200-μl aliquot of the culture and transferring it to a 10, 20, 30, 40, 50, 70, 100, 150, 200 or 1,000 μM IPTG and cultured for
Nunc 96-well plate with an optically clear bottom (Thermo Scientific, 16 h under the same conditions. Cells were then diluted 1:1,000 into
165305). The OD was then measured using a Synergy H1 plate reader 1 ml M9 medium (for E. coli sRpa, the medium also contained 100 nM
600
Nature Chemical Biology

## Page 15

Article https://doi.org/10.1038/s41589-024-01730-1
p-Coum) and cultured for 4 h at 37 °C and 900 rpm (InforsHT Multitron 1 ml M9 medium and cultured for 2 h under the same conditions. Then
Pro shaker incubator) in 2 ml deep-well plates (USA Scientific, 1896- 900 μl of medium was used to measure the OD in a spectrophotom-
600
2000) under the same induction conditions as before. The plates were eter (Agilent Cary 60 UV-Vis). Each sample was diluted to an OD of
600
then spun at 4,500g for 10 min at room temperature to pellet the cells. 0.1 and grown under the same conditions for 2 h before measuring
A 400-μl aliquot of the supernatant medium was filter sterilized using the OD again. Doubling time was calculated assuming exponential
600
a 0.2-μm regenerated cellulose filter (Chrom Tech, 96F-RC020). Single growth by multiplying the elapsed time (in minutes) divided by the
colonies of receiver cells were cultured for 16 h in M9 medium contain- number of doublings in that time (log(final OD /initial OD ))
2 600 600
ing Gm. Receiver cells were diluted 1:1,000 into 150 μl of the sender (Supplementary Fig. 12).
supernatant and cultured for 3 h in shallow-bottom plates (Thermo
Scientific, 249662) at 37 °C and 1,000 rpm (ELMI plate shaker). Aliquots Co-culture of E. coli subcircuits
(50 μl) of the culture were then diluted into 180 μl PBS with 1 mg ml−1 These experiments correspond to Supplementary Fig. 14. Subc ircuit
Kan, analyzed via flow cytometry, converted to RNAP/s and fitted to strains were streaked from glycerol stocks onto LB-agar plates con-
equation (2) (Supplementary Fig. 8). taining appropriate antibiotics and incubated at 37 °C overnight.
Single colonies were inoculated into 100 μl M9 medium and grown
Circuit characterization (fluorescence) in shallow-bottom plates (Thermo Scientific, 249662) at 37 °C and
Strains were streaked from glycerol stocks onto LB-agar plates contain- 1,000 rpm (ELMI plate shaker) for 8 h. The two subcircuit cultures
ing appropriate antibiotics and incubated at 37 °C overnight. Single were combined in a co-culture, diluted 1:2,500 in 150 μl M9 medium
colonies were inoculated into 100 μl M9 medium (with 20 μg ml−1 Gm if with appropriate inducers and grown in shallow-bottom plates at 37 °C
appropriate) and grown in shallow-bottom plates (Thermo Scientific, and 1,000 rpm (ELMI plate shaker) for 16 h. Aliquots of the 16-h culture
249662) at 37 °C and 1,000 rpm (ELMI plate shaker) for 8 h. The cultures were diluted 1:1,000 into 1 ml M9 medium with different combina-
were then diluted 1:2,500 into 150 μl M9 medium (with Gm if appropri- tions of inducers in 2-ml deep-well plates (USA Scientific, 1896-2000)
ate) with appropriate inducers and grown in shallow-bottom plates at and cultured for 4 h at 37 °C and 900 rpm (InforsHT Multitron Pro
37 °C and 1,000 rpm for 16 h (ELMI plate shaker). Then, a 1-μl aliquot shaker incubator). For strains producing pC-HSL, 100 nM Coum was
of the culture was diluted into 300 μl PBS containing 1 mg ml−1 Kan for added to the medium. The plates were then spun at 4,500g for 10 min
flow cytometry. The medians of the resulting distributions were used at room temperature to pellet cells. From the plates, 600 μl of the
to calculate the activities of the output promoters. supernatant was aspirated and filtered to remove cells. The samples
were filtered through regenerated cellulose 96-well filter plates (Chrom
Circuit characterization (to receiver cells) Tech, 96F-RC020). The filtered supernatant was then used to induce
To induce the receiver cells via cell−cell communication signals, the receiver cells. The receiver cells were prepared by streaking from
the above ‘circuit characterization’ assay was continued as follows. glycerol stocks onto LB-agar plates with 20 μg ml−1 Gm and incubating
Aliquots of the 16-h culture were diluted 1:1,000 into 1 ml M9 medium at 37 °C overnight. Single colonies were picked into 150 μl M9 medium
with appropriate inducers (and Gm if appropriate) in 2-ml deep-well and grown for 16 h in shallow-bottom plates at 37 °C and 1,000 rpm.
plates (USA Scientific, 1896-2000) and cultured for 4 h at 37 °C and Aliquots were taken and diluted 1:1,000 into 150 μl of the supernatant
900 rpm (InforsHT Multitron Pro shaker incubator). For strains produc- collected from the circuit and incubated for 3 h at 37 °C and 1,000 rpm
ing pC-HSL, the medium also contained 100 nM p-Coum. The plates were in shallow-bottom plates. Aliquots (50 μl) of the culture were then
then spun at 4,500g for 10 min at room temperature to pellet cells. diluted in 180 μl PBS with 1 mg ml−1 Kan and analyzed via flow cytometry.
From the plates, 500 μl of the supernatant was aspirated and filtered
to remove cells. When the circuit outputs led to the production of Reporting summary
OC6, pC-HSL or DAPG, the samples were filtered using either cellulose Further information on research design is available in the Nature
acetate 96-well filter plates (Cytiva Life Sciences, 7700-2808) or Portfolio Reporting Summary linked to this article.
regenerated cellulose 96-well filter plates (Chrom Tech, 96F-RC020).
OHC14-producing strains were processed using the Chrom Tech filters Data availability
because we found that OHC14 does not pass through cellulose acetate Sequences for strains and plasmids used in this work are included in
filters. The filtered supernatant was then used to induce the appropri- the Supplementary Information file. GenBank files of full constructs
ate receiver cells: E. coli rLux, E. coli rCin, E. coli rRpa and E. coli rPhl. for each subcircuit can be found at https://doi.org/10.5281/zenodo.
The receiver cells were prepared by streaking from glycerol stocks 13247698 ref. 121. Additional data are available from the correspond-
onto LB-agar plates with 20 μg ml−1 Gm followed by incubation at 37 °C ing author upon reasonable request. Source data are provided with
overnight. Single colonies were picked into 150 μl M9 medium and this paper.
grown for 16 h in shallow-bottom plates at 37 °C and 1,000 rpm.
Aliquots were taken and diluted 1:1,000 into 150 μl of the supernatant Code availability
collected from the circuit and incubated for 3 h at 37 °C and 1,000 rpm Cello 2.1 is available at cellocad.org and can be accessed via Google
in shallow-bottom plates. Aliquots (50 μl) of the culture were then account. All files for Cello 2.1 can be found at https://github.com/
diluted into 180 μl PBS containing 1 mg ml−1 Kan and analyzed via CIDARLAB/Cello-v2-1-Core/tree/main/library. The script used to simu-
flow cytometry. late the MD5 algorithm can be found at https://github.com/VoigtLab/
MD5_Circuit. The manual for Cello 2.1 is provided as Supplementary
Growth impact of subcircuit sc5 Software.
Strains of E. coli G6 and E. coli JAI_MKC300 were streaked from glycerol
stocks onto LB-agar plates (with Gm as appropriate) and grown over- References
night. Single colonies were picked into 100 μl M9 medium (with Gm 117. Wolf, C. Design and Implementation of the Yosys Open SYnthesis
as appropriate) and cultured in shallow-bottom Nunc 96-well plates Suite https://yosyshq.net/yosys/files/yosys_manual.pdf (2013).
(Thermo Scientific, 249662) at 37 °C and 1,000 rpm in an ELMI shaker. 118. Paysan-Lafosse, T. et al. InterPro in 2022. Nucleic Acids Res. 51,
The strains were then diluted 1:2,500 in 1 ml M9 medium and appropri- D418–D427 (2022).
ate inducers (with Gm if necessary) and cultured for 16 h at 37 °C and 119. Drozdetskiy, A., Cole, C., Procter, J. & Barton, G. J. JPred4: a
900 rpm (InforsHT Multitron Pro shaker incubator) in 2-ml deep-well protein secondary structure prediction server. Nucleic Acids Res.
plates (USA Scientific, 1896-2000). The cells were then diluted 1:100 in 43, W389–W394 (2015).
Nature Chemical Biology

## Page 16

Article https://doi.org/10.1038/s41589-024-01730-1
120. Edgar, R. C. MUSCLE: multiple sequence alignment with high accu- W.C., Y.Z., D.D. and E.S. implemented the partitioning and edge
racy and high throughput. Nucleic Acids Res. 32, 1792–1797 (2004). coloring algorithm. C.K., W.Z.H. and D.D. developed Cello 2.1. J.P., J.S.
121. Voight, C & Sun, J. Subcircuit genome files. Zenodo and C.A.V. wrote the manuscript.
https://doi.org/10.5281/zenodo.13247698 (2004).
Competing interests
Acknowledgements The authors declare no competing interests.
We thank J. Roberts (Boston University) and S. Oliveira (North Carolina
A&T State University) for their help in developing Cello 2.1. This work Additional information
was supported by funding from the National Science Foundation Supplementary information The online version
SemiSynBio program awards CCF-1807575 (J.P., J.S., C.A.V.) and contains supplementary material available at
CCF-1849588 (W.C., E.D.S., C.A.V.); DARPA Synergistic Discovery and https://doi.org/10.1038/s41589-024-01730-1.
Design program (SD2) award FA8750-17-C-0229 (J.P., J.S., C.A.V.); an
award from the Schmidt Innovation Fellows Program (J.P., J.S., C.A.V.); Correspondence and requests for materials should be addressed to
Air Force Office of Scientific Research award FA9550-22-1-0316 Christopher A. Voigt.
(W.C., E.D.S); National Science Foundation award 2211040 (Y.Z., D.D.)
and National Science Foundation’s Semiconductor Synthetic Biology Peer review information Nature Chemical Biology thanks Irene
for Information Storage and Retrieval award 2027045 (C.K., W.Z.H.). Otero-Muras, Xiao-Jun Tian and the other, anonymous, reviewer(s) for
their contribution to the peer review of this work.
Author contributions
J.P., J.S. and C.A.V. conceived the study and designed the experiments. Reprints and permissions information is available at
J.P. and J.S. performed the experiments and analyzed the data. www.nature.com/reprints.
Nature Chemical Biology

## Page 17

_No extractable text on this page._

## Page 18

_No extractable text on this page._

## Page 19

_No extractable text on this page._
