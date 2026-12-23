# image-prompt-always-dec23

[![GitHub stars](https://img.shields.io/github/stars/arnesarizky/image-prompt-always-dec23?style=flat-square)](https://github.com/arnesarizky/image-prompt-always-dec23/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/arnesarizky/image-prompt-always-dec23?style=flat-square)](https://github.com/arnesarizky/image-prompt-always-dec23/commits)
[![License](https://img.shields.io/github/license/arnesarizky/image-prompt-always-dec23?style=flat-square)](https://github.com/arnesarizky/image-prompt-always-dec23/blob/main/LICENSE)

A deterministic entry for the make.fun micro "One Image Prompt That Always
Works": `main.py` writes a two-line text to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(or `/output/entry.txt`). Line one is a reusable image-generation prompt
built from a subject slot, a fixed time of day, raking light from one side,
and an eye-level 35mm camera position; line two names the one concrete
visual detail the prompt forces. The whole file stays within the
140-character gate.
