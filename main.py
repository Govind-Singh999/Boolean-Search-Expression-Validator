"""Validate a bounded Boolean expression grammar with quoted terms, parentheses and explicit AND OR NOT operators; no search execution or personal data."""
import re
TOKEN=re.compile(r'\s*("[^"\r\n]+"|[()]|[A-Za-z0-9_+.#-]+)')
def run(text):
    if not isinstance(text,str) or not text.strip() or len(text)>2000: raise ValueError('expression')
    tokens=[]; pos=0; text=text.strip()
    while pos<len(text):
        m=TOKEN.match(text,pos)
        if not m: raise ValueError('token')
        tokens.append(m.group(1));pos=m.end()
    if len(tokens)>200: raise ValueError('too many tokens')
    i=0; terms=0; operators=0; depth=0
    def atom():
        nonlocal i,terms,operators,depth
        if i>=len(tokens): raise ValueError('missing operand')
        t=tokens[i];i+=1
        if t=='NOT': operators+=1;atom()
        elif t=='(':
            depth+=1
            if depth>32: raise ValueError('depth')
            expr()
            if i>=len(tokens) or tokens[i]!=')': raise ValueError('missing closing parenthesis')
            i+=1;depth-=1
        elif t in ('AND','OR',')'): raise ValueError('unexpected token')
        else: terms+=1
    def expr():
        nonlocal i,operators
        atom()
        while i<len(tokens) and tokens[i] in ('AND','OR'):
            operators+=1;i+=1;atom()
    expr()
    if i!=len(tokens): raise ValueError('unexpected token')
    return {'valid':True,'terms':terms,'operators':operators}


if __name__ == '__main__':
    import argparse,json
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        if not args.input.is_file(): raise ValueError('regular file required')
        with args.input.open('rb') as f: raw=f.read(2000001)
        if len(raw)>2000000: raise ValueError('input too large')
        print(json.dumps(run(json.loads(raw)),indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OverflowError,RecursionError,OSError) as exc:
        parser.exit(2,f'Invalid input: {type(exc).__name__}\n')
