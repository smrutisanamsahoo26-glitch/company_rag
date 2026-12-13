# like what to do when anything fails and whom to connect
# like policy and all that can be retrived 
# agentic rag copilot 
# private kb,then if it is weak then web searcha nd then ewak then rewrite the query and do all again
#langraph,pinecone,hf embedding model,grok llm
# tavily,fastapi,html,css,js
# sqlite audit logging
# document ingestion and add document is needed
# hallucinatd answer rejection using grading 

# do not search web untill internal evidence is insufficient
# cite whether aswer came from web or knowledge base

# userinput to llm router 
# router will decide whether to do kg or direct or rag

# state required
# question,kb_docs,web result,source_used,retry_count,answer

# github repo
# structure and env
# config file 
# topk and max retries 
# audit db for conversations
# upload dir for knowledge retrival
# logging informations 

# data can be present anywhere so you have to extract that from that source 
# take data then chunk and embedding and store in vector store

# every embedding model returns different dimentions so take care about that 

# ingest sample kb for creating pinecone database
# define the states for the agent 

# audit file for database integration 
# store before allmajor events for persistant 

# you can add document using the secret key 