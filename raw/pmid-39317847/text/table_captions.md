# Table captions (heuristic)

## 1. (paper p.6)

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

## 2. (supplemental p.2)

Supplementary Table 1: Sources and names of phage repressors/promoters ....................................... 76

## 3. (supplemental p.2)

Supplementary Table 2: Sources and names of phage repressors/promoters not in final gate set ....... 77

## 4. (supplemental p.2)

Supplementary Table 3: Gate response function parameters (genome) ................................................ 78

## 5. (supplemental p.2)

Supplementary Table 4: Gate response function parameters (plasmid) ................................................. 79

## 6. (supplemental p.2)

Supplementary Table 5: Parameterization of receiver devices ............................................................... 80

## 7. (supplemental p.2)

Supplementary Table 6: Response function parameters for sender-to-receiver cell communication .... 81

## 8. (supplemental p.2)

Supplementary Table 7: Sensor data used by Cello ................................................................................. 82

## 9. (supplemental p.2)

Supplementary Table 8: List of strains encoding gates ........................................................................... 83

## 10. (supplemental p.2)

Supplementary Table 9: List of strains containing subcircuits ................................................................. 84

## 11. (supplemental p.2)

Supplementary Table 10: Other strains used in this work ....................................................................... 85

## 12. (supplemental p.2)

Supplementary Table 11: DNA sequences for parts in this study ............................................................ 86
Supplementary Methods: Methods for Supplementary Information ..................................................... 95
1

## 13. (supplemental p.36)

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

## 14. (supplemental p.78)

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

## 15. (supplemental p.79)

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

## 16. (supplemental p.80)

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

## 17. (supplemental p.80)

Supplementary Table 8 for a strain list.
79

## 18. (supplemental p.81)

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

## 19. (supplemental p.82)

Supplementary Table 5: Receiver device parameters
Parametersa
Receiver y max (RNAP/s) y min (RNAP/s) K D (µM) n
E. coli rLux 0.83 0.004 0.01 1.9
E. coli rCin 0.44 0.001 0.19 3.6
E. coli rRpa 0.63 0.003 0.99 1.2
E. coli rPhl 0.67 0.003 1.30 1.9
a. The parameters were obtained through a fit to Equation 2. The response functions are shown in Supplementary

## 20. (supplemental p.83)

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

## 21. (supplemental p.84)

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

## 22. (supplemental p.85)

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

## 23. (supplemental p.85)

Supplementary Table 11.
b. All strains were cloned into E. coli YJP_MKC17428
84

## 24. (supplemental p.86)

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

## 25. (supplemental p.86)

Supplementary Table 11 and full constructs as GenBank files in 10.5281/zenodo.13247698.
b. The plasmid present during subcircuit characterization. See Supplementary Subcircuit Datasheets for complete
plasmid maps, including antibiotic resistances.
c. Note plJAI_531 was assembled directly onto the genome using plasmids plJAI_505, plJAI_506, and plJAI_530
(Supplementary Figure 17) (Supplementary Methods). As such, the fully assembled plasmid is not available as
unintegrated construct.
85

## 26. (supplemental p.87)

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

## 27. (supplemental p.89)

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

## 28. (supplemental p.96)

Supplementary Table 8.
Promoter optimization. Unique 15 bp spacer sequences were placed upstream of each promoter. Random sequences
95

