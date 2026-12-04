import os
from engine import PROMPT, ROWS

def generate(question, result):
    fact,url,date=result
    if not os.getenv('OPENAI_API_KEY') or not any(r['fact']==fact and r['url']==url for r in ROWS):
        return result
    try:
        from openai import OpenAI
        response=OpenAI().chat.completions.create(model=os.getenv('OPENAI_MODEL','gpt-4.1-mini'),messages=[{'role':'system','content':PROMPT+' Return the supplied fact verbatim, without any additional text.'},{'role':'user','content':fact}],max_tokens=250)
        generated=response.choices[0].message.content.strip()
        # Fail closed: only source-identical output is accepted.
        return (generated if generated==fact else fact,url,date)
    except Exception:
        return result
