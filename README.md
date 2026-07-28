## Project Overview

This project investigates differences in heart rate and heart rate variability between younger and older individuals using the Fantasia heart rate dataset.

The analysis focuses on several heart rate variability metrics, including:

* Mean heart rate in beats per minute
* Root Mean Square of Successive Differences (RMSSD)
* Percentage of successive RR intervals differing by more than 50 milliseconds (pNN50)
* Poincaré plots of consecutive RR intervals

Statistical tests and data visualisations are used to examine how these measurements vary according to age group and sex.

## Objectives

The main objectives of this project are to:

1. Combine heart rate variability measurements with participant information.
2. Process normal-to-normal RR intervals from individual recordings.
3. Produce Poincaré plots to visualise beat-to-beat variability.
4. Compare mean heart rate and RMSSD between younger and older participants.
5. Examine associations between age, sex, RMSSD, pNN50 and mean heart rate.
6. Discuss the limitations of using a t-test for heart rate variability analysis.

## Dataset

The project uses the Fantasia dataset, which contains heart rate recordings from:

* 10 younger individuals
* 10 older individuals

Participant information includes age and sex. Heart rate measurements include mean BPM, RMSSD and pNN50.

The dataset is not included in this repository unless its original licence permits redistribution.

## Methods

### Data Preparation

The heart rate variability measurements were merged with participant information using the recording filename.

For the Poincaré plot analysis, only normal-to-normal RR intervals were retained. Rows containing missing values were removed before visualisation.

### Statistical Analysis

Independent-samples t-tests were used to compare:

* Mean BPM between younger and older participants
* RMSSD between younger and older participants

Additional exploratory comparisons were conducted according to sex for:

* RMSSD
* Mean BPM
* pNN50

### Visualisation

The project includes:

* Poincaré plots
* Box plots
* Scatter plots
* Regression trend lines
* Mean and standard-error visualisations

## Key Findings

The analysis found no statistically significant difference in mean BPM between the younger and older groups.

However, RMSSD was significantly higher in the younger group, suggesting that younger participants had greater heart rate variability than older participants.

The Poincaré plots supported this result. Younger participants generally showed a wider dispersion of consecutive RR intervals, while older participants showed tighter clustering.

These findings suggest that heart rate variability may be more sensitive to ageing than mean heart rate.

## Limitations

The dataset contains only 20 participants, consisting of 10 younger and 10 older individuals. This small sample size limits the generalisability of the findings.

The independent-samples t-test is also sensitive to outliers and does not capture the temporal structure or complexity of heartbeat recordings.

Future analysis could consider:

* Non-parametric statistical tests
* Detrended Fluctuation Analysis
* Additional frequency-domain HRV measurements
* Larger and more diverse participant samples

## Technologies

The analysis was completed using Python and Jupyter Notebook.

Main libraries:

* pandas
* NumPy
* Matplotlib
* seaborn
* SciPy
* hrv

## Repository Structure

```text
heart-rate-variability-analysis/
├── README.md
├── hrv_analysis.ipynb
├── requirements.txt
├── .gitignore
├── data/
└── figures/
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/heart-rate-variability-analysis.git
cd heart-rate-variability-analysis
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Open the notebook:

```bash
jupyter notebook hrv_analysis.ipynb
```

## Author

Zhaojun Yao

MSc Data Science
University of Exeter
