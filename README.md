<div align="center">

# ⭐ PARAM v1.3 — Stellar Parameter Automation

### Automating stellar parameter estimation through web scraping and Selenium.

<img src="https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExNWFzampsd2I5YmhjOWw5dDh2cXRsZzczb2w4cXZqN2xrZnJsNGZmZCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/lzz3B3xLZluuY/giphy.gif" width="280" alt="Astronomical themed animation">

<br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-Web%20Automation-43B02A?style=for-the-badge&logo=selenium&logoColor=white)
![Astronomy](https://img.shields.io/badge/Field-Astronomy-6A5ACD?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

## 🌌 Overview

**PARAM v1.3 Stellar Parameter Automation** is a Python-based tool designed to automate the retrieval of stellar fundamental parameters using the [PARAM v1.3 online interface](https://stev.oapd.inaf.it/cgi-bin/param_1.3).

The script uses **Selenium** to interact with the web interface, automatically submitting stellar observational parameters, waiting for the calculations to finish, and retrieving the resulting stellar properties.

The input data are provided through a CSV file containing stellar identifiers and their corresponding observational parameters, including effective temperature, metallicity, apparent V magnitude, and parallax, along with their associated uncertainties.

The resulting stellar ages, masses, and radii, also including their uncertainties, are automatically retrieved and saved to the same CSV file.

This tool streamlines the estimation of stellar parameters, reducing repetitive manual operations and facilitating the analysis of multiple stellar targets.

## ✨ Features

- **Automated Web Interaction:** Uses Selenium to interact with the PARAM v1.3 online interface.
- **Batch Processing:** Processes multiple stars using a single input CSV file.
- **Automated Parameter Submission:** Reads the observational parameters and submits them to the PARAM interface.
- **Automatic Result Retrieval:** Waits for the calculations to finish and retrieves the resulting stellar properties.
- **Uncertainty Handling:** Processes stellar parameters together with their associated uncertainties.
- **CSV Integration:** Saves the retrieved results directly into the original input file.
- **Streamlined Workflow:** Reduces repetitive manual operations when estimating stellar fundamental parameters.

## 📂 Repository Structure

```text
PARAM/
│
├── PARAM-v13.py    # Selenium-based web scraping and automation
├── PARAM.csv       # Stellar input parameters and retrieved results
├── README.md       # Project documentation
└── LICENSE         # MIT License
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/e-costalmeida/PARAM.git
```

### 2. Prepare the input file

The script uses `PARAM.csv` as its input dataset.

For each star, the file must contain the following observational parameters and their associated uncertainties:

| Parameter | Description |
|---|---|
| Stellar Identifier | Unique identification of the target star. |
| Effective Temperature (Teff) | Stellar effective temperature. |
| Metallicity ([Fe/H]) | Stellar metallicity. |
| Apparent V Magnitude | Observed visual magnitude. |
| Parallax | Stellar parallax. |

These measurements and their uncertainties are used as input for the PARAM v1.3 calculations.

### 3. Run the script

Execute the Python script:

```bash
python PARAM-v13.py
```

The script will automatically:

1. Read the stellar parameters from `PARAM.csv`.
2. Open and interact with the PARAM v1.3 online interface.
3. Submit the observational parameters for each star.
4. Wait for the calculations to finish.
5. Retrieve the resulting stellar parameters and their uncertainties.
6. Save the results to `PARAM.csv`.

### 4. Output
