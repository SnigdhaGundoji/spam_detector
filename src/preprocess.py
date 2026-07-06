import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
import nltk
nltk.download('punkt')
#nltk.download("punkt_tab")
nltk.download('stopwords')
stemmer = PorterStemmer()
stops=set(stopwords.words('english'))
def clean_text(text):
    # Remove special characters and digits
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    # Convert to lowercase
    text = text.lower()
    words=word_tokenize(text)
    words=[stemmer.stem(word) for word in words if word not in stops]
    return ' '.join(words)