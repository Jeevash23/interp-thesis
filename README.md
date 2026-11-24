# What activation patching shows

One thesis, eight papers and the code behind every number.

Interpretability research often works by intervention. You change a state inside a trained network, let the rest of the computation run, and see whether the output changes. This project asks what such an experiment really shows. Each study takes one step of a patching analysis and tests it in a setting where the answer can be checked.

This repository is the front door. It holds the thesis that brings the studies together, and it points to the repository of each study.

## Start here

| If you have | Read |
|---|---|
| Five minutes | The eight findings below |
| Half an hour | Chapter 1 and Chapter 10 of [`thesis.pdf`](thesis.pdf) |
| An afternoon | The chapter on the step you care about, after Chapter 2 |

The thesis has ten chapters. Chapter 1 gives the question and the findings. Chapter 2 explains the methods and their terms from the beginning. Chapters 3 to 9 are the studies. Chapter 10 is a checklist of what a patching result does and does not show, with the evidence for each check.

## The eight findings

Every number below is printed in the thesis or in the paper it comes from, and `tools/check_numbers.py` confirms it.

### 1. How you average over donors changes what a patching sweep flags

Patching with many donor inputs can average their activations first, or patch each donor and average the scores. The two disagree about which sites matter at 4 to 10% of sites, and the disagreements sit near the importance threshold. What the donors contain matters more for a circuit. The share of the model's errors that the indirect-object circuit reproduces falls from 72% to 22% when the donors' place and object words change as well as their names.

Thesis Chapter 3. [Paper](https://richardjeevash.com/papers/jeevash-2026-donor-pooling.pdf), [code](https://github.com/Jeevash23/interp-donor-pooling), [archive](https://doi.org/10.5281/zenodo.23553939).

### 2. A repaired answer does not tell you how the answer was computed

Adding activation differences from a donor in another wording repairs about half of a corrupted answer, and top-1 accuracy rises from 35.8% to 86.7%. Downstream, the repaired run looks like the recipient. So does a run repaired with the recipient's own differences. A positive control then showed that a known change of route moves the measure by less than its bound. The similarity is a limit of the measurement. It is not evidence about the computation.

Thesis Chapter 4. [Paper](https://richardjeevash.com/papers/jeevash-2026-answer-repair.pdf), [code](https://github.com/Jeevash23/interp-answer-repair), [archive](https://doi.org/10.5281/zenodo.23553660).

### 3. The same internal signal helps or harms depending on name order

One cached signal raises the correct answer by 1.27 logits when the receiving sentence names the two people in the donor's order. It lowers it by 1.11 when the order is reversed. The signal works as a relative-position cue. A set of known components removes 70.9% of the order effect, which falls short of the 75% fixed in advance.

Thesis Chapter 5. [Paper](https://richardjeevash.com/papers/jeevash-2026-position-cue.pdf), [code](https://github.com/Jeevash23/interp-position-cue), [archive](https://doi.org/10.5281/zenodo.23554358).

### 4. Patching one position in arithmetic moves operands and output digits

Replacing one residual-stream vector almost never carried the donor's intermediate result. It did so in 0 of 128 held-out attempts in one experiment and in 16 of 240 in another. What the patch did carry was simpler. At operand positions it carried the operand, and late in the network it set the next output token.

Thesis Chapter 6. [Paper](https://richardjeevash.com/papers/jeevash-2026-arithmetic-patching.pdf), [code](https://github.com/Jeevash23/interp-arithmetic-patching), [archive](https://doi.org/10.5281/zenodo.23553392).

### 5. Testing two variables at once found failures in GPT-2 that single tests missed

When an alignment maps two variables to orthogonal subspaces at one site, a joint interchange equals two single interchanges applied in turn. A joint test can then only add something under a narrow condition. In small trained networks it added little. Only 7 of the 127 alignments that passed every single test failed a joint one. In GPT-2 the result went the other way, against our own prediction. Joint tests detected far more failing alignments than single tests drawn from the training queries, by 0.613 and 0.640 in detection probability.

Thesis Chapter 7. [Paper](https://richardjeevash.com/papers/jeevash-2026-joint-vs-single.pdf), [code](https://github.com/Jeevash23/interp-joint-vs-single), [archive](https://doi.org/10.5281/zenodo.23554241).

### 6. A gradient-based estimate finds the components that matter and sizes their effects badly

In models of the fly visual system every silencing can be simulated exactly, so a cheap first-order estimate can be scored against the truth. As a screen it works. Of its ten top-ranked cell types, a share of 0.815 have large effects, against 0.646 for anatomy. As an estimate of size it fails. Its error of 0.155 is worse than the 0.101 of predicting no change at all. The error comes from the nonlinear readout.

Thesis Chapter 8. [Paper](https://richardjeevash.com/papers/jeevash-2026-flyvis-first-order.pdf), [code](https://github.com/Jeevash23/interp-flyvis-first-order), [archive](https://doi.org/10.5281/zenodo.23553590).

### 7. Silencing in the models matches real flies for part of the circuit

Exact silencing in the models was compared with published silencing experiments in flies, with the predictions fixed in advance. The models agreed with the flies on 34 of 64 comparisons, which is not distinguishable from chance overall. Agreement was above chance for the ON pathway. A post hoc check then found that most of the mismatch for single OFF-pathway inputs came from how the response was measured. On a corrected measurement, silencing Tm9 reduced the response in 26 of 40 models, where the first measurement gave 14. One input, Tm4, remains a miss.

Thesis Chapter 9. [Paper](https://richardjeevash.com/papers/jeevash-2026-model-vs-fly.pdf), [code](https://github.com/Jeevash23/interp-model-vs-fly), [archive](https://doi.org/10.5281/zenodo.23553452). The measurement check has its own [code](https://github.com/Jeevash23/interp-t5-paths) and [archive](https://doi.org/10.5281/zenodo.24384493).

### 8. Training two skills separately did not make later updates more selective

This study is about learning and is not a chapter of the thesis. Small networks were trained on two skills that changed either one at a time or together. Afterwards one skill was replaced, and the damage to the other was measured. The training history made no detectable difference. In the larger confirmation with 153 new task families the differences in damage were 0.019 and 0.018 for the two kinds of network. That excludes a benefit larger than 0.020, and the study narrowly missed showing that the two histories are equivalent. The damage passes through the 32 readout weights that the two skills share.

[Paper](https://richardjeevash.com/papers/jeevash-2026-skill-updates.pdf), [code](https://github.com/Jeevash23/interp-skill-updates), [archive](https://doi.org/10.5281/zenodo.23554360).

## How far to trust it

- The studies use small and medium-sized models. GPT-2, Qwen3 and the fly models are named in each chapter, and the findings are claims about those models.
- Where a chapter says a prediction or threshold was prespecified, it was fixed before the data were seen. Analyses added afterwards are labelled post hoc.
- Nulls and failed predictions are reported. Findings 3, 5 and 8 each include one.
- Every number in the papers is generated from saved outputs. Each of the eight study repositories has a `make quick-check` that recomputes them.

## What is in this repository

| Path | Contents |
|---|---|
| `thesis.pdf` | The thesis |
| `latex/` | Its LaTeX source, with the figures and the generated numbers |
| `Makefile` | `make thesis` builds the PDF with `latexmk` |
| `tools/check_numbers.py` | Checks the numbers in this README against the thesis and the eighth paper |
| `CITATION.cff` | How to cite |

The code, the saved outputs and the frozen study protocols live in the study repositories linked above.

## Use of AI assistants

Language-model assistants were used throughout this work, under the author's direction. They helped to design the studies, to write and run the code for the experiments and analyses, to draft and revise the text of the papers and of the thesis, to assemble the papers into the chapters of the thesis, and to check the references against their online records. All reported results come from the saved study outputs, and the numbers in the text were generated from those outputs or checked against them.

## Licence

MIT. See [`LICENSE`](LICENSE).

## Contact

Richard Jeevash, independent researcher. jeevash@richardjeevash.com. ORCID [0009-0005-7812-0939](https://orcid.org/0009-0005-7812-0939).
