import streamlit as st
import math
import re

# Page Configuration

st.set_page_config(
    page_title="Scientific Calculator",
    layout="centered"
)

st.title("Adeel's Scientific Calculator", text_alignment= 'center')

# Session State

if "expression" not in st.session_state:
    st.session_state.expression = ""

if "answer" not in st.session_state:
    st.session_state.answer = 0

if "calculated" not in st.session_state:
    st.session_state.calculated = False

# Helper Functions

def add(value):

    if st.session_state.expression == "Error" or st.session_state.calculated:
        st.session_state.expression = ""
        st.session_state.calculated = False

    st.session_state.expression += value
    st.rerun()

def clear():
    st.session_state.expression = ""
    st.rerun()

def backspace():
    st.session_state.expression = st.session_state.expression[:-1]
    st.rerun()

def sin_deg(x):
    return math.sin(math.radians(x))


def cos_deg(x):
    return math.cos(math.radians(x))


def tan_deg(x):
    return math.tan(math.radians(x))

def to_eval_string(expr):
    # Convert the friendly symbols the user sees
    # into real Python/math code, only at eval time.

    expr = expr.replace("sin(", "sin_deg(")
    expr = expr.replace("cos(", "cos_deg(")
    expr = expr.replace("tan(", "tan_deg(")
    expr = expr.replace("exp(", "math.exp(")
    expr = expr.replace("√(", "math.sqrt(")
    expr = expr.replace("π", "math.pi")
    expr = expr.replace("^", "**")

    # Replace standalone "e" only,
    # not the "e" inside words like "math.exp"
    expr = re.sub(r"\be\b", "math.e", expr)

    return expr
def close_brackets(expr):
    open_count = expr.count("(")
    close_count = expr.count(")")

    if open_count > close_count:
        expr += ")" * (open_count - close_count)

    return expr

def calculate():
    try:
        expression = close_brackets(st.session_state.expression)
        eval_string = to_eval_string(expression)

        result = eval(
            eval_string,
            {
                "__builtins__": None,
                "math": math,
                "sin_deg": sin_deg,
                "cos_deg": cos_deg,
                "tan_deg": tan_deg
            }
        )

        st.session_state.answer = result
        st.session_state.expression = str(result)
        st.session_state.calculated = True
        st.rerun()

    except Exception:
        st.session_state.expression = "Error"

# Button Layout

buttons = [

    ["AC", "⌫", "(", ")", "%"],

    ["sin", "cos", "tan", "√", "π"],

    ["7", "8", "9", "/", "^"],

    ["4", "5", "6", "*", "e"],

    ["1", "2", "3", "-", "EXP"],

    ["0", ".", "Ans", "+", "="]

]
display = st.empty()
# Create Buttons (state gets updated here)

for row in buttons:

    cols = st.columns(5)

    for index, button in enumerate(row):

        if cols[index].button(button, use_container_width=True):

            # Clear Display
            if button == "AC":

                clear()

            # Remove Last Character
            elif button == "⌫":

                backspace()

            # Equal Button
            elif button == "=":

                calculate()

            # Scientific Functions
            elif button == "sin":

                add("sin(")

            elif button == "cos":

                add("cos(")

            elif button == "tan":

                add("tan(")

            elif button == "√":

                add("√(")

            elif button == "π":

                add("π")

            elif button == "e":

                add("e")

            elif button == "EXP":

                add("exp(")

            elif button == "Ans":

                add(str(st.session_state.answer))

            # Power
            elif button == "^":

                add("^")

            # Normal Buttons
            else:

                add(button)

# Display

display.text_input(
    "Output",
    value=st.session_state.expression,
    disabled=False
)
