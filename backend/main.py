
import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from google import genai

from password_checker import analyze_password
from password_generator import generate_password

import vault_auth
import vault_manager


# ==========================================================
# GEMINI AI CONFIGURATION
# ==========================================================

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

gemini_client = (
    genai.Client(api_key=GEMINI_API_KEY)
    if GEMINI_API_KEY
    else None
)



# ==========================================================
# PASSGUARD API CONFIGURATION
# ==========================================================

app = FastAPI(
    title="PASSGUARD API",
    description="Backend API for the PASSGUARD security platform",
    version="1.0.0"
)

FRONTEND_ORIGIN = os.getenv("FRONTEND_ORIGIN")

ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

if FRONTEND_ORIGIN:
    ALLOWED_ORIGINS.append(FRONTEND_ORIGIN.rstrip("/"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ==========================================================
# REQUEST MODELS
# ==========================================================

class PasswordRequest(BaseModel):
    password: str = Field(max_length=10000)


class PasswordGenerateRequest(BaseModel):
    length: int = Field(default=16, ge=1, le=256)
    use_uppercase: bool = True
    use_lowercase: bool = True
    use_numbers: bool = True
    use_symbols: bool = True


class MasterPasswordRequest(BaseModel):
    master_password: str = Field(min_length=1, max_length=1024)


class MasterPasswordSetupRequest(BaseModel):
    master_password: str = Field(min_length=1, max_length=1024)
    confirmation: str = Field(min_length=1, max_length=1024)


class CredentialRequest(BaseModel):
    website: str = Field(min_length=1, max_length=255)
    username: str = Field(min_length=1, max_length=320)
    password: str = Field(min_length=1, max_length=10000)
    notes: str = Field(default="", max_length=5000)
    master_password: str = Field(min_length=1, max_length=1024)


class AIQuestionRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)



# ==========================================================
# GENERAL ENDPOINTS
# ==========================================================

@app.get("/")
def home():
    return {
        "success": True,
        "message": "Welcome to PASSGUARD API"
    }


@app.get("/api/health")
def health_check():
    return {
        "success": True,
        "message": "PASSGUARD API is running"
    }



# ==========================================================
# AI SECURITY ASSISTANT
# ==========================================================

import time

@app.post("/api/ai-assistant")
def ai_assistant_api(request: AIQuestionRequest):

    if not gemini_client:
        raise HTTPException(
            status_code=503,
            detail="Gemini API key is not configured."
        )

    try:
        start_time = time.time()

        response = gemini_client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=request.question,
            config={
                "system_instruction": (
                    "You are PASSGUARD AI, a cybersecurity education "
                    "assistant. Explain concepts clearly and simply. "
                    "Focus on defensive security, password safety, "
                    "network security, cloud security, and secure coding. "
                    "Do not provide instructions for stealing credentials, "
                    "deploying malware, or attacking systems. "
                    "Keep answers concise and beginner-friendly. "
                    "Prefer 3-5 short bullet points."
                ),
                "temperature": 0.4,
                "max_output_tokens": 500
            }
        )

        print(
            "GEMINI RESPONSE TIME:",
            round(time.time() - start_time, 2),
            "seconds"
        )

        answer = response.text

        if not answer:
            raise HTTPException(
                status_code=502,
                detail="The AI assistant returned an empty response."
            )

        return {
            "success": True,
            "answer": answer
        }

    except HTTPException:
        raise

    except Exception as error:
     print("GEMINI ERROR:", repr(error))
    raise HTTPException(
        status_code=502,
        detail="Unable to generate an AI response. Please try again."
    )


# ==========================================================
# PASSWORD ANALYZER
# ==========================================================

@app.post("/api/analyze-password")
def analyze_password_api(request: PasswordRequest):
    try:
        result = analyze_password(request.password)

        return {
            "success": True,
            "message": "Password analysis completed",
            "analysis": result
        }

    except (TypeError, ValueError):
        raise HTTPException(
            status_code=400,
            detail="Unable to analyze the supplied password."
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Password analysis failed."
        )


# ==========================================================
# PASSWORD GENERATOR
# ==========================================================

@app.post("/api/generate-password")
def generate_password_api(request: PasswordGenerateRequest):
    try:
        password = generate_password(
            length=request.length,
            use_uppercase=request.use_uppercase,
            use_lowercase=request.use_lowercase,
            use_numbers=request.use_numbers,
            use_symbols=request.use_symbols
        )

        return {
            "success": True,
            "message": "Password generated successfully",
            "password": password,
            "length": len(password)
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Password generation failed."
        )


# ==========================================================
# SECURE VAULT — STATUS
# ==========================================================

@app.get("/api/vault/status")
def vault_status():
    try:
        vault_manager.configure_auth_paths()

        configured = vault_auth.has_master_password()

        return {
            "success": True,
            "configured": configured
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to check vault status."
        )


# ==========================================================
# SECURE VAULT — SET UP MASTER PASSWORD
# ==========================================================

@app.post("/api/vault/setup")
def vault_setup(request: MasterPasswordSetupRequest):
    try:
        vault_manager.setup_master_password(
            request.master_password,
            request.confirmation
        )

        return {
            "success": True,
            "message": "Vault master password configured successfully."
        }

    except FileExistsError:
        raise HTTPException(
            status_code=409,
            detail="A master password is already configured."
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Vault setup failed."
        )


# ==========================================================
# SECURE VAULT — UNLOCK
# ==========================================================

@app.post("/api/vault/unlock")
def vault_unlock(request: MasterPasswordRequest):
    try:
        vault_manager.verify_master_password(
            request.master_password
        )

        return {
            "success": True,
            "message": "Vault unlocked successfully."
        }

    except ValueError:
        raise HTTPException(
            status_code=401,
            detail="Incorrect master password or vault not initialized."
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to unlock the vault."
        )


# ==========================================================
# SECURE VAULT — LIST CREDENTIALS
# ==========================================================

@app.post("/api/vault/credentials/list")
def list_credentials(request: MasterPasswordRequest):
    try:
        credentials = vault_manager.get_credentials(
            request.master_password
        )

        return {
            "success": True,
            "credentials": credentials
        }

    except ValueError:
        raise HTTPException(
            status_code=401,
            detail="Incorrect master password."
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve vault credentials."
        )


# ==========================================================
# SECURE VAULT — ADD CREDENTIAL
# ==========================================================

@app.post("/api/vault/credentials")
def add_credential(request: CredentialRequest):
    try:
        vault_manager.add_credential(
            website=request.website,
            username=request.username,
            password=request.password,
            master_password=request.master_password,
            notes=request.notes
        )

        return {
            "success": True,
            "message": "Credential saved securely."
        }

    except ValueError as error:
        message = str(error)

        if "Incorrect master password" in message:
            raise HTTPException(status_code=401, detail=message)

        raise HTTPException(status_code=400, detail=message)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to save the credential."
        )


# ==========================================================
# SECURE VAULT — EDIT CREDENTIAL
# ==========================================================

@app.put("/api/vault/credentials/{index}")
def update_credential(index: int, request: CredentialRequest):
    try:
        vault_manager.edit_credential(
            index=index,
            website=request.website,
            username=request.username,
            password=request.password,
            master_password=request.master_password,
            notes=request.notes
        )

        return {
            "success": True,
            "message": "Credential updated successfully."
        }

    except IndexError:
        raise HTTPException(
            status_code=404,
            detail="Credential not found."
        )

    except ValueError as error:
        message = str(error)

        if "Incorrect master password" in message:
            raise HTTPException(status_code=401, detail=message)

        raise HTTPException(status_code=400, detail=message)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to update the credential."
        )


# ==========================================================
# SECURE VAULT — DELETE CREDENTIAL
# ==========================================================

@app.delete("/api/vault/credentials/{index}")
def remove_credential(
    index: int,
    request: MasterPasswordRequest
):
    try:
        vault_manager.delete_credential(
            index=index,
            master_password=request.master_password
        )

        return {
            "success": True,
            "message": "Credential deleted successfully."
        }

    except IndexError:
        raise HTTPException(
            status_code=404,
            detail="Credential not found."
        )

    except ValueError:
        raise HTTPException(
            status_code=401,
            detail="Incorrect master password."
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to delete the credential."
        )
