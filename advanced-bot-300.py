import gradio as gr
from learnathon.diy4youth_students.diy4youth_student_api import call_api
from PIL import Image

chat_history = []
diy4youth_student_api_key = "H2-v0wkwn72djgy"

def display_image(image):
    # Just return the image as is
    return image

def chat(question, system_message, prompt_template1, welcome_message):
    global chat_history

    # Create the prompt
    prompt = f"""
    {prompt_template1}
    {welcome_message}
    Chat history:
    {chat_history}
    User query:
    {question}
    """

    # Call DIY4Youth API with student key
    response = call_api(diy4youth_student_api_key, prompt, system_message)

    # Update chat history
    tmp_msg = {
        "User": question,
        "Bot": response
    }
    chat_history.append(tmp_msg)
    return response

# Image display interface
image_interface = gr.Interface(
    fn=display_image,
    inputs=gr.Image(type="pil", label="Calendar of classes and events"),
    outputs=gr.Image(type="pil", label="Uploaded image"),
    title="Image Display"
)

# Chat bot interface
chat_interface = gr.Interface(
    fn=chat,
    inputs=[
        gr.Textbox(label="Enter student question", placeholder="Type student question here..."),
        gr.Textbox(label="System Message", placeholder="Edit the system message..."),
        gr.Textbox(label="Prompt Template 1", placeholder="Edit the prompt template 1...", lines=10),
        gr.Textbox(label="Welcome Message (do not edit)", placeholder="Welcome to curious minds academy! Here we teach many advanced topics! \n We also have many different outdoor activities! If there is an event, we will post it here! So far, there are no events coming up ", lines=10)
    ],
    outputs="text",
    title="Welcome to The Curious Minds Academy Learning GPT"
)

# Combine both interfaces into a single tabbed interface
demo = gr.TabbedInterface([image_interface, chat_interface], ["Image Display", "Chat Bot"])

demo.launch()
