Majority Illusion Simulation
============================

This project simulates the Majority Illusion — a phenomenon where a globally rare behavior appears common locally due to the influence of highly connected nodes.

----------------------------------------
Project Overview
----------------------------------------
The simulation uses a Barabási–Albert (BA) scale-free network to model how degree-based minority labeling can distort local perceptions of majority.

The script generates network visualizations and histograms before and after flipping top-degree nodes.

----------------------------------------
Files and Structure
----------------------------------------
sim.py                      - Main simulation script
majority_illusion_sim/       - Folder where output images are saved
    ├── before.png
    ├── after.png
    ├── hist_before.png
    ├── hist_after.png
    └── bar.png

----------------------------------------
Parameters
----------------------------------------
n               - Number of nodes (default: 120)
m               - Edges per new node (default: 2)
minority_frac   - Fraction of minority (red) nodes (default: 0.12)
flip_k          - Number of top-degree minority nodes flipped to blue (default: 5)
seed            - Random seed for reproducibility (default: 42)
save_folder     - Output folder (default: "majority_illusion_sim")

----------------------------------------
How to Run
----------------------------------------
1. Install dependencies:
   pip install networkx matplotlib numpy

2. Run the script:
   python sim.py

3. Output images will be saved in:
   majority_illusion_sim/

----------------------------------------
Output Description
----------------------------------------
before.png       - Network before flipping top hubs
after.png        - Network after flipping top hubs
hist_before.png  - Histogram of local red fractions before flipping
hist_after.png   - Histogram of local red fractions after flipping
bar.png          - Bar comparison of illusion strength before and after

----------------------------------------
Concept Summary
----------------------------------------
The Majority Illusion demonstrates how a small minority can appear as a majority locally if minority members are highly connected. This effect explains biased perceptions in social and information networks.


