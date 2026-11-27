import inspect
from typing import Any

import streamlit as st

from functions_lib import FUNCTION_REGISTRY

st.set_page_config(page_title="Code Vault", page_icon=":mag:", layout="wide")

st.markdown(
    """
    <style>
    .stApp {
        background: #f6f8fb;
        color: #172033 !important;
        color-scheme: light;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .stApp h1 {
        color: #10213f !important;
        font-weight: 750;
        margin-bottom: 0.25rem;
    }

    .stApp h2, .stApp h3 {
        color: #172033 !important;
        letter-spacing: 0;
    }

    [data-testid="stCaptionContainer"] {
        color: #5b677d !important;
    }

    .stApp [data-testid="stMarkdownContainer"] p,
    .stApp [data-testid="stWidgetLabel"] p {
        color: #172033 !important;
    }

    div[data-testid="stForm"],
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px solid #dce3ee;
        border-radius: 8px;
        background: #ffffff;
        box-shadow: 0 8px 24px rgba(20, 34, 61, 0.06);
    }

    div[data-testid="stTextInput"] input,
    div[data-testid="stNumberInput"] input,
    div[data-testid="stTextArea"] textarea,
    div[data-baseweb="select"] > div {
        border-color: #cfd8e6;
        border-radius: 7px;
        background: #ffffff;
    }

    .stApp input,
    .stApp textarea,
    .stApp [data-baseweb="select"] * {
        color: #172033 !important;
        -webkit-text-fill-color: #172033 !important;
    }

    .stApp input::placeholder,
    .stApp textarea::placeholder {
        color: #667085 !important;
        -webkit-text-fill-color: #667085 !important;
        opacity: 1;
    }

    div[data-testid="stTextInput"] input:focus,
    div[data-testid="stNumberInput"] input:focus,
    div[data-testid="stTextArea"] textarea:focus {
        border-color: #2563eb;
        box-shadow: 0 0 0 1px #2563eb;
    }

    .stButton > button {
        border-radius: 7px;
        border: 1px solid #2563eb;
        background: #2563eb;
        color: #ffffff;
        font-weight: 600;
    }

    .stButton > button:hover {
        border-color: #1d4ed8;
        background: #1d4ed8;
        color: #ffffff;
    }

    div[data-testid="stCodeBlock"] {
        border: 1px solid #d9e2ef;
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 8px 24px rgba(20, 34, 61, 0.05);
    }

    hr {
        border-color: #dce3ee;
        margin: 1.75rem 0;
    }

    /* Example Input / Example Output boxes: force dark, readable text
       even though the fields are disabled. Browsers dim disabled text
       by default (including via -webkit-text-fill-color), so both
       properties need to be overridden together. */
    div[data-testid="stTextArea"] textarea:disabled,
    div[data-testid="stTextArea"] textarea[disabled],
    div[data-testid="stTextArea"] textarea[aria-disabled="true"] {
        color: #172033 !important;
        -webkit-text-fill-color: #172033 !important;
        opacity: 1 !important;
        background: #f3f6fb !important;
        font-weight: 500;
        border: 1px solid #d9e2ef !important;
    }

    label[data-testid="stWidgetLabel"] p {
        color: #10213f !important;
        font-weight: 600;
    }

    div[data-testid="stMarkdownContainer"] p {
        color: #2b3752 !important;
    }

    /* The rule above also darkens button labels, since Streamlit renders
       button text inside the same markdown/paragraph wrapper. Force
       button labels back to white so they stay readable on the blue
       background. */
    .stButton > button div[data-testid="stMarkdownContainer"] p {
        color: #ffffff !important;
    }

    .stButton > button:disabled {
        opacity: 0.6;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def get_entry(name: str) -> dict[str, Any]:
    return next(entry for entry in FUNCTION_REGISTRY if entry["name"] == name)


def convert_value(value: Any, annotation: Any) -> Any:
    if annotation is inspect.Signature.empty:
        return value
    if annotation is int:
        return int(value)
    if annotation is float:
        return float(value)
    if annotation is str:
        return str(value)
    return value


def format_result(name: str, result: Any) -> str:
    if name == "cube_of_number":
        return f"Cube of each number: {result}"
    if name == "square_of_list":
        return f"Square of each number: {result}"
    if name == "temperature_to_fahrenheit":
        return f"Fahrenheit Temperatures: {result}"
    if name == "largest_number_list":
        return f"Largest number is: {result}"
    if name == "max_of_three_numbers":
        return f"Largest number is: {result:g}"
    if name == "sum_of_digits":
        return f"Sum of digits is: {result}"
    if name == "factorial":
        return f"Factorial is: {result}"
    return str(result)


def select_function(function_name: str) -> None:
    entry = get_entry(function_name)
    st.session_state.selected_name = function_name
    st.session_state.selected_category = entry["category"]
    st.session_state.search_query = ""


st.title("Code Vault")
st.caption("Search, inspect, and run documented Python functions from one simple library.")

entries_by_name = {entry["name"]: entry for entry in FUNCTION_REGISTRY}
categories = sorted({entry["category"] for entry in FUNCTION_REGISTRY})

if "selected_name" not in st.session_state:
    st.session_state.selected_name = FUNCTION_REGISTRY[0]["name"]

if "selected_category" not in st.session_state:
    st.session_state.selected_category = entries_by_name[st.session_state.selected_name]["category"]

search_query = st.text_input("Search by function name or keyword", key="search_query", placeholder="Example: sum")
query = search_query.strip().lower()

if query:
    search_results = [
        entry
        for entry in FUNCTION_REGISTRY
        if query in entry["name"].lower()
    ]
    st.markdown("**Search Results**")
    if search_results:
        for entry in search_results:
            st.button(
                entry["name"],
                key=f"search_result_{entry['name']}",
                on_click=select_function,
                args=(entry["name"],),
            )
    else:
        st.info(f"No function found for: {search_query}")

category_index = categories.index(st.session_state.selected_category) if st.session_state.selected_category in categories else 0
category = st.selectbox("Select a category", categories, index=category_index, key="selected_category")

category_entries = [entry for entry in FUNCTION_REGISTRY if entry["category"] == category]
if st.session_state.selected_name not in [entry["name"] for entry in category_entries]:
    st.session_state.selected_name = category_entries[0]["name"]

display_labels = [entry["name"] for entry in category_entries]
selected_display = st.selectbox(
    "Select a function",
    display_labels,
    index=display_labels.index(st.session_state.selected_name),
)

st.session_state.selected_name = selected_display
selected_entry = entries_by_name[selected_display]
selected_func = selected_entry["func"]
selected_signature = inspect.signature(selected_func)

st.subheader(selected_entry["name"])
st.markdown("**Description**")
st.write(inspect.getdoc(selected_func))

st.markdown("**Code**")
st.code(inspect.getsource(selected_func), language="python")

st.markdown("---")
st.subheader("Run the function")

example_values = selected_entry.get("example", {})
example_input = "\n".join(f"{name}: {value}" for name, value in example_values.items())

st.markdown("**Example Input**")
st.text_area(
    "example_input",
    value=example_input,
    height=90,
    key=f"example_input_{selected_entry['name']}",
    disabled=True,
)

st.markdown("**Example Output**")
st.text_area(
    "example_output",
    value=selected_entry.get("example_output", ""),
    height=110,
    key=f"example_output_{selected_entry['name']}",
    disabled=True,
)

st.markdown("**Your Input**")
user_values: dict[str, Any] = {}

for param_name, param in selected_signature.parameters.items():
    default_value = example_values.get(param_name, "")
    field_key = f"input_{selected_entry['name']}_{param_name}"

    if param.annotation is int:
        user_values[param_name] = st.number_input(
            param_name,
            value=int(default_value) if str(default_value).strip() else 0,
            step=1,
            key=field_key,
        )
    elif param.annotation is float:
        user_values[param_name] = st.number_input(
            param_name,
            value=float(default_value) if str(default_value).strip() else 0.0,
            key=field_key,
        )
    else:
        user_values[param_name] = st.text_input(
            param_name,
            value=str(default_value),
            key=field_key,
        )

run_col, reset_col = st.columns([1, 1])
with run_col:
    if st.button("Run"):
        try:
            args = {
                name: convert_value(user_values[name], param.annotation)
                for name, param in selected_signature.parameters.items()
            }
            result = selected_func(**args)
            st.text_area("Output", value=format_result(selected_entry["name"], result), height=140)
        except Exception as error:
            st.error(f"Error: {error}")

with reset_col:
    if st.button("Reset"):
        st.rerun()
