# Automated Normalization Prototype (1NF–3NF)

This repository contains the prototype implementation developed for the WAB  
**“Automated Normalisation: An Empirical Comparison of an Automated Prototype and Manual Analysis for 1NF–3NF Detection.”**

The code provides a proof-of-concept tool for automatically detecting normalization-relevant issues in relational datasets and generating normalized schema variants up to Third Normal Form (3NF). It is intended to support empirical evaluation rather than to serve as a production-ready normalization system.

---

## Purpose and Scope

The prototype was developed to support the following research goal:

> To evaluate whether automated, data-driven normalization can approximate the findings of a careful manual normalization analysis.

Accordingly, the code focuses on:
- instance-based detection of normalization-relevant patterns,
- reproducibility and transparency of the analysis process,
- pragmatic heuristics rather than semantic inference.

The implementation deliberately avoids schema-level assumptions (e.g., predefined keys or constraints) and operates solely on the observed data.

---

## Supported Functionality

The prototype performs the following steps for each input dataset:

### 1. Data Ingestion
- Imports CSV files into a relational representation using SQLite.
- Treats each dataset as a single initial relation without predefined constraints.

### 2. Automated Detection
The tool automatically detects normalization-relevant patterns using data-driven heuristics:

- **Candidate primary keys**  
  Attribute combinations of size one to three that uniquely identify rows.

- **First Normal Form (1NF) violations**  
  Detection of multivalued attributes based on repeated delimiter-separated values in textual columns.

- **Second Normal Form (2NF) indicators**  
  Empirical detection of partial functional dependencies with respect to candidate keys.

- **Third Normal Form (3NF) indicators**  
  Detection of transitive dependencies inferred from value cardinalities and instance-level regularities.

### 3. Automated Normalization
- Generates normalized schema variants up to 3NF.
- Introduces auxiliary tables and foreign key constraints where applicable.
- Removes redundant attributes based on detected dependencies.

### 4. Contextual Measurements
For each dataset, the prototype records:
- query execution time for a fixed set of basic queries,
- Python-level memory usage during execution,
- database file size before and after normalization.

These measurements are collected for contextual comparison and are **not** intended as workload-specific performance benchmarks.

---

## Methodological Notes

- Functional dependencies are inferred **empirically** from the concrete dataset instance.
- All detection heuristics are instance-dependent and may not generalize beyond the observed data.
- The prototype does **not** incorporate domain semantics or external knowledge.
- Automated results are intended to support, not replace, manual schema design.

These design choices reflect the methodological framing of the accompanying thesis.

---

## Repository Structure

```
├── data/                                      # Folder for all the data
├── data/DBs/                                  # Where .db files will be generated (create the folder if needed!)
│   ├── Air_Quality.csv                         
│   ├── Earthquake_Epicenter_(1971-2008).csv    
│   └── Air_Quality.csv                         
├── wab3.ipynb                                 # Code for automated normalization 
├── wab3_manual.py                             # Code for running manual normalization and simple checks of the .db files
├── requirements.txt                           # Pip packages needed
└── readme.md                                  
```
---

## Reproducibility

The prototype is designed to be deterministic under fixed input data and parameters.  
Each dataset is processed independently, and database state is reset between runs.

To reproduce results:
1. Place CSV files in the `/data/` directory.
2. Execute the ``wab3.ipynb`` script(s).
3. Inspect generated database files and console output.

---

## Intended Audience

This repository is intended for:
- academic review in the context of the accompanying WAB,
- inspection of the implemented normalization logic,
- understanding the experimental procedure described in the thesis.

It is **not** intended for production use.

---

## License and Use

This code is provided for academic and evaluation purposes only.  
No guarantees are made regarding correctness beyond the scope discussed in the thesis.

---

## Acknowledgments

This prototype was developed as part of a university coursework project.  
AI-based tools were used for assistance in brainstorming, phrasing, and code scaffolding.  
All conceptual decisions, experimental design choices, and interpretations are the author’s own.
