# Network KPI Analysis

A Python-based network performance analysis project designed to analyze Key Performance Indicators (KPIs) of telecom network cells. The project uses Advanced Python concepts, NumPy, Pandas, decorators, generators, and data visualization to evaluate network health and identify poorly performing cells.

## Project Overview

The system reads network KPI data from a CSV dataset and performs validation, statistical analysis, network performance analysis, and visualization.

The project analyzes important network parameters such as:

* RSRP
* SINR
* Latency
* Throughput
* Packet Loss
* Connected Users

Each network cell is evaluated using predefined KPI thresholds to identify performance issues and determine the worst-performing cells.

## Features

* CSV-based network KPI data processing
* Dataset validation using `KPIValidator`
* KPI analysis using `KPIAnalyzer`
* Report generation using `ReportGenerator`
* Function execution time measurement using decorators
* Function activity logging
* Generator-based detection of bad KPIs
* NumPy statistical analysis
* Pandas-based network KPI analysis
* Network performance visualizations

## Advanced Python Concepts

The project implements object-oriented programming using separate classes for validation, analysis, and report generation.

Custom decorators are used to measure function execution time and log function execution.

A generator named `yield_bad_kpis()` processes network cells one at a time and yields only cells containing poor KPI values.

## NumPy Analysis

NumPy is used to calculate the following statistical measures:

* Mean
* Median
* Variance
* Standard Deviation

These calculations are performed on RSRP, SINR, Latency, and Throughput.

## Pandas Analysis

Pandas is used to perform network-level analysis including:

* Average RSRP per site
* Average network latency
* Identification of the worst 10 cells
* Peak traffic hour detection

A severity score is calculated using KPI thresholds to rank poorly performing network cells.

## Data Visualization

The project provides the following visualizations:

* Throughput Trend
* Latency Trend
* SINR Distribution
* RSRP Heatmap
* KPI Correlation Matrix

These visualizations help identify network trends, signal quality issues, congestion, and relationships between different KPIs.

## Project Structure

```text
network-kpi-analysis/
│
├── data/
│   └── network_kpi.csv
│
├── main.py
├── analyzer.py
├── validator.py
├── report_generator.py
├── decorator.py
├── visualisations.py
├── README.md
└── .gitignore
```

## Technologies Used

* Python
* NumPy
* Pandas
* Matplotlib
* Seaborn

## How to Run

Create and activate a Python virtual environment, install the required dependencies, and run the main Python file.

```bash
python3 -m venv venv
source venv/bin/activate
pip install pandas numpy matplotlib seaborn
python main.py
```

## Conclusion

The Network KPI Analysis project provides a structured approach to validating and analyzing telecom network performance data. It combines statistical analysis, KPI-based cell evaluation, and visual reporting to identify network performance problems and understand overall network behaviour.

## Author
Vibhuti Chaddha
