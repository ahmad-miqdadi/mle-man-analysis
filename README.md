# Functions of *man* in a Multicultural London English sample

This repository contains the dataset and code for a short corpus analysis for SPC4004 Assessment 3.

## Research question

How is *man* used in Multicultural London English, and which functions dominate in casual spoken data?

## Dataset

The dataset is a 50-sentence sample from the `man-sentences.xlsx` file provided for the Week 8 London English Corpus activity. Each sentence contains the word *man*.

The final classified dataset is:

- `data/man_mle_classified_sample_revised.csv`

## Classification categories

The revised classification uses four categories:

1. **Pragmatic marker / vocative**: *man* is used for emphasis, stance, or direct address.
2. **Standard referential noun**: *man* means an adult male person.
3. **"my man" / social relation**: *man* occurs in a fixed social phrase.
4. **First-person pronoun**: *man* means I/me/myself. This category was included because it is associated with MLE, but it did not occur in this 50-sentence sample.

## Main result

| Function of *man* | Count | Percentage |
|---|---:|---:|
| Pragmatic marker / vocative | 32 | 64% |
| Standard referential noun | 12 | 24% |
| "my man" / social relation | 6 | 12% |
| First-person pronoun | 0 | 0% |

The main finding is that *man* is mainly used pragmatically in this sample, rather than as a literal noun meaning adult male.

## AI use and manual revision

The file `data/ai_prompts.txt` contains the exact prompts used. AI was used to support initial classification, but the categories were manually revised. The main revision was merging discourse marker/emphasis and address/vocative into one broader category: pragmatic marker/vocative.

## Code

Run:

```bash
python scripts/analyze_man_mle.py
```

This recalculates the count table from the revised classified dataset.
