# Q6: Earnings Reaction & Event Windows (Semiconductors, 167 Companies)

![Q6 Summary Chart](q6_summary_chart.svg)

## 1. Research Question
> **Across the 167 companies in the Semiconductors and semiconductor equipment sector, how do stock returns and trading reactions behave around earnings announcements (pre- vs. post-announcement windows, positive vs. negative earnings reactions, and volatility shifts)?**

## 2. Completed 167-Company Scan Findings & Data Completeness Check
- **167-Company Repository Scan (`q6_167_company_search.json`):** Scanned specifically across the **`167`** semiconductor companies, identifying **`237`** matched files, **`15474`** total matched lines, **`120`** Q6-related keyword hits, and **`8`** related Q6 files across the repositories.
- **Data Gap & Completeness Status:** Explicit cumulative abnormal return (`CAR`) or precomputed event-window return columns in sampled keyword hits (`explicit_car_or_event_window_keyword_in_sample_hits = False`) require inspection of the raw matched lines and related Q6 files stored in `q6_167_company_search.json` before treating any window numbers as empirical aggregates.

### Top Matched Files for the 167 Semiconductor Companies
- `Final-Project-GitHub\all_kompany_information_codes\all_kompany_information_codes.md`: **1156** matched lines
- `Final-Project-GitHub\all_kompany_information_codes\all_kompany_information_codes.csv`: **1130** matched lines
- `Final-Project-2\q7_estimate_errors\outputs\q7_167_company_search.json`: **731** matched lines
- `Final-Project-2\q7_estimate_errors\outputs\Q7_ALL_IN_ONE.md`: **689** matched lines
- `Final-Project-2\q3_cross_sector_correlation\outputs\Q3_ALL_IN_ONE.md`: **681** matched lines
- `Final-Project-2\q4_volume_lead_follow\outputs\Q4_ALL_IN_ONE.md`: **676** matched lines
- `Final-Project-2\q5_operating_margin_return\outputs\Q5_ALL_IN_ONE.md`: **676** matched lines
- `Final-Project-GitHub\data\company_en_cache.json`: **641** matched lines
- `Final-Project-2\q7_estimate_errors\outputs\q7_complete_summary.json`: **514** matched lines
- `Final-Project-2\q3_cross_sector_correlation\outputs\q3_complete_summary.json`: **507** matched lines

### Related Q6 Files Identified in Repositories
- `Final-Project-GitHub\JASURBEK\q6_earnings_reaction.png` (106470 bytes)
- `Final-Project-GitHub\TOTAL RESULT\chart_6_q6.png` (42683 bytes)
- `Final-Project-GitHub\TOTAL RESULT\q6_sector_dispersion.csv` (354 bytes)
- `Final-Project-2\check_final_project_q6.py` (1118 bytes)
- `Final-Project-2\check_q6_real_numbers.py` (1105 bytes)
- `Final-Project-2\q6_earnings_reaction\build_q6_final.py` (10176 bytes)
- `Final-Project-2\q6_earnings_reaction\finalize_q6_complete.py` (11605 bytes)
- `Final-Project-2\scan_q6_167_only.py` (6793 bytes)

## 3. Semiconductors Sector Scope (167 Companies)
- **Sector (`sector_en`):** `Semiconductors and semiconductor equipment` — **`167`** companies out of `4836` (`3.4533%`).
- **Exchange:** `KOSPI` = **167** (`100.0%`).

## 4. Complete List of All 167 Semiconductor Companies (`q6_semiconductors_167.csv`)

1. `000660` | `SK Hynix` | `KOSPI` | `Semiconductors and semiconductor equipment`
2. `000990` | `DB HiTek` | `KOSPI` | `Semiconductors and semiconductor equipment`
3. `003160` | `DI` | `KOSPI` | `Semiconductors and semiconductor equipment`
4. `005930` | `Samsung Electronics` | `KOSPI` | `Semiconductors and semiconductor equipment`
5. `005935` | `Samsung Electronics` | `KOSPI` | `Semiconductors and semiconductor equipment`
6. `006200` | `Korea Electronic Holdings` | `KOSPI` | `Semiconductors and semiconductor equipment`
7. `011930` | `Shinsung ENG` | `KOSPI` | `Semiconductors and semiconductor equipment`
8. `025560` | `future industry` | `KOSPI` | `Semiconductors and semiconductor equipment`
9. `029460` | `KC` | `KOSPI` | `Semiconductors and semiconductor equipment`
10. `042700` | `Hanmi Semiconductor` | `KOSPI` | `Semiconductors and semiconductor equipment`
11. `077500` | `Uniquest` | `KOSPI` | `Semiconductors and semiconductor equipment`
12. `092220` | `KEC` | `KOSPI` | `Semiconductors and semiconductor equipment`
13. `195870` | `Haeseong DS` | `KOSPI` | `Semiconductors and semiconductor equipment`
14. `281820` | `KC Tech` | `KOSPI` | `Semiconductors and semiconductor equipment`
15. `402340` | `SK Square` | `KOSPI` | `Semiconductors and semiconductor equipment`
16. `005290` | `Dongjin Semichem` | `KOSPI` | `Semiconductors and semiconductor equipment`
17. `024850` | `HLB Innovation` | `KOSPI` | `Semiconductors and semiconductor equipment`
18. `030530` | `Wonik Holdings` | `KOSPI` | `Semiconductors and semiconductor equipment`
19. `031980` | `PSK Holdings` | `KOSPI` | `Semiconductors and semiconductor equipment`
20. `032580` | `Fidelix` | `KOSPI` | `Semiconductors and semiconductor equipment`
21. `033160` | `MK Electronics` | `KOSPI` | `Semiconductors and semiconductor equipment`
22. `033170` | `Signetics` | `KOSPI` | `Semiconductors and semiconductor equipment`
23. `033640` | `nepes` | `KOSPI` | `Semiconductors and semiconductor equipment`
24. `036200` | `Unisem` | `KOSPI` | `Semiconductors and semiconductor equipment`
25. `036540` | `SFA Semiconductor` | `KOSPI` | `Semiconductors and semiconductor equipment`
26. `036810` | `FST` | `KOSPI` | `Semiconductors and semiconductor equipment`
27. `036930` | `Jusung Engineering` | `KOSPI` | `Semiconductors and semiconductor equipment`
28. `039030` | `EO Technics` | `KOSPI` | `Semiconductors and semiconductor equipment`
29. `039440` | `STI` | `KOSPI` | `Semiconductors and semiconductor equipment`
30. `045300` | `Seongwoo Techron` | `KOSPI` | `Semiconductors and semiconductor equipment`
31. `050090` | `BK Holdings` | `KOSPI` | `Semiconductors and semiconductor equipment`
32. `052860` | `I&C` | `KOSPI` | `Semiconductors and semiconductor equipment`
33. `052900` | `KX Hitech` | `KOSPI` | `Semiconductors and semiconductor equipment`
34. `053610` | `Protech` | `KOSPI` | `Semiconductors and semiconductor equipment`
35. `054450` | `telechips` | `KOSPI` | `Semiconductors and semiconductor equipment`
36. `054940` | `Excinc` | `KOSPI` | `Semiconductors and semiconductor equipment`
37. `058470` | `Reno Industry` | `KOSPI` | `Semiconductors and semiconductor equipment`
38. `059090` | `Miko` | `KOSPI` | `Semiconductors and semiconductor equipment`
39. `059120` | `AJINXTECH` | `KOSPI` | `Semiconductors and semiconductor equipment`
40. `061970` | `LB Semicon` | `KOSPI` | `Semiconductors and semiconductor equipment`
41. `064290` | `Intech Plus` | `KOSPI` | `Semiconductors and semiconductor equipment`
42. `064520` | `techel` | `KOSPI` | `Semiconductors and semiconductor equipment`
43. `064760` | `TCK` | `KOSPI` | `Semiconductors and semiconductor equipment`
44. `066310` | `QSI` | `KOSPI` | `Semiconductors and semiconductor equipment`
45. `067310` | `Hana Micron` | `KOSPI` | `Semiconductors and semiconductor equipment`
46. `071280` | `Roche Systems` | `KOSPI` | `Semiconductors and semiconductor equipment`
47. `074600` | `Wonik QnC` | `KOSPI` | `Semiconductors and semiconductor equipment`
48. `077360` | `Deoksan High Metal` | `KOSPI` | `Semiconductors and semiconductor equipment`
49. `078350` | `Hanyang Digitech` | `KOSPI` | `Semiconductors and semiconductor equipment`
50. `079370` | `Zeus` | `KOSPI` | `Semiconductors and semiconductor equipment`
51. `080220` | `Jeju Semiconductor` | `KOSPI` | `Semiconductors and semiconductor equipment`
52. `080520` | `ODTECH` | `KOSPI` | `Semiconductors and semiconductor equipment`
53. `080580` | `Aukins Electronics` | `KOSPI` | `Semiconductors and semiconductor equipment`
54. `082270` | `Gemvax` | `KOSPI` | `Semiconductors and semiconductor equipment`
55. `083310` | `LOT Vacuum` | `KOSPI` | `Semiconductors and semiconductor equipment`
56. `083450` | `GST` | `KOSPI` | `Semiconductors and semiconductor equipment`
57. `084370` | `Eugene Tech` | `KOSPI` | `Semiconductors and semiconductor equipment`
58. `086390` | `Unitest` | `KOSPI` | `Semiconductors and semiconductor equipment`
59. `087600` | `Pixel Plus` | `KOSPI` | `Semiconductors and semiconductor equipment`
60. `089030` | `tech wing` | `KOSPI` | `Semiconductors and semiconductor equipment`
61. `089530` | `AT Semicon` | `KOSPI` | `Semiconductors and semiconductor equipment`
62. `089790` | `JT` | `KOSPI` | `Semiconductors and semiconductor equipment`
63. `089890` | `coseth` | `KOSPI` | `Semiconductors and semiconductor equipment`
64. `089970` | `APTC` | `KOSPI` | `Semiconductors and semiconductor equipment`
65. `092070` | `DNF` | `KOSPI` | `Semiconductors and semiconductor equipment`
66. `092870` | `Exicon` | `KOSPI` | `Semiconductors and semiconductor equipment`
67. `093520` | `Macus` | `KOSPI` | `Semiconductors and semiconductor equipment`
68. `093640` | `KRM` | `KOSPI` | `Semiconductors and semiconductor equipment`
69. `094170` | `Dongwoon Anatech` | `KOSPI` | `Semiconductors and semiconductor equipment`
70. `094360` | `Chips and Media` | `KOSPI` | `Semiconductors and semiconductor equipment`
71. `095340` | `ISC` | `KOSPI` | `Semiconductors and semiconductor equipment`
72. `095610` | `tess` | `KOSPI` | `Semiconductors and semiconductor equipment`
73. `096610` | `RF Semi` | `KOSPI` | `Semiconductors and semiconductor equipment`
74. `097800` | `winpack` | `KOSPI` | `Semiconductors and semiconductor equipment`
75. `098120` | `micro contact sole` | `KOSPI` | `Semiconductors and semiconductor equipment`
76. `101160` | `Waldex` | `KOSPI` | `Semiconductors and semiconductor equipment`
77. `101400` | `Encitron` | `KOSPI` | `Semiconductors and semiconductor equipment`
78. `101490` | `S&S Tech` | `KOSPI` | `Semiconductors and semiconductor equipment`
79. `102120` | `Above Semiconductor` | `KOSPI` | `Semiconductors and semiconductor equipment`
80. `102710` | `ENF Technology` | `KOSPI` | `Semiconductors and semiconductor equipment`
81. `105330` | `K&W` | `KOSPI` | `Semiconductors and semiconductor equipment`
82. `112290` | `YC Chem` | `KOSPI` | `Semiconductors and semiconductor equipment`
83. `114810` | `Hansol IONES` | `KOSPI` | `Semiconductors and semiconductor equipment`
84. `117670` | `Alpha Holdings` | `KOSPI` | `Semiconductors and semiconductor equipment`
85. `119830` | `ITEC` | `KOSPI` | `Semiconductors and semiconductor equipment`
86. `122640` | `Yesty` | `KOSPI` | `Semiconductors and semiconductor equipment`
87. `123010` | `iWin Plus` | `KOSPI` | `Semiconductors and semiconductor equipment`
88. `131290` | `TSE` | `KOSPI` | `Semiconductors and semiconductor equipment`
89. `131970` | `Doosan Tesna` | `KOSPI` | `Semiconductors and semiconductor equipment`
90. `136510` | `Smart Solutions` | `KOSPI` | `Semiconductors and semiconductor equipment`
91. `140070` | `Surplus Global` | `KOSPI` | `Semiconductors and semiconductor equipment`
92. `142210` | `Unitrontech` | `KOSPI` | `Semiconductors and semiconductor equipment`
93. `144960` | `New Power Plasma` | `KOSPI` | `Semiconductors and semiconductor equipment`
94. `146320` | `BC&C` | `KOSPI` | `Semiconductors and semiconductor equipment`
95. `147760` | `PMT` | `KOSPI` | `Semiconductors and semiconductor equipment`
96. `160980` | `Cymax` | `KOSPI` | `Semiconductors and semiconductor equipment`
97. `166090` | `Hana Materials` | `KOSPI` | `Semiconductors and semiconductor equipment`
98. `170920` | `LTC` | `KOSPI` | `Semiconductors and semiconductor equipment`
99. `171010` | `RAM Technology` | `KOSPI` | `Semiconductors and semiconductor equipment`
100. `172670` | `ALT` | `KOSPI` | `Semiconductors and semiconductor equipment`
101. `183300` | `Comico` | `KOSPI` | `Semiconductors and semiconductor equipment`
102. `200470` | `Afact` | `KOSPI` | `Semiconductors and semiconductor equipment`
103. `200710` | `AD Technology` | `KOSPI` | `Semiconductors and semiconductor equipment`
104. `217190` | `Genesem` | `KOSPI` | `Semiconductors and semiconductor equipment`
105. `217500` | `Russell` | `KOSPI` | `Semiconductors and semiconductor equipment`
106. `219130` | `Tiger Electric` | `KOSPI` | `Semiconductors and semiconductor equipment`
107. `222160` | `NPX` | `KOSPI` | `Semiconductors and semiconductor equipment`
108. `224060` | `The Cody` | `KOSPI` | `Semiconductors and semiconductor equipment`
109. `227950` | `N2Tech` | `KOSPI` | `Semiconductors and semiconductor equipment`
110. `232140` | `YIK` | `KOSPI` | `Semiconductors and semiconductor equipment`
111. `232680` | `Raon Tech` | `KOSPI` | `Semiconductors and semiconductor equipment`
112. `240810` | `Wonik IPS` | `KOSPI` | `Semiconductors and semiconductor equipment`
113. `241770` | `To Mecca` | `KOSPI` | `Semiconductors and semiconductor equipment`
114. `241790` | `Ocean Bridge` | `KOSPI` | `Semiconductors and semiconductor equipment`
115. `252990` | `Sam C&S` | `KOSPI` | `Semiconductors and semiconductor equipment`
116. `253590` | `neosem` | `KOSPI` | `Semiconductors and semiconductor equipment`
117. `254490` | `future semiconductor` | `KOSPI` | `Semiconductors and semiconductor equipment`
118. `264660` | `C&G Hi-Tech` | `KOSPI` | `Semiconductors and semiconductor equipment`
119. `303030` | `Genitics` | `KOSPI` | `Semiconductors and semiconductor equipment`
120. `306620` | `neon tech` | `KOSPI` | `Semiconductors and semiconductor equipment`
121. `311320` | `geoelement` | `KOSPI` | `Semiconductors and semiconductor equipment`
122. `319660` | `PSK` | `KOSPI` | `Semiconductors and semiconductor equipment`
123. `322310` | `Oros Technology` | `KOSPI` | `Semiconductors and semiconductor equipment`
124. `330860` | `Nepes Ark` | `KOSPI` | `Semiconductors and semiconductor equipment`
125. `348210` | `Nextin` | `KOSPI` | `Semiconductors and semiconductor equipment`
126. `355150` | `costexis` | `KOSPI` | `Semiconductors and semiconductor equipment`
127. `356860` | `TLB` | `KOSPI` | `Semiconductors and semiconductor equipment`
128. `357780` | `Soulbrain` | `KOSPI` | `Semiconductors and semiconductor equipment`
129. `365590` | `high dip` | `KOSPI` | `Semiconductors and semiconductor equipment`
130. `376190` | `LB Lusem` | `KOSPI` | `Semiconductors and semiconductor equipment`
131. `382800` | `G&BS Eco` | `KOSPI` | `Semiconductors and semiconductor equipment`
132. `389020` | `Jaram Technology` | `KOSPI` | `Semiconductors and semiconductor equipment`
133. `394280` | `Open Edge Technology` | `KOSPI` | `Semiconductors and semiconductor equipment`
134. `396270` | `Next Chip` | `KOSPI` | `Semiconductors and semiconductor equipment`
135. `396470` | `wort` | `KOSPI` | `Semiconductors and semiconductor equipment`
136. `399720` | `Gaon Chips` | `KOSPI` | `Semiconductors and semiconductor equipment`
137. `402490` | `Green Resources` | `KOSPI` | `Semiconductors and semiconductor equipment`
138. `403870` | `HPSP` | `KOSPI` | `Semiconductors and semiconductor equipment`
139. `405100` | `QRT` | `KOSPI` | `Semiconductors and semiconductor equipment`
140. `412350` | `Laser Cell` | `KOSPI` | `Semiconductors and semiconductor equipment`
141. `417500` | `JI Tech` | `KOSPI` | `Semiconductors and semiconductor equipment`
142. `417840` | `Justem` | `KOSPI` | `Semiconductors and semiconductor equipment`
143. `418420` | `Laontech` | `KOSPI` | `Semiconductors and semiconductor equipment`
144. `420770` | `gigabis` | `KOSPI` | `Semiconductors and semiconductor equipment`
145. `424980` | `micro to nano` | `KOSPI` | `Semiconductors and semiconductor equipment`
146. `425040` | `TEMC` | `KOSPI` | `Semiconductors and semiconductor equipment`
147. `425420` | `TF` | `KOSPI` | `Semiconductors and semiconductor equipment`
148. `429270` | `Sigitronics` | `KOSPI` | `Semiconductors and semiconductor equipment`
149. `432720` | `Qualitas Semiconductor` | `KOSPI` | `Semiconductors and semiconductor equipment`
150. `440110` | `fado` | `KOSPI` | `Semiconductors and semiconductor equipment`
151. `445090` | `ASIC LAND` | `KOSPI` | `Semiconductors and semiconductor equipment`
152. `445180` | `Purit` | `KOSPI` | `Semiconductors and semiconductor equipment`
153. `451220` | `IMT` | `KOSPI` | `Semiconductors and semiconductor equipment`
154. `452160` | `J&B` | `KOSPI` | `Semiconductors and semiconductor equipment`
155. `452430` | `Sapien Semiconductor` | `KOSPI` | `Semiconductors and semiconductor equipment`
156. `323350` | `Dawon Nex View` | `KOSPI` | `Semiconductors and semiconductor equipment`
157. `464500` | `iron device` | `KOSPI` | `Semiconductors and semiconductor equipment`
158. `482630` | `Samyang NCChem` | `KOSPI` | `Semiconductors and semiconductor equipment`
159. `212710` | `IST` | `KOSPI` | `Semiconductors and semiconductor equipment`
160. `489500` | `LK Chem` | `KOSPI` | `Semiconductors and semiconductor equipment`
161. `226590` | `MD Device` | `KOSPI` | `Semiconductors and semiconductor equipment`
162. `234030` | `Cynic Solution` | `KOSPI` | `Semiconductors and semiconductor equipment`
163. `388210` | `CMTX` | `KOSPI` | `Semiconductors and semiconductor equipment`
164. `950250` | `Terra view` | `KOSPI` | `Semiconductors and semiconductor equipment`
165. `490470` | `semi five` | `KOSPI` | `Semiconductors and semiconductor equipment`
166. `0017J0` | `Semits` | `KOSPI` | `Semiconductors and semiconductor equipment`
167. `0155E0` | `Hatchtech` | `KOSPI` | `Semiconductors and semiconductor equipment`
