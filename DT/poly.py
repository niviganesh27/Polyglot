import gradio as gr
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=input("Enter your OpenAI API Key: "))

# ------------------------------
# Translation logic
# ------------------------------
def translate_code(code):
    prompt = f"""
    You are an advanced polyglot code generator.
    Convert the following code or pseudocode into:
    1. Java
    2. C++
    3. C#
    4. Python
    
    Each section should be clearly labeled with the language name.
    Keep formatting clean and professional.
    
    Code/Pseudocode:
    {code}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    output = response.choices[0].message.content

    # Split response into labeled sections
    sections = {"Java": "", "C++": "", "C#": "", "Python": ""}
    current = None
    for line in output.splitlines():
        if "Java" in line:
            current = "Java"
        elif "C++" in line:
            current = "C++"
        elif "C#" in line:
            current = "C#"
        elif "Python" in line:
            current = "Python"
        elif current:
            sections[current] += line + "\n"

    return sections["Java"], sections["C++"], sections["C#"], sections["Python"]

# ------------------------------
# UI Layout (Vertical stacked outputs)
# ------------------------------
with gr.Blocks(theme=gr.themes.Default(primary_hue="violet")) as demo:
    gr.Markdown(
        """
        <div style='text-align: center; font-family: Poppins, sans-serif;'>
            <h1 style='color:#C084FC; font-size: 2.5em; font-weight:800; margin-bottom:0.2em;'>
                🌐 Polyglot Code Generator
            </h1>
            <p style='font-size:1.1em; color:#E5E7EB;'>
                Convert your code or pseudocode into multiple programming languages instantly ⚡
            </p>
        </div>
        """
    )

    code_input = gr.Textbox(
        label="✏ Input Code or Pseudocode",
        lines=8,
        placeholder="Example: For i = 1 to 10 print i"
    )

    translate_button = gr.Button("🚀 Generate Code")

    gr.Markdown("### 💻 Generated Outputs:")

    # Vertically stacked code outputs (one after another)
    java_out = gr.Code(label="☕ Java", language="cpp")
    cpp_out = gr.Code(label="💎 C++", language="cpp")
    csharp_out = gr.Code(label="🧩 C#", language="cpp")
    python_out = gr.Code(label="🐍 Python", language="python")

    translate_button.click(
        translate_code,
        inputs=code_input,
        outputs=[java_out, cpp_out, csharp_out, python_out]
    )

demo.launch(share=True)