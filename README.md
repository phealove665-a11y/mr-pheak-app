# MR PHEAK — Digital & Gaming Services (Streamlit Demo UI)

A mobile-first web storefront UI for **MR PHEAK** wrapped in Streamlit so it can be deployed directly to [Streamlit Community Cloud](https://share.streamlit.io/).

## Features
- Branded **MR PHEAK** header logo & customizable profile chip (`English / ខ្មែរ` language toggle)
- Cosmic **GAME TOP UP** hero banner
- Purple wallet balance card (`Your balance`, `Add funds`) — Demo UI only
- `01 Choose a service` 3×2 category grid
- Interactive order form: **Category → Service → Link / ID → SERVICE DETAILS (2×2 stats) → Quantity → Duration → Total (Demo)**
- 5-tab floating bottom navigation (`Home`, `Services`, `Orders`, `Deposit`, `Support`)

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Push this repository to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub.
3. Click **New app**, select this repository, branch `main`, and main file path **`app.py`**.
4. Click **Deploy**.
