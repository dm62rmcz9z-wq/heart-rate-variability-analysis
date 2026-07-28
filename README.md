# Heart Rate Variability Analysis

Heart rate variability analysis comparing younger and older adults using Python, HRV metrics, statistical testing and Poincaré plots.

## Project Overview

This project investigates differences in heart rate and heart rate variability between younger and older adults using the Fantasia ECG dataset.

Annotated heartbeat recordings are processed to calculate heart rate variability metrics. The project then uses statistical testing and data visualisation to compare the younger and older participant groups.

The analysis includes Poincaré plots, independent-samples t-tests and visual comparisons of heart rate variability according to age and sex.

## Objectives

The main objectives of this project are to:

- Process annotated ECG heartbeat recordings.
- Identify normal-to-normal heartbeat intervals.
- Calculate heart rate and heart rate variability metrics.
- Compare younger and older participant groups.
- Create Poincaré plots to visualise beat-to-beat variability.
- Test whether Mean BPM and RMSSD differ between age groups.
- Explore relationships between heart rate variability, age and sex.
- Evaluate the suitability and limitations of the t-test for this analysis.

## Dataset

The project uses the Fantasia heart rate dataset, which contains ECG recordings from 20 healthy participants:

- 10 younger adults
- 10 older adults
- Equal numbers of male and female participants

Each recording is approximately 120 minutes long and was collected while the participant watched the film *Fantasia* in a supine position.

The heartbeat files contain the timing and classification of each recorded heartbeat.

## HRV Metrics

The following heart rate variability metrics are calculated:

- **Mean NN:** Mean duration of normal-to-normal heartbeat intervals.
- **Mean BPM:** Mean number of heartbeats per minute.
- **SDNN:** Standard deviation of all normal-to-normal intervals.
- **RMSSD:** Root mean square of successive differences between normal-to-normal intervals.
- **pNN20:** Percentage of successive interval differences greater than 20 milliseconds.
- **pNN50:** Percentage of successive interval differences greater than 50 milliseconds.

## Project Files

### `hrv.py`

Contains the main heartbeat-processing code.

The script:

- Reads individual heartbeat CSV files.
- Removes rows containing missing values.
- Calculates intervals between consecutive heartbeats.
- Identifies normal-to-normal intervals.
- Calculates Mean NN, Mean BPM, SDNN, RMSSD, pNN20 and pNN50.
- Returns `None` for HRV metrics when fewer than 500 valid intervals are available.
- Processes multiple heartbeat recordings.
- Handles errors while continuing to process valid files.
- Saves the calculated results as `fantasia.csv`.

### `hrv_analysis.ipynb`

Contains the exploratory analysis, statistical testing and visualisation.

The notebook includes:

- Loading the calculated HRV results.
- Merging HRV measurements with participant age and sex information.
- Displaying the complete processed dataset.
- Creating Poincaré plots for the participant recordings.
- Comparing younger and older participant groups.
- Performing independent-samples t-tests.
- Visualising Mean BPM and RMSSD by age group.
- Exploring RMSSD, Mean BPM and pNN50 according to age and sex.
- Discussing the statistical results and limitations.

## Repository Structure

```text
heart-rate-variability-analysis/
├── README.md
├── requirements.txt
├── hrv.py
├── hrv_analysis.ipynb
│
└── Upload-Coursework2-2/
    ├── investigating_hrv_dataset/
    │   ├── y01.csv
    │   ├── y02.csv
    │   └── ...
    │
    ├── fantasia_individuals.csv
    │
    └── File_out/
        └── fantasia.csv
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/heart-rate-variability-analysis.git
```

Enter the repository folder:

```bash
cd heart-rate-variability-analysis
```

Install the required Python packages:

```bash
python3 -m pip install -r requirements.txt
```

## Running the Project

Run the heartbeat-processing script:

```bash
python3 hrv.py
```

The processed HRV results will be saved to:

```text
Upload-Coursework2-2/File_out/fantasia.csv
```

Open the analysis notebook:

```bash
jupyter notebook hrv_analysis.ipynb
```

Run the notebook cells from top to bottom.

## Technologies Used

- Python
- pandas
- NumPy
- Matplotlib
- seaborn
- SciPy
- Jupyter Notebook

## Statistical Analysis

Independent-samples t-tests are used to compare:

- Mean BPM between younger and older adults.
- RMSSD between younger and older adults.

The project also uses graphical analysis to examine the distribution of the measurements and compare the statistical findings with the patterns shown by the Poincaré plots.

## Main Findings

The analysis found no statistically significant difference in Mean BPM between the younger and older participant groups.

RMSSD was higher among younger participants, indicating greater beat-to-beat heart rate variability in the younger group.

The Poincaré plots also generally showed wider dispersion for younger participants and tighter clustering for older participants.

These results suggest that heart rate variability may show age-related differences that are not apparent from mean heart rate alone.

## Limitations

The dataset contains only 20 participants, which limits the generalisability and statistical power of the analysis.

The independent-samples t-test also relies on assumptions including independence, approximate normality and appropriate treatment of variance.

The test may be sensitive to:

- Small sample size
- Outliers
- Non-normal distributions
- Unequal group variances

Alternative approaches could include non-parametric tests, additional HRV metrics and analysis using a larger participant sample.

## Author

**Zhaojun Yao**

MSc Data Science  
University of Exeter
