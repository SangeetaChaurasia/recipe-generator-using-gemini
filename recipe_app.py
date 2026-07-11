import streamlit as st
from google import genai
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Recipe Generator", page_icon="🍲", layout="centered")

# --- Cache the client so it isn't recreated on every rerun ---
@st.cache_resource
def get_client():
    return genai.Client()

client = get_client()


def generate_recipe(ingredients, cuisine, diet):
    """
    Generate a recipe using the ingredients provided.
    cuisine can be "Italian", "Mexican", "Jain", "Any" etc.
    diet can be "Vegan", "Vegetarian", "Any", etc.
    """
    prompt = f"""
    Generate one food recipe using these ingredients: {','.join(ingredients)}
    Recipe should not be more than 100 words.
    Cuisine: {cuisine}
    Diet: {diet}
    """
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
    )
    return response.text


# --- UI ---
st.title("🍲 AI Recipe Generator")
st.write("Enter what you have on hand, pick a cuisine and diet, and get a recipe in seconds.")

ingredients_input = st.text_input(
    "Ingredients (comma-separated)",
    placeholder="e.g. tomatoes, lentils, onion, jeera, salt",
)

col1, col2 = st.columns(2)
with col1:
    cuisine = st.selectbox(
        "Cuisine",
        ["Any", "Indian", "Italian", "Mexican", "Chinese", "Jain", "Thai", "Mediterranean"],
    )
with col2:
    diet = st.selectbox(
        "Diet",
        ["Any", "Vegetarian", "Vegan", "Non-Vegetarian", "Gluten-Free", "Keto"],
    )

generate_clicked = st.button("Generate Recipe", type="primary")

if generate_clicked:
    if not ingredients_input.strip():
        st.warning("Please enter at least one ingredient.")
    else:
        ingredients = [i.strip() for i in ingredients_input.split(",") if i.strip()]
        with st.spinner("Cooking up a recipe..."):
            try:
                recipe = generate_recipe(ingredients, cuisine, diet)
                st.markdown("### Your Recipe")
                st.markdown(recipe)
            except Exception as e:
                st.error(f"Something went wrong while generating the recipe: {e}")

st.caption("Powered by Google Gemini.")
