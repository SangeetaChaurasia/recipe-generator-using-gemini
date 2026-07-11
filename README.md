# 🍲 AI Recipe Generator

A simple Streamlit app that generates recipes from a list of ingredients using Google's Gemini API. Pick your ingredients, cuisine, and diet, and get a recipe (under 100 words) in seconds.

## Features

- Enter any comma-separated list of ingredients
- Choose a cuisine (Indian, Italian, Mexican, Chinese, Jain, Thai, Mediterranean, or Any)
- Choose a diet (Vegetarian, Vegan, Non-Vegetarian, Gluten-Free, Keto, or Any)
- Recipe generated on demand using Google Gemini (`gemini-3.5-flash`)

## Demo

```
streamlit run recipe_app.py
```

## Requirements

- Python 3.9+
- A Google Gemini API key ([get one here](https://aistudio.google.com/apikey))

## Setup

1. **Clone the repo**

   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API key**

   Create a `.env` file in the project root:

   ```
   GEMINI_API_KEY=your_api_key_here
   ```

5. **Run the app**

   ```bash
   streamlit run recipe_app.py
   ```

   The app will open automatically in your browser at `http://localhost:8501`.

## Project Structure

```
.
├── recipe_app.py       # Main Streamlit app
├── requirements.txt    # Python dependencies
├── .env                # Your API key (not committed to git)
└── README.md
```

## Notes

- Do **not** commit your `.env` file or API key to GitHub. Add a `.gitignore` with at least:

  ```
  .env
  venv/
  __pycache__/
  ```

- The model used is `gemini-3.5-flash`. You can change it in `recipe_app.py` if you'd like to try a different Gemini model.

## License

MIT — feel free to use and modify.
