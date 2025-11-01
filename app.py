import streamlit as st

st.set_page_config(page_title="Smart Calculator", page_icon="🧮")

# ---- STYLES ----
st.markdown("""
<style>
    .calc-box {
        background: white;
        padding: 20px;
        border-radius: 18px;
        box-shadow: 0px 0px 25px rgba(0,0,0,0.2);
    }
    h1 {
        text-align:center;
        color:#130f40;
        font-size:40px;
    }
    .stButton>button {
        border-radius: 10px;
        font-size: 24px;
        padding: 12px;
        width: 100%;
    }
    .display {
        background: #dff9fb;
        font-size: 30px;
        padding: 15px;
        text-align: right;
        border-radius: 10px;
        margin-bottom: 15px;
        border: 2px solid #130f40;
    }
</style>
""", unsafe_allow_html=True)

# ---- SESSION ----
if "expression" not in st.session_state:
    st.session_state.expression = ""

# ---- ACTION HANDLERS ----
def add_to_expression(value):
    st.session_state.expression += value

def calculate():
    try:
        st.session_state.expression = str(eval(st.session_state.expression))
    except:
        st.session_state.expression = "Error"

def clear():
    st.session_state.expression = ""

# ---- UI ----
st.markdown("<h1>✨ Smart Calculator 🧮</h1>", unsafe_allow_html=True)
st.markdown("<div class='calc-box'>", unsafe_allow_html=True)

# Display screen
st.markdown(f"<div class='display'>{st.session_state.expression}</div>", unsafe_allow_html=True)

# Digit layout
buttons = [
    ["7","8","9","/"],
    ["4","5","6","*"],
    ["1","2","3","-"],
    ["0",".","=","+"],
]

for row in buttons:
    cols = st.columns(4)
    for i, btn in enumerate(row):
        if cols[i].button(btn):
            if btn == "=":
                calculate()
            else:
                add_to_expression(btn)

# Clear button
if st.button("Clear"):
    clear()

st.markdown("</div>", unsafe_allow_html=True)
