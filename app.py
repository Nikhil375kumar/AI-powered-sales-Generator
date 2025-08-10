import streamlit as st
from email_generator import generate_sales_email

st.title("AI-Powered Sales Email Generator")

st.write("Fill in the details below to generate a personalized sales email.")

with st.form("email_form"):
    prospect_name = st.text_input("Prospect Name", "John Doe")
    company_name = st.text_input("Company Name", "Acme Corp")
    industry = st.text_input("Industry", "Retail")
    pain_point = st.text_area("Pain Point", "difficulty managing online inventory")
    offer = st.text_area("Your Offer", "our AI-powered inventory management tool")

    submit = st.form_submit_button("Generate Email")

if submit:
    if not (prospect_name and company_name and industry and pain_point and offer):
        st.error("Please fill all the fields.")
    else:
        with st.spinner("Generating email..."):
            email = generate_sales_email(prospect_name, company_name, industry, pain_point, offer)
        st.subheader("Generated Sales Email")
        st.write(email)
