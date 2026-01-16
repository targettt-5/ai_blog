import streamlit as st
from openai import OpenAI

# --- CONFIGURE STREAMLIT PAGE ---
st.set_page_config(layout="wide")
st.title('Blogcraft: Your AI Writing Companion')
st.subheader("Craft perfect blogs with the help of AI")

# --- SIDEBAR INPUTS ---
with st.sidebar:
    st.title("Input your blog details")
    st.subheader("Enter details of the blog you want to generate")
    
    blog_title = st.text_input("Blog Title")
    keywords = st.text_area("Keywords (comma-separated)")
    num_words = st.slider("Number of words", min_value=250, max_value=2000, step=250)
    num_images = st.number_input("Number of images", min_value=1, max_value=10, step=1)
    submit_button = st.button("Generate Blog")

# --- GENERATE BLOG USING NEW OPENAI API ---
if submit_button:
    if not blog_title:
        st.error("Please provide a blog title!")
    else:
        if "OPENAI_API_KEY" not in st.secrets:
            st.error("Please set your OpenAI API key in Streamlit secrets as OPENAI_API_KEY.")
        else:
            with st.spinner("Writing your blog..."):
                # Initialize client
                client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
                
                # Construct prompt
                prompt = (
                    f"You are an expert SEO blog writer. Write a blog post titled '{blog_title}'. "
                    f"The blog should be approximately {num_words} words long. "
                    f"Focus on these keywords: {keywords}. "
                    "Format the output in Markdown, include headers, bold text, and lists."
                )
                
                # Call the new Chat Completions API
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",  # or "gpt-4" if you have access
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=num_words * 2  # approximate token limit
                )
                
                blog_content = response.choices[0].message.content
                
                # --- DISPLAY BLOG AND IMAGES ---
                st.divider()
                st.markdown(blog_content)
                
                for _ in range(num_images):
                    st.image(f"https://loremflickr.com/800/400/blog,tech")  # placeholder images
                
                # --- DOWNLOAD BUTTON ---
                st.download_button("Download Blog as Text", blog_content, file_name="blog.txt")
