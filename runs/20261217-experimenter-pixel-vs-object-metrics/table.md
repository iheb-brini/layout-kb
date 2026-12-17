# E-B3-04 — pixel-level vs object-level rankings

Kendall tau-b and Spearman rho between the method rankings under a pixel metric and an object metric, per dataset. `configs` = method x training size (few-shot seeds averaged), `runs` = every run, `configs+zero-shot` adds E-B3-06's zero-shot models (oracle left out). Discordant = pairs the two views order differently (ties skipped).

## Rank agreement

| dataset | task | items | pixel metric | object metric | n | tau-b | rho | discordant | top-1 pixel | top-1 object |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| arams | lines | runs | pix_poly_iou | obj_cbad_f_poly | 27 | 0.368 | 0.426 | 111/351 | unet-k3-s2 | kraken-ft-k1-s1 |
| arams | lines | runs | pix_poly_iou | obj_liu | 27 | 0.366 | 0.447 | 89/296 | unet-k3-s2 | kraken-ft-k1-s1 |
| arams | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | 27 | 0.920 | 0.987 | 14/351 | kraken-ft-k1-s1 | kraken-ft-k1-s1 |
| arams | lines | configs | pix_poly_iou | obj_cbad_f_poly | 9 | 0.222 | 0.200 | 14/36 | kraken-ft-k1 | kraken-ft-k1 |
| arams | lines | configs | pix_poly_iou | obj_liu | 9 | 0.366 | 0.452 | 11/35 | kraken-ft-k1 | kraken-ft-k1 |
| arams | lines | configs | pix_bl_cov_f_all | obj_cbad_f_all | 9 | 1.000 | 1.000 | 0/36 | kraken-ft-k1 | kraken-ft-k1 |
| arams | lines | configs+zero-shot | pix_poly_iou | obj_cbad_f_poly | 14 | 0.516 | 0.675 | 22/91 | zs-surya | zs-paddle |
| arams | lines | configs+zero-shot | pix_poly_iou | obj_liu | 14 | 0.641 | 0.794 | 16/90 | zs-surya | zs-paddle-quad |
| arams | lines | configs+zero-shot | pix_bl_cov_f_all | obj_cbad_f_all | 14 | 0.956 | 0.991 | 2/91 | zs-paddle | zs-paddle |
| badam | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | 27 | 0.806 | 0.934 | 34/351 | kraken-ft-k5-s1 | kraken-ft-k5-s1 |
| badam | lines | configs | pix_bl_cov_f_all | obj_cbad_f_all | 9 | 0.944 | 0.983 | 1/36 | kraken-ft-k3 | kraken-ft-k3 |
| badam | lines | configs+zero-shot | pix_bl_cov_f_all | obj_cbad_f_all | 14 | 0.780 | 0.916 | 10/91 | zs-paddle | zs-kraken |
| diva-cb55 | lines | runs | pix_poly_iou | obj_cbad_f_all | 6 | -0.067 | -0.143 | 8/15 | kraken-n3-s2 | kraken-n10-s0 |
| diva-cb55 | lines | runs | pix_poly_iou | obj_liu | 6 | nan | nan | 0/0 | kraken-n3-s2 | kraken-n10-s0 |
| diva-cb55 | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | 6 | 0.867 | 0.943 | 1/15 | kraken-n10-s0 | kraken-n10-s0 |
| diva-cb55 | lines | configs | pix_poly_iou | obj_cbad_f_all | 4 | -0.333 | -0.400 | 4/6 | kraken0-n0 | kraken-n10 |
| diva-cb55 | lines | configs | pix_poly_iou | obj_liu | 4 | nan | nan | 0/0 | kraken0-n0 | kraken-n10 |
| diva-cb55 | lines | configs | pix_bl_cov_f_all | obj_cbad_f_all | 4 | 1.000 | 1.000 | 0/6 | kraken-n10 | kraken-n10 |
| diva-cb55 | regions | runs | pix_official_mean_iu | obj_region_f1@0.5 | 10 | 0.822 | 0.927 | 4/45 | unet-nall-s0 | unet-nall-s0 |
| diva-cb55 | regions | runs | pix_fg_iou | obj_region_f1@0.5 | 10 | 0.822 | 0.927 | 4/45 | unet-nall-s0 | unet-nall-s0 |
| diva-cb55 | regions | runs | pix_official_mean_iu | obj_region_f1@0.75 | 10 | 0.731 | 0.873 | 3/35 | unet-nall-s0 | unet-nall-s0 |
| diva-cb55 | regions | configs | pix_official_mean_iu | obj_region_f1@0.5 | 6 | 1.000 | 1.000 | 0/15 | unet-nall | unet-nall |
| diva-cb55 | regions | configs | pix_fg_iou | obj_region_f1@0.5 | 6 | 1.000 | 1.000 | 0/15 | unet-nall | unet-nall |
| diva-cb55 | regions | configs | pix_official_mean_iu | obj_region_f1@0.75 | 6 | 0.894 | 0.941 | 0/12 | unet-nall | unet-nall |
| diva-csg18 | lines | runs | pix_poly_iou | obj_cbad_f_all | 6 | 0.200 | 0.314 | 6/15 | kraken-n3-s2 | kraken-n10-s0 |
| diva-csg18 | lines | runs | pix_poly_iou | obj_liu | 6 | nan | nan | 0/0 | kraken-n3-s2 | kraken-n10-s0 |
| diva-csg18 | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | 6 | 0.867 | 0.943 | 1/15 | kraken-n10-s0 | kraken-n10-s0 |
| diva-csg18 | lines | configs | pix_poly_iou | obj_cbad_f_all | 4 | 0.667 | 0.800 | 1/6 | kraken-nall | kraken-n10 |
| diva-csg18 | lines | configs | pix_poly_iou | obj_liu | 4 | nan | nan | 0/0 | kraken-nall | kraken-n10 |
| diva-csg18 | lines | configs | pix_bl_cov_f_all | obj_cbad_f_all | 4 | 1.000 | 1.000 | 0/6 | kraken-n10 | kraken-n10 |
| diva-csg18 | regions | runs | pix_official_mean_iu | obj_region_f1@0.5 | 10 | 0.644 | 0.782 | 8/45 | unet-n10-s0 | unet-nall-s0 |
| diva-csg18 | regions | runs | pix_fg_iou | obj_region_f1@0.5 | 10 | 0.556 | 0.758 | 10/45 | unet-n10-s0 | unet-nall-s0 |
| diva-csg18 | regions | runs | pix_official_mean_iu | obj_region_f1@0.75 | 10 | 0.556 | 0.758 | 10/45 | unet-n10-s0 | unet-nall-s0 |
| diva-csg18 | regions | configs | pix_official_mean_iu | obj_region_f1@0.5 | 6 | 0.867 | 0.943 | 1/15 | unet-n10 | unet-nall |
| diva-csg18 | regions | configs | pix_fg_iou | obj_region_f1@0.5 | 6 | 0.600 | 0.771 | 3/15 | unet-n10 | unet-nall |
| diva-csg18 | regions | configs | pix_official_mean_iu | obj_region_f1@0.75 | 6 | 0.733 | 0.886 | 2/15 | unet-n10 | unet-nall |
| diva-csg863 | lines | runs | pix_poly_iou | obj_cbad_f_all | 6 | 0.600 | 0.657 | 3/15 | kraken-nall-s0 | kraken-nall-s0 |
| diva-csg863 | lines | runs | pix_poly_iou | obj_liu | 6 | nan | nan | 0/0 | kraken-nall-s0 | kraken-n10-s0 |
| diva-csg863 | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | 6 | 0.467 | 0.600 | 4/15 | kraken-nall-s0 | kraken-nall-s0 |
| diva-csg863 | lines | configs | pix_poly_iou | obj_cbad_f_all | 4 | 1.000 | 1.000 | 0/6 | kraken-nall | kraken-nall |
| diva-csg863 | lines | configs | pix_poly_iou | obj_liu | 4 | nan | nan | 0/0 | kraken-nall | kraken-n10 |
| diva-csg863 | lines | configs | pix_bl_cov_f_all | obj_cbad_f_all | 4 | 0.667 | 0.800 | 1/6 | kraken-nall | kraken-nall |
| diva-csg863 | regions | runs | pix_official_mean_iu | obj_region_f1@0.5 | 10 | 0.689 | 0.842 | 7/45 | unet-nall-s0 | unet-nall-s0 |
| diva-csg863 | regions | runs | pix_fg_iou | obj_region_f1@0.5 | 10 | 0.689 | 0.842 | 7/45 | unet-nall-s0 | unet-nall-s0 |
| diva-csg863 | regions | runs | pix_official_mean_iu | obj_region_f1@0.75 | 10 | 0.883 | 0.957 | 1/39 | unet-nall-s0 | unet-nall-s0 |
| diva-csg863 | regions | configs | pix_official_mean_iu | obj_region_f1@0.5 | 6 | 0.867 | 0.943 | 1/15 | unet-nall | unet-nall |
| diva-csg863 | regions | configs | pix_fg_iou | obj_region_f1@0.5 | 6 | 0.867 | 0.943 | 1/15 | unet-nall | unet-nall |
| diva-csg863 | regions | configs | pix_official_mean_iu | obj_region_f1@0.75 | 6 | 0.690 | 0.812 | 2/14 | unet-nall | unet-nall |
| muharaf | lines | runs | pix_poly_iou | obj_cbad_f_poly | 27 | -0.066 | -0.153 | 187/351 | unet-k5-s2 | kraken-ft-k5-s0 |
| muharaf | lines | runs | pix_poly_iou | obj_liu | 27 | 0.504 | 0.661 | 87/351 | unet-k5-s2 | unet-k5-s1 |
| muharaf | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | 27 | 0.926 | 0.987 | 13/351 | kraken-ft-k1-s0 | kraken-ft-k5-s0 |
| muharaf | lines | configs | pix_poly_iou | obj_cbad_f_poly | 9 | 0.056 | -0.050 | 17/36 | unet-k5 | kraken-ft-k1 |
| muharaf | lines | configs | pix_poly_iou | obj_liu | 9 | 0.389 | 0.500 | 11/36 | unet-k5 | unet-k5 |
| muharaf | lines | configs | pix_bl_cov_f_all | obj_cbad_f_all | 9 | 0.944 | 0.983 | 1/36 | kraken-ft-k1 | kraken-ft-k1 |
| muharaf | lines | configs+zero-shot | pix_poly_iou | obj_cbad_f_poly | 14 | -0.077 | -0.169 | 49/91 | unet-k5 | kraken-ft-k1 |
| muharaf | lines | configs+zero-shot | pix_poly_iou | obj_liu | 14 | 0.516 | 0.719 | 22/91 | unet-k5 | zs-surya |
| muharaf | lines | configs+zero-shot | pix_bl_cov_f_all | obj_cbad_f_all | 14 | 0.890 | 0.965 | 5/91 | kraken-ft-k1 | kraken-ft-k1 |
| vml-ahte | lines | runs | pix_poly_iou | obj_cbad_f_poly | 27 | 0.140 | -0.015 | 151/351 | unetpp-cc-k5-s2 | kraken-ft-k1-s1 |
| vml-ahte | lines | runs | pix_poly_iou | obj_liu | 27 | 0.903 | 0.976 | 17/351 | unetpp-cc-k5-s2 | unetpp-cc-k5-s2 |
| vml-ahte | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | 27 | 0.863 | 0.953 | 24/351 | kraken-ft-k3-s2 | kraken-ft-k1-s1 |
| vml-ahte | lines | configs | pix_poly_iou | obj_cbad_f_poly | 9 | 0.000 | -0.350 | 18/36 | unetpp-cc-k5 | kraken-ft-k5 |
| vml-ahte | lines | configs | pix_poly_iou | obj_liu | 9 | 0.944 | 0.983 | 1/36 | unetpp-cc-k5 | unetpp-cc-k5 |
| vml-ahte | lines | configs | pix_bl_cov_f_all | obj_cbad_f_all | 9 | 1.000 | 1.000 | 0/36 | kraken-ft-k5 | kraken-ft-k5 |
| vml-ahte | lines | configs+zero-shot | pix_poly_iou | obj_cbad_f_poly | 14 | -0.209 | -0.398 | 55/91 | unetpp-cc-k5 | zs-paddle-quad |
| vml-ahte | lines | configs+zero-shot | pix_poly_iou | obj_liu | 14 | 0.780 | 0.829 | 10/91 | unetpp-cc-k5 | unetpp-cc-k5 |
| vml-ahte | lines | configs+zero-shot | pix_bl_cov_f_all | obj_cbad_f_all | 14 | 0.736 | 0.864 | 12/91 | kraken-ft-k5 | zs-paddle-quad |

## Scores per configuration (mean over seeds)

### arams — lines

| config | n | pix_poly_iou | obj_cbad_f_poly | obj_liu | pix_bl_cov_f_all | obj_cbad_f_all | merges_per_100_gt | splits_per_100_gt | pred_per_gt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| zs-surya | 1 | 0.880 | 0.896 | 0.831 | 0.794 | 0.872 | 0.997 | 0.272 | 1.035 |
| zs-kraken | 1 | 0.871 | 0.889 | 0.817 | 0.831 | 0.855 | 0.000 | 4.533 | 1.121 |
| zs-paddle-quad | 1 | 0.854 | 0.915 | 0.863 | 0.884 | 0.889 | 0.000 | 1.088 | 1.059 |
| zs-paddle | 1 | 0.796 | 0.921 | 0.612 | 0.921 | 0.897 | 0.000 | 1.904 | 1.089 |
| kraken-ft-k1 | 3 | 0.757 | 0.807 | 0.599 | 0.789 | 0.786 | 0.000 | 11.907 | 1.149 |
| unetpp-cc-k3 | 3 | 0.744 | 0.183 | 0.002 | 0.169 | 0.189 | 7.676 | 4.110 | 0.412 |
| unetpp-cc-k5 | 3 | 0.671 | 0.118 | 0.001 | 0.108 | 0.120 | 5.893 | 0.756 | 0.300 |
| zs-docufcn | 1 | 0.629 | 0.821 | 0.187 | 0.781 | 0.808 | 2.992 | 2.901 | 1.053 |
| kraken-ft-k5 | 3 | 0.626 | 0.669 | 0.304 | 0.690 | 0.629 | 0.000 | 32.940 | 1.532 |
| kraken-ft-k3 | 3 | 0.511 | 0.608 | 0.139 | 0.669 | 0.597 | 0.000 | 30.100 | 1.293 |
| unetpp-cc-k1 | 3 | 0.505 | 0.357 | 0.000 | 0.306 | 0.346 | 3.596 | 1.179 | 0.605 |
| unet-k3 | 3 | 0.486 | 0.134 | 0.002 | 0.110 | 0.146 | 4.201 | 1.541 | 0.253 |
| unet-k1 | 3 | 0.275 | 0.370 | 0.000 | 0.316 | 0.356 | 1.360 | 5.591 | 0.660 |
| unet-k5 | 3 | 0.232 | 0.256 | 0.003 | 0.225 | 0.250 | 2.659 | 16.108 | 0.698 |

### badam — lines

| config | n | pix_poly_iou | obj_cbad_f_poly | obj_liu | pix_bl_cov_f_all | obj_cbad_f_all | merges_per_100_gt | splits_per_100_gt | pred_per_gt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kraken-ft-k1 | 3 | — | — | — | 0.901 | 0.694 | — | — | 1.134 |
| kraken-ft-k3 | 3 | — | — | — | 0.915 | 0.703 | — | — | 1.291 |
| kraken-ft-k5 | 3 | — | — | — | 0.845 | 0.672 | — | — | 1.102 |
| unet-k1 | 3 | — | — | — | 0.557 | 0.478 | — | — | 0.708 |
| unet-k3 | 3 | — | — | — | 0.797 | 0.677 | — | — | 0.810 |
| unet-k5 | 3 | — | — | — | 0.720 | 0.628 | — | — | 0.683 |
| unetpp-cc-k1 | 3 | — | — | — | 0.400 | 0.376 | — | — | 0.656 |
| unetpp-cc-k3 | 3 | — | — | — | 0.707 | 0.601 | — | — | 0.851 |
| unetpp-cc-k5 | 3 | — | — | — | 0.743 | 0.643 | — | — | 0.841 |
| zs-docufcn | 1 | — | — | — | 0.808 | 0.634 | — | — | 1.145 |
| zs-kraken | 1 | — | — | — | 0.901 | 0.735 | — | — | 0.869 |
| zs-paddle | 1 | — | — | — | 0.928 | 0.690 | — | — | 1.351 |
| zs-paddle-quad | 1 | — | — | — | 0.869 | 0.682 | — | — | 1.175 |
| zs-surya | 1 | — | — | — | 0.806 | 0.654 | — | — | 0.803 |

### diva-cb55 — lines

| config | n | pix_poly_iou | obj_cbad_f_all | obj_liu | pix_bl_cov_f_all | merges_per_100_gt | splits_per_100_gt | pred_per_gt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kraken0-n0 | 1 | 0.426 | 0.970 | 0.000 | 0.968 | 0.000 | 0.000 | 1.020 |
| kraken-nall | 1 | 0.426 | 0.991 | 0.000 | 0.994 | 0.000 | 0.000 | 0.997 |
| kraken-n10 | 1 | 0.422 | 0.995 | 0.000 | 0.999 | 0.000 | 0.000 | 1.010 |
| kraken-n3 | 3 | 0.417 | 0.979 | 0.000 | 0.993 | 0.000 | 0.111 | 1.024 |

### diva-cb55 — regions

| config | n | pix_official_mean_iu | obj_region_f1@0.5 | pix_fg_iou | obj_region_f1@0.75 | merges_per_100_gt | splits_per_100_gt | pred_per_gt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| unet-nall | 1 | 0.950 | 0.566 | 0.939 | 0.451 | 13.805 | 13.131 | 1.310 |
| unet-n10 | 1 | 0.949 | 0.527 | 0.939 | 0.385 | 11.953 | 16.498 | 1.498 |
| unet-n3 | 3 | 0.937 | 0.475 | 0.922 | 0.334 | 12.795 | 19.473 | 1.612 |
| kraken-nall | 1 | 0.639 | 0.143 | 0.557 | 0.000 | 5.892 | 17.172 | 1.106 |
| kraken-n10 | 1 | 0.634 | 0.130 | 0.549 | 0.000 | 6.229 | 17.845 | 1.109 |
| kraken-n3 | 3 | 0.611 | 0.105 | 0.523 | 0.000 | 5.836 | 15.769 | 0.893 |

### diva-csg18 — lines

| config | n | pix_poly_iou | obj_cbad_f_all | obj_liu | pix_bl_cov_f_all | merges_per_100_gt | splits_per_100_gt | pred_per_gt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kraken-nall | 1 | 0.348 | 0.967 | 0.000 | 0.993 | 1.099 | 0.000 | 1.011 |
| kraken-n10 | 1 | 0.346 | 0.971 | 0.000 | 0.993 | 1.099 | 0.000 | 1.004 |
| kraken-n3 | 3 | 0.341 | 0.897 | 0.000 | 0.986 | 0.488 | 0.611 | 1.187 |
| kraken0-n0 | 1 | 0.295 | 0.717 | 0.000 | 0.815 | 1.099 | 0.366 | 1.857 |

### diva-csg18 — regions

| config | n | pix_official_mean_iu | obj_region_f1@0.5 | pix_fg_iou | obj_region_f1@0.75 | merges_per_100_gt | splits_per_100_gt | pred_per_gt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| unet-n10 | 1 | 0.897 | 0.691 | 0.901 | 0.566 | 5.900 | 19.100 | 1.361 |
| unet-nall | 1 | 0.885 | 0.726 | 0.896 | 0.605 | 6.800 | 15.000 | 1.251 |
| unet-n3 | 3 | 0.878 | 0.616 | 0.886 | 0.492 | 7.100 | 21.167 | 1.495 |
| kraken-n10 | 1 | 0.681 | 0.344 | 0.633 | 0.004 | 3.800 | 5.600 | 0.990 |
| kraken-n3 | 3 | 0.678 | 0.337 | 0.632 | 0.002 | 4.600 | 8.333 | 0.971 |
| kraken-nall | 1 | 0.675 | 0.322 | 0.633 | 0.003 | 4.900 | 4.000 | 0.982 |

### diva-csg863 — lines

| config | n | pix_poly_iou | obj_cbad_f_all | obj_liu | pix_bl_cov_f_all | merges_per_100_gt | splits_per_100_gt | pred_per_gt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| kraken-nall | 1 | 0.431 | 0.970 | 0.000 | 0.994 | 0.000 | 0.000 | 1.053 |
| kraken-n10 | 1 | 0.426 | 0.945 | 0.000 | 0.992 | 0.000 | 0.662 | 1.103 |
| kraken0-n0 | 1 | 0.393 | 0.799 | 0.000 | 0.869 | 0.000 | 0.000 | 1.616 |
| kraken-n3 | 3 | 0.387 | 0.755 | 0.000 | 0.904 | 0.000 | 1.325 | 1.877 |

### diva-csg863 — regions

| config | n | pix_official_mean_iu | obj_region_f1@0.5 | pix_fg_iou | obj_region_f1@0.75 | merges_per_100_gt | splits_per_100_gt | pred_per_gt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| unet-nall | 1 | 0.864 | 0.367 | 0.825 | 0.266 | 12.686 | 23.752 | 1.881 |
| unet-n10 | 1 | 0.796 | 0.311 | 0.785 | 0.247 | 11.471 | 22.267 | 2.242 |
| unet-n3 | 3 | 0.765 | 0.209 | 0.733 | 0.124 | 8.547 | 39.316 | 2.976 |
| kraken-n10 | 1 | 0.600 | 0.212 | 0.529 | 0.000 | 3.104 | 18.354 | 1.047 |
| kraken-nall | 1 | 0.599 | 0.199 | 0.524 | 0.000 | 2.969 | 19.163 | 1.076 |
| kraken-n3 | 3 | 0.556 | 0.082 | 0.443 | 0.000 | 4.453 | 13.855 | 1.145 |

### muharaf — lines

| config | n | pix_poly_iou | obj_cbad_f_poly | obj_liu | pix_bl_cov_f_all | obj_cbad_f_all | merges_per_100_gt | splits_per_100_gt | pred_per_gt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| unet-k5 | 3 | 0.731 | 0.489 | 0.083 | 0.527 | 0.489 | 10.159 | 9.811 | 0.941 |
| zs-paddle-quad | 1 | 0.713 | 0.549 | 0.117 | 0.654 | 0.549 | 0.745 | 30.775 | 1.899 |
| unetpp-cc-k5 | 3 | 0.697 | 0.399 | 0.046 | 0.410 | 0.399 | 9.687 | 10.060 | 0.994 |
| zs-surya | 1 | 0.687 | 0.621 | 0.131 | 0.647 | 0.621 | 6.483 | 12.444 | 1.393 |
| unetpp-cc-k3 | 3 | 0.675 | 0.395 | 0.041 | 0.414 | 0.395 | 7.601 | 16.915 | 0.982 |
| zs-paddle | 1 | 0.666 | 0.568 | 0.071 | 0.774 | 0.568 | 0.447 | 34.799 | 2.108 |
| unet-k3 | 3 | 0.645 | 0.442 | 0.036 | 0.503 | 0.442 | 7.899 | 23.472 | 1.487 |
| unet-k1 | 3 | 0.614 | 0.323 | 0.021 | 0.323 | 0.323 | 7.079 | 12.519 | 0.939 |
| zs-kraken | 1 | 0.605 | 0.913 | 0.046 | 0.982 | 0.913 | 0.671 | 5.589 | 1.033 |
| kraken-ft-k1 | 3 | 0.604 | 0.914 | 0.046 | 0.982 | 0.914 | 0.671 | 5.614 | 1.035 |
| kraken-ft-k3 | 3 | 0.603 | 0.912 | 0.045 | 0.981 | 0.912 | 0.671 | 6.011 | 1.039 |
| kraken-ft-k5 | 3 | 0.602 | 0.905 | 0.046 | 0.980 | 0.905 | 0.720 | 6.508 | 1.037 |
| unetpp-cc-k1 | 3 | 0.578 | 0.256 | 0.010 | 0.263 | 0.256 | 6.036 | 14.406 | 1.108 |
| zs-docufcn | 1 | 0.267 | 0.515 | 0.004 | 0.767 | 0.515 | 0.596 | 50.224 | 2.999 |

### vml-ahte — lines

| config | n | pix_poly_iou | obj_cbad_f_poly | obj_liu | pix_bl_cov_f_all | obj_cbad_f_all | merges_per_100_gt | splits_per_100_gt | pred_per_gt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| unetpp-cc-k5 | 3 | 0.752 | 0.569 | 0.255 | 0.490 | 0.569 | 21.894 | 0.246 | 0.567 |
| unetpp-cc-k3 | 3 | 0.739 | 0.494 | 0.188 | 0.412 | 0.494 | 22.878 | 0.123 | 0.503 |
| unet-k5 | 3 | 0.738 | 0.491 | 0.177 | 0.410 | 0.491 | 23.862 | 0.000 | 0.491 |
| unet-k3 | 3 | 0.732 | 0.469 | 0.171 | 0.391 | 0.469 | 21.648 | 0.000 | 0.456 |
| unetpp-cc-k1 | 3 | 0.707 | 0.338 | 0.093 | 0.270 | 0.338 | 19.926 | 0.000 | 0.326 |
| unet-k1 | 3 | 0.698 | 0.270 | 0.084 | 0.228 | 0.270 | 13.530 | 0.123 | 0.252 |
| kraken-ft-k5 | 3 | 0.683 | 0.895 | 0.049 | 0.980 | 0.895 | 0.369 | 14.022 | 1.192 |
| kraken-ft-k3 | 3 | 0.682 | 0.860 | 0.040 | 0.978 | 0.860 | 0.369 | 19.557 | 1.288 |
| kraken-ft-k1 | 3 | 0.679 | 0.794 | 0.043 | 0.949 | 0.794 | 0.246 | 26.691 | 1.593 |
| zs-kraken | 1 | 0.678 | 0.865 | 0.040 | 0.824 | 0.865 | 0.369 | 1.845 | 1.022 |
| zs-paddle | 1 | 0.665 | 0.908 | 0.013 | 0.928 | 0.908 | 0.738 | 5.166 | 1.066 |
| zs-paddle-quad | 1 | 0.616 | 0.918 | 0.002 | 0.937 | 0.918 | 6.273 | 2.952 | 0.967 |
| zs-docufcn | 1 | 0.602 | 0.792 | 0.150 | 0.842 | 0.792 | 8.856 | 13.653 | 1.125 |
| zs-surya | 1 | 0.235 | 0.349 | 0.007 | 0.448 | 0.349 | 0.000 | 42.066 | 1.576 |

## Swap diagnosis

For each discordant pair: is the item the pixel view prefers the one with more merges / splits / predicted objects per GT object? (count of pairs where yes / pairs where the two differ)

| dataset | task | items | pixel | object | merges | splits | pred/GT |
| --- | --- | --- | --- | --- | --- | --- | --- |
| arams | lines | runs | pix_poly_iou | obj_cbad_f_poly | 100/110 | 10/110 | 11/111 |
| arams | lines | runs | pix_poly_iou | obj_liu | 76/86 | 5/89 | 13/89 |
| arams | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | 6/9 | 9/14 | 10/14 |
| arams | lines | configs | pix_poly_iou | obj_cbad_f_poly | 14/14 | 1/14 | 1/14 |
| arams | lines | configs | pix_poly_iou | obj_liu | 9/11 | 0/11 | 2/11 |
| arams | lines | configs+zero-shot | pix_poly_iou | obj_cbad_f_poly | 18/19 | 5/22 | 4/22 |
| arams | lines | configs+zero-shot | pix_poly_iou | obj_liu | 13/15 | 2/16 | 3/16 |
| arams | lines | configs+zero-shot | pix_bl_cov_f_all | obj_cbad_f_all | 0/2 | 2/2 | 2/2 |
| badam | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | — | — | 29/34 |
| badam | lines | configs | pix_bl_cov_f_all | obj_cbad_f_all | — | — | 1/1 |
| badam | lines | configs+zero-shot | pix_bl_cov_f_all | obj_cbad_f_all | — | — | 9/10 |
| diva-cb55 | lines | runs | pix_poly_iou | obj_cbad_f_all | — | 0/2 | 6/8 |
| diva-cb55 | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | — | 0/1 | 1/1 |
| diva-cb55 | lines | configs | pix_poly_iou | obj_cbad_f_all | — | 0/1 | 2/4 |
| diva-cb55 | regions | runs | pix_official_mean_iu | obj_region_f1@0.5 | 2/4 | 2/4 | 4/4 |
| diva-cb55 | regions | runs | pix_fg_iou | obj_region_f1@0.5 | 2/4 | 2/4 | 4/4 |
| diva-cb55 | regions | runs | pix_official_mean_iu | obj_region_f1@0.75 | 1/3 | 3/3 | 3/3 |
| diva-csg18 | lines | runs | pix_poly_iou | obj_cbad_f_all | 0/4 | 4/5 | 5/6 |
| diva-csg18 | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | 0/1 | 1/1 | 1/1 |
| diva-csg18 | lines | configs | pix_poly_iou | obj_cbad_f_all | — | — | 1/1 |
| diva-csg18 | regions | runs | pix_official_mean_iu | obj_region_f1@0.5 | 3/7 | 7/8 | 5/8 |
| diva-csg18 | regions | runs | pix_fg_iou | obj_region_f1@0.5 | 5/9 | 7/10 | 5/10 |
| diva-csg18 | regions | runs | pix_official_mean_iu | obj_region_f1@0.75 | 5/9 | 7/10 | 5/10 |
| diva-csg18 | regions | configs | pix_official_mean_iu | obj_region_f1@0.5 | 0/1 | 1/1 | 1/1 |
| diva-csg18 | regions | configs | pix_fg_iou | obj_region_f1@0.5 | 2/3 | 1/3 | 2/3 |
| diva-csg18 | regions | configs | pix_official_mean_iu | obj_region_f1@0.75 | 0/2 | 2/2 | 1/2 |
| diva-csg863 | lines | runs | pix_poly_iou | obj_cbad_f_all | — | 3/3 | 3/3 |
| diva-csg863 | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | — | 4/4 | 4/4 |
| diva-csg863 | lines | configs | pix_bl_cov_f_all | obj_cbad_f_all | — | 1/1 | 1/1 |
| diva-csg863 | regions | runs | pix_official_mean_iu | obj_region_f1@0.5 | 5/7 | 7/7 | 7/7 |
| diva-csg863 | regions | runs | pix_fg_iou | obj_region_f1@0.5 | 5/7 | 7/7 | 7/7 |
| diva-csg863 | regions | runs | pix_official_mean_iu | obj_region_f1@0.75 | 0/1 | 1/1 | 1/1 |
| diva-csg863 | regions | configs | pix_official_mean_iu | obj_region_f1@0.5 | 1/1 | 1/1 | 1/1 |
| diva-csg863 | regions | configs | pix_fg_iou | obj_region_f1@0.5 | 1/1 | 1/1 | 1/1 |
| diva-csg863 | regions | configs | pix_official_mean_iu | obj_region_f1@0.75 | 0/2 | 2/2 | 0/2 |
| muharaf | lines | runs | pix_poly_iou | obj_cbad_f_poly | 166/186 | 105/185 | 62/187 |
| muharaf | lines | runs | pix_poly_iou | obj_liu | 59/79 | 42/85 | 30/86 |
| muharaf | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | 2/10 | 11/13 | 11/13 |
| muharaf | lines | configs | pix_poly_iou | obj_cbad_f_poly | 16/17 | 15/17 | 3/17 |
| muharaf | lines | configs | pix_poly_iou | obj_liu | 9/11 | 9/11 | 4/11 |
| muharaf | lines | configs | pix_bl_cov_f_all | obj_cbad_f_all | 0/1 | 1/1 | 0/1 |
| muharaf | lines | configs+zero-shot | pix_poly_iou | obj_cbad_f_poly | 43/49 | 33/49 | 17/49 |
| muharaf | lines | configs+zero-shot | pix_poly_iou | obj_liu | 18/22 | 13/22 | 6/22 |
| muharaf | lines | configs+zero-shot | pix_bl_cov_f_all | obj_cbad_f_all | 0/5 | 5/5 | 4/5 |
| vml-ahte | lines | runs | pix_poly_iou | obj_cbad_f_poly | 141/142 | 8/147 | 10/151 |
| vml-ahte | lines | runs | pix_poly_iou | obj_liu | 8/8 | 6/14 | 9/16 |
| vml-ahte | lines | runs | pix_bl_cov_f_all | obj_cbad_f_all | 1/6 | 23/23 | 23/23 |
| vml-ahte | lines | configs | pix_poly_iou | obj_cbad_f_poly | 18/18 | 0/18 | 0/18 |
| vml-ahte | lines | configs | pix_poly_iou | obj_liu | 1/1 | 0/1 | 0/1 |
| vml-ahte | lines | configs+zero-shot | pix_poly_iou | obj_cbad_f_poly | 45/55 | 9/55 | 10/55 |
| vml-ahte | lines | configs+zero-shot | pix_poly_iou | obj_liu | 4/10 | 3/10 | 3/10 |
| vml-ahte | lines | configs+zero-shot | pix_bl_cov_f_all | obj_cbad_f_all | 2/12 | 12/12 | 12/12 |
