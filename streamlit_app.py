# streamlit_app.py
import streamlit as st
import pandas as pd
from wta_ilp import load_data, run_ilp
from wta_ga import WTAGA

st.title('Weapon Target Allocation — Demo')
weapons_file = st.file_uploader('Upload weapons.csv', type='csv')
targets_file = st.file_uploader('Upload targets.csv', type='csv')
probs_file = st.file_uploader('Upload probabilities.csv', type='csv')

solver = st.selectbox('Solver', ['ILP (PuLP)','Genetic Algorithm'])

if st.button('Run'):
    if not (weapons_file and targets_file and probs_file):
        st.error('Upload all three CSVs')
    else:
        W = pd.read_csv(weapons_file)
        T = pd.read_csv(targets_file)
        P = pd.read_csv(probs_file)
        if solver == 'ILP (PuLP)':
            assignments, obj = run_ilp(W, T, P)
            st.write('Objective:', obj)
            if assignments:
                st.table(pd.DataFrame(assignments, columns=['weapon','target']))
            else:
                st.write('No assignments found.')
        else:
            ga = WTAGA(W, T, P, pop_size=80, gens=150)
            best, score = ga.run()
            st.write('GA score (expected value):', score)
            df = pd.DataFrame({'weapon': list(ga.weapons), 'assigned_target': best})
            st.table(df)
