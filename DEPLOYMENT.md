# Deployment Guide - PATH Grants Dashboard

## Local Testing

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run dashboard
streamlit run app.py
```

Dashboard will be available at `http://localhost:8501`

## Deploy to Streamlit Cloud (FREE)

### Step 1: Push to GitHub

```bash
# Create GitHub repo
gh repo create path-grants-dashboard --public --source=. --remote=origin --push
```

### Step 2: Deploy on Streamlit Cloud

1. Go to https://streamlit.io/cloud
2. Click "New app"
3. Select your GitHub repo: `your-username/path-grants-dashboard`
4. Main file: `app.py`
5. Click "Deploy!"

Your dashboard will be live at: `https://your-app-name.streamlit.app`

### Step 3: (Optional) Custom Domain

Configure custom domain in Streamlit Cloud settings:
- Example: `grants.path.org` or `path-grants.vtkl.ai`

## Environment Variables (if using real APIs)

If connecting to real grant databases, add these secrets in Streamlit Cloud:

```toml
# .streamlit/secrets.toml
GRANTS_GOV_API_KEY = "your-key"
SUPABASE_URL = "your-url"
SUPABASE_KEY = "your-key"
```

## Next Steps

### Phase 2 Enhancements:
- Connect to live Grants.gov API
- Add email alerts for new high-match grants
- Export functionality (CSV, PDF reports)
- User accounts for PATH team members
- Grant application tracking

### Phase 3 (Pro Version):
- AI-powered grant writing assistant
- Success probability modeling
- Competitive landscape analysis
- Automated proposal drafting

## Support

For deployment issues: support@vtkl.ai
