# main.py
import os
import re
from typing import Any, List
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

FULL_NAME_LOWER = "antara_mitra"    
DOB_DDMMYYYY = "25032004"         
EMAIL = "antara@gmail.com"
ROLL_NUMBER = "22BEC0424"
# ------------------------------------

app = FastAPI()

class InputData(BaseModel):
    data: List[Any]

def is_int_string(s: str) -> bool:
    return re.fullmatch(r"\d+", s) is not None

def alternating_caps_reversed(upper_alpha_tokens: List[str]) -> str:
    # join tokens in order, reverse the resulting full string, then alternate caps
    s = "".join(upper_alpha_tokens)[::-1]
    return "".join(ch.lower() if i % 2 else ch.upper() for i, ch in enumerate(s))

@app.post("/bfhl")
def bfhl(input_data: InputData):
    try:
        evens, odds, alphabets, specials = [], [], [], []
        total = 0
        for item in input_data.data:
            s = str(item)
            if is_int_string(s):
                n = int(s)
                if n % 2 == 0:
                    evens.append(s)   # keep as string
                else:
                    odds.append(s)
                total += n
            elif s.isalpha():
                alphabets.append(s.upper())
            else:
                specials.append(s)

        return {
            "is_success": True,
            "user_id": f"{FULL_NAME_LOWER}_{DOB_DDMMYYYY}",
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": odds,
            "even_numbers": evens,
            "alphabets": alphabets,
            "special_characters": specials,
            "sum": str(total),
            "concat_string": alternating_caps_reversed(alphabets)
        }
    except Exception as e:
        return {
            "is_success": False,
            "user_id": f"{FULL_NAME_LOWER}_{DOB_DDMMYYYY}",
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": [],
            "even_numbers": [],
            "alphabets": [],
            "special_characters": [],
            "sum": "0",
            "concat_string": "",
            "error": str(e)
        }

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000)

