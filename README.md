## Author

```text
Prayash Poudel
University of the West of England (UWE Bristol)
Module: AI for Search and Optimisation
```

# Travelling Salesman Problem

## Project Overview

This project implements and compares different search and optimisation algorithms to solve the Travelling Salesman Problem (TSP).

The implemented algorithms are:

- Simple Hill Climbing
- Steepest Hill Climbing
- Stochastic Hill Climbing
- Simulated Annealing
- Genetic Algorithm

## Project Structure

```text

AI_Search_Optimisation_Project/
	-data/
		--cities.csv
	-notebooks/
		--01_setup.ipynb
		--02_hill_climbing.ipynb
		--03_simulated_annealing.ipynb
		--04_genetic_algorithm.ipynb
		--05_algorithm_comparison.ipynb
	-results/
	-src/
		--tsp_shared_code.py
	-README.md

- `data/` – Contains the city coordinates dataset.
- `notebooks/` – Contains implementations and experiments.
- `results/` – Stores experimental results and best routes.
- `src/` – Contains shared Python functions.

```

## Hardware Requirements

- Standard desktop or laptop.
- No dedicated GPU required.
- 4 GB Ram and at least 256 GB storage for datasets and experimental results is recommended for smooth running but is not absolutely required.

## Software Requirements

- Python 3
- JupyterLab or Jupyter Notebook
- Pandas
- Matplotlib
- SciPy

I developed this project using JupyterLab on the university CST Cloud environment.

## Running the Project

1. Clone or download the repository.
2. Open the project folder in JupyterLab.
3. Install the required libraries using the installation cell in `01_setup.ipynb`.
4. Run the notebooks in numerical order from 01 to 05.
5. Run all cells within each notebook in order.

Experimental results are saved in the results folder automatically.

## Experimental Settings

- Problem sizes: 10, 20, 30, 40 and 50 cities.
- Runs: 30 per algorithm per problem size.
- Evaluation budget: 50,000 per run.
- Final experiment seeds: 0–29.
- Separate seeds used for parameter tuning.