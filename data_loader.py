"""Load grant data from Vercel Blob or local file."""

import json
import os
from typing import Dict, Any, List
import httpx
import logging

logger = logging.getLogger(__name__)

# Vercel Blob public URL (set after first upload)
VERCEL_BLOB_URL = os.environ.get(
    "VERCEL_BLOB_URL",
    "https://blob.vercel-storage.com/path-grants-data.json"
)

# Local fallback
LOCAL_DATA_PATH = "path_grants_data.json"


def load_grants_data() -> Dict[str, Any]:
    """Load grants data from Vercel Blob or local file.
    
    Tries in order:
    1. Vercel Blob (if URL configured)
    2. Local file (if exists)
    3. Sample data (fallback)
    
    Returns:
        Dict with 'grants' key containing list of grant dicts
    """
    
    # Try Vercel Blob first
    if VERCEL_BLOB_URL and VERCEL_BLOB_URL != "https://blob.vercel-storage.com/path-grants-data.json":
        try:
            logger.info(f"Loading from Vercel Blob: {VERCEL_BLOB_URL}")
            response = httpx.get(VERCEL_BLOB_URL, timeout=10.0)
            response.raise_for_status()
            data = response.json()
            logger.info(f"✓ Loaded {len(data.get('grants', []))} grants from Vercel Blob")
            return data
        except Exception as e:
            logger.warning(f"Failed to load from Vercel Blob: {e}")
    
    # Try local file
    if os.path.exists(LOCAL_DATA_PATH):
        try:
            logger.info(f"Loading from local file: {LOCAL_DATA_PATH}")
            with open(LOCAL_DATA_PATH, "r") as f:
                data = json.load(f)
            logger.info(f"✓ Loaded {len(data.get('grants', []))} grants from local file")
            return data
        except Exception as e:
            logger.warning(f"Failed to load from local file: {e}")
    
    # Fallback to sample data
    logger.warning("Using sample data (no Vercel Blob or local file found)")
    from sample_grants import SAMPLE_GRANTS
    return {
        "last_updated": "2026-03-08T00:00:00Z",
        "total_grants": len(SAMPLE_GRANTS),
        "grants": SAMPLE_GRANTS,
    }


def get_grants() -> List[Dict[str, Any]]:
    """Get list of grants from data source."""
    data = load_grants_data()
    return data.get("grants", [])


def get_last_updated() -> str:
    """Get timestamp of last data update."""
    data = load_grants_data()
    return data.get("last_updated", "Unknown")
