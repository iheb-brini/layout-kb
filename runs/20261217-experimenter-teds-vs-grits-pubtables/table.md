# E-B5-02: TEDS vs GriTS per table, E-B5-01 structure predictions (20000 PubTables-1M test tables)

| Tables | n | TEDS | TEDS-Struct | GriTS_Top | GriTS_Con | GriTS_Loc | AccCon |
| --- | --- | --- | --- | --- | --- | --- | --- |
| simple | 9480 | 0.9909 | 0.9923 | 0.9949 | 0.9939 | 0.9922 | 0.9535 |
| complex | 10520 | 0.9648 | 0.9676 | 0.9765 | 0.9778 | 0.9675 | 0.7163 |
| all | 20000 | 0.9772 | 0.9793 | 0.9853 | 0.9854 | 0.9792 | 0.8287 |

| Pair | Tables | Spearman | Kendall tau-b | Pearson | Spearman / Kendall without tables perfect on both |
| --- | --- | --- | --- | --- | --- |
| teds vs grits_con | all (20000) | 0.971 [0.967, 0.975] | 0.950 | 0.954 | 0.880 / 0.737 (n=3611) |
| teds vs grits_con | simple (9480) | 0.918 | 0.913 | 0.956 | 0.797 / 0.673 (n=521) |
| teds vs grits_con | complex (10520) | 0.979 | 0.943 | 0.954 | 0.902 / 0.754 (n=3090) |
| teds_struct vs grits_top | all (20000) | 0.976 [0.972, 0.979] | 0.956 | 0.961 | 0.893 / 0.752 (n=3550) |
| teds_struct vs grits_top | simple (9480) | 0.914 | 0.909 | 0.960 | 0.788 / 0.671 (n=483) |
| teds_struct vs grits_top | complex (10520) | 0.985 | 0.952 | 0.960 | 0.921 / 0.775 (n=3067) |
| teds vs grits_top | all (20000) | 0.968 | 0.947 | 0.956 | 0.882 / 0.737 (n=3611) |
| teds vs grits_top | simple (9480) | 0.881 | 0.874 | 0.946 | 0.769 / 0.633 (n=521) |
| teds vs grits_top | complex (10520) | 0.982 | 0.947 | 0.959 | 0.919 / 0.769 (n=3090) |
| teds_struct vs grits_con | all (20000) | 0.961 | 0.936 | 0.931 | 0.835 / 0.685 (n=3611) |
| teds_struct vs grits_con | simple (9480) | 0.870 | 0.864 | 0.921 | 0.687 / 0.568 (n=521) |
| teds_struct vs grits_con | complex (10520) | 0.974 | 0.932 | 0.937 | 0.872 / 0.713 (n=3090) |
| teds vs grits_loc | all (20000) | 0.950 | 0.920 | 0.937 | 0.841 / 0.686 (n=3833) |
| teds vs grits_loc | simple (9480) | 0.919 | 0.911 | 0.947 | 0.746 / 0.594 (n=521) |
| teds vs grits_loc | complex (10520) | 0.958 | 0.907 | 0.930 | 0.870 / 0.712 (n=3312) |
| teds_struct vs grits_loc | all (20000) | 0.940 | 0.908 | 0.916 | 0.803 / 0.647 (n=3832) |
| teds_struct vs grits_loc | simple (9480) | 0.873 | 0.865 | 0.911 | 0.633 / 0.498 (n=520) |
| teds_struct vs grits_loc | complex (10520) | 0.953 | 0.898 | 0.915 | 0.845 / 0.682 (n=3312) |
| teds vs teds_struct | all (20000) | 0.992 | 0.985 | 0.987 | 0.972 / 0.922 (n=3611) |
| teds vs teds_struct | simple (9480) | 0.963 | 0.960 | 0.981 | 0.929 / 0.862 (n=521) |
| teds vs teds_struct | complex (10520) | 0.996 | 0.986 | 0.989 | 0.981 / 0.935 (n=3090) |
| grits_top vs grits_con | all (20000) | 0.983 | 0.965 | 0.957 | 0.907 / 0.785 (n=3467) |
| grits_top vs grits_con | simple (9480) | 0.953 | 0.949 | 0.950 | 0.855 / 0.761 (n=443) |
| grits_top vs grits_con | complex (10520) | 0.987 | 0.956 | 0.964 | 0.919 / 0.793 (n=3024) |

| Error type (predicted grid shape vs GT) | n | TEDS | GriTS_Con | TEDS-Struct | GriTS_Top |
| --- | --- | --- | --- | --- | --- |
| rows_only | 922 | 0.8103 | 0.8695 | 0.8406 | 0.8790 |
| cols_only | 170 | 0.8046 | 0.8640 | 0.8247 | 0.8670 |
| rows_and_cols | 30 | 0.7029 | 0.7883 | 0.7631 | 0.8216 |
| same_shape | 18878 | 0.9873 | 0.9925 | 0.9878 | 0.9918 |
| same_shape_header_rows_differ | 414 | 0.8289 | 0.9267 | 0.8353 | 0.9198 |
| same_shape_same_header_rows | 18464 | 0.9909 | 0.9940 | 0.9912 | 0.9934 |
| exactly_one_row_off: mean loss (1 - score) | 621 | 0.1111 | 0.0703 | 0.0950 | 0.0678 |
| exactly_one_col_off: mean loss (1 - score) | 151 | 0.1773 | 0.1211 | 0.1627 | 0.1220 |

Largest disagreements (table id, no content):

| Case | Table id | TEDS | GriTS_Con | TEDS-Struct | GriTS_Top | GT rows x cols | Pred rows x cols | GT cells | Pred cells | GT spanning | Header rows GT / pred |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| teds_much_lower_than_grits_con | PMC6111317_table_0 | 0.250 | 0.676 | 0.250 | 0.625 | 2x4 | 2x4 | 5 | 8 | 3 | 2 / 1 |
| teds_much_lower_than_grits_con | PMC3485977_table_0 | 0.293 | 0.692 | 0.348 | 0.471 | 9x10 | 5x10 | 55 | 50 | 35 | 1 / 1 |
| teds_much_lower_than_grits_con | PMC5767242_table_1 | 0.393 | 0.761 | 0.464 | 0.673 | 4x7 | 4x7 | 15 | 22 | 6 | 3 / 2 |
| teds_much_lower_than_grits_con | PMC2878316_table_1 | 0.394 | 0.752 | 0.545 | 0.733 | 5x6 | 5x6 | 24 | 26 | 6 | 2 / 1 |
| teds_much_higher_than_grits_con | PMC5087559_table_0 | 0.563 | 0.337 | 1.000 | 1.000 | 5x2 | 5x2 | 10 | 10 | 0 | 1 / 1 |
| teds_much_higher_than_grits_con | PMC5000712_table_0 | 0.969 | 0.765 | 0.985 | 1.000 | 17x4 | 17x4 | 45 | 46 | 9 | 1 / 1 |
| teds_much_higher_than_grits_con | PMC6242369_table_1 | 0.983 | 0.785 | 0.983 | 0.978 | 43x4 | 43x4 | 132 | 134 | 2 | 1 / 1 |
| teds_much_higher_than_grits_con | PMC4737242_table_0 | 0.775 | 0.588 | 1.000 | 1.000 | 2x2 | 2x2 | 4 | 4 | 0 | 1 / 1 |
| teds_struct_much_lower_than_grits_top | PMC6111317_table_0 | 0.250 | 0.676 | 0.250 | 0.625 | 2x4 | 2x4 | 5 | 8 | 3 | 2 / 1 |
| teds_struct_much_lower_than_grits_top | PMC3231896_table_1 | 0.457 | 0.715 | 0.457 | 0.808 | 5x8 | 5x8 | 20 | 28 | 10 | 3 / 2 |
| teds_struct_much_lower_than_grits_top | PMC1919390_table_2 | 0.412 | 0.764 | 0.412 | 0.750 | 3x4 | 3x4 | 9 | 12 | 3 | 2 / 1 |
| teds_struct_much_lower_than_grits_top | PMC1351197_table_4 | 0.213 | 0.556 | 0.213 | 0.526 | 5x16 | 6x16 | 33 | 81 | 17 | 4 / 2 |
| teds_struct_much_higher_than_grits_top | PMC4652684_table_2 | 0.230 | 0.401 | 0.471 | 0.257 | 14x8 | 4x8 | 52 | 32 | 18 | 1 / 1 |
| teds_struct_much_higher_than_grits_top | PMC3388474_table_0 | 0.929 | 0.821 | 0.929 | 0.780 | 23x2 | 23x2 | 31 | 29 | 6 | 1 / 1 |
| teds_struct_much_higher_than_grits_top | PMC1352358_table_0 | 0.495 | 0.379 | 0.495 | 0.365 | 22x4 | 22x4 | 37 | 72 | 3 | 18 / 0 |
| teds_struct_much_higher_than_grits_top | PMC3172645_table_0 | 0.211 | 0.162 | 0.211 | 0.111 | 9x3 | 9x3 | 3 | 27 | 3 | 9 / 1 |
