# Figure captions (heuristic)

## 1. (paper p.3)

Fig. 1 | Multicellular implementation of the MD5 circuit. a, Verilog behavioral were determined, Cello was used to map the subcircuits to DNA sequences to be
code used to create the circuit performing the MD5 function116 (Methods). inserted into the cell genomes. The algorithm is described in more detail in the
b, The Verilog file was used with Yosys to create the initial 131-gate circuit Methods and Supplementary Figs. 2 and 3. d, Impact of changing the constraints
diagram comprising only NOR and NOT gates (Methods). The meanings of the on the number of cells required to encode the MD5 circuit. Effects are shown for
variables describing the 16 inputs and 2 outputs are provided in the main text increasing the number of total channels with various values for the maximum
and Supplementary Fig. 1. c, The circuit partitioning function. The constraints number of gates per cell (left) and gates per cell with various values for the total
used to divide the MD5 circuit were a maximum of five max gates per cell and four number of channels (right).
channels. Gray gates show the initial gate chosen for each group. After partitions

## 2. (paper p.4)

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

## 3. (paper p.6)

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

## 4. (paper p.8)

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

## 5. (supplemental p.2)

Supplementary Figure 1: Schematic describing the complete hashing of a message by the 2-bit MD5
algorithm ................................................................................................................................................. 2

## 6. (supplemental p.2)

Supplementary Figure 2: Block diagram of partitioning algorithm ......................................................... 4

## 7. (supplemental p.2)

Supplementary Figure 3: Diagram of edge coloring algorithm ................................................................ 6

## 8. (supplemental p.2)

Supplementary Figure 4: Strain design to measure crosstalk, sensors, reference promoters, and cell-cell
communication device ............................................................................................................................ 7

## 9. (supplemental p.2)

Supplementary Figure 5: Replicates of crosstalk measurements between phage repressors and promoters
................................................................................................................................................................. 8

## 10. (supplemental p.2)

Supplementary Figure 6: Sensor responses from the sensor array transferred from E. coli Marionette.
................................................................................................................................................................. 9

## 11. (supplemental p.2)

Supplementary Figure 7: Induction of receiver cells by exogenous signaling chemicals ........................ 10

## 12. (supplemental p.2)

Supplementary Figure 8: Transmission of a signal from a sender cell to a receiver cell ......................... 11

## 13. (supplemental p.2)

Supplementary Figure 9: MD5 circuit showing subcircuit numbering .................................................... 12

## 14. (supplemental p.2)

Supplementary Figure 10: Conversion of arbitrary units to RNAP/s ....................................................... 14

## 15. (supplemental p.2)

Supplementary Figure 11: Representative raw cytometry distributions for subcircuits ......................... 15

## 16. (supplemental p.2)

Supplementary Figure 12: Comparison of the growth of the strain containing the largest subcircuit (E. coli
sc5) with the parental strain. ................................................................................................................... 16

## 17. (supplemental p.2)

Supplementary Figure 13: Propagation of the signal through layers of subcircuits in a co-culture ........ 17

## 18. (supplemental p.2)

Supplementary Figure 14: Example of full MD5 hash based on the individual empirical response of E. coli
strains carrying the subcircuits ................................................................................................................ 18

## 19. (supplemental p.2)

Supplementary Figure 15: Flow cytometry gating strategy ..................................................................... 19

## 20. (supplemental p.2)

Supplementary Figure 16: Plasmid maps of strains used in this study .................................................... 20
Supplementary Gate Datasheets ............................................................................................................. 21
Supplementary Subcircuit Datasheets ..................................................................................................... 34

## 21. (supplemental p.4)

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

## 22. (supplemental p.7)

Supplementary Figure 2: Block diagram of the circuit partitioning algorithm. The steps to
generate the initial partition prior to the merging step are shown (Methods). The input is a circuit diagram,
and the output is a set of subcircuits satisfying the user specified constraints where each gate is assigned
to a particular subcircuit. The initial gate is chosen randomly from the set of gates containing the fewest
intergate connections. Once these are exhausted, gates are randomly selected from those containing next
lowest number of gate connections. When a candidate gate is added to the subcircuit, the algorithm
determines if adding the gate causes the subcircuit to require more than the user specified number of
communication channels available. If it does, the gate is not added to the subcircuit.
6

## 23. (supplemental p.8)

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

## 24. (supplemental p.9)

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

## 25. (supplemental p.10)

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

## 26. (supplemental p.11)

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

## 27. (supplemental p.12)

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

## 28. (supplemental p.13)

Supplementary Figure 8: Transmission of a signal from a sender cell to a receiver cell. These data
were used to build the response functions of the combined sender and receiver devices (Methods). The
sender strains were induced with the following concentrations of IPTG: 0, 10, 20, 30, 40, 50, 70, 100, 150,
200, and 1000 µM. The y-axes are the activities of the output promoters (P , P , P , and P ) in the
LuxB Cin Rpa*A PhlF
receiver strains. The points represent three replicates taken on different days and the lines are fit to
Equation 2 (parameters in Supplementary Table 7). The genome diagrams for the strains are shown in

## 29. (supplemental p.13)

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

## 30. (supplemental p.15)

Supplementary Figure 9: MD5 circuit showing subcircuit numbering. (A) This circuit diagram is a
reproduction of Figure 4a. A-I lettering indicates identical subcircuits used in multiple locations (Figure
4b). (B) The subcircuit numbers label each individual subcircuit and correspond to the numbering in the
Supplementary Subcircuit Datasheets and Supplementary Table 9.
14

## 31. (supplemental p.16)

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

## 32. (supplemental p.17)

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

## 33. (supplemental p.18)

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

## 34. (supplemental p.19)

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

## 35. (supplemental p.20)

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

## 36. (supplemental p.21)

Supplementary Figure 15: Flow cytometry gating strategy. > 30,000 events were collected and
gating was performed based on forward scatter (FSC-H) and side scatter (SSC-H) as indicated by the black
rectangle. (A) for E. coli overnight cultures: 1,500-10,000 FSC-H and 5,000-10,000 SSC-H. (B) For E. coli in
mid-exponential phase: 3,00-11,500 FSC-H and 10,000-50,000 SSC-H.
20

## 37. (supplemental p.22)

Supplementary Figure 16: Plasmid maps used in this study. Plasmid maps not shown in other
figures are provided in this figure. plJAI69 and plJAI_365 were used to construct E. coli JAI_MKC4 and
JAI_MKC324. plCHR_1013 and plAF_1013 were used to knockout araC to construct E. coli JAI_MKC299.
plJAI_505 to plJAI-507 were used as cloning vectors to assemble plJAI_531, the plasmid integrated into
the attB2 landing pad to build E. coli sc5. plJAI_RPUin and pJSBS_RPU were used to convert units to RNAP/s
for the plasmid-encoded NOT gates (Supplementary Gate Datasheets). plJAI_468 shows the DAPG sender
device used in E. coli sPhl (Supplementary Figure 4). plJAI_614 shows a derivative with a lower copy origin
used in some subcircuit strains (Supplementary Subcircuit Datasheets). plJAI_JR#-cross and plJAI_pJR#-
cross show the plasmids used for the cross-talk strains, where # is the repressor 1-12 (Supplementary

## 38. (supplemental p.22)

Figure 4). Part plasmid sequences are provided in Supplementary Table 11.
21

## 39. (supplemental p.36)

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

## 40. (supplemental p.82)

Figure 7. The receiver devices were used for all communication experiments.
81

## 41. (supplemental p.107)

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

## 42. (supplemental p.111)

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

## 43. (supplemental p.112)

Figure 3. The score table shows the predicted activity levels for the circuit's inputs, gates, and outputs.
Each row corresponds to an input combination; each column corresponds to an input, gate, or output.
Red highlights correspond to the output scores for each of the input combinations for which the digital
logic output is 0; Green highlights correspond to the output scores for each of the input combinations for
which the digital logic output is 1. The bolded values represent the highest ‘Off’ (i.e., red) value and lowest
‘On’ (i.e., green) value, which are used to calculate the final circuit score.

## 44. (supplemental p.112)

Figure 4. Binary table showing the binary representation of the digital logic from the Verilog circuit. Each
row corresponds to an input combination; each column corresponds to an input, gate, or output. Red
highlights correspond to the outputs with a logical Off state; Green highlights correspond to the outputs
with a logical On state.
8

## 45. (supplemental p.113)

Figure 5. The SBOL diagram corresponds to one of the part orders validated by miniEugene.
9

## 46. (supplemental p.114)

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

## 47. (supplemental p.115)

Figure 7. Cello home screen. Users can log in with a Google account.
11

## 48. (supplemental p.116)

Figure 8. Cello parameters screen. Users can specify the UCF, Input, Output, and Verilog files they want
to test. Clicking the toggle buttons on the right allows users to select from a list of preset options.

## 49. (supplemental p.116)

Figure 9. Cello option to download template files. To generate their own UCF, Input, Output, or Verilog
files, it is recommended that users download the existing example files as a starting point and modify
them as needed.
12

## 50. (supplemental p.117)

Figure 10. Cello indicator for the status of the run. The green card indicates a successful run with a link to
the Results; a red card indicates a failed run with some error code. NOTE: Cello may occasionally fail to
run due to configuration errors or service or connectivity problems. Users can try rerunning the
configuration (re-logging if necessary), and if the problem persists, they should investigate the input files
to ensure compliance with all requirements. If users are unable to resolve the problem, they can try
contacting supporters listed on the GitHub page.

## 51. (supplemental p.117)

Figure 11. First section of the Cello Results page. This section is the Wiring Diagram (or technology
mapping) section, which represents the logic described in the provided Verilog file. NOTE: The web app
will not save results from prior runs, so subsequently rerunning the program will overwrite the existing
results. It is recommended to always save the zip file of all results to avoid any unintended loss of data.
Click the blue download icon in the upper right to download a zip file of all results.
13

## 52. (supplemental p.118)

Figure 12. Part Assignment section of the Cello Results page. This section shows the SBOL diagrams for
different valid part orders.

## 53. (supplemental p.118)

Figure 13. The Part Sequence section of the Cello Results page shows the actual DNA sequences for the
different part orders. The part sequences are consolidated into each landing pad/genetic location. Users
can click the ‘Next’ and ‘Previous’ buttons to cycle through the available part orders or the clipboard icon
to copy the sequence to their clipboard.
14

## 54. (supplemental p.119)

Figure 14. Scores section of the Cello Results page. This table shows the predicted activity levels for each
input, output, and gate in the circuit, as well as the final score for this circuit, which was the circuit with
the best score that Cello was able to find.

## 55. (supplemental p.119)

Figure 15. Binary section of the Cello Results page. This table’s layout matches the Scores table above
and shows the binary representation of the digital logic from the circuit.
15

## 56. (supplemental p.120)

Figure 16. Response plots section of the Cello Results page. These plots show the predicted activity levels,
with each row corresponding to a different circuit output. For the left and right plots, vertical axes show
the predicted level (in the units shown), and horizontal axes show each input combination. The center
plots represent the communication molecule hill functions, with the horizontal axes showing the input
levels and the vertical axes showing the output levels. Outputs corresponding to communication
molecules have additional plots to represent the predicted activity of the output promoter after the hill
function was applied.
16

## 57. (supplemental p.121)

Figure 17. The top figure shows a standard circuit diagram representing the logic contained in the
provided Verilog file. The bottom figure shows the corresponding graph generated by Cello (and the Yosys
module), with genetic components assigned to each gate. Note that for this circuit, Cello assigned CMs
to all outputs. These CMs are discussed further below.
17

## 58. (supplemental p.122)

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

## 59. (supplemental p.122)

Figure 19 shows an example of the response plots that were generated by Cello for the sc5 circuit. A row of plots is
generated for each circuit output. Outputs corresponding to communication molecules have additional plots to represent
the hill response curves applied to those outputs and the resulting output predictions. The units of RNAP/s were specified
in the output file. In this case, we can see that applying the hill function preserves the large ratio between the ‘On’ and
‘Off’ signals for each output.
18

## 60. (supplemental p.123)

Figure 18. Figure shows the information used by Cello to score the circuit. The upper-left panel includes the values—
taken from the UCF, Input, and Output files—that are used in the calculations. The upper-right panel lists the formulas
that are used to calculate the predicted activity levels at each node. The center panel includes the graph representing
the circuit logic, with genetic components assigned to each node. The bottom panels show the predicted activity levels
for all of the components, as well as the binary representation of the circuit logic at the bottom. The ‘Output Scores’ are
calculated for each output, taking the lowest ‘ON’ value divided by the highest ‘OFF’ value, e.g. for OC6, 0.1212 / 0.0013
≈ 94.1055 (slight variation due to rounding). The final circuit score is then the lowest such score across all outputs.
19

## 61. (supplemental p.124)

Figure 19. Response plots section of the Cello Results page. These plots show the predicted activity levels, with each row
corresponding to a different circuit output. For the left and right plots, vertical axes show the predicted level (in RNAP/s),
and horizontal axes show each input combination. The center plots represent the communication molecule hill functions,
with the horizontal axes showing the input levels and the vertical axes showing the output levels.
20

