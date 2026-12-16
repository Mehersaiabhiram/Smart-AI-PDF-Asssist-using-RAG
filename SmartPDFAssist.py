#!/usr/bin/env python
# coding: utf-8

# In[3]:


from dotenv import load_dotenv
load_dotenv()


# In[17]:


from langchain_groq import ChatGroq 
from langchain_core.prompts import PromptTemplate 
from langchain_core.output_parsers import StrOutputParser 
from langchain_community.document_loaders import PyPDFLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter 
from langchain_huggingface import HuggingFaceEmbeddings 
from langchain_chroma import Chroma 
response = ChatGroq(
    model = 'openai/gpt-oss-20b',
    api_key = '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',
    max_tokens = 1000)
pdf_files = [
    r"C:\Users\meher\Videos\Captures\doc\SCT_UNIT-1.pdf",
    r"C:\Users\meher\Videos\Captures\doc\SCT_UNIT-2 MATERIAL.pdf",
    r"C:\Users\meher\Videos\Captures\doc\SCT_UNIT-3 MATERIAL.pdf",
    r"C:\Users\meher\Videos\Captures\doc\SCT_UNIT-4.pdf",
    r"C:\Users\meher\Videos\Captures\doc\SCT_UNIT-5.pdf"
]
document = []
for file in pdf_files:
    loader = PyPDFLoader(file)
    document.extend(loader.load())

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 600,
    chunk_overlap = 60
)
chunk = splitter.split_documents(document)
model = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
)


# In[18]:


db = Chroma.from_documents(
    documents = chunk ,
    embedding = model
)
retrieved = db.as_retriever(
    search_type = 'similarity',
    search_kwargs = {'k':2}
)
user = input('Enter the Question: ')
retrieved_chunk = retrieved.invoke(user)
context = '\n'.join(doc.page_content for doc in retrieved_chunk)
prompt = PromptTemplate.from_template(
    """ explain like friend
    following given sample pdf's. tell me in easy way to study and understand
    answer the following question based on context
    'context':{context},
    'question':{topic}"""
)
parser = StrOutputParser()
chain = prompt | response | parser 
result = chain.invoke({
    'context': context,
    'topic': user
})
print(result)

