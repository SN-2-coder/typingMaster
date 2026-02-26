import flet as ft 
import random

def main(page: ft.Page):
    words = ["Ventriloquism", "facade", "masquerade", "labyrinth", "serendipity"
             "silhouette", "ethereal","trnquility", "premiscious", "aquarelle"
             "aurora", "cherish", "enchant", "ephimeral", "porcelain"]
    random.shuffle(words)
    
    word_to_type = ft.Text(value=words[0], size=30, weight="bold")
    user_input = ft.TextField(label="Type here", width=300)
    status_label = ft.Text(value="")
    progress_label = ft.Text(value=f"0 words typed out of {len(words)}")
    accuracy_label = ft.Text(value="Accuracy: 0%")
    
state = {"idx": 0, "correct": 0, "mistakes": 0}

def handle_submit(e):
    if user_input.value.strip() == current_word:
        status_label.value = "correct!"
        status_label.color = "green"
        state["correct"] += 1
        
    else:
        status_label.value = "incorrect!"
        status_label.color = "red"
        state["mistakes"] += 1
        
    state["idx"] += 1
    user_input.value = ""
    page.update()
    
    user_input.on_submit = handle_submit    
    
    