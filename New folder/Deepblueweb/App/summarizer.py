# import nltk
# # nltk.download('stopwords')
# from nltk.corpus import stopwords
# from nltk.cluster.util import cosine_distance
# import numpy as np
# import networkx as nx

# def read_article(file_name):
#     # file = open(file_name,"r")
#     # filedata = file.read()
#     filedata = file_name
#     filedata.replace("[^a-zA-Z]"," ")
#     article = filedata.split(" ")   # with ". " as delimeter
#     sentences=article
#     print(f"READ ARTICLE  : {sentences}")
#     return sentences        # Return all the sentences that are present from which we have to summarize

# def sentence_similarity(sent1,sent2,stopwords=None):# It will calculate the similarity between two sent
#     if stopwords is None:       #stopwords(a, an, the) alreadt present in nltk
#         stopwords=[]            # If it is none, then it will create a list of the words
#     sent1 = [w.lower() for w in sent1]           # pass each of the words in the particular sentence
#     sent2 = [w.lower() for w in sent2]
#     all_words = list(set(sent1+sent2))          # Unique words of char in sent1 and sent2

#     vector1 = [0] * len(all_words)              # Vector1 of Length of all the words of sent1
#     vector2 = [0] * len(all_words)                          
#     for w in sent1:
#         if w in stopwords:
#             continue
#         vector1[all_words.index(w)] += 1
#     for w in sent2:
#         if w in stopwords:
#             continue
#         vector2[all_words.index(w)] += 1
#     return 1-cosine_distance(vector1,vector2)       # Present in nltk

# def gen_sim_matrix(sentences,stop_words):
#     np.seterr(invalid='ignore')
#     simmilarity_matrix = np.zeros((len(sentences),len(sentences)))  # Empty matrix(row, col) for similar 
#     for idx1 in range(len(sentences)):
#         for idx2 in range(len(sentences)):
#             if idx1 == idx2:
#                 continue
#             simmilarity_matrix[idx1][idx2]=sentence_similarity(sentences[idx1],sentences[idx2],stop_words)
#     return simmilarity_matrix

# def generate_summary(file_name,top_n=5):
#     stop_words=stopwords.words('english')       # Only stopwors that are relevant to English
#     summarize_text=[]
#     sentences=read_article(file_name)
#     print("gone matrix")
#     sentence_similarity_matrix=gen_sim_matrix(sentences,None) # Call the function
#     print("gtwo graph")
#     sentence_similarity_graph=nx.from_numpy_array(sentence_similarity_matrix)  #                         # Generate an empty graph in above part  
#     print("gthree scores")
#     scores = nx.pagerank(sentence_similarity_graph)
#     print(scores)
#     print(f"Sentences \n {sentences}")
#     ranked_sentences=sorted(((scores[i],s)for i,s in enumerate(sentences)),reverse=True)  
#     # print(ranked_sentences)           #Sort on basis of Rank(descending) i.e. reversein above code
#     for i in range(top_n):      # So that summary is sorter in range
#         summarize_text.append(" ".join(ranked_sentences[i][1]))  
#     print("Summary \n",". ".join(summarize_text)) 
#     # with open("summary.txt","w") as f:
#     sti = ""
#     sti+="".join(summarize_text)
#     return sti
#     # f.write("".join(summarize_text))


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
   

