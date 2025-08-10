from transformers import pipeline

# Load the bloom-560m model for text generation (CPU friendly)
generator = pipeline(
    "text-generation",
    model="bigscience/bloom-560m",
    device=-1  # CPU only
)

def generate_sales_email(prospect_name, company_name, industry, pain_point, offer):
    prompt = f"""
    Write a friendly and professional sales email to {prospect_name} at {company_name}, 
    a company in the {industry} industry. They face the challenge of {pain_point}. 
    Offer them {offer} as a solution.
    """
    outputs = generator(
        prompt,
        max_new_tokens=150,
        do_sample=True,
        temperature=0.7,
        top_p=0.9,
        early_stopping=True,
        num_return_sequences=1
    )
    return outputs[0]['generated_text']
