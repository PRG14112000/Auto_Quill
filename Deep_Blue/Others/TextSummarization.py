import nltk
# nltk.download('stopwords')
from nltk.corpus import stopwords
from nltk.cluster.util import cosine_distance
import numpy as np
import networkx as nx

def read_article(file_name):
    file = open(file_name,"r")
    filedata = file.read()
    article = filedata.split(". ")   # with ". " as delimeter
    sentences=[]
    for sentence in article:
        sentences.append(sentence.replace("[^a-zA-Z]"," ").split(" "))   # We are craeting a regex
    sentences.pop()
    return sentences        # Return all the sentences that are present from which we have to summarize

def sentence_similarity(sent1,sent2,stopwords=None):# It will calculate the similarity between two sent
    if stopwords is None:       #stopwords(a, an, the) alreadt present in nltk
        stopwords=[]            # If it is none, then it will create a list of the words
    sent1 = [w.lower() for w in sent1]           # pass each of the words in the particular sentence
    sent2 = [w.lower() for w in sent2]
    all_words = list(set(sent1+sent2))          # Unique words of char in sent1 and sent2

    vector1 = [0] * len(all_words)              # Vector1 of Length of all the words of sent1
    vector2 = [0] * len(all_words)                          
    for w in sent1:
        if w in stopwords:
            continue
        vector1[all_words.index(w)] += 1
    for w in sent2:
        if w in stopwords:
            continue
        vector2[all_words.index(w)] += 1
    return 1-cosine_distance(vector1,vector2)       # Present in nltk

def gen_sim_matrix(sentences,stop_words):
    simmilarity_matrix = np.zeros((len(sentences),len(sentences)))  # Empty matrix(row, col) for similar 
    for idx1 in range(len(sentences)):
        for idx2 in range(len(sentences)):
            if idx1 == idx2:
                continue
            simmilarity_matrix[idx1][idx2]=sentence_similarity(sentences[idx1],sentences[idx2],stop_words)
    return simmilarity_matrix

def generate_summary(file_name,top_n=5):
    stop_words=stopwords.words('english')       # Only stopwors that are relevant to English
    summarize_text=[]
    sentences=read_article(file_name)
    sentence_similarity_matrix=gen_sim_matrix(sentences,stop_words) # Call the function
    sentence_similarity_graph=nx.from_numpy_array(sentence_similarity_matrix)  #                         # Generate an empty graph in above part  
    scores = nx.pagerank(sentence_similarity_graph)
    print(scores)
    print(f"Sentences \n {sentences}")
    ranked_sentences=sorted(((scores[i],s)for i,s in enumerate(sentences)),reverse=True)  
    # print(ranked_sentences)           #Sort on basis of Rank(descending) i.e. reversein above code
    for i in range(top_n):      # So that summary is sorter in range
        summarize_text.append(" ".join(ranked_sentences[i][1]))  
    print("Summary \n",". ".join(summarize_text)) 
    with open("summary.txt","w") as f:
        f.write("".join(summarize_text))

generate_summary("Python.txt", 2)                     