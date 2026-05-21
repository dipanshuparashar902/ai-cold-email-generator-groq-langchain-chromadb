import pandas as pd
import chromadb
import uuid


import os  # Add this import at the top

class Portfolio:
    def __init__(self, file_path=None):
        # If no path is provided, build it relative to this script
        if file_path is None:
            # This finds the directory where portfolio.py lives
            current_dir = os.path.dirname(__file__)
            # Joins it with the resource folder
            self.file_path = os.path.join(current_dir, "resource/my_portfolio.csv")
        else:
            self.file_path = file_path

        # Also make the vectorstore path consistent
        self.chroma_client = chromadb.PersistentClient(path='vectorstore')
        self.data = pd.read_csv(self.file_path)
        self.collection = self.chroma_client.get_or_create_collection(name="portfolio")


    def load_portfolio(self):
        if not self.collection.count():
            for _, row in self.data.iterrows():
                self.collection.add(documents=row["Techstack"],
                                    metadatas={"links": row["Links"]},
                                    ids=[str(uuid.uuid4())])

    def query_links(self, skills):
        return self.collection.query(query_texts=skills, n_results=2).get('metadatas', [])
