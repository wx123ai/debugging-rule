# Checks run for this entry

## 1. It compiles

```bash
python3 -m py_compile main.py
```

Exits silently, no errors.

## 2. Two runs give identical bytes

```bash
rm -rf /tmp/out-debugging-rule-1 /tmp/out-debugging-rule-2
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-debugging-rule-1 python3 main.py
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-debugging-rule-2 python3 main.py
cmp /tmp/out-debugging-rule-1/entry.txt /tmp/out-debugging-rule-2/entry.txt
```

`cmp` prints nothing: the files match byte for byte. The program
writes one fixed string and nothing else — no clock, no random
numbers, no downloads — so the same source always yields the same
text. It also reads the file back after writing and aborts if the
bytes on disk differ from the entry.

## 3. It passes the gate

```bash
python3 -c "t=open('/tmp/out-debugging-rule-1/entry.txt',encoding='utf-8').read(); print(len(t), repr(t))"
wc -c /tmp/out-debugging-rule-1/entry.txt
```

Result: a single line of 180 characters (180 bytes), one sentence,
inside the required 1–200 character range, with no trailing newline.
`main.py` also enforces the same gate before writing (length,
single line, exactly one sentence, no leading or trailing space).
