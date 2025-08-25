# WTA-DRDO-Internship Project

## Files
- wta_ilp.py : ILP model using PuLP
- wta_ortools.py : CP-SAT model using OR-Tools
- wta_ga.py : Genetic Algorithm heuristic
- simulate.py : simple simulator to compare methods
- streamlit_app.py : Streamlit demo UI
- sample_data/ : sample CSVs
- report.md : short report template
- requirements.txt : Python dependencies

## Quick start (VSCode)
1. Open this folder in VSCode.
2. Create a virtual env: `python -m venv venv` then activate it.
3. Install deps: `pip install -r requirements.txt`
4. Run ILP: `python wta_ilp.py`
5. Run GA: `python wta_ga.py`
6. Run Streamlit demo: `streamlit run streamlit_app.py`
