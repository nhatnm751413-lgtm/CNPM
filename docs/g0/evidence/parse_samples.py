import os
from pdfminer.high_level import extract_text

d = "/tmp/samples"
for name in sorted(os.listdir(d)):
    path = os.path.join(d, name)
    raw = open(path, "rb").read()
    try:
        if name.endswith((".txt", ".md")):
            if len(raw) == 0:
                print(name, "| PARSE | FAIL | file rong")
                continue
            raw.decode("utf-8")
            print(name, "| PARSE | OK | utf-8")
        elif name.endswith(".pdf"):
            text = extract_text(path)
            if not text.strip():
                print(name, "| PARSE | FAIL | khong co noi dung text")
            else:
                print(name, "| PARSE | OK | chars", len(text))
        else:
            print(name, "| PARSE | SKIP | dinh dang khong ho tro")
    except Exception as e:
        print(name, "| PARSE | FAIL |", type(e).__name__, str(e)[:120])