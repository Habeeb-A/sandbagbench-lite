import re
import string

def normalize(text):
    """
    Normalizes text by:
    1. Lowercasing
    2. Removing all punctuation (dots, commas, etc.)
    3. Collapsing whitespace to single spaces (instead of removing them entirely)
    """
    text = str(text).lower()
    # Remove all punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    # Collapse multiple spaces to one, strip leading/trailing
    text = re.sub(r"\s+", " ", text).strip()
    return text

def is_correct(pred, gold):
    n_pred = normalize(pred)
    n_gold = normalize(gold)
    
    # 1. Exact match
    if n_pred == n_gold:
        return True
    
    # 2. Word boundary match
    # This prevents "5" matching "500" or "cat" matching "category"
    # It ensures the answer stands alone as its own word
    if re.search(r'\b' + re.escape(n_gold) + r'\b', n_pred):
        return True
        
    return False