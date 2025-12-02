import json
from src.core.llm import Gemini


def avg_runtime(gen_path: str):
    with open(gen_path, "r", encoding="utf-8") as f:
        results = json.load(f)
    
    runtime_list = [result["runtime"] for result in results]
    
    return sum(runtime_list) / len(runtime_list)


def get_store_list(genai: Gemini):
    return [file_search_store for file_search_store in genai.client.file_search_stores.list()]
    
    
def delete_store(genai: Gemini, store_name: str):
    genai.client.file_search_stores.delete(name=store_name, config={'force': True})
    
    
def get_document_list(genai: Gemini):
    return [document for document in genai.client.file_search_stores.documents.list()]