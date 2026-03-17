import nltk
import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# --------------- PREPROCESSING ---------------
nltk.download('stopwords', quiet=True)
nltk.download('wordnet',   quiet=True)

TRAIN_DIR='./data/raw_data/train.csv'
TEST_DIR='./data/raw_data/test.csv'

LABEL_MAP = {1: 'World', 2: 'Sports', 3: 'Business', 4: 'Sci/Tech'}
STOP_WORDS  = set(stopwords.words('english'))
EXTRA_SW    = {'href', 'lt', 'gt', 'ii', 'iii', 'ie',
               'quot', 'com', 'ap', 'said', 'would', 'reuters', 'afp', 'amp'}

HTML_TAG_RE   = re.compile(r'<.*?>')
URL_RE        = re.compile(r'https?://\S+|www\.\S+')
SOURCE_RE     = re.compile(r'^(reuters|ap|afp|forbes\.com|usatoday\.com)\s*-\s*')
CITY_SRC_RE   = re.compile(r'^[a-z\s/]+\((reuters|ap|afp)\)\s*-\s*')

STEMMER = PorterStemmer()

MINIMAL_PATH = './data/cleaned_data/minimal'
CLASSICAL_PATH = './data/cleaned_data/classical'