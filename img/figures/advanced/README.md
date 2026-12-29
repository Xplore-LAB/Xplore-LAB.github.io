# Editable research figure examples

These are independent mechanism studies and synthetic examples. See manifest.json
for the underlying papers. To compare a paper with its faithful reconstruction,
visit https://xplore-lab.github.io/figures/#fig-original-comparison.

Labels, shapes and connectors are editable in the SVG files. Named groups organize
the five mechanisms. Edit these in Inkscape or edit the Python source and run
`python scripts/build_advanced_figures.py` from the unpacked folder. Rebuilding
requires Python 3.10+, NumPy, Matplotlib and the Inkscape command line. Keep a separate copy of
any manual edits, since running the script regenerates the diagrams.

The industrial loop is a design illustration. The CLIP drawing uses four example
pairs and schematic scores. The Switch example assumes enough expert capacity.
The Transformer diagram uses post-norm blocks. The DPO panel shows one pair's loss.

The CSV uses seed 42 and zero-based indices for 3 methods, 3 conditions and
20 independent simulated draws per cell. The plots label methods from 1 to 3.
Conditions 0, 1 and 2 are Nominal, Shift A and Shift B. Intervals use the sample
mean plus or minus 1.96 sample standard errors, an approximate normal interval.
Panel d reuses panel b observations. Panels a and c use separate constructed
traces and points. All values are illustrative.
