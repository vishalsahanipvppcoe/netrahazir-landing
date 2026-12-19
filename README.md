# NetraHazir — Landing Page

Live site: https://netrahazir-landing.vercel.app  
Main app: https://netrahazir-attendance.streamlit.app

Marketing and product showcase site for **NetraHazir: Intelligent AI Attendance System**, built with **Flask** and configured for **Vercel** (`vercel.json`).

Built by **Vishal Sahani**.

## Configuration
| Variable | Description | Default |
|---|---|---|
| `APP_URL` | Base URL of the deployed NetraHazir Streamlit app | `http://localhost:8502/` |

## Run Locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate  |  macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --host 127.0.0.1 --port 5000
```

## Deploy
Deploy directly to **Vercel** and set the `APP_URL` environment variable to your live Streamlit app URL.
