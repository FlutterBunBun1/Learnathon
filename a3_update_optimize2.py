# import necessary libraries
from sentence_transformers import SentenceTransformer  # library to work with sentence transformers for embeddings
from a2_p1_update_optimize2 import extract_text_from_pdf
from a2_p2_update_optimize2 import split_text_into_chunks


# define the generate embedding function
def generate_embedding(string, model='all-MiniLM-L6-v2', device='cpu'):
    # get the singleton instance of the SentenceTransformer model
    model = SentenceTransformer(model, device)
    # generate and return the embedding for the string
    embedding_encode = model.encode(string)

    # return the result as a list, not numpy array
    return embedding_encode.tolist()


def generate_embeddings_for_chunks(chunks, model='all-MiniLM-L6-v2', device='cpu'):
    # generate embeddings for all the chunks
    embeddings = []
    # loop through all the chunks
    for chunk in chunks:
        # encode the chunk
        current_embedding = generate_embedding(chunk, model, device=device)
        # add it to the embeddings list
        embeddings.append(current_embedding)

    # return the result
    return embeddings

# get the chunks
pdf_path = "rocks_and _minerals.pdf"
extracted_text = extract_text_from_pdf(pdf_path)
chunks = split_text_into_chunks(extracted_text, chunk_size=100, overlap=10)

# embed the chunks
embeddings_of_chunks = generate_embeddings_for_chunks(chunks)
# print out the result
#print(embeddings_of_chunks)