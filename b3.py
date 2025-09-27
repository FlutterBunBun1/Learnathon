from b2 import question_embedding
from a4_update_optimize2 import read_data_from_json
from sklearn.neighbors import NearestNeighbors

# Read the embeddings from the JSON file
data = read_data_from_json("data.json")
embeddings = data["embeddings"]
"""
embeddings = [[1, 2, 3]
              [4, 5, 6]
              [7, 8, 9]]
"""
# Ensure embeddings are in the correct format (list of lists)
# Flatten the embeddings if necessary
if type(embeddings[0][0]) == list:
    flattened_embeddings = []
    for e in embeddings:
        flattened_embeddings.append(e[0])
    embeddings = flattened_embeddings

# Ensure question_embedding is in the correct format (single list)
# Extract the actual embedding if it's nested
if type(question_embedding[0]) == list:
    question_embedding = question_embedding[0]

# Number of nearest neighbors to find
K = 5

# Initialize the NearestNeighbors model with cosine metric
nn = NearestNeighbors(n_neighbors=K, metric='cosine')

# Fit the model with the embeddings
nn.fit(embeddings)

# Find the top K nearest neighbors
distances, indices = nn.kneighbors([question_embedding])

# Print the results
print(f"Top {K} nearest neighbors:")
for i in range(len(indices[0])):
    idx = indices[0][i]
    distance = distances[0][i]
    print(f"Index: {idx}, Distance: {distance}, Embedding: {embeddings[idx]}")
