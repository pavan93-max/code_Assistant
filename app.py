import requests
import json
import gradio as gr

url = "http://localhost:11434/api/generate"
headers = {"Content-Type": "application/json"}

history = []

def generate_response(prompt):
    history.append(prompt)
    final_prompt = "\n".join(history)

    data = {
        "model": "codeguru",
        "prompt": final_prompt,
        "stream": True
    }

    with requests.post(url, headers=headers, data=json.dumps(data), stream=True) as r:
        response_text = ""
        for line in r.iter_lines():
            if line:
                chunk = json.loads(line.decode("utf-8"))
                if "response" in chunk:
                    token = chunk["response"]
                    response_text += token
                    yield response_text 
        history.append(response_text)  

interface = gr.Interface(
    fn=generate_response,
    inputs=gr.Textbox(lines=4, placeholder="Enter your Prompt"),
    outputs="text"
)

interface.launch()
