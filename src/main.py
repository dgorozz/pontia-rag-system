import sys
sys.path.append('.')

from src.chain import rag_chain
import uvicorn
import warnings
warnings.filterwarnings("ignore")

if __name__ == "__main__":
    uvicorn.run("src.app:app", host="0.0.0.0", port=8000, reload=False, env_file='.env')
    # while True:
    #     question = input("> ")
    #     if question == "exit":
    #         print("Bye!")
    #         break
    #     result = rag_chain.invoke({"question": question})
        
    #     for doc, score in result["docs"]:
    #         print(doc.metadata)
    #         print(score)
    #         print(doc.page_content)
    #         print("\n\n")

    #     print(result["answer"])