Lift = share of map mass inside the union of kept boxes (score >= 0.3) / share of page area they cover (1 = no more than a uniform map). Pointing = map maximum inside a kept box.

| map | pages | mean lift | median lift | pages lift > 1 | mass in boxes | area in boxes | pointing hit rate | median own-box mass |
|---|---|---|---|---|---|---|---|---|
| detr/decoder_attention | 60 | 1.03 | 1.001 | 32 | 0.765 | 0.768 | 0.667 | 0.496 |
| detr/eigencam | 60 | 0.998 | 1.002 | 31 | 0.769 | 0.768 | 0.267 |  |
| yolo/eigencam | 58 | 1.01 | 0.994 | 24 | 0.511 | 0.514 | 0.224 |  |

Mean lift (pointing hit rate) by page type:

| map | drawing | form | handwriting | paper | print | report |
|---|---|---|---|---|---|---|
| detr/decoder_attention | 0.823 (0.2) | 1.027 (0.7) | 0.944 (0.5) | 1.156 (0.9) | 1.079 (0.8) | 1.149 (0.9) |
| detr/eigencam | 1.005 (0.5) | 0.988 (0.2) | 1.006 (0.7) | 0.999 (0.0) | 1.004 (0.2) | 0.985 (0.0) |
| yolo/eigencam | 0.99 (0.1) | 1.016 (0.5) | 0.981 (0.111) | 0.971 (0.2) | 1.129 (0.333) | 0.98 (0.1) |
