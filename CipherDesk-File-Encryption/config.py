import os
from pathlib import Path
ROOT=Path(__file__).resolve().parent
class Config:
 SECRET_KEY=os.environ.get('SECRET_KEY','local-development-key-change-before-deployment')
 DATABASE=str(ROOT/'instance'/'database.db')
 MAX_CONTENT_LENGTH=16*1024*1024
