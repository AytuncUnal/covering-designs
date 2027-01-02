# 190 covering designs with t = 2 to 5, 48 of them new upper bounds

190 covering designs, each in its own text file, with two independent checkers. They were found in December 2026 and on 1 January 2027. The first version was published on 29 December 2026, this one on 2 January 2027. **48 of them use fewer blocks than the best values listed on the live [Covering Repository](https://coveringrepository.com)**, looked up by hand on 2 January 2027. The other 142 improve nothing.

A covering design C(v,k,t) is a set of blocks of k points, chosen from v points, such that every group of t points lies inside at least one block. The aim is to use as few blocks as possible. Here 16 designs have t = 2, 86 have t = 3, 65 have t = 4 and 23 have t = 5.

Permanent copy on Zenodo, for citing: [10.5281/zenodo.25759299](https://doi.org/10.5281/zenodo.25759299)

Version 1.4, 2 January 2027: the same 190 designs as version 1.3. The 157 designs listed there as not checked on the live table have now been looked up. 48 are new upper bounds, and the others moved to the two groups below them.

Version 1.3, 2 January 2027: 16 designs added, and 8 replaced by designs with fewer blocks: C(73,21,3) (72), C(81,23,3) (74), C(85,23,3) (79), C(86,23,3) (81), C(63,22,4) (125), C(67,25,4) (110), C(70,23,4) (177), C(43,21,5) (100).

Version 1.2, 31 December 2026: 18 designs added, and 7 replaced by designs with fewer blocks: C(65,19,3) (70), C(85,24,3) (75), C(88,17,3) (224), C(49,19,4) (104), C(66,24,4) (114), C(67,25,4) (111), C(46,19,5) (279).

Version 1.1, 29 December 2026: five designs added, and C(49,20,4) and C(83,18,3) replaced by designs with fewer blocks (91 and 147). Version 1.0 of the same day had 151 designs. The older versions stay on Zenodo.

| Group | Designs |
|---|---|
| New upper bounds: fewer blocks than the live table and every other value we could read | 48 |
| Same number of blocks as the best known value | 89 |
| More blocks than the best known value | 53 |

## New upper bounds

The values in the second column were looked up by hand on the live Covering Repository on 2 January 2027. We also compared with the La Jolla Covering Repository data of March 2026 and with openly published lists on Zenodo and GitHub, read again the same day. We found no earlier designs with as few blocks, but not every source could be opened, so we may have missed one. The results have not been peer reviewed. They are improved upper bounds, not proofs that fewer blocks are impossible: none of them reaches the lower bound in the last column.

If you know an earlier design with as few blocks, please [open an issue](https://github.com/AytuncUnal/covering-designs/issues) and it will be corrected here.

| Design | Live table, 2 January 2027 | New bound | Lower bound |
|---|---|---|---|
| [C(44,11,3)](C_44_11_3_109.txt) | 110 | **109** | 96 |
| [C(53,12,3)](C_53_12_3_145.txt) | 147 | **145** | 129 |
| [C(58,16,3)](C_58_16_3_77.txt) | 78 | **77** | 69 |
| [C(59,12,3)](C_59_12_3_195.txt) | 196 | **195** | 168 |
| [C(65,19,3)](C_65_19_3_70.txt) | 71 | **70** | 55 |
| [C(66,19,3)](C_66_19_3_72.txt) | 73 | **72** | 60 |
| [C(68,22,3)](C_68_22_3_49.txt) | 50 | **49** | 44 |
| [C(69,20,3)](C_69_20_3_71.txt) | 72 | **71** | 56 |
| [C(70,20,3)](C_70_20_3_73.txt) | 74 | **73** | 60 |
| [C(71,17,3)](C_71_17_3_116.txt) | 117 | **116** | 97 |
| [C(72,21,3)](C_72_21_3_70.txt) | 72 (*) | **70** | 55 |
| [C(73,21,3)](C_73_21_3_72.txt) | 73 | **72** | 56 |
| [C(79,18,3)](C_79_18_3_138.txt) | 140 | **138** | 119 |
| [C(79,23,3)](C_79_23_3_71.txt) | 72 | **71** | 55 |
| [C(80,18,3)](C_80_18_3_140.txt) | 143 | **140** | 120 |
| [C(81,18,3)](C_81_18_3_141.txt) | 144 | **141** | 126 |
| [C(82,23,3)](C_82_23_3_75.txt) | 76 | **75** | 61 |
| [C(82,24,3)](C_82_24_3_69.txt) | 71 | **69** | 52 |
| [C(83,24,3)](C_83_24_3_71.txt) | 72 | **71** | 56 |
| [C(84,18,3)](C_84_18_3_153.txt) | 154 | **153** | 140 |
| [C(86,18,3)](C_86_18_3_160.txt) | 161 | **160** | 144 |
| [C(88,17,3)](C_88_17_3_224.txt) | 225 | **224** | 187 |
| [C(88,20,3)](C_88_20_3_138.txt) | 139 | **138** | 115 |
| [C(89,18,3)](C_89_18_3_183.txt) | 184 | **183** | 159 |
| [C(95,19,3)](C_95_19_3_187.txt) | 189 | **187** | 160 |
| [C(99,22,3)](C_99_22_3_144.txt) | 145 | **144** | 122 |
| [C(30,12,4)](C_30_12_4_93.txt) | 94 | **93** | 73 |
| [C(42,16,4)](C_42_16_4_106.txt) | 108 | **106** | 87 |
| [C(42,17,4)](C_42_17_4_93.txt) | 95 (*) | **93** | 72 |
| [C(43,16,4)](C_43_16_4_110.txt) | 111 | **110** | 95 |
| [C(43,17,4)](C_43_17_4_95.txt) | 99 | **95** | 74 |
| [C(44,17,4)](C_44_17_4_101.txt) | 104 | **101** | 86 |
| [C(45,17,4)](C_45_17_4_109.txt) | 110 | **109** | 88 |
| [C(46,18,4)](C_46_18_4_101.txt) | 102 | **101** | 77 |
| [C(59,23,4)](C_59_23_4_100.txt) | 101 | **100** | 75 |
| [C(61,21,4)](C_61_21_4_137.txt) | 138 | **137** | 114 |
| [C(62,22,4)](C_62_22_4_120.txt) | 121 | **120** | 105 |
| [C(62,24,4)](C_62_24_4_103.txt) | 104 | **103** | 78 |
| [C(64,25,4)](C_64_25_4_101.txt) | 102 | **101** | 75 |
| [C(65,22,4)](C_65_22_4_143.txt) | 149 (*) | **143** | 122 |
| [C(29,17,5)](C_29_17_5_47.txt) | 48 | **47** | 35 |
| [C(30,15,5)](C_30_15_5_93.txt) | 94 | **93** | 68 |
| [C(33,20,5)](C_33_20_5_42.txt) | 43 | **42** | 27 |
| [C(34,21,5)](C_34_21_5_39.txt) | 40 | **39** | 25 |
| [C(37,18,5)](C_37_18_5_104.txt) | 105 | **104** | 74 |
| [C(43,21,5)](C_43_21_5_100.txt) | 101 | **100** | 70 |
| [C(45,25,5)](C_45_25_5_56.txt) | 57 | **56** | 40 |
| [C(46,19,5)](C_46_19_5_279.txt) | 286 | **279** | 177 |

(*) Lower values than on the live table were published elsewhere: 71 for C(72,21,3) by Chulmin Pyo ([Zenodo](https://doi.org/10.5281/zenodo.25705289)), and 94 for C(42,17,4) and 145 for C(65,22,4) by Ali Serda Çarlı ([Zenodo](https://doi.org/10.5281/zenodo.25749427)). The new bounds are below these too.

## Same number of blocks as the best known value

These improve nothing. They are separate examples that anyone can check and reuse.

| Design | Blocks here | Best known to us | Lower bound |
|---|---|---|---|
| [C(53,8,2)](C_53_8_2_54.txt) | 54 | 54 | 53 |
| [C(57,10,2)](C_57_10_2_41.txt) | 41 | 41 | 40 |
| [C(61,7,2)](C_61_7_2_92.txt) | 92 | 92 | 88 |
| [C(67,11,2)](C_67_11_2_48.txt) | 48 | 48 | 45 |
| [C(68,11,2)](C_68_11_2_49.txt) | 49 | 49 | 46 |
| [C(70,8,2)](C_70_8_2_91.txt) | 91 | 91 | 88 |
| [C(74,12,2)](C_74_12_2_49.txt) | 49 | 49 | 46 |
| [C(83,13,2)](C_83_13_2_51.txt) | 51 | 51 | 49 |
| [C(89,14,2)](C_89_14_2_51.txt) | 51 | 51 | 48 |
| [C(90,21,2)](C_90_21_2_24.txt) | 24 | 24 | 22 |
| [C(91,14,2)](C_91_14_2_52.txt) | 52 | 52 | 50 |
| [C(93,15,2)](C_93_15_2_48.txt) | 48 | 48 | 44 |
| [C(96,15,2)](C_96_15_2_51.txt) | 51 | 51 | 49 |
| [C(97,16,2)](C_97_16_2_47.txt) | 47 | 47 | 43 |
| [C(42,12,3)](C_42_12_3_73.txt) | 73 | 73 | 63 |
| [C(48,14,3)](C_48_14_3_71.txt) | 71 | 71 | 62 |
| [C(52,14,3)](C_52_14_3_81.txt) | 81 | 81 | 75 |
| [C(53,15,3)](C_53_15_3_75.txt) | 75 | 75 | 64 |
| [C(54,15,3)](C_54_15_3_76.txt) | 76 | 76 | 69 |
| [C(55,12,3)](C_55_12_3_157.txt) | 157 | 157 | 138 |
| [C(55,16,3)](C_55_16_3_71.txt) | 71 | 71 | 59 |
| [C(55,18,3)](C_55_18_3_47.txt) | 47 | 47 | 43 |
| [C(59,16,3)](C_59_16_3_79.txt) | 79 | 79 | 74 |
| [C(60,13,3)](C_60_13_3_160.txt) | 160 | 160 | 139 |
| [C(60,17,3)](C_60_17_3_75.txt) | 75 | 75 | 64 |
| [C(63,15,3)](C_63_15_3_121.txt) | 121 | 121 | 101 |
| [C(63,17,3)](C_63_17_3_80.txt) | 80 | 80 | 75 |
| [C(65,14,3)](C_65_14_3_164.txt) | 164 | 164 | 140 |
| [C(67,18,3)](C_67_18_3_82.txt) | 82 | 82 | 75 |
| [C(67,19,3)](C_67_19_3_74.txt) | 74 | 74 | 60 |
| [C(70,19,3)](C_70_19_3_79.txt) | 79 | 79 | 70 |
| [C(71,15,3)](C_71_15_3_167.txt) | 167 | 167 | 142 |
| [C(71,20,3)](C_71_20_3_75.txt) | 75 | 75 | 64 |
| [C(73,20,3)](C_73_20_3_78.txt) | 78 | 78 | 70 |
| [C(74,20,3)](C_74_20_3_79.txt) | 79 | 79 | 71 |
| [C(74,21,3)](C_74_21_3_75.txt) | 75 | 75 | 60 |
| [C(75,21,3)](C_75_21_3_76.txt) | 76 | 76 | 65 |
| [C(76,19,3)](C_76_19_3_97.txt) | 97 | 97 | 84 |
| [C(77,16,3)](C_77_16_3_170.txt) | 170 | 170 | 150 |
| [C(78,17,3)](C_78_17_3_147.txt) | 147 | 147 | 134 |
| [C(78,21,3)](C_78_21_3_81.txt) | 81 | 81 | 71 |
| [C(79,16,3)](C_79_16_3_181.txt) | 181 | 181 | 158 |
| [C(79,17,3)](C_79_17_3_148.txt) | 148 | 148 | 140 |
| [C(79,21,3)](C_79_21_3_81.txt) | 81 | 81 | 76 |
| [C(79,22,3)](C_79_22_3_77.txt) | 77 | 77 | 65 |
| [C(80,16,3)](C_80_16_3_186.txt) | 186 | 186 | 165 |
| [C(80,21,3)](C_80_21_3_82.txt) | 82 | 82 | 77 |
| [C(80,22,3)](C_80_22_3_78.txt) | 78 | 78 | 70 |
| [C(80,23,3)](C_80_23_3_73.txt) | 73 | 73 | 56 |
| [C(81,23,3)](C_81_23_3_74.txt) | 74 | 74 | 60 |
| [C(83,18,3)](C_83_18_3_147.txt) | 147 | 147 | 134 |
| [C(83,22,3)](C_83_22_3_82.txt) | 82 | 82 | 76 |
| [C(85,23,3)](C_85_23_3_79.txt) | 79 | 79 | 71 |
| [C(85,24,3)](C_85_24_3_75.txt) | 75 | 75 | 61 |
| [C(86,19,3)](C_86_19_3_145.txt) | 145 | 145 | 127 |
| [C(87,19,3)](C_87_19_3_147.txt) | 147 | 147 | 129 |
| [C(94,20,3)](C_94_20_3_151.txt) | 151 | 151 | 141 |
| [C(98,21,3)](C_98_21_3_151.txt) | 151 | 151 | 140 |
| [C(99,20,3)](C_99_20_3_165.txt) | 165 | 165 | 154 |
| [C(99,21,3)](C_99_21_3_152.txt) | 152 | 152 | 142 |
| [C(28,10,4)](C_28_10_4_144.txt) | 144 | 144 | 110 |
| [C(28,11,4)](C_28_11_4_99.txt) | 99 | 99 | 84 |
| [C(29,11,4)](C_29_11_4_102.txt) | 102 | 102 | 90 |
| [C(36,14,4)](C_36_14_4_103.txt) | 103 | 103 | 85 |
| [C(40,15,4)](C_40_15_4_112.txt) | 112 | 112 | 91 |
| [C(43,24,4)](C_43_24_4_26.txt) | 26 | 26 | 21 |
| [C(47,18,4)](C_47_18_4_106.txt) | 106 | 106 | 87 |
| [C(48,21,4)](C_48_21_4_66.txt) | 66 | 66 | 51 |
| [C(56,22,4)](C_56_22_4_99.txt) | 99 | 99 | 74 |
| [C(57,22,4)](C_57_22_4_102.txt) | 102 | 102 | 78 |
| [C(58,22,4)](C_58_22_4_102.txt) | 102 | 102 | 80 |
| [C(58,23,4)](C_58_23_4_98.txt) | 98 | 98 | 74 |
| [C(63,22,4)](C_63_22_4_125.txt) | 125 | 125 | 112 |
| [C(63,23,4)](C_63_23_4_113.txt) | 113 | 113 | 94 |
| [C(66,23,4)](C_66_23_4_127.txt) | 127 | 127 | 112 |
| [C(67,25,4)](C_67_25_4_110.txt) | 110 | 110 | 89 |
| [C(68,25,4)](C_68_25_4_113.txt) | 113 | 113 | 93 |
| [C(69,25,4)](C_69_25_4_114.txt) | 114 | 114 | 94 |
| [C(70,23,4)](C_70_23_4_177.txt) | 177 | 177 | 134 |
| [C(71,25,4)](C_71_25_4_120.txt) | 120 | 120 | 108 |
| [C(31,18,5)](C_31_18_5_51.txt) | 51 | 51 | 37 |
| [C(33,18,5)](C_33_18_5_58.txt) | 58 | 58 | 50 |
| [C(37,20,5)](C_37_20_5_60.txt) | 60 | 60 | 50 |
| [C(41,22,5)](C_41_22_5_60.txt) | 60 | 60 | 51 |
| [C(42,23,5)](C_42_23_5_58.txt) | 58 | 58 | 42 |
| [C(43,22,5)](C_43_22_5_72.txt) | 72 | 72 | 59 |
| [C(43,23,5)](C_43_23_5_60.txt) | 60 | 60 | 51 |
| [C(44,24,5)](C_44_24_5_58.txt) | 58 | 58 | 43 |
| [C(45,24,5)](C_45_24_5_60.txt) | 60 | 60 | 51 |

## More blocks than the best known value

Better designs than these are known. They are included so that the collection is complete.

| Design | Blocks here | Best known to us | Lower bound |
|---|---|---|---|
| [C(52,8,2)](C_52_8_2_53.txt) | 53 | 52 | 52 |
| [C(85,6,2)](C_85_6_2_250.txt) | 250 | 245 | 241 |
| [C(55,15,3)](C_55_15_3_79.txt) | 79 | 78 | 74 |
| [C(59,13,3)](C_59_13_3_156.txt) | 156 | 153 | 132 |
| [C(60,16,3)](C_60_16_3_81.txt) | 81 | 80 | 75 |
| [C(71,16,3)](C_71_16_3_141.txt) | 141 | 137 | 120 |
| [C(76,20,3)](C_76_20_3_82.txt) | 82 | 81 | 76 |
| [C(77,21,3)](C_77_21_3_79.txt) | 79 | 78 | 70 |
| [C(77,22,3)](C_77_22_3_74.txt) | 74 | 73 | 60 |
| [C(78,22,3)](C_78_22_3_76.txt) | 76 | 75 | 61 |
| [C(80,17,3)](C_80_17_3_156.txt) | 156 | 153 | 142 |
| [C(84,23,3)](C_84_23_3_79.txt) | 79 | 78 | 70 |
| [C(85,18,3)](C_85_18_3_159.txt) | 159 | 158 | 142 |
| [C(86,23,3)](C_86_23_3_81.txt) | 81 | 80 | 72 |
| [C(87,23,3)](C_87_23_3_82.txt) | 82 | 81 | 77 |
| [C(97,21,3)](C_97_21_3_150.txt) | 150 | 149 | 130 |
| [C(29,10,4)](C_29_10_4_184.txt) | 184 | 183 | 145 |
| [C(31,10,4)](C_31_10_4_250.txt) | 250 | 242 | 186 |
| [C(47,19,4)](C_47_19_4_95.txt) | 95 | 89 | 65 |
| [C(49,19,4)](C_49_19_4_104.txt) | 104 | 103 | 78 |
| [C(49,20,4)](C_49_20_4_91.txt) | 91 | 86 | 64 |
| [C(51,20,4)](C_51_20_4_102.txt) | 102 | 101 | 74 |
| [C(52,20,4)](C_52_20_4_105.txt) | 105 | 104 | 78 |
| [C(52,21,4)](C_52_21_4_97.txt) | 97 | 88 | 65 |
| [C(53,21,4)](C_53_21_4_100.txt) | 100 | 95 | 74 |
| [C(55,22,4)](C_55_22_4_97.txt) | 97 | 93 | 73 |
| [C(56,23,4)](C_56_23_4_91.txt) | 91 | 83 | 61 |
| [C(57,23,4)](C_57_23_4_95.txt) | 95 | 88 | 65 |
| [C(59,22,4)](C_59_22_4_111.txt) | 111 | 110 | 92 |
| [C(60,23,4)](C_60_23_4_107.txt) | 107 | 106 | 79 |
| [C(61,23,4)](C_61_23_4_109.txt) | 109 | 108 | 88 |
| [C(61,24,4)](C_61_24_4_102.txt) | 102 | 99 | 74 |
| [C(62,16,4)](C_62_16_4_488.txt) | 488 | 483 | 349 |
| [C(62,23,4)](C_62_23_4_112.txt) | 112 | 111 | 92 |
| [C(63,24,4)](C_63_24_4_107.txt) | 107 | 106 | 79 |
| [C(63,25,4)](C_63_25_4_98.txt) | 98 | 94 | 66 |
| [C(64,22,4)](C_64_22_4_136.txt) | 136 | 128 | 114 |
| [C(64,23,4)](C_64_23_4_116.txt) | 116 | 115 | 101 |
| [C(64,24,4)](C_64_24_4_110.txt) | 110 | 109 | 88 |
| [C(65,23,4)](C_65_23_4_117.txt) | 117 | 116 | 105 |
| [C(65,24,4)](C_65_24_4_113.txt) | 113 | 111 | 93 |
| [C(65,25,4)](C_65_25_4_106.txt) | 106 | 104 | 78 |
| [C(66,24,4)](C_66_24_4_114.txt) | 114 | 113 | 94 |
| [C(66,25,4)](C_66_25_4_109.txt) | 109 | 108 | 80 |
| [C(67,24,4)](C_67_24_4_117.txt) | 117 | 115 | 101 |
| [C(70,25,4)](C_70_25_4_117.txt) | 117 | 115 | 101 |
| [C(72,24,4)](C_72_24_4_151.txt) | 151 | 142 | 126 |
| [C(38,21,5)](C_38_21_5_58.txt) | 58 | 57 | 42 |
| [C(41,16,5)](C_41_16_5_363.txt) | 363 | 345 | 234 |
| [C(41,17,5)](C_41_17_5_270.txt) | 270 | 267 | 177 |
| [C(42,16,5)](C_42_16_5_389.txt) | 389 | 378 | 273 |
| [C(42,24,5)](C_42_24_5_53.txt) | 53 | 51 | 37 |
| [C(43,16,5)](C_43_16_5_425.txt) | 425 | 404 | 296 |

The lower bounds come from the La Jolla Covering Repository data. The best known values come from the Covering Repository, mostly looked up by hand between 25 December 2026 and 2 January 2027, and from openly published lists, among them [covering-design-records](https://github.com/WynandVStaden/covering-design-records) by Wynand van Staden. Some follow from published values by simple standard rules.

## Check them yourself

Only Python 3 is needed.

```sh
python check_all.py
python verify.py 28 10 4 C_28_10_4_144.txt
```

`verify.py` collects every covered group and counts what is missing. `verify2.py` was written differently: it walks through all the groups and looks for a block that contains each one. `check_all.py` runs both on every file, which takes about a quarter of an hour. `sha256sum -c SHA256SUMS.txt` tests that no file was changed.

## Files

- `C_v_k_t_blocks.txt`: the designs, one block per line, points numbered from 1.
- `designs.csv`: the three tables above in one file.
- `verify.py`, `verify2.py`, `check_all.py`: the checkers.
- `SHA256SUMS.txt`: checksums of the files.
- `LICENSE`, `LICENSE-DATA.txt`, `LICENSE-CODE.md`: the licences.

## How they were found

By an AI-assisted computer search in December 2026 and January 2027. The search software is not public. Every design here can be checked without it.

These designs are also in the collection [covering-designs](https://github.com/AytuncUnal/covering-designs) on GitHub, next to twenty-two new upper bounds with t = 2.

## Licence

Free for noncommercial use, with credit. The design and the texts are under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The Python checkers are under the [PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0). For commercial use, please [open an issue](https://github.com/AytuncUnal/covering-designs/issues) first.
