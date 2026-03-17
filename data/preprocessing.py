import pandas as pd
from utils import load_data
from config import LABEL_MAP, TRAIN_DIR, TEST_DIR, MINIMAL_PATH, CLASSICAL_PATH
import re
from utils import clean_html, preprocess_minimal, preprocess_classical, save_data
import os

def pipeline(dir: str):
    '''
    Pipeline preprocessing raw data
    '''
    df = load_data(dir)
    
    df['Label'] = df['ID'].map(LABEL_MAP)
    df = df.drop(columns='ID')

    minimal_df = df.copy()
    classical_df = df.copy()

    for column in df.columns[:-1]:
        minimal_df[column] = minimal_df[column].apply(preprocess_minimal)
        classical_df[column] = classical_df[column].apply(preprocess_classical)
    return minimal_df, classical_df

    
def main():
    train_minimal_df, train_classical_df = pipeline(TRAIN_DIR)
    test_minimal_df, test_classical_df = pipeline(TEST_DIR)

    save_data(dir=MINIMAL_PATH, endpoint='train.csv', df=train_minimal_df)
    save_data(dir=MINIMAL_PATH, endpoint='test.csv', df=test_minimal_df)
    save_data(dir=CLASSICAL_PATH, endpoint='train.csv', df=train_classical_df)
    save_data(dir=CLASSICAL_PATH, endpoint='test.csv', df=test_classical_df)

main()