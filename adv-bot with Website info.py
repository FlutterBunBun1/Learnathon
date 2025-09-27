from flask import Flask
import gradio as gr
from learnathon.diy4youth_students.diy4youth_student_api import call_api
chat_history = []
diy4youth_student_api_key = "H2-v0wkwn72djgy"
app = Flask(__name__)

@app.route('/')
def home():
    return '''
<!DOCTYPE html>
<html>
<head>
    <title>Welcome to Curious Mind Academy</title>
    <style>
        body {
            font-family: Bradley Hand ITC, sans-serif;  /* Sets the font to Bradley Hand ITC and uses sans-serif if Bradley Hand ITC is unavailable */
            font-size: 24px;                   /* Sets the text size to 24 pixels */
            color: #FF0000;                   /* Sets the text color to red */
            background-color: #D1DCFF;       /* Sets the background color of the page to a light gray */
            margin: 0;                         /* Removes default margins around the body */
            padding: 0;                        /* Removes default padding around the body */
        }
        p {
            margin: 20px 0;                    /* Adds space above and below each paragraph */
        }
        .links {
            margin: 20px 0;                    /* Adds space above and below the links section */
        }
        a {
            color: #0000FF;                    /* Sets the link color to blue */
            text-decoration: none;             /* Removes the underline from links */
        }
        a:hover {
            text-decoration: underline;        /* Adds an underline on hover */
        }
    </style>
</head>
<body>
    <div class="container">
        <p>Hello! Welcome to Curious Mind Academy!</p>      
    </div>
    <p>Our business will teach young kids about many advanced subjects using a platform that includes a GPT that is designed to get your kids learning in no time!</p>
    <p>We have groups for people to make new friends, participate in many activities, and much more.</p>       
    <p>We even have some young musicians that will perform and share the power of music with all.</p>     
    <p>We want the next generation to rise and be successful. We believe that with our activities and classes, our students are able to use their skills to solve worldwide issues.</p>
    <p>We teach our kids with a GPT bot that is designed to be friendly and to teach kids much more advanced topics. If someone doesn’t understand, our teachers will step in and provide max assistance. Even better, we offer our lessons at a very low price. We even host concerts and eco activities.</p> 
    <p>At Curious Minds Academy, we believe that the world should be filled with knowledge, happiness, and pollution-free environments!</p>
    <p>Our services include outdoor eco activities (like picking up trash), music concerts (performed by young musicians), and many other classes that will teach kids with big learning objectives about advanced subjects like human anatomy, chemistry, advanced math, history, and so on!</p> 
    <p>Sometimes we will sell drinks and treats, and we will also have yard sales. Occasionally, we will teach kids how to make crafts that will help them to improve their creative thinking skills and that will help the environment.</p> 
    <p>We teach children about the fundamentals of bullying, probability and statistics, important historical events, and the basics of speaking French. We even include science, history, English, French, or math camps in the summer.</p>
    <p>Our website will include where and when we are going to have events.</p>
    <p>We will be quite pleased if our students have enthusiasm for learning. Even if they don’t, we will provide extra care. We teach from the age of 3 to the age of 14.</p>

    <div class="links">
        <p><a href="http://127.0.0.1:7860">Click on me to see our learning GPT!</a> </p>
        <p>Contact our manager at BestlittleClare@gmail.com or at tintin.manina@gmail.com</p>
    </div>
</body>
</html>
    '''



def chat(question, system_message, prompt_template):
    # create the chat function
    # add one more parameter for the system message
    global chat_history # access the global chat history

    # assemble the prompt
    prompt = f"""
    {prompt_template}
    Chat history:
    {chat_history}  
    User query:
    {question}
"""
    # call DIY4Youth API with student key
    response = call_api(diy4youth_student_api_key, prompt, system_message)

    # update chat history
    tmp_msg = {
        "User": question,
        "Bot": response
    }
    chat_history.append(tmp_msg)
    return response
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

if __name__ == '__main__':
    app.run(debug=True)