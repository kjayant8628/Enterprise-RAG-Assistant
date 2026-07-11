# main.py - This file should contain ALL the following code

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import JWTError, jwt
from typing import Optional
from pydantic import BaseModel

# Imports for serving static files
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

# --- Password Hashing Configuration ---
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifies a plain password against a hashed password."""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Hashes a plain password."""
    return pwd_context.hash(password)

# --- User Database (in-memory for this basic example) ---
# This dictionary will be reset every time the server restarts.
fake_users_db = {
    "jayant": {
        "username": "jayant",
        "hashed_password": get_password_hash("HCL"),
    },
    "testuser": {
        "username": "testuser",
        "hashed_password": get_password_hash("password123"),
    }
}

# Function to get a user from the fake database
def get_user(username: str):
    """Retrieves a user from the fake database by username."""
    return fake_users_db.get(username)

# --- JWT Configuration ---
SECRET_KEY = "your-super-secret-key-replace-me-securely" # **IMPORTANT: Change this in production!**
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Creates a JWT access token.
    Args:
        data: A dictionary containing the payload for the token.
        expires_delta: Optional timedelta for token expiration. Defaults to ACCESS_TOKEN_EXPIRE_MINUTES.
    Returns:
        The encoded JWT string.
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# --- OAuth2 Scheme for Token Extraction ---
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# --- Current User Dependency ---
def get_current_user(token: str = Depends(oauth2_scheme)):
    """
    Dependency to get the current authenticated user from a JWT token.
    Raises HTTPException if the token is invalid or expired.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        return {"username": username}
    except JWTError:
        raise credentials_exception

# --- Pydantic Model for User Registration ---
class UserRegister(BaseModel):
    username: str
    password: str

# --- FastAPI Application Instance ---
app = FastAPI()

# Mount the static files directory
# This means requests to /static/* will serve files from the 'static' directory
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.post("/register", response_model=dict, status_code=status.HTTP_201_CREATED)
async def register_user(user: UserRegister):
    """
    Registers a new user in the in-memory database.
    """
    if get_user(user.username):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, # 409 Conflict for resource already exists
            detail="Username already registered"
        )

    hashed_password = get_password_hash(user.password)
    fake_users_db[user.username] = {
        "username": user.username,
        "hashed_password": hashed_password
    }
    return {"message": f"User '{user.username}' registered successfully"}


@app.post("/token")
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Endpoint for user login.
    Takes username and password, verifies them, and returns an access token.
    """
    user = get_user(form_data.username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Incorrect username or password",
        )
    if not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Incorrect username or password",
        )

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["username"]}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/users/me/")
async def read_users_me(current_user: dict = Depends(get_current_user)):
    """
    Protected endpoint that requires authentication.
    Returns details of the current authenticated user.
    """
    return current_user

# The root endpoint now serves the HTML page
@app.get("/", response_class=HTMLResponse)
async def read_root_html():
    """Serves the login/registration HTML page."""
    # Construct the path to your index.html file
    html_file_path = Path("static/index.html")
    
    # Check if the file exists to provide a helpful error if not
    if not html_file_path.is_file():
        raise HTTPException(status_code=404, detail="index.html not found in the 'static' directory!")

    with open(html_file_path, "r") as f:
        html_content = f.read()
    return HTMLResponse(content=html_content)