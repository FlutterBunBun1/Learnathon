import gradio as gr
from learnathon.diy4youth_students.diy4youth_student_api import call_api


diy4youth_student_api_key = "H2-v0wkwn72djgy"
def chat(question, system_message, prompt_template):  # create the chat function  # add one more parameter for hte system message
    prompt = f"""
    {prompt_template}
    User Query:
    {question}
    """
    answer = call_api(diy4youth_student_api_key, prompt, system_message)
    return answer


demo = gr.Interface(
   fn=chat,  # call the chat function
   # define MultiKey parameters in a python list
   inputs=[
       gr.components.Textbox(label="Enter your question", placeholder="Type your question here..."),  # query parameter
       gr.components.Textbox(label="System Message", placeholder="Edit the system message..."), # add input field for system role (aka system message)
       gr.components.Textbox(label="Prompt Template", placeholder="Edit the prompt template...", lines=10)# add input field for system role (aka system message)
    ],
    outputs="text",  # result output from gpt api
)
demo.launch()  # launch our gradio website!