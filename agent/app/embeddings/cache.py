import sqlite3
from pydantic import BaseModel, Field
import hashlib
import json

class EmbeddingsInput(BaseModel):
    cache_key: str = Field()
    text: str = Field()
    vector_json: str = Field()

class EmbeddingsCache:
    def __init__(self, db_path: str = "embedding_cache.db"):
        self._connection = sqlite3.connect(db_path)
        self._table_name = "embeddings"
        # TODO: change model name later
        self._model_name = "embed-v4.0"
        self.__create_table()


    def __create_table(self):
        with self._connection:
            self._connection.execute(f"""
                CREATE TABLE IF NOT EXISTS {self._table_name} (
                    cache_key TEXT PRIMARY KEY,
                    model_name TEXT NOT NULL,
                    text TEXT NOT NULL,
                    vector_json TEXT NOT NULL
                )
        
            """)

    def __insert_data_in_db(self, embedding_inputs: list[EmbeddingsInput]):
        query = f"""
            INSERT INTO {self._table_name} (cache_key, model_name, text, vector_json)
            VALUES (?, ?, ?, ?)
            ON CONFLICT (cache_key) DO NOTHING
        """

        rows = [
            (item.cache_key, self._model_name, item.text , item.vector_json)
            for item in embedding_inputs
        ]

        with self._connection:
            self._connection.executemany(query, rows)


    def __query_vector_json_in_db(self, keys: list[str]):
        placeholders = ", ".join("?" for _ in keys)

        query = f"""
            SELECT cache_key, vector_json FROM {self._table_name} WHERE cache_key IN ({placeholders})
        """

        cursor = self._connection.execute(query, keys)
        return {cache_key: json.loads(vec_json) for cache_key, vec_json in cursor}


    def get_cache_key(self, chunk_text: str):
        text = f"{self._model_name}{chunk_text.strip()}"
        md5_hash = hashlib.md5(text.encode("utf-8")).hexdigest()
        return md5_hash

    def save_data(self, texts: list[str], vectors: list[str]):
        if len(texts) != len(vectors):
            return

        embedding_input_list: list[EmbeddingsInput] = []
        for i, text in enumerate(texts):
            cache_key = self.get_cache_key(text)
            embeddingsInput = EmbeddingsInput(
                cache_key = cache_key,
                text = text,
                vector_json = json.dumps(vectors[i])
            )
            embedding_input_list.append(embeddingsInput)

        self.__insert_data_in_db(embedding_inputs=embedding_input_list)

    # def get_data(self, texts: list[str]):
    #     cache_keys = [self.get_cache_key(chunk_text=text) for text in texts]
    #     data = self.__query_vector_json_in_db(keys=cache_keys)
    #     vectors = json.loads(data)
    #     return vectors

    def get_data(self, texts: list[str]) -> list[list[float] | None]:
        cache_keys = [self.get_cache_key(chunk_text=text) for text in texts]
        cached_map = self.__query_vector_json_in_db(keys=cache_keys)
        print("--------------")
        print(cached_map)
        print("//////////////////////")
        return [cached_map[key] for key in cache_keys if key in cached_map]


