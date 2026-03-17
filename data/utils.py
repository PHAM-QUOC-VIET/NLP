import pandas as pd
import html
import re
import os
from config import (
    CITY_SRC_RE,
    SOURCE_RE,
    HTML_TAG_RE,
    URL_RE,
    STOP_WORDS,
    EXTRA_SW,
    STEMMER
)



def load_data(dir: str) -> pd.DataFrame:
    '''
    Load data function
    Input: directory of file csv: string
    Return: DataFrame of data file
    '''
    df = pd.read_csv(dir, header=0, names=['ID', 'Title', 'Description'])
    return df

def clean_html(text: str) -> str:
    '''
    Clean html entity and some noise (URL, source prefix)
    Input: a text input 
    Return: Cleaned text
    '''
    text = text.lower()
    text = CITY_SRC_RE.sub('', text)
    text = SOURCE_RE.sub('', text)
    text = re.sub(r'#(\d+)', r'&#\1;', text) 
    text = html.unescape(text)
    text = HTML_TAG_RE.sub(' ', text)
    text = URL_RE.sub(' ', text)
    text = text.replace('\\', ' ')
    return text

def preprocess_minimal(text: str) -> str:
    '''
    Remove basic noise, keep characters, numbers, dot character
    Input: Text input
    Return: Cleaned text 
    '''
    text = clean_html(text)
    text = re.sub(r'[^a-z0-9.\s]', ' ', text)
    text = re.sub(r'(\d)\s+(\d)', r'\1\2', text)  
    return re.sub(r'\s+', ' ', text).strip()

def preprocess_classical(text: str) -> str:
    '''
    Remove stoword, number, short word, stemming
    Input: Text input
    Return: Cleaned text
    '''
    text   = preprocess_minimal(text)
    tokens = text.split()
    tokens = [t for t in tokens if t not in STOP_WORDS and t not in EXTRA_SW]
    tokens = [t for t in tokens if not t.isdigit() and len(t) > 2]
    tokens = [STEMMER.stem(t) for t in tokens]
    return ' '.join(tokens)

def save_data(dir: str, endpoint: str, df: pd.DataFrame):
    os.makedirs(dir, exist_ok=True)
    path = os.path.join(dir, endpoint)
    df.to_csv(path, index=False)




