# E-B5-01 structure: released TATR v1.0 on PubTables-1M test (93834 tables)

Structure-object AP/AR: all 93834 tables. GriTS / AccCon / AdjCon: 20000 tables (random subset, seed 0).

| Metric | Reproduced | Paper (arXiv 2110.00061v3 (CVPR 2022)) | README (released weights) |
| --- | --- | --- | --- |
| AP (structure objects) | 0.902 | 0.912 | 0.902 |
| AP50 (structure objects) | 0.970 | 0.971 | 0.970 |
| AP75 (structure objects) | 0.941 | 0.948 | 0.941 |
| AR (structure objects) | 0.935 | 0.942 | 0.935 |

| Tables | Metric | Reproduced | Paper Table 4 (DETR, canonical) | README |
| --- | --- | --- | --- | --- |
| simple (9480) | AccCon | 0.9535 | 0.9468 | -- |
| simple (9480) | GriTS_Top | 0.9949 | 0.9949 | -- |
| simple (9480) | GriTS_Con | 0.9939 | 0.9938 | -- |
| simple (9480) | GriTS_Loc | 0.9922 | 0.9922 | -- |
| simple (9480) | AdjCon (DAR, blanks ignored) | 0.9895 | 0.9893 | -- |
| simple (9480) | AdjCon (DAR with blanks) | 0.9886 | -- | -- |
| complex (10520) | AccCon | 0.7163 | 0.6944 | -- |
| complex (10520) | GriTS_Top | 0.9765 | 0.9752 | -- |
| complex (10520) | GriTS_Con | 0.9778 | 0.9763 | -- |
| complex (10520) | GriTS_Loc | 0.9675 | 0.9654 | -- |
| complex (10520) | AdjCon (DAR, blanks ignored) | 0.9691 | 0.9667 | -- |
| complex (10520) | AdjCon (DAR with blanks) | 0.9637 | -- | -- |
| all (20000) | AccCon | 0.8287 | 0.8138 | 0.8243 |
| all (20000) | GriTS_Top | 0.9853 | 0.9845 | 0.9849 |
| all (20000) | GriTS_Con | 0.9854 | 0.9846 | 0.9850 |
| all (20000) | GriTS_Loc | 0.9792 | 0.9781 | 0.9786 |
| all (20000) | AdjCon (DAR, blanks ignored) | 0.9788 | 0.9774 | -- |
| all (20000) | AdjCon (DAR with blanks) | 0.9755 | -- | -- |
