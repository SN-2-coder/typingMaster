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
    
    page.add(word_to_type, user_input, status_label, progress_label, accuracy_label)
    
    ft.app(target=main)
    