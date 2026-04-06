import streamlit as st

st.set_page_config(page_title="PaaS Calculator")

st.title("Simple PaaS Calculator")
st.write("This app is running on **Render** (Platform as a Service).")

# Calculator UI
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

operation = st.selectbox("Choose an operation", ("Add", "Subtract", "Multiply", "Divide"))

if st.button("Calculate"):
    if operation == "Add":
        result = num1 + num2
    elif operation == "Subtract":
        result = num1 - num2
    elif operation == "Multiply":
        result = num1 * num2
    elif operation == "Divide":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero!"
    
    st.success(f"The result is: {result}")