# 🎈 Blank app template

A simple Streamlit app template for you to modify!

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://blank-app-template.streamlit.app/)

### How to run it on your own machine
### How to run it on your own machine

Run locally with a virtual environment and Streamlit:

1. Create and activate a virtual environment

```
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies

```
pip install --upgrade pip
pip install streamlit plotly
```

3. Start the app

```
streamlit run app.py
```

Optional: if you use `uv` as in the original template, you can still follow those instructions.

## Deploy to Streamlit Cloud (public URL)

1. Push your repository to GitHub (create a new repo if needed).

2. Go to https://share.streamlit.io and sign in with GitHub.

3. Click **New app**, select your repository, branch `main`, and the file `app.py` as the entrypoint, then click **Deploy**.

4. After deployment, Streamlit Cloud provides a public URL (something like `https://your-repo-username.streamlit.app`). I cannot create that URL from here — you will get it after deploying — but I can help with pushing the repo or walking through the steps.

Tip: `requirements.txt` is included for dependency installation by Streamlit Cloud.
