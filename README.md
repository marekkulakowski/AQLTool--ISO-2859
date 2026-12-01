# AQLTool

A script that generates accepted/rejected values, sample size and letter code ​​for a given lot size, inspection level and AQL thresholds (in accordance with ISO 2859). Includes a GUI in Tkinter. Using pandas i extracted a table from the standard and embedded it into the code. The current version allows for the calculation of values ​​for normal inspection and a single sampling plan (the most commonly used method). Further development of the tool is planned.

<img width="585" height="555" alt="image" src="https://github.com/user-attachments/assets/f2a2ca10-2ee0-44cb-8c4c-c43430f47d23" />

## ISO 2859 Standard (AQL Sampling)
**ISO 2859** defines acceptance sampling plans and procedures by attributes indexed by **Acceptable Quality Limit (AQL)** for lot-by-lot quality inspection.
* **Purpose:** Provides a structured way to accept or reject production lots using sample inspection without inspecting 100% of units, balancing producer and consumer risk while tracking process stability.
* **Application:** Used in quality control (incoming goods, in-process checks, and final inspection) to determine sample size code letters, sample sizes, and acceptance/rejection numbers (`Ac` / `Re`) based on lot size, inspection level, and AQL values.
* **Key mechanisms:** Covers general and special inspection levels, single/double/multiple sampling plans, and rules for switching between normal, tightened, and reduced inspection.
