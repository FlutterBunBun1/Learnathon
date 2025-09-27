# Import the necessary functions and modules from different files
from b3_update_optimize2 import get_topk_embeddings_related_to_string, pack_topk
from b1 import question
from b2 import question_embedding
from a4_update_optimize2 import read_data_from_json

# Read the embeddings from the JSON file located at "data.json"
data = read_data_from_json("data.json")

# Extract the chunk data from the JSON data
chunks = data["chunks"]

# Extract the embedding data from the JSON data
embeddings = data["embeddings"]

# Print the embedding related to the question for debugging purposes
print(question_embedding)

# Get the top k most similar text chunks to the question_embedding
# `distances` holds the similarity scores, and `indices` holds the indices of the most similar chunks
distances, indices = get_topk_embeddings_related_to_string(question_embedding, embeddings, K=5)


# Function to put embeddings into chunks
def put_embedding_into_chunks(chunks, indices):
    # Initialize an empty list to hold the most similar text chunks
    most_similar_chunks = []

    # Iterate through the indices to collect the most similar chunks based on their similarity scores
    for i in range(len(indices[0])):
        # Get the index of the current most similar chunk
        idx = indices[0][i]
        # Get the distance (similarity score) of the current most similar chunk
        distance = distances[0][i]
        # Append the most similar chunk to the list
        most_similar_chunks.append(chunks[idx])

    # Return the result
    return most_similar_chunks


# Print the most similar chunks for debugging purposes
most_similar_chunks = put_embedding_into_chunks(chunks, indices)
print(most_similar_chunks)


# Function to assemble prompt
def assemble_prompt(most_similar_chunks, question):
    # Initialize an empty string to build the final prompt
    prompt = ""

    # Add a heading "search results:" to the prompt
    prompt += 'search results:\n\n'

    # Iterate through each of the most similar chunks
    for c in most_similar_chunks:
        # Add the chunk to the prompt, followed by double newlines
        prompt += c + '\n\n'

    # Add detailed instructions to the prompt on how to summarize and reply to the query
    prompt += "Instructions: Compose a comprehensive reply to the query using the search results given. " \
              "Cite each reference using [ Page Number] notation (every result has this number at the beginning). " \
              "Citation should be done at the end of each sentence. If the search results mention multiple subjects " \
              "with the same name, create separate answers for each. Only include information found in the results and " \
              "don't add any additional information. Make sure the answer is correct and don't output false content. " \
              "If the ALL of the texts does not relate to the query, simply state 'Text Not Found in DOCS'. Ignore outlier " \
              "search results which has nothing to do with the question. Only answer what is asked. The " \
              "answer should be short and concise. Answer step-by-step. \n\n "

    # Append the user's query to the `prompt` list, along with the introductory "Query" and "Answer" labels.
    # The `f-string` is used to format and include the value of the `question` variable.
    prompt += f"Query: {question}\nAnswer:"

    # Return the result
    return prompt


print(assemble_prompt(most_similar_chunks, question))