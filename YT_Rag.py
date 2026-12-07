from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel, RunnableLambda, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

#INDEXING
video_id = "Gfr50f6ZBvo" # only the id, not full url

#create an instance of the YouTubeTranscriptApi
transcript_api = YouTubeTranscriptApi()

def format_docs(retrieved_docs):
    context_text = "\n\n".join(doc.page_content for doc in retriever_docs)
    return context_text

try:
    # If you don't care which language, this returns the best one
    transcript_list = transcript_api.fetch(video_id, languages=["en"])

    #flatten it to a plain text
    transcript = " ".join(t.text for t in transcript_list)
    # print(transcript)
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.create_documents([transcript])

    #create embeddings
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    #create a vectorstore
    vector_store = Chroma.from_documents(chunks, embeddings)

    #retrieve the vectorstore
    retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 4})

    llm = ChatOpenAI(model="gpt-5.5", temperature=0.2)

    prompt = PromptTemplate(
        template="""
        You are a helpful assistant
        Answer ONLY from the provided transcript context.
        If the context is insufficient, say I don't know
        
        {context}
        Question: {question}""",
        input_variables=["context", "question"]
    )

    question = "is the topic of nuclear fusion discussed in the video? if yes what was discussed about it?"
    retriever_docs = retriever.invoke(question)

    # context_text = "\n\n".join(doc.page_content for doc in retriever_docs)
    # print(context_text)

    # final_prompt = prompt.invoke({"context": context_text, "question": question})
    # print(final_prompt)

    # answer = llm.invoke(final_prompt)
    # print(answer)

    parallel_chain = RunnableParallel({
        "context": retriever | RunnableLambda(format_docs),
        "question": RunnablePassthrough()
    })

    # parallel_output = parallel_chain.invoke("who is Demis")

    parser = StrOutputParser()

    main_chain = parallel_chain | prompt | llm | parser

    result = main_chain.invoke(question)

    print(result)


except TranscriptsDisabled:
    print("No captions available for this video.")
