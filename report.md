# Weapon Target Allocation — Internship Report

## Introduction
This report accompanies the Weapon Target Allocation (WTA) project. It describes problem, models, experiments and conclusions.

## Model & Methods
See code files for ILP (PuLP), OR-Tools CP-SAT variant, and a Genetic Algorithm heuristic.

## Experiments
Use `simulate.py` to run randomized tests comparing ILP and GA.

## Results & Conclusions
Include sample outputs from runs and discuss tradeoffs: ILP gives optimal solution but can scale poorly; GA gives fast approximations.

## Future Work
- Linearize multi-shot thresholds
- Multi-stage allocation
- Integrate sensor uncertainty
