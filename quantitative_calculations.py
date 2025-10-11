#!/usr/bin/env python3
"""quantitative_calculations.py
Reproduces descriptive and inferential summaries from prepost_composites.csv, inferential_results.csv, and bootstrap_cohen_d.csv.
No LaTeX generation here — outputs CSV summaries and simple plots (optional).
Requires: pandas, numpy, scipy, matplotlib (optional)
"""
import pandas as pd
import numpy as np
from pathlib import Path
from scipy import stats
def load_data(path='.'):
    base = Path(path)
    prepost = pd.read_csv(base / 'prepost_composites.csv')
    infer = pd.read_csv(base / 'inferential_results.csv')
    boot = pd.read_csv(base / 'bootstrap_cohen_d.csv')
    cron = pd.read_csv(base / 'cronbach_alpha.csv')
    return prepost, infer, boot, cron

def summary_stats(prepost):
    print('Descriptive summary by construct/cohort/time:')
    print(prepost.groupby(['construct','cohort','time']).agg({'n':'sum','mean':['mean'],'sd':'mean'}))

def main():
    prepost, infer, boot, cron = load_data('.')
    summary_stats(prepost)
    print('\nInferential table:')
    print(infer)
    print('\nBootstrapped d:')
    print(boot)
    print('\nCronbach alpha table:')
    print(cron)

if __name__ == '__main__':
    main()
