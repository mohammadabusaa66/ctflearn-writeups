# 18. Blank Page (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Blank Page](https://ctflearn.com/challenge/959) by Haker |
| **Video** | [Watch on YouTube](https://youtu.be/DGqJS3l0-mw) |
| **Category** | Forensics |
| **Level** | Easy, 30 points |
| **Tools** | `wc`, `xxd`, `python3` |
| **You will learn** | How to read text that you cannot see |

## The question

We are a new spy on our first day. The boss sent us a secret message, but we don't remember how to read it. The file is called `TheMessage.txt`.

## The idea

Open the file. It is empty. But look at its size:

```console
$ wc -c TheMessage.txt
2620 TheMessage.txt
```

An empty page with 2,620 bytes? A blank page is not an empty page. Something is written here, with **invisible ink**.

Computers have many characters that you can't see. A space is one of them. If you have two different invisible characters, you can write anything, because computers also use only two things: **0 and 1**.

## Solution

### Step 1: See the invisible

`xxd` shows the bytes, even when the characters are invisible:

```console
$ xxd TheMessage.txt | head -2
00000000: 20e2 808f 2020 20e2 808f e280 8f20 20e2   ...   ......  .
00000010: 808f e280 8fe2 808f 2020 e280 8f20 20e2  ........  ...  .
```

Only two things repeat again and again:

| Bytes | Character |
|---|---|
| `20` | A normal space |
| `e2 80 8f` | An invisible character called RIGHT-TO-LEFT MARK. It is used in languages like Arabic and Hebrew |

### Step 2: Change them to 0 and 1

Let's guess: space = `0`, and the other one = `1`. The first eight characters are:

```text
space  mark  space  space  space  mark  mark  space
  0     1      0      0      0     1     1      0
```

`01000110` is the letter **F**. It works!

### Step 3: Write a script

Nobody wants to do this by hand 166 times. Save this as `decode.py`, or download it from this folder: [decode.py](decode.py).

```python
text = open("TheMessage.txt", encoding="utf-8").read()

bits = ""
for char in text:
    bits += "0" if char == " " else "1"

message = ""
for i in range(0, len(bits), 8):
    message += chr(int(bits[i:i + 8], 2))

print(message)
```

| Part | What it does |
|---|---|
| First loop | Changes every character to `0` or `1` |
| Second loop | Takes 8 bits at a time, because one letter has 8 bits |
| `int(..., 2)` | Reads the 8 bits as a binary number |
| `chr(...)` | Changes the number into a letter |

```console
$ python3 decode.py
From The Global Anti-Terrorists Tactics

If you read this you passed. Congrats.
...
CTFlearn{********}
```

Copy the flag exactly. One of its letters is drawn with two symbols, a slash and a backslash.

## Go deeper: is this used in real life?

Yes. Invisible characters can mark a document. A company can give every person a copy that looks the same, but with different invisible characters. If someone shares it, the company knows whose copy it was.

So before you publish a text that somebody sent you, remember: it can carry more than you see.

## Common mistakes

- **Closing the file because it looks empty.** Always check the size.
- **Copying the text from the editor.** Some editors remove invisible characters. Work with the original file.
- **What if you choose 0 and 1 the wrong way?** You get garbage. Just swap them and try again.

## Practice: write your own blank page

```python
secret = "hello"

bits = "".join(format(ord(char), "08b") for char in secret)
text = bits.replace("0", " ").replace("1", "\u200f")

open("empty.txt", "w", encoding="utf-8").write(text)
```

Open `empty.txt`, and you see nothing. Then change the file name in `decode.py` and read your message.

## Check your file

```console
$ sha256sum TheMessage.txt
1016fddc4f4f88d3e2d542f10d664921a8d80d279bb335d508cf1827da6d5218  TheMessage.txt
```

---

[17. GandalfTheWise](../17-gandalf-the-wise/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [19. abandoned place](../19-abandoned-place/README.md)
