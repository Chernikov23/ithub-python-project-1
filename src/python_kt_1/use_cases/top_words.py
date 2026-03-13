import re
from collections import Counter
import spacy
from nltk.stem import SnowballStemmer
try:
    nlp = spacy.load("ru_core_news_sm")
except Exception:
    nlp = None

stemmer = SnowballStemmer("russian")
STOP_WORDS = {"и", "в", "во", "не", "что", "он", "на", "я", "с", "со", "как", "а", "то", "все", "она", "так", "его", "но", "да", "ты", "к", "у", "же", "вы", "за", "бы", "по", "только", "ее", "мне", "было", "вот", "от", "меня", "еще", "нет", "о", "из", "ему", "теперь", "когда", "даже", "ну", "вдруг", "ли", "если", "уже", "или", "ни", "быть", "был", "него", "до", "вас", "нибудь", "опять", "уж", "вам", "ведь", "там", "потом", "себя", "ничего", "ей", "может", "они", "тут", "где", "есть", "надо", "ней", "для", "мы", "тебя", "их", "чем", "была", "сам", "чтоб", "без", "будто", "чего", "раз", "тоже", "себе", "под", "будет", "ж", "тогда", "кто", "этот", "того", "потому", "этого", "какой", "совсем", "ним", "здесь", "этом", "один", "почти", "мой", "тем", "чтобы", "нее", "сейчас", "были", "куда", "зачем", "всех", "никогда", "можно", "при", "наконец", "два", "об", "другой", "хоть", "после", "над", "больше", "тот", "через", "эти", "нас", "про", "всего", "них", "какая", "много", "разве", "три", "эту", "моя", "впрочем", "хорошо", "свою", "этой", "перед", "иногда", "лучше", "чуть", "том", "нельзя", "такой", "им", "более", "всегда", "конечно", "всю", "между"}

def get_top_words(
    text: str, 
    limit: int = 10, 
    use_lemmas: bool = False, 
    use_stemming: bool = False,
    relevant_pos: list = None
):
    words = re.findall(r'\b[а-яА-ЯёЁa-zA-Z]+\b', text.lower())
    words = [w for w in words if w not in STOP_WORDS]
    if (use_lemmas or relevant_pos) and nlp:
        doc = nlp(" ".join(words))
        processed_words = []
        for token in doc:
            if relevant_pos and token.pos_ not in relevant_pos:
                continue
            
            if use_lemmas:
                processed_words.append(token.lemma_)
            else:
                processed_words.append(token.text)
        words = processed_words
        
    elif use_stemming:
        words = [stemmer.stem(w) for w in words]
        
    return Counter(words).most_common(limit)