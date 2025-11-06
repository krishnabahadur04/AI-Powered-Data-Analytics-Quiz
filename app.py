import gradio as gr
import random
import os
from dotenv import load_dotenv

load_dotenv()

CATEGORIES = [
    "Statistics & Probability",
    "Data Visualization", 
    "Machine Learning",
    "SQL & Databases",
    "Python for Data Science"
]

QUESTIONS = {
    "Statistics & Probability": [
        {"q": "What does p-value represent?", "opts": ["Probability of null hypothesis being true", "Probability of alternative hypothesis", "Sample size", "Effect size"], "ans": 0},
        {"q": "What is the central limit theorem?", "opts": ["Sample means approach normal distribution", "All data is normally distributed", "Larger samples are better", "Standard deviation decreases"], "ans": 0}
    ],
    "Data Visualization": [
        {"q": "Best chart for correlation?", "opts": ["Bar chart", "Scatter plot", "Pie chart", "Line chart"], "ans": 1},
        {"q": "What library creates interactive plots in Python?", "opts": ["matplotlib", "plotly", "seaborn", "pandas"], "ans": 1}
    ],
    "Machine Learning": [
        {"q": "What is overfitting?", "opts": ["Model too simple", "Model memorizes training data", "Not enough data", "Too many features"], "ans": 1},
        {"q": "Which is unsupervised learning?", "opts": ["Linear regression", "Classification", "Clustering", "Decision trees"], "ans": 2}
    ],
    "SQL & Databases": [
        {"q": "What does JOIN do?", "opts": ["Combines tables", "Sorts data", "Filters rows", "Creates tables"], "ans": 0},
        {"q": "Which is aggregate function?", "opts": ["WHERE", "SELECT", "COUNT", "FROM"], "ans": 2}
    ],
    "Python for Data Science": [
        {"q": "Main library for data manipulation?", "opts": ["numpy", "pandas", "matplotlib", "scipy"], "ans": 1},
        {"q": "What does df.head() do?", "opts": ["Shows last rows", "Shows first rows", "Counts rows", "Sorts data"], "ans": 1}
    ]
}

def start_quiz(category):
    questions = QUESTIONS[category]
    random.shuffle(questions)
    return questions, 0, 0, questions[0]["q"], questions[0]["opts"], ""

def submit_answer(questions, current_idx, score, selected):
    if selected is None:
        return questions, current_idx, score, questions[current_idx]["q"], questions[current_idx]["opts"], "Please select an answer!"
    
    correct = questions[current_idx]["ans"]
    if selected == correct:
        score += 1
        feedback = "✅ Correct!"
    else:
        feedback = f"❌ Wrong. Correct answer: {questions[current_idx]['opts'][correct]}"
    
    current_idx += 1
    if current_idx >= len(questions):
        return questions, current_idx, score, "Quiz Complete!", [], f"{feedback}\n\nFinal Score: {score}/{len(questions)}"
    
    return questions, current_idx, score, questions[current_idx]["q"], questions[current_idx]["opts"], feedback

with gr.Blocks(title="Data Analytics Quiz") as app:
    gr.Markdown("# 📊 Data Analytics Quiz")
    
    with gr.Row():
        category = gr.Dropdown(CATEGORIES, label="Select Category", value=CATEGORIES[0])
        start_btn = gr.Button("Start Quiz", variant="primary")
    
    questions_state = gr.State([])
    current_idx = gr.State(0)
    score = gr.State(0)
    
    question_text = gr.Markdown("Click 'Start Quiz' to begin!")
    options = gr.Radio([], label="Choose your answer", interactive=True)
    submit_btn = gr.Button("Submit Answer")
    feedback = gr.Markdown("")
    
    start_btn.click(
        start_quiz,
        inputs=[category],
        outputs=[questions_state, current_idx, score, question_text, options, feedback]
    )
    
    submit_btn.click(
        submit_answer,
        inputs=[questions_state, current_idx, score, options],
        outputs=[questions_state, current_idx, score, question_text, options, feedback]
    )

if __name__ == "__main__":
    app.launch()
