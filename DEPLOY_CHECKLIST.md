# 🚀 Deploy Checklist - PATH Grants Dashboard

**Quick Reference:** 2-minute deployment to Streamlit Cloud

---

## ✅ Pre-Deploy Validation (COMPLETED)

- [x] **Checkpoint 1:** Python imports work
- [x] **Checkpoint 2:** Streamlit runs locally
- [x] **Checkpoint 3:** Data loader functions
- [x] **Checkpoint 4:** Grants.gov API validated
- [x] **GitHub:** Code pushed to https://github.com/tony-vtkl/path-grants-dashboard
- [x] **Documentation:** README.md + IMPLEMENTATION.md complete
- [x] **Bugs:** 6 found and fixed (0 blockers remaining)

**Status:** ✅ READY FOR PRODUCTION DEPLOY

---

## 📋 Streamlit Cloud Deployment (2 minutes)

### Step 1: Access Streamlit Cloud
1. Open: https://share.streamlit.io/
2. Sign in with **GitHub** (use account: tony-vtkl)

### Step 2: Create New App
3. Click: **"New app"** (top right)

### Step 3: Configure
4. Fill in the form:
   ```
   Repository:       tony-vtkl/path-grants-dashboard
   Branch:           main
   Main file path:   app.py
   App URL:          path-grants (or custom name)
   ```

### Step 4: Deploy
5. Click: **"Deploy!"**
6. Wait ~90 seconds (Streamlit builds and starts app)

### Step 5: Verify
7. Dashboard opens automatically at: `https://[your-name].streamlit.app`
8. Check:
   - [ ] Dashboard loads without errors
   - [ ] Shows 8 sample grants
   - [ ] Filters work (match score, funder, deadline, budget)
   - [ ] Charts render (4 analytics views)
   - [ ] "Last Updated" shows timestamp

**Expected Result:** Live dashboard with sample data

---

## 🎯 Post-Deploy (Optional)

### Add Vercel Blob for Production Data

**When:** After Streamlit deploy is confirmed working

**Steps:**
1. Create Vercel Blob store:
   ```bash
   vercel blob create path-grants-data
   ```

2. Get credentials:
   - BLOB_READ_WRITE_TOKEN
   - VERCEL_BLOB_URL

3. Add to Streamlit Cloud:
   - Dashboard: https://share.streamlit.io/
   - Click your app → Settings → Secrets
   - Paste:
     ```toml
     [vercel]
     BLOB_READ_WRITE_TOKEN = "vercel_blob_xxxxx"
     VERCEL_BLOB_URL = "https://xxxxx.public.blob.vercel-storage.com/grants.json"
     ```

4. Restart app (automatic after secrets save)

5. Run backend sync:
   ```bash
   cd grant-pipeline/python_ingestion
   source venv/bin/activate
   python vercel_blob_sync.py
   ```

**Result:** Dashboard switches from sample data → live Grants.gov data

---

## 🔗 URLs

**GitHub Repo:**  
https://github.com/tony-vtkl/path-grants-dashboard

**Streamlit Cloud:**  
https://share.streamlit.io/

**Live Dashboard (after deploy):**  
`https://path-grants.streamlit.app` (or your custom URL)

**Local Test:**  
```bash
cd ~/.openclaw/workspace/path-grants-dashboard
source venv/bin/activate
streamlit run app.py
```
Opens at: http://localhost:8501

---

## 📊 Success Criteria

After deployment, dashboard should:

- ✅ Load in <3 seconds
- ✅ Show 8 sample grants (or more if Vercel Blob connected)
- ✅ Filters reduce visible grants correctly
- ✅ Charts update when filters change
- ✅ Grant cards expandable with details
- ✅ Mobile responsive (test on phone)
- ✅ No error messages in console

---

## 🐛 Troubleshooting

### "Module not found" error
- **Cause:** requirements.txt not installed
- **Fix:** Check Streamlit Cloud logs, verify requirements.txt in repo

### Dashboard loads but shows no grants
- **Cause:** Data loader falling back to empty state
- **Fix:** Check sample_grants.py exists and has data

### "Pydantic validation error"
- **Cause:** PATH_PROFILE field access issue
- **Fix:** Verify PATH_PROFILE uses `.attribute` not `["key"]`

### Charts not rendering
- **Cause:** Plotly dependency missing
- **Fix:** Add `plotly>=5.0.0` to requirements.txt

---

## 📞 Support

**Issues?**
- Check: IMPLEMENTATION.md (complete technical docs)
- Review: Streamlit Cloud logs (Settings → Logs)
- Contact: victor@vtkl.ai

---

**Last Updated:** March 8, 2026 05:48 HST  
**Version:** 1.0  
**Status:** Ready to Deploy ✅
