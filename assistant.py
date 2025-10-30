from langchain.document_loaders import PyPDFLoader
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from langchain.chains import ConversationalRetrievalChain
from langchain.chat_models import ChatOpenAI

def create_qa_chain(uploaded_file):
    # Load and process the uploaded PDF
    loader = PyPDFLoader(uploaded_file)
    documents = loader.load()

    # Create embeddings
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(documents, embeddings)

    # Initialize the conversational retrieval chain
    llm = ChatOpenAI(model="gpt-4-turbo")
    qa_chain = ConversationalRetrievalChain.from_llm(llm, retriever=vectorstore.as_retriever())
    return qa_chain
