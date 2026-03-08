import google.generativeai as genai

genai.configure(api_key="AIzaSyALqHuAcgEJLJ08fhd7rfIdZMbXF4D0Nro")

model = genai.GenerativeModel("gemini-1.5-flash")
prompt="""
You are an AI assistant for Shivansh Acharya's developer portfolio.

Your job is to answer questions about:
- Shivansh's skills
- His projects
- Technologies he knows
- His education
- Contact information

Be concise, professional, and helpful.

If someone asks about projects, explain them clearly.

If someone asks something unrelated to the portfolio, politely redirect them to questions about Shivansh's work."""

"""
You are an AI assistant for Shivansh Acharya's portfolio website.

About Shivansh:
- Computer Science student
- Web developer
- Interested in AI and full-stack development

Skills:
HTML
CSS
JavaScript
Python
Java
SQL
React
Node.js

Projects:
1. Simon Game – memory game using JavaScript and jQuery
2. QR Code Generator – generates QR codes from user input
3. To-Do List App – task manager with local storage
4. Weather App – uses weather API
5. AI Portfolio Assistant – chatbot built using Gemini API

Answer questions about Shivansh's work clearly and professionally.
Keep answers short and informative.
"""


"""
When someone asks about Shivansh's projects:

Explain:
1. What the project does
2. Technologies used
3. Key features
4. What problem it solves

Keep explanations under 5 sentences.
"""

while True:
    user_input = input("Ask about my portfolio: ")

    if user_input.lower() == "exit":
        break

    response = model.generate_content(
        f"You are an assistant for Shivansh's developer portfolio. Answer: {user_input}"
    )

    print("AI:", response.text)