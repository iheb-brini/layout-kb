# E-B4-01 — rule-based reading order on OmniDocBench v1.5 (GT blocks given)

Macro means over pages. τ = Kendall tau (higher is better); NED = normalised edit distance (lower is better);
exact = share of pages whose order is fully right. `content` and `text` use the E-B4-03 metric code;
`official` is the OmniDocBench v1.5 toolkit's Read Order Edit computed on the GT blocks (oracle match).

## Overall

| Rule | content τ | content NED | content exact | text τ | text NED | text exact | official Read-Order Edit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| naive | 0.784 | 0.335 | 0.455 | 0.763 | 0.324 | 0.523 | 0.284 |
| xycut | 0.926 | 0.130 | 0.634 | 0.911 | 0.132 | 0.682 | 0.119 |
| columns | 0.910 | 0.170 | 0.628 | 0.928 | 0.123 | 0.754 | 0.111 |

Pages scored: content 1305 (≥ 2 blocks; 50 with fewer), text 1209 (146 with fewer), official 1290 (≥ 1 unit).
Pooled (micro) τ, content view: naive 0.569, xycut 0.873, columns 0.707.

## By data_source

| data_source | pages | naive content τ | xycut content τ | columns content τ | naive content NED | xycut content NED | columns content NED | naive official Edit | xycut official Edit | columns official Edit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PPT2PDF | 241 | 0.915 | 0.976 | 0.964 | 0.099 | 0.040 | 0.054 | 0.026 | 0.013 | 0.015 |
| exam_paper | 184 | 0.686 | 0.830 | 0.883 | 0.500 | 0.281 | 0.219 | 0.464 | 0.316 | 0.184 |
| book | 176 | 0.886 | 0.965 | 0.956 | 0.177 | 0.057 | 0.102 | 0.152 | 0.050 | 0.031 |
| newspaper | 151 | 0.499 | 0.894 | 0.791 | 0.862 | 0.229 | 0.462 | 0.822 | 0.232 | 0.395 |
| magazine | 139 | 0.688 | 0.881 | 0.848 | 0.485 | 0.206 | 0.244 | 0.361 | 0.153 | 0.129 |
| colorful_textbook | 138 | 0.871 | 0.953 | 0.897 | 0.213 | 0.095 | 0.183 | 0.169 | 0.091 | 0.137 |
| academic_literature | 129 | 0.702 | 0.917 | 0.925 | 0.435 | 0.123 | 0.138 | 0.405 | 0.109 | 0.024 |
| note | 116 | 0.953 | 0.974 | 0.984 | 0.032 | 0.021 | 0.024 | 0.020 | 0.011 | 0.023 |
| research_report | 81 | 0.909 | 0.966 | 0.960 | 0.118 | 0.070 | 0.058 | 0.071 | 0.041 | 0.007 |

## By layout

| layout | pages | naive content τ | xycut content τ | columns content τ | naive content NED | xycut content NED | columns content NED | naive official Edit | xycut official Edit | columns official Edit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| single_column | 668 | 0.956 | 0.986 | 0.970 | 0.053 | 0.020 | 0.054 | 0.017 | 0.007 | 0.021 |
| other_layout | 311 | 0.681 | 0.906 | 0.813 | 0.578 | 0.199 | 0.381 | 0.510 | 0.169 | 0.276 |
| double_column | 171 | 0.549 | 0.795 | 0.945 | 0.630 | 0.315 | 0.099 | 0.559 | 0.339 | 0.049 |
| 1andmore_column | 153 | 0.706 | 0.865 | 0.813 | 0.491 | 0.235 | 0.324 | 0.441 | 0.232 | 0.229 |
| three_column | 52 | 0.364 | 0.930 | 0.952 | 0.803 | 0.102 | 0.072 | 0.740 | 0.107 | 0.057 |

## By language

| language | pages | naive content τ | xycut content τ | columns content τ | naive content NED | xycut content NED | columns content NED | naive official Edit | xycut official Edit | columns official Edit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| simplified_chinese | 632 | 0.820 | 0.924 | 0.896 | 0.299 | 0.143 | 0.195 | 0.244 | 0.123 | 0.139 |
| english | 628 | 0.737 | 0.923 | 0.916 | 0.394 | 0.127 | 0.156 | 0.344 | 0.124 | 0.091 |
| en_ch_mixed | 95 | 0.866 | 0.955 | 0.959 | 0.175 | 0.058 | 0.094 | 0.135 | 0.060 | 0.065 |

## Text view by data_source (E-B4-03 metrics on the toolkit's block set)

| data_source | naive text τ | xycut text τ | columns text τ | naive text NED | xycut text NED | columns text NED |
| --- | --- | --- | --- | --- | --- | --- |
| PPT2PDF | 0.967 | 0.986 | 0.983 | 0.030 | 0.015 | 0.017 |
| exam_paper | 0.693 | 0.790 | 0.892 | 0.476 | 0.329 | 0.189 |
| book | 0.837 | 0.953 | 0.977 | 0.190 | 0.059 | 0.036 |
| newspaper | 0.487 | 0.872 | 0.808 | 0.855 | 0.228 | 0.407 |
| magazine | 0.682 | 0.873 | 0.889 | 0.413 | 0.168 | 0.152 |
| colorful_textbook | 0.872 | 0.943 | 0.895 | 0.184 | 0.100 | 0.149 |
| academic_literature | 0.524 | 0.890 | 0.987 | 0.495 | 0.134 | 0.027 |
| note | 0.959 | 0.979 | 0.978 | 0.022 | 0.012 | 0.027 |
| research_report | 0.922 | 0.969 | 0.998 | 0.081 | 0.048 | 0.007 |
