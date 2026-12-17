##### &#x20;**Final Bioinformatics Report:**

&#x20;              Exploratory Analysis and Visualization of Stage-Related Gene Expression in HR-Positive/HER2-Negative Breast Cancer



**Project**    : SWYNEX Bioinformatics Project  

**Dataset**    : GSE326778  

**Organism**   : Homo sapiens  

**Platform**   : GPL96 – Affymetrix Human Genome U133A Array







&#x20;**1. Abstract**



&#x20;      \*Breast cancer exhibits molecular heterogeneity across clinical stages. Understanding gene expression patterns across different stages may provide insights into the molecular characteristics of the disease.



&#x20;      \*This project presents an exploratory bioinformatics analysis of the publicly available NCBI Gene Expression Omnibus (GEO) dataset GSE326778, titled "Stage-related transcriptional changes in HR-positive/HER2-negative breast cancer."



&#x20;      \*The dataset contains 1,152 samples and 22,283 gene expression probes. The workflow involved dataset selection, expression data quality assessment, probe annotation mapping, clinical metadata extraction, sample matching, and visualization using Python.



&#x20;      \*Four visualizations were generated: cancer stage distribution, stage-wise expression distribution, gene expression heatmap, and probe mean expression versus variability.



&#x20;      \*The analysis provides a descriptive overview of the dataset and exploratory expression patterns across clinical stages. The results are not intended to establish statistically significant differential expression or validated clinical biomarkers.



&#x20;**2. Research Question**



How can gene expression data from HR-positive/HER2-negative breast cancer samples be explored and visualized across different AJCC clinical stages using bioinformatics methods?\*\*



&#x20;2.1 Objectives



\- Identify a suitable publicly available breast cancer gene expression dataset.

\- Examine the structure and quality of the expression matrix.

\- Perform probe-to-gene annotation mapping.

\- Extract AJCC clinical stage information.

\- Match clinical metadata with expression matrix samples.

\- Generate visualizations to explore expression patterns and variability.

\- Interpret the results scientifically while identifying analytical limitations.



&#x20;**3. Dataset Description**



The dataset was obtained from the NCBI Gene Expression Omnibus.



|           Parameter           |        Description       

| GEO accession                 | GSE326778          

| Study                         | Stage-related transcriptional changes in HR-positive/HER2-negative breast cancer 

| Organism                      | Homo sapiens 

| Platform                      | GPL96 

| Technology                    | Affymetrix microarray 

| Samples                       | 1,152 

| Expression probes             | 22,283 

| Clinical grouping             | AJCC stages I, IIA, IIB, III and IV 



Dataset source:  

&#x20;     https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326778



&#x20;**4. Materials and Software**



The following tools and resources were used:



\- Python for data processing and analysis.

\- Python IDLE for script execution.

\- NumPy for numerical calculations.

\- Matplotlib for visualization.

\- CSV processing for tabular data handling.

\- Microsoft Excel for inspecting output files.

\- NCBI GEO for public gene expression and clinical metadata.

\- Affymetrix GPL96 annotation information for probe mapping.

\- GitHub for project documentation and sharing.



&#x20;**5. Methodology**



&#x20;5.1 Dataset Selection



&#x20;           \*GSE326778 was selected because it contains gene expression measurements from HR-positive/HER2-negative breast cancer samples with clinical stage information.



&#x20;           \*The dataset uses the Affymetrix Human Genome U133A microarray platform.



&#x20;5.2 Expression Data Inspection

&#x20;

&#x20;           \*The normalized expression matrix was inspected to determine its dimensions and structure.



The dataset contained:



\- 1,152 sample columns.

\- 22,283 probe rows.

\- 25,670,016 numerical expression measurements.



The expression matrix was approximately 291.32 MB in size.



&#x20;5.3 Data Cleaning and Quality Assessment



&#x20;            \*Python was used to inspect probe identifiers, numerical expression values, missing measurements, and duplicate probe IDs.



The following results were obtained:



|     Quality parameter           |    Result 

| Total probes processed          | 22,283 

| Total samples                   | 1,152 

| Unique probe IDs                | 22,283

| Duplicate probe IDs             | 0 

| Valid numerical values          | 25,670,016 

| Missing values                  | 0 

| Invalid values                  | 0 

| Data completeness               | 100% 



No missing or invalid numerical measurements were detected in the processed expression matrix.



&#x20;5.4 Probe-to-Gene Annotation Mapping



&#x20;         The expression probe identifiers were compared with the GPL96 annotation information.



The mapping results were:



| Mapping parameter          | Result |

| Total probes               | 22,283 |

| Successfully mapped probes | 21,225 |

| Unmapped probes            | 1,058  |

| Mapping coverage           | 95.25% |



The annotation file contained information such as gene symbols, gene titles, Entrez Gene IDs, and RefSeq transcript IDs.



Unmapped probes were retained as an annotation limitation rather than assigned unsupported gene identities.



5.5 Clinical Metadata Extraction



&#x20;       Clinical stage information was extracted from the GEO Series Matrix file.



The AJCC clinical stage information was organized into five groups:



\- Stage I

\- Stage IIA

\- Stage IIB

\- Stage III

\- Stage IV



A matched metadata file was generated with three columns:



\- Sample\_ID

\- GEO\_ID

\- AJCC\_Stage



&#x20;5.6 Sample Matching and Validation



&#x20;         \*The expression matrix sample identifiers were compared with the sample titles in the GEO Series Matrix.



&#x20;         \*The sample titles were converted into the corresponding internal sample identifiers.



&#x20;         \*The comparison confirmed that all 1,152 sample identifiers matched in identical order.



| Validation parameter      | Result|

| Series Matrix samples     | 1,152 |

| Expression matrix samples | 1,152 |

| Matching sample positions | 1,152 |

| Missing stage values      | 0     |



This verification allowed clinical stage information to be associated with the corresponding expression samples.



&#x20;5.7 Visualization Methods



Four visualizations were generated using Python and Matplotlib.



A. Cancer Stage Distribution



A bar chart was created to display the number of samples in each AJCC clinical stage.



B. Stage-wise Expression Distribution



A boxplot was generated using pooled normalized expression measurements from all probes and samples within each stage.



This visualization provides a descriptive comparison of the overall expression-value distributions.



C. Gene Expression Heatmap



A heatmap was generated using:



\- 50 selected samples.

\- 10 samples from each clinical stage.

\- 30 probes with the highest variance among the selected samples.

\- Row-wise Z-score standardization.



The first 10 samples available in the expression matrix for each stage were selected.



D. Probe Mean Expression versus Variability



Mean expression and standard deviation were calculated for each of the 22,283 probes across all 1,152 samples.



A scatter plot was generated to examine the relationship between average expression and variability.



&#x20;**6. Results**



&#x20;6.1 Clinical Stage Distribution



The dataset contained the following sample distribution:



&#x20; AJCC Stage | Number of Samples 

&#x20; I          |    195 

&#x20; IIA        |    342 

&#x20; IIB        |    227 

&#x20; III        |    187 

&#x20; IV         |    201 

&#x20;  Total     |  1,1523 



\* Stage IIA represented the largest group, with 342 samples. Stage III represented the smallest group, with 187 samples.



\* This distribution describes the composition of the selected dataset.



&#x20;6.2 Stage-wise Expression Distribution



&#x20;    \* The expression distribution analysis processed 25,670,016 numerical measurements.



&#x20;    \* The number of expression measurements in each stage was:



&#x20;     Stage    | Expression Measurements 

&#x20;       I      | 4,345,185 

&#x20;      IIA     | 7,620,786 

&#x20;      IIB     | 5,058,241 

&#x20;      III     | 4,166,921 

&#x20;       IV     | 4,478,883 



&#x20;  \* The boxplot provides an overview of the distribution of normalized expression values across clinical groups.



&#x20;  \*It is a descriptive analysis and does not establish gene-specific differential expression.



&#x20;6.3 Gene Expression Heatmap



&#x20;  \*The heatmap was generated successfully with dimensions of 30 probes by 50 samples.



&#x20;  \*Each clinical stage contributed 10 selected samples.



&#x20;  \*The row-wise Z-score transformation allowed relative expression patterns to be visualized across the selected samples.



&#x20;  \*The heatmap is useful for exploratory inspection of expression similarities and differences. However, visual patterns alone cannot establish statistically significant stage-associated expression changes.



&#x20;6.4 Probe Mean Expression versus Variability



&#x20;  \*All 22,283 probes were included in this analysis.



&#x20;  \*For each probe, mean normalized expression and standard deviation were calculated across 1,152 samples.



&#x20;  \*The scatter plot provides an overview of probe-level expression variability and the relationship between average expression and variation.



&#x20;  \*It does not identify statistically significant genes or establish associations with clinical stage.



&#x20;**7. Scientific Interpretation**



&#x20;  \*The analysis demonstrates that the GSE326778 dataset contains expression measurements across five AJCC clinical stage groups.



&#x20;  \*The successful matching of 1,152 sample identifiers with the corresponding clinical metadata provides a basis for stage-wise exploratory visualization.



&#x20;  \*The stage distribution indicates that Stage IIA is the most represented group in this dataset.



&#x20;  \*The expression distribution boxplot describes pooled expression measurements across stages, while the heatmap provides a more focused visual examination of selected variable probes.



&#x20;  \*The mean-versus-variability scatter plot provides an overview of variation across all probes.



Together, these visualizations support exploratory examination of the dataset and help identify potential directions for more advanced statistical analysis.



&#x20;**8. Limitations**



The following limitations should be considered when interpreting the results:



&#x20;   1. The analysis is primarily descriptive and exploratory.

&#x20;   2. The stage distribution reflects the composition of this dataset and cannot be interpreted as population-level breast cancer prevalence.

&#x20;   3. The expression distribution boxplot pools measurements across probes and samples; it does not identify gene-specific differences.

&#x20;   4. The heatmap includes only 50 selected samples rather than the complete sample collection.

&#x20;   5. The first 10 available samples in each stage were selected; this was not random sampling.

&#x20;   6. The 30 selected probes were chosen based on variance, not statistical significance.

&#x20;   7. Probe annotation was incomplete, with 1,058 probes remaining unmapped.

&#x20;   8. No formal differential expression analysis or multiple-testing correction was performed.

&#x20;   9. No independent validation or clinical biomarker assessment was conducted.

&#x20;  10. The visualizations cannot establish causal relationships between cancer stage and gene expression.



&#x20;**9. Future Scope**



&#x20;   Further analysis could improve the biological interpretation of the dataset.



Potential next steps include:



\- Differential gene expression analysis using appropriate statistical methods.

\- Multiple-testing correction using the Benjamini-Hochberg procedure.

\- Identification of genes associated with clinical stage.

\- Functional enrichment analysis using Gene Ontology and pathway databases.

\- Hierarchical clustering of samples and genes.

\- Independent validation using additional breast cancer datasets.

\- Investigation of potential prognostic molecular signatures.



These analyses would be required before drawing stronger conclusions about stage-associated molecular changes.



&#x20;**10. Conclusion**



* This project demonstrates a structured exploratory bioinformatics workflow using the publicly available GSE326778 breast cancer gene expression dataset.
* The work included dataset selection, expression data inspection, quality assessment, probe annotation mapping, clinical metadata extraction, sample matching, and four Python-based visualizations.
* The analysis successfully processed 1,152 samples and 22,283 probes, with 100% completeness of the numerical expression measurements.
* The resulting visualizations provide descriptive insights into clinical stage distribution, overall expression distributions, relative patterns among selected variable probes, and probe-level variability.
* Although the findings provide a useful foundation for further investigation, additional statistical testing and independent validation are necessary to identify reliable stage-associated molecular changes.



&#x20;**11. References**



1\. NCBI Gene Expression Omnibus (GEO). GSE326778: Stage-related transcriptional changes in HR-positive/HER2-negative breast cancer.  

&#x20;  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326778



2\. NCBI Gene Expression Omnibus. GPL96: Affymetrix Human Genome U133A Array.  

&#x20;  https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL96



3\. Barrett, T., et al. (2013). NCBI GEO: archive for functional genomics data sets—update. Nucleic Acids Research, 41(Database issue), D991–D995.  

&#x20;  https://doi.org/10.1093/nar/gks1193



4\. Benjamini, Y., and Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. Journal of the Royal Statistical Society: Series B, 57(1), 289–300.  

&#x20;  https://doi.org/10.1111/j.2517-6161.1995.tb02031.x



\---



**End of Report**

