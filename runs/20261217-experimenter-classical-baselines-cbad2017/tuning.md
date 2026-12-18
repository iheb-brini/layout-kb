# E-B3-01 parameter choice on cBAD 2017 train pages (every 3rd page: 72 Track A, 90 Track B)

cBAD F (Transkribus BaseLineEvaluationScheme v0.1.3, dynamic tolerance). The chosen setting per
method is the one with the highest mean F over the three columns (marked **).

| variant | method | params | A, regions F | A, page F | B, page F | mean F |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| docstrum_ft2 | docstrum | `{"f_t": 2.0}` | 0.4073 | 0.3560 | 0.3526 | 0.3720 |
| docstrum_ft3 | docstrum | `{"f_t": 3.0}` | 0.4759 | 0.4118 | 0.3845 | 0.4241 |
| docstrum_ft4 | docstrum | `{"f_t": 4.0}` | 0.4923 | 0.4285 | 0.3982 | 0.4397 |
| docstrum_ft6 | docstrum | `{"f_t": 6.0}` | 0.5045 | 0.4420 | 0.3938 | 0.4468 |
| **docstrum_ft8** | docstrum | `{"f_t": 8.0}` | 0.5068 | 0.4449 | 0.3961 | **0.4493** |
| docstrum_k12_ft4 | docstrum | `{"k": 12, "f_t": 4.0}` | 0.3537 | 0.2517 | 0.3220 | 0.3091 |
| docstrum_k8_ft3 | docstrum | `{"k": 8, "f_t": 3.0}` | 0.4969 | 0.4262 | 0.3956 | 0.4396 |
| docstrum_k8_ft4 | docstrum | `{"k": 8, "f_t": 4.0}` | 0.4984 | 0.4086 | 0.3896 | 0.4322 |
| pp_gap16 | pp | `{"gap_h": 16.0}` | 0.8216 | 0.6504 | 0.4507 | 0.6409 |
| pp_gap2 | pp | `{"gap_h": 2.0}` | 0.6873 | 0.5772 | 0.4853 | 0.5833 |
| pp_gap32 | pp | `{"gap_h": 32.0}` | 0.8286 | 0.6480 | 0.4265 | 0.6344 |
| pp_gap4 | pp | `{"gap_h": 4.0}` | 0.7595 | 0.6217 | 0.5022 | 0.6278 |
| **pp_gap8** | pp | `{"gap_h": 8.0}` | 0.8032 | 0.6443 | 0.4824 | **0.6433** |
| rlsa_c1 | rlsa | `{"c_h": 1.0}` | 0.4449 | 0.3781 | 0.3866 | 0.4032 |
| rlsa_c2 | rlsa | `{"c_h": 2.0}` | 0.5513 | 0.4494 | 0.4111 | 0.4706 |
| **rlsa_c3** | rlsa | `{"c_h": 3.0}` | 0.5875 | 0.4647 | 0.4161 | **0.4894** |
| rlsa_c5 | rlsa | `{"c_h": 5.0}` | 0.5924 | 0.4427 | 0.3994 | 0.4782 |
| rlsa_c8 | rlsa | `{"c_h": 8.0}` | 0.5858 | 0.4114 | 0.3632 | 0.4535 |
