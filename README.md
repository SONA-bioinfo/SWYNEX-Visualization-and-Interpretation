 SWYNEX Task 3: Visualization and Scientific Interpretation

 Project Overview:

  *This project focuses on visualizing and interpreting gene expression data from the NCBI Gene Expression Omnibus (GEO) dataset GSE326778.

  *The objective is to explore gene expression patterns across different AJCC clinical stages of HR-positive/HER2-negative breast cancer using Python-based data visualization techniques.

 Dataset Information:

* GEO Accession          : GSE326778
* Organism               : Homo sapiens
* Platform               : GPL96 – Affymetrix Human Genome U133A Array
* Total Samples          : 1,152
* Total Probes           : 22,283
* Cancer Stages          : I, IIA, IIB, III and IV

*Dataset Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326778

 Data Validation and Sample Matching:

  Clinical metadata was extracted from the GEO Series Matrix file.

The expression matrix sample IDs were compared with the Series Matrix sample titles.

   * Total samples matched: 1,152
   * Matching sample positions: 1,152
   * Missing clinical stage values: 0

The verified metadata was saved as `GSE326778_stage_metadata_matched.csv`.

Visualization Methods:

 1. Cancer Stage Distribution

Displays the number of samples belonging to each AJCC clinical stage.

| Stage        |      Samples |
| I            |        195   |
| IIA          |        342   |
| IIB          |        227   |
| III          |        187   |
| IV           |        201   |

 2. Stage-wise Expression Distribution

   *A boxplot comparing the overall normalized expression-value distributions across the five cancer stages.

   *This visualization provides a descriptive overview of expression distributions but does not identify individual differentially expressed genes.

 3. Gene Expression Heatmap

A heatmap was generated using:
         * 10 selected samples from each clinical stage.
         * 50 samples in total.
         * 30 most variable probes.
         * Row-wise Z-score standardization.

This visualization enables exploratory examination of relative expression patterns across selected samples and probes.

 4. Probe Mean Expression vs Variability

    * A scatter plot showing the relationship between mean normalized expression and standard deviation across all 22,283 probes.

    *This provides an overview of probe-level expression variability.

 Scientific Interpretation:

  *The visualizations provide descriptive and exploratory insights into the expression dataset.

  *Stage IIA contains the largest number of samples, while Stage III contains the smallest number.

The heatmap allows visual exploration of expression patterns among selected variable probes. The mean-versus-variability plot provides an overview of expression variation across probes.

 Limitations:

  * The stage distribution represents the composition of this dataset, not population-level cancer prevalence.
  * The boxplot describes pooled expression distributions and does not establish gene-specific stage differences.
  * The heatmap uses selected samples and variable probes; it does not establish statistical significance.
  * The heatmap samples were selected as the first 10 available samples from each stage.
  * The scatter plot does not identify stage-associated genes.
  * No differential expression testing or independent biomarker validation was performed.

Further statistical analysis, multiple-testing correction and independent validation would be necessary to establish stage-associated molecular changes.

 Tools and Technologies:

  - Python
  - NumPy
  - Matplotlib
  - CSV processing
  - NCBI GEO

 Project Outcome:

  Four visualizations were generated to explore the GSE326778 breast cancer gene expression dataset.

The project demonstrates clinical metadata extraction, sample matching, expression data visualization and scientific interpretation while acknowledging the limitations of exploratory analysis.
