import os

import pickle
from typing import Optional, List, Dict, Any, Tuple

import numpy as np
import pandas as pd
import http
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from dotenv import load_dotenv


load_dotenv()
TMDB_AI_KEY = os.getenv('TMDB_API_KEY')

API_BASE = "https://movie-rec-466x.onrender.com" or "http://127.0.0.1:8000"
TMDB_IMG = "https://image.tmdb.org/t/p/w500"

if not TMDB_AI_KEY:
    raise RuntimeError('TMDB_API_KEY missing. Put it in .env as TMDB_API_KEY=xxxx')

app = FastAPI(title='Movie Reccommender API', version='1.0')

app.add_middleware (
    CORSMiddleware,
    allow_originals=['*'],
    allow_credentials=True,
    allow_methods=['*']
    allow_headers=['*']
)

Base_DIR = os.path.dirname(os.path)