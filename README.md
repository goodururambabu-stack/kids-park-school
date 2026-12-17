# Kids Park School — Streamlit Landing Page

## Included
- `app.py` — responsive Streamlit landing page
- `requirements.txt` — Python dependency
- `images/` — editable SVG illustrations used as temporary image placeholders

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the website:
   ```bash
   streamlit run app.py
   ```

## Important before publishing
- Replace the SVG illustrations in `images/` with real, school-approved photos. Keep the same filenames, or update the filenames in `app.py`.
- Confirm the official spelling of the correspondent's name, address, classes offered, bus routes, facilities and achievements.
- The enquiry form currently validates and displays the submitted details in the browser only. To receive enquiries, connect it to an approved email service or Google Sheets integration.
- Add the school's official phone number, email, fee details and admission dates when confirmed.

## Deploy
You can deploy this folder to Streamlit Community Cloud by pushing it to a GitHub repository and selecting `app.py` as the main file.
