# E-B5-01 structure: released TATR v1.0 on PubTables-1M test (200 tables, SMOKE)

| Metric | Reproduced | Paper (arXiv 2110.00061v3 (CVPR 2022)) | README (released weights) |
| --- | --- | --- | --- |
| AP (structure objects) | 0.911 | 0.912 | 0.902 |
| AP50 (structure objects) | 0.976 | 0.971 | 0.970 |
| AP75 (structure objects) | 0.950 | 0.948 | 0.941 |
| AR (structure objects) | 0.940 | 0.942 | 0.935 |

| Tables | Metric | Reproduced | Paper Table 4 (DETR, canonical) | README |
| --- | --- | --- | --- | --- |
| simple (88) | AccCon | 0.9773 | 0.9468 | -- |
| simple (88) | GriTS_Top | 0.9989 | 0.9949 | -- |
| simple (88) | GriTS_Con | 0.9991 | 0.9938 | -- |
| simple (88) | GriTS_Loc | 0.9979 | 0.9922 | -- |
| simple (88) | AdjCon (DAR, blanks ignored) | 0.9983 | 0.9893 | -- |
| simple (88) | AdjCon (DAR with blanks) | 0.9977 | -- | -- |
| complex (112) | AccCon | 0.7232 | 0.6944 | -- |
| complex (112) | GriTS_Top | 0.9782 | 0.9752 | -- |
| complex (112) | GriTS_Con | 0.9785 | 0.9763 | -- |
| complex (112) | GriTS_Loc | 0.9699 | 0.9654 | -- |
| complex (112) | AdjCon (DAR, blanks ignored) | 0.9675 | 0.9667 | -- |
| complex (112) | AdjCon (DAR with blanks) | 0.9650 | -- | -- |
| all (200) | AccCon | 0.8350 | 0.8138 | 0.8243 |
| all (200) | GriTS_Top | 0.9873 | 0.9845 | 0.9849 |
| all (200) | GriTS_Con | 0.9875 | 0.9846 | 0.9850 |
| all (200) | GriTS_Loc | 0.9822 | 0.9781 | 0.9786 |
| all (200) | AdjCon (DAR, blanks ignored) | 0.9810 | 0.9774 | -- |
| all (200) | AdjCon (DAR with blanks) | 0.9794 | -- | -- |
