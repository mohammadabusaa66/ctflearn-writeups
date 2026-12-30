# 17. GandalfTheWise (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [GandalfTheWise](https://ctflearn.com/challenge/936) by kcbowhunter |
| **Video** | [Watch on YouTube](https://youtu.be/kfxt64cubW8) |
| **Category** | Forensics |
| **Level** | Easy, 30 points |
| **Tools** | `exiftool -a`, `base64`, `python3` |
| **You will learn** | What XOR is, and how to write your first solving script |

## The question

We get a picture of a famous wizard. The challenge says that we may need to write a quick script.

## The idea

**XOR** is one of the simplest ways to hide data. It mixes two numbers and gives a third one. It has a magic property: **if you do it twice with the same key, you get the original back.**

```text
secret XOR key    = garbage
garbage XOR key   = secret
```

Think of a light switch. Press it once, and the light changes. Press it again, and you are back where you started.

## Solution

### Step 1: Read all the comments

```console
$ exiftool -a Gandalf.jpg | grep -i comment
Comment                         : Q1RG************************************.
Comment                         : xD6kfO2U********************************.
Comment                         : h2riEIj1********************************.
```

There are three comments, and all of them are Base64. I shortened them here.

### Step 2: Decode the first one

It starts with `Q1RG`, so it should be a flag:

```console
$ echo Q1RG... | base64 -d
CTFlearn{xor_*******************}
```

It looks like the flag, but it is a **hint**. It tells us to use XOR. We have two comments left, and XOR needs exactly two things. That is not an accident.

### Step 3: Look at the other two

```console
$ echo xD6kfO2U... | base64 -d | xxd | head -1
00000000: c43e a47c ed94 ac4e 529c b43a 5a01 122b  .>.|...NR..:Z..+
```

This is not text. Both comments decode to garbage with the same length, 30 bytes. So: garbage XOR key = secret.

### Step 4: Write the script

Save this as `xor.py`. You can also download it from this folder: [xor.py](xor.py).

```python
from base64 import b64decode
import subprocess

lines = subprocess.check_output(["strings", "Gandalf.jpg"], text=True).split()
one = b64decode(lines[2][1:])
two = b64decode(lines[3][1:])

print("".join(chr(a ^ b) for a, b in zip(one, two)))
```

| Line | What it does |
|---|---|
| `check_output(["strings", ...])` | Runs `strings` and saves the result |
| `lines[2][1:]` | Takes the second comment, without its first character. `strings` adds a `+` there, and it is not part of the comment |
| `b64decode(...)` | Decodes the Base64 |
| `zip(one, two)` | Takes one byte from each list, side by side |
| `a ^ b` | This is XOR in Python |
| `chr(...)` | Changes the number into a letter |

```console
$ python3 xor.py
CTFlearn{********}
```

## Go deeper: where does the `+` come from?

In a JPEG, each comment starts with its length. The length here is 43, and 43 is the character `+`. So `strings` thinks that it is part of the text. In [Rubber Duck](../07-rubber-duck/README.md) we saw where this length is stored.

## Common mistakes

- **Submitting the first flag.** Read what it says!
- **Using XOR on the Base64 text.** Decode both comments first, then use XOR.
- **Forgetting to remove the `+`.** Then the Base64 is wrong, and the result is garbage.

## Practice: hide a word with XOR

```bash
python3 -c 'k=ord("K"); s="hello"; e=[ord(c)^k for c in s]; print(e); print("".join(chr(n^k) for n in e))'
```

The first line is the secret version, and the second line is the original again. The key is the letter `K`. Change the word and the key.

## Check your file

```console
$ sha256sum Gandalf.jpg
1083303c7b8130e357e10d00aaaf926ec1c73cfb21a36867579cc4a1fac17e96  Gandalf.jpg
```

---

[16. Pho Is Tasty!](../16-pho-is-tasty/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [18. Blank Page](../18-blank-page/README.md)
