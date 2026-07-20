# 🧮 Scientific Calculator

A simple scientific calculator built with **Python** and **Streamlit**.
No OOP — just plain functions and Streamlit's session state.

## Features

- Basic math: `+ − × ÷`
- Scientific functions: `sin`, `cos`, `tan`, `√` (square root), `π`, `e`, `exp`, `^` (power)
- `Ans` button to reuse the last result
- `AC` (clear all) and `⌫` (backspace)
- Auto-closes brackets if you forget to close them (e.g. `sin(30` still works)
- Type directly on your keyboard, or click the on-screen buttons
- Press **Enter** to calculate

## How it works

- Every button click updates one shared variable called `expression`, stored in Streamlit's `session_state`.
- Scientific symbols (`sin(`, `π`, `√(`, etc.) are shown in a friendly way on screen.
- When you press `=` or Enter, the expression is converted into real Python math code and calculated using `eval()`.
- `eval()` is locked down to only allow basic math — no other Python code can run through it.

## How to run

1. Install Streamlit:
   ```
   pip install streamlit
   ```
2. Run the app:
   ```
   streamlit run calculator.py
   ```
3. It will open in your browser automatically.

## Tech used

- Python
- Streamlit
- `math` module

## Notes

This project was built step by step as a learning exercise — no classes, just functions and Streamlit's state system.
