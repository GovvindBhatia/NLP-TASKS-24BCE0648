#!/usr/bin/env python
# coding: utf-8

# In[1]:


import nltk
from nltk.corpus import brown
brown.categories()
brown.words(categories='fiction')[:10]


# In[2]:


from nltk.corpus import inaugural
inaugural.fileids()
inaugural.words(fileids='2009-Obama.txt')[:50]


# In[3]:


text1='You are Claude Code acting as a highly experienced PhD-level researcher, academic author, research engineer, and IEEE technical-paper writer.Your task is to independently research, design, write, format, validate, and generate a complete professional research paper from scratch based on the research idea provided below.'
fd=nltk.FreqDist(text1.split())
fd


# In[7]:


from nltk.probability import ConditionalFreqDist
cfd = ConditionalFreqDist((len(word),word) for word in text1.split())
cfd[3]
cfd[3]['the']
cfd[3].most_common()


# In[ ]:




