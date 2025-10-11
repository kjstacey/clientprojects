#!/usr/bin/env python3
"""qualitative_extraction.py
Performs basic loading and summary of qualitative CSVs produced by keyword-assisted pipeline.
No LaTeX generation.
"""
import pandas as pd
from pathlib import Path
def main(path='.'):
    base = Path(path)
    counts = pd.read_csv(base / 'qual_theme_counts.csv')
    quotes = pd.read_csv(base / 'qual_representative_quotes.csv')
    print('Theme counts:')
    print(counts)
    print('\nRepresentative quotes:')
    print(quotes)

if __name__ == '__main__':
    main()
