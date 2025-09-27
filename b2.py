from b1 import question
from a3_update_optimize2 import generate_embedding

# generate embedding for the question defined in b1_question.py
question_embedding = generate_embedding(question)
print(question_embedding)