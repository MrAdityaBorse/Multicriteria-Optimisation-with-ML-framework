# Multicriteria-Optimisation-with-ML-framework

A Reinforcement Learning (RL) based machine learning pipeline for multi-objective structural optimisation, specifically developed to optimise automotive crash box structural parameters for crashworthiness metrics.

## Project Pipeline & Features

This framework employs a comprehensive, data-driven methodology consisting of the following key stages:

* **FE Data Generation:** Runs a two-step Abaqus workflow (eigenmode analysis followed by an explicit impact simulation on an imperfect crash box) and parses the results into `model_database` files for seeds 1 to 10.
* **Synthetic Data Generation:** Utilises Generative Adversarial Networks (GANs) for synthetic data augmentation.
* **Surrogate Modelling:** Incorporates data analysis and a tree-based Finite Element (FE) surrogate model (XGBoost).
* **Design Space Mapping:** Identifies 6 specific configurations within the objective design space to rigorously test the robustness of the ML pipeline.
* **Agent Benchmarking:** Conducts baseline testing to identify the most suitable and efficient RL agent for the highly constrained optimisation environment.
* **Reward Engineering:** Formulates and evaluates appropriate reward functions to robustly handle conflicting multi-objective criteria.
* **Sensitivity Analysis:** Performs a final sensitivity study to validate the chosen RL agent and reward pairing across all 6 predefined configurations.
* **Physical Ground-Truth Validation:** Validates the RL-predicted optimal designs (evaluating 1 configuration from each of the 3 main design zones) against actual high-fidelity FE simulations to ensure physical plausibility and success.

## Prerequisites

### Core Software
* **Abaqus** (for eigenmode analysis, explicit Finite Element simulations, and validation)
* **Python 3.x**

### Virtual Environment Dependencies
To run this pipeline, set up a virtual environment and install the following libraries. 

**Reinforcement Learning & Deep Learning:**
* `stable-baselines3` (SB3)
* `gymnasium`
* `tensorflow`

**Machine Learning & Data Processing:**
* `xgboost`
* `scikit-learn` (sklearn)
* `pandas`
* `numpy`
* `joblib`

**Visualisation:**
* `matplotlib`
* `seaborn`

**Utilities & Standard Libraries:**
* `tqdm` (specifically `tqdm.notebook` for Jupyter environments)
* `glob`
* `sys`
* `time`

## Getting Started

To replicate the study or explore the framework, it is recommended to navigate through the folders in sequential order. Each folder contains the necessary scripts, datasets, and the pre-computed results from our runs.

1. **FE Data Generation** (FEM simulations scripts ABAQUS)
   - What it does: Contains the Abaqus scripts used to generate the Finite Element (FE) dataset from scratch through a three-part workflow: (1) an eigenmode analysis to extract buckling modes, (2) an explicit impact simulation using the crash box with geometric imperfections, and (3) a data parsing routine that compiles the simulation outputs into a `model_database` for each seed from 1 to 10.
   - Usage: Run these scripts in Abaqus to regenerate the FE databases across seeds 1 to 10. If you prefer to use the pre-computed FE database directly, you can skip this step and start at step 2 (0 surrogate training).
2. **Data Analysis & Surrogate Training** (0 surrogate training)
   - What it does: Contains the finite element (FE) database and scripts for initial exploratory data analysis, including identifying the 6 configurations and mapping the distinct design zones. It also houses the Generative Adversarial Network (GAN) implementation for synthetic data generation, the XGBoost surrogate model training scripts, and the evaluation scripts to test the trained surrogate's prediction quality.
   - Usage: Start here to analyse the dataset (Data analysis.ipynb) and define the objective space (Config_finder.ipynb). Then, run the training scripts (surrogate_training.ipynb) to generate the surrogate model and normalisation file (surrogate_training.json and output_scaler.bin files) and execute the evaluation scripts (reliability_plot.ipynb) to verify their predictive accuracy before moving on to the Reinforcement Learning environments.
3. **RL Agent Baseline Testing** (1 Basetesting)
   - What it does: Contains the scripts used to evaluate various Reinforcement Learning algorithms (e.g., PPO, SAC, DDPG) against the surrogate environment.
   - Usage: Use this folder to see how the initial baseline agents (Stable Baselines-3: A2C, DQN, PPO and R-PPO) perform and to identify the most stable algorithm for the crashworthiness optimisation problem.
4. **Reward Engineering** (2 reward engg)
   - What it does: Focuses on formulating the mathematical reward function. It contains the comparison between different reward strategies (e.g., sparse, dense vs. weighted).
   - Usage: Run these scripts to observe how shaping the reward landscape impacts the convergence speed and accuracy of the chosen RL agent.
5. **Final Sensitivity Study** (3 Final sensitivity study)
   - What it does: Tests the robustness of the fully engineered RL pipeline across the 6 identified configurations within the objective design space.
   - Usage: Execute these notebooks to generate the final convergence plots, efficiency bar charts, and robustness metrics for the multi-criteria optimisation.
6. **Physical FEA Validation** (4 Validation_FE_based)
   - What it does: Contains the Abaqus scripts and setup files required to validate the RL agent's predicted optimal designs against explicit physical FE simulations.
   - Usage: Use this folder to run the final ground-truth verification of the predicted structural parameters across the three distinct design zones with the chosen RL agent-reward pairing and run for five seed values to test the statistical robustness.