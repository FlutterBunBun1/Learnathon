# Import the necessary libraries
from b4_update_optimize2 import assemble_prompt, put_embedding_into_chunks
from b1 import question
from b2 import question_embedding
from a4_update_optimize2 import read_data_from_json
from b3_update_optimize2 import get_topk_embeddings_related_to_string
from learnathon.diy4youth_students.diy4youth_student_api import call_api

# Read data from JSON file
data = read_data_from_json("data.json")

# Extract the chunk data from the JSON data
chunks = data["chunks"]

# Extract the embedding data from the JSON data
embeddings = data["embeddings"]

# Search for the most relevant texts
distances, indices = get_topk_embeddings_related_to_string(question_embedding, embeddings, K=5)

# Convert the embeddings into chunks
most_similar_chunks = put_embedding_into_chunks(chunks, indices)

# Assemble the prompt
prompt = assemble_prompt(most_similar_chunks, question)

# Define the API key (ensure to keep this secure and out of the source code in actual applications)
diy4youth_student_api_key = "P1-4545g35g3j4g5j34g5"

# Call the diy4youth_student_api
response = call_api(
                    diy4youth_student_api_key=diy4youth_student_api_key,
                    prompt=prompt,
                    system_content="You are an AI assistant for answering questions based on the extracted parts of a long document"
                   )

print(response)