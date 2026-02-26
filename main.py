import flet as ft
import random

def main(page: ft.Page):
    words = ["Ventriloquism", "facade", "masquerade", "labyrinth", "serendipity",
             "silhouette", "ethereal", "tranquility", "hologram", "aquarelle",
             "aurora", "cherish", "enchant", "ephemeral", "porcelain"]
    random.shuffle(words)

    state = {"idx": 0, "correct": 0, "mistakes": 0}

    word_to_type = ft.Text(value=words[0], size=30, weight="bold")
    user_input = ft.TextField(label="Type here", width=300)
    status_label = ft.Text(value="")
    progress_label = ft.Text(value=f"0 words typed out of {len(words)}")
    accuracy_label = ft.Text(value="Accuracy: 0%")

    def handle_submit(e):
        current_word = words[state["idx"]]
        
        if user_input.value.strip() == current_word:
            status_label.value = "Correct!"
            status_label.color = "green"
            state["correct"] += 1
        else:
            status_label.value = "Incorrect!"
            status_label.color = "red"
            state["mistakes"] += 1

        state["idx"] += 1
        user_input.value = "" 

        if state["idx"] < len(words):
            word_to_type.value = words[state["idx"]]
            progress_label.value = f"{state['idx']} words typed out of {len(words)}"
        else:
            accuracy = (state["correct"] / len(words)) * 100
            word_to_type.value = "Game Finished!"
            accuracy_label.value = f"Final Accuracy: {accuracy:.2f}%"
            user_input.disabled = True
            
        page.update()

    user_input.on_submit = handle_submit

    page.add(
        word_to_type, 
        user_input, 
        status_label, 
        progress_label, 
        accuracy_label
    )

ft.app(target=main)