from b2 import question_embedding
from a4_update_optimize2 import read_data_from_json
from sklearn.neighbors import NearestNeighbors

# Read the embeddings from the JSON file
data = read_data_from_json("data.json")
# get chunk data
chunks = data["chunks"]
embeddings = data["embeddings"]


def get_topk_embeddings_related_to_string(string, embeddings, K):
    # Ensure embeddings are in the correct format (list of lists)
    # Flatten the embeddings if necessary
    if type(embeddings[0][0]) == list:
        flattened_embeddings = []
        for e in embeddings:
            flattened_embeddings.append(e[0])
        embeddings = flattened_embeddings


    # Initialize the NearestNeighbors model with cosine metric
    nn = NearestNeighbors(n_neighbors=K, metric='cosine')

    # Fit the model with the embeddings
    nn.fit(embeddings)

    # Find the top K nearest neighbors
    # Ensure question_embedding is in the correct format (single list)
    # Extract the actual embedding if it's nested
    if type(string[0]) == list:
        distances, indices = nn.kneighbors(question_embedding)
    else:
        distances, indices = nn.kneighbors([question_embedding])

    return distances, indices


# function to pack topk chunks
def pack_topk(distances, chunks):
    # Zip the two variables together into a list of lists in order
    zipped_list = list(zip(distances, chunks))

    # Create a new list for sorted items
    sorted_list = []

    # Sort the zipped list by finding the smallest remaining element
    while zipped_list:
        # Find the smallest element (based on the first item of each pair)
        smallest = zipped_list[0]
        for item in zipped_list:
            if item[0] < smallest[0]:
                smallest = item

        # Add the smallest element to the sorted list
        sorted_list.append(smallest)
        # Remove the smallest element from the original list
        zipped_list.remove(smallest)

    return sorted_list


# define K
K = 5

# get results from function
distances, indices = get_topk_embeddings_related_to_string(question_embedding, embeddings, K)

# Print the results
print(f"Top {K} nearest neighbors:")
for i in range(len(indices[0])):
    idx = indices[0][i]
    distance = distances[0][i]
    print(f"Index: {idx}, Distance: {distance}, Chunk Text: {chunks[idx]}")