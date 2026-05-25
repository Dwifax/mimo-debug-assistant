#!/usr/bin/env python3
"""MiMo Debug Assistant - AI debugging."""
import os, argparse
from openai import OpenAI

client = OpenAI(api_key=os.getenv("MIMO_API_KEY"), base_url="https://api.xiaomimimo.com/v1")

def debug(error, code="", lang="python"):
    r = client.chat.completions.create(model="mimo-v2.5-pro", messages=[
        {"role": "system", "content": f"Expert {lang} debugger. Root cause + fix + prevention."},
        {"role": "user", "content": f"Error:\n{error}\n\nCode:\n{code}" if code else f"Error:\n{error}"}])
    return r.choices[0].message.content

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("error"); p.add_argument("--code")
    a = p.parse_args(); print(debug(a.error, open(a.code).read() if a.code else ""))
