"""E-B6-02 prompts: one grounding prompt per page, per model, in that model's documented output format.

The ten labels are the OmniDocBench v1.5 layout-evaluation classes (toolkit v1_5 configs/layout_detection.yaml,
eval_cat.block_level), described in plain words. The wording is fixed before any run; changing it changes the
experiment, so PROMPT_ID is written into every raw output and every run's config.yaml.
"""

PROMPT_ID = "e-b6-02-v1"

LABELS = ["title", "text", "abandon", "figure", "figure_caption", "table", "table_caption",
          "table_footnote", "isolate_formula", "formula_caption"]

CLASS_LINES = """- title: the document title or a section / paragraph heading
- text: a paragraph or block of body text, a list item, an abstract or a reference entry
- abandon: page furniture: running header, footer, page number, page footnote or margin note
- figure: a picture, photo, chart, diagram, drawing or code listing
- figure_caption: the caption of a figure
- table: a table (the whole grid)
- table_caption: the caption or title of a table
- table_footnote: a note printed right under a table that belongs to that table
- isolate_formula: a displayed mathematical formula on its own line(s)
- formula_caption: the number of a displayed formula, such as (1)"""

# Qwen2.5-VL: JSON list of {"bbox_2d": [x1, y1, x2, y2], "label": ...} in absolute pixels of the resized model input.
# Wording follows the Qwen2.5-VL spatial-understanding cookbook ("Outline the position of each small cake and output
# all the coordinates in JSON format."), system prompt "You are a helpful assistant", text before image.
QWEN_SYSTEM = "You are a helpful assistant"
QWEN_PROMPT = (
    "Outline the position of every layout element on this document page and output all the coordinates in JSON format.\n"
    "Give each element a label from this list, and use no other label:\n"
    + CLASS_LINES + "\n"
    "Output one JSON list with one object per element: {\"bbox_2d\": [x1, y1, x2, y2], \"label\": \"<label>\"}. "
    "Give separate boxes to separate paragraphs, headings and captions. Cover every element on the page, from top to bottom."
)

# InternVL3: <ref>label</ref><box>[[x1, y1, x2, y2], ...]</box>, coordinates normalised to 0-1000 of image width and
# height (InternVL docs, "chat data format", V3Det detection example). Opening sentence follows that example's question
# ("Please detect and label all objects in the following image and mark their positions.").
INTERNVL_PROMPT = (
    "<image>\nPlease detect and label all layout elements in the following document page and mark their positions.\n"
    "Use only these labels:\n"
    + CLASS_LINES + "\n"
    "Answer with one line per label: <ref>label</ref><box>[[x1, y1, x2, y2], [x1, y1, x2, y2], ...]</box>, "
    "with coordinates normalised to 0-1000. Give separate boxes to separate paragraphs, headings and captions. "
    "Cover every element on the page."
)
