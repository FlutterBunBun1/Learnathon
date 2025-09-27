# import necessary libraries
import json
from a2_p1_update_optimize2 import extract_text_from_pdf
from a2_p2_update_optimize2 import split_text_into_chunks
from a3_update_optimize2 import generate_embeddings_for_chunks

# get the embeddings
pdf_path = "rocks_and _minerals.pdf"
extracted_text = extract_text_from_pdf(pdf_path)
chunks = split_text_into_chunks(extracted_text, chunk_size=100, overlap=10)
embeddings = generate_embeddings_for_chunks(chunks)


# data binder function
def data_binder(extracted_text, chunks, embeddings):
    data = {"original": extracted_text,
            "chunks": chunks,
            "embeddings": embeddings}
    return data


# assign the json file path
json_file_path = "data.json"

# write data to json file
with open(json_file_path, 'w') as file:
    json.dump(data_binder(extracted_text, chunks, embeddings), file, indent=4)
    # Set indent to 2 spaces for better readability

# read data from json file
with open(json_file_path, 'r') as file:
    loaded_data = json.load(file)

print(loaded_data)