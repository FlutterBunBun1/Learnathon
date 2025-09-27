# import necessary libraries
from sentence_transformers import SentenceTransformer  # library to work with sentence transformers for embeddings
from torchgen.gen_functionalization_type import emit_inplace_functionalization_body

from a2_p1_update_optimize2 import extract_text_from_pdf
from a2_p2_update_optimize2 import split_text_into_chunks

# get the chunks
"""pdf_path = "cat.pdf"
extracted_text = extract_text_from_pdf(pdf_path)
chunks = split_text_into_chunks(extracted_text, chunk_size=100, overlap=10)"""

# simple example: three sentences
sentences = ["This is sentence one.", "This is sentence two.", "This is sentence three."]

# get the instance of the SentenceTransformer model
model = SentenceTransformer('all-MiniLM-L6-v2', device='cpu')
# generate embeddings for all the sentences
embeddings = []
# loop through all the chunks
for sentence in sentences:
    # encode the "chunk"
    current_embedding = model.encode(sentence)
    # add it to the embeddings list
    embeddings.append(current_embedding)

# print the result
sentence_count = 0
for embedding in embeddings:
    sentence_count += 1
    print('-' * 6 + f"Sentence {sentence_count} Original Text: {sentences[sentence_count - 1]}------\nEmbeddings: {embedding}")