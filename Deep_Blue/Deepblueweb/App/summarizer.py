from typing import Text
import spacy
from spacy.lang.en.stop_words import STOP_WORDS
from string import punctuation
from heapq import nlargest



    # def summarize(txtfile):
    #     return

def summarizer(txtfile):   
    stopwords = list(STOP_WORDS)

    nlp = spacy.load('en_core_web_sm')

    text = txtfile
    doc = nlp(text)

    tokens = [token.text for token in doc]
    print(tokens, '\n')

    punctuations = punctuation + '\n' 
    # print("Punctuation")
    # print(punctuation)

    print("Word Frequencies")
    word_frequencies = {}
    for word in doc:
        if word.text.lower() not in stopwords:
            if word.text.lower() not in punctuations:
                if word.text not in word_frequencies.keys():
                    # If word occurence is 1 time
                    word_frequencies[word.text] = 1
                else:
                    # If word occurence is more than 1 time
                    word_frequencies[word.text] += 1
    print(word_frequencies, '\n')

    max_frequency = max(word_frequencies.values())
    print("Maximum Frequency = ", max_frequency, '\n')

    # Now we are going to divide each( of these element with 11 so that     a normalised frequency can be achieved
    for word in word_frequencies.keys():
        word_frequencies[word] = word_frequencies[word]/max_frequency
    print(word_frequencies)

    sentence_tokens = [sent for sent in doc.sents]
    print(sentence_tokens)

    # Create dictionary for sentences_scores
    sentences_scores = {}
    for sent in sentence_tokens:
        for word in sent:
            if word.text.lower() in word_frequencies.keys():
                if sent not in sentences_scores.keys():
                    sentences_scores[sent] = word_frequencies[word.text.lower()]
                else:
                    sentences_scores[sent] += word_frequencies[word.text.lower()]

    print('n')
    # It takes 30% i.e 0.3 of the sentence present
    select_length = int(len(sentence_tokens)*0.3)
    print(select_length,'\n')

    # from heapq import nlargest
    # nlargest: (n: int, iterable, key)
    summary = nlargest(select_length, sentences_scores, key=sentences_scores.get)
    print('\n')
    print('\n')

    print('Original Text :')
    print(text,'\n')

    print('Final Summary : ')
    l=text.split().pop(0)   # Tarique dekh le yeh
    print(l.center(100))    # include karna hae ki nahi
    final_summary = [word.text for word in summary]
    summary = ' '.join(final_summary)
    return summary
   
