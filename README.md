# Evaluation-of-manual-and-AI-based-DS-for-triage-of-HPV-positive-women-compared-with-cytology
Research project: Evaluation of manual and artificial intelligence-based p16/Ki-67 dual-stain testing for triage of HPV-positive women compared with cytology: a prospective cohort study

## Reproduce the aggregate results

Run the following command from this directory with Python 3. It uses only the
standard library and the counts published in the [open-access paper](https://doi.org/10.1371/journal.pmed.1005309).

```sh
python3 -m unittest -v test_table2
```

The check calculates positivity, sensitivity, specificity, positive predictive
value and the complement of negative predictive value from the last four rows
of [Table 1](https://doi.org/10.1371/journal.pmed.1005309.t001). It compares
each percentage with [Table 2](https://doi.org/10.1371/journal.pmed.1005309.t002)
at the published precision. The primary analysis includes people without a
biopsy in the group below CIN3.

The check covers cytology, manual dual staining and automated dual staining
at 15 st.sd. Table 1 does not give a separate breakdown for 20 st.sd.
The check does not run the Stata files or reproduce confidence intervals,
paired comparisons or ROC curves. The study's individual records are
restricted and are unnecessary for this check.
