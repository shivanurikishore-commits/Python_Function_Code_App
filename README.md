# Function Explorer

A simple Streamlit application for browsing, searching, inspecting, and running documented Python functions.

## Structure

- app.py: Streamlit user interface, search, category filter, function registry, and execution
- functions_lib.py: Function library and registry with categories, examples, docstrings, and type hints
- requirements.txt: Project dependencies

## Run locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the app:
   ```bash
   streamlit run app.py
   ```

## Team contribution note

- Function Author(s): Added Python functions with docstrings and examples.
- UI Builder: Built the Streamlit search, category filter, detail view, and theme.
- Integration Lead: Built the function registry, connected it to dynamic parameter inputs, and wired it to direct function execution.
- QA / Docs: Checked examples, error handling, and README instructions.
