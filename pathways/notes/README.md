# Pathway authoring notes (M2a)
One file per pathway. Each one has the author's reasoning, what was left out on purpose and why, and the points where the text alone doesn't settle the answer. They're written for the independent reviewer and for QA. They are **not** compiled into the pack.

Conventions used in every pathway (SPEC-2 §5.2 doesn't spell these out; they're proposed in the M2a report):
- **Milestone = stage header.** A milestone carries the stage's headline cites. Its requirement and limit nodes are its children (`milestone → requirement`). In journeys, each requirement also points to the next milestone, so a starting-point chip that starts at milestone M trims every earlier stage and that stage's requirements, because they are ancestors of M.
- **Decision branches:** the `anyOf` members are the branch heads. Branch detail nodes hang off their branch head and have no edge to the node after the decision.
- **Sub-pathway nodes** use the field `"pathway": "Pxx"` and carry 1–3 headline cites of their own, which also ground their summary sentence.
- **Path ""** cites a section's unlabelled intro block (61.195, 67.101 style).
- **Table spans** (61.23(d)) use `occurrence`, counted row-major across all cells of the table block.
- **≤ 3 spans per node** (Lead's rule). Rule 4 (≤ 60%) is measured in words, per cited block. The 9 deliberate exceptions are listed in the files below.
- Pack: 14 (eCFR Title 14 up to date as of 12/21/2026). Every span was checked by script: exact, unique (or `occurrence` given), 3–60 words. Summary numbers are grounded in spans of the node or its ancestors.
