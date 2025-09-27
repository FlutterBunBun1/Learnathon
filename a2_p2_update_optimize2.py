# import the extract text function from our previous code
from a2_p1_update_optimize2 import extract_text_from_pdf

# assign the pdf path
pdf_path = "rocks_and _minerals.pdf"
# extract the text from the pdf
extracted_text_list = extract_text_from_pdf(pdf_path)


# chunk split function
def split_text_into_chunks(page_texts, chunk_size=25, overlap=10):
    chunks = []
    # loop through all the pages in the extracted text
    for page_num, page_text in enumerate(page_texts, 1):
        # split all the text into a list of separate "words" (split by whitespace character)
        words = page_text.split()
        # create a temporary variable for each current chunk
        current_chunk = []
        # we need to count the words because we have to limit the amount of words to the specified chunk size
        current_word_count = 0
        # we will keep this for future citations, for future reference about where the semantic search got their info
        current_chunk_num = 1
        #print("******************************", page_num)

        # loop through each word
        for word in words:
            # add word the chunk list
            current_chunk.append(word)
            # add one the word count
            current_word_count += 1

            # check if the word count is bigger than the chunk size
            if current_word_count >= chunk_size:
                # if so, store the chunk data
                # print the chunk page number and word count
                #print("---chunk:", current_chunk_num, current_word_count)
                # store the chunk text by adding the page number, chunk number and chunk data into the list.
                chunk_text = f"Page {page_num}, Chunk {current_chunk_num}: " + " ".join(current_chunk)
                # add to chunk data
                chunks.append(chunk_text)
                # print out the chunk text
                #print("\t\t\t", current_chunk_num, chunk_text)
                # reset the counter and data
                # assign the current chunk to the overlap (new starting point)
                current_chunk = current_chunk[chunk_size - overlap:]
                # get the word count of the new current chunk (can't start at one because there is already text)
                current_word_count = len(current_chunk)
                # add one to the chunk number
                current_chunk_num += 1

        # if the for loop finished and there is still chunk data, you still need to add that last chunk into the
        # chunks list
        if current_chunk:
            # same code as before:
            # add the chunk text
            chunk_text = f"Page {page_num}, Chunk {current_chunk_num}: " + " ".join(current_chunk)
            # add it to the chunks list
            chunks.append(chunk_text)
            # print it out
            #print("---chunk:", current_chunk_num, current_word_count)
            #print("\t\t\t", current_chunk_num, chunk_text)

    # return the result
    return chunks


# get output from function
chunks_list = split_text_into_chunks(extracted_text_list, chunk_size=100, overlap=10)

# Printing each chunk with the original PDF page number and overlap as part of the chunk text
for chunk in chunks_list:
    # print the chunk
    print(chunk)
    # print a separator
    print("-" * 30)