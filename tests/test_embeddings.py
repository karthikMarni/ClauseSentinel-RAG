from legallens.embeddings import get_embeddings

embeddings = get_embeddings()

text = "The tenant must pay monthly rent."

vector = embeddings.embed_query(text)

print("Original Text:", text)
print("Vector Dimensions:", len(vector))
print("First 10 Values:", vector[:10])
print("Embedding generated successfully!")