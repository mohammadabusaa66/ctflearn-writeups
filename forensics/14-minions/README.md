# 14. Minions (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Minions](https://ctflearn.com/challenge/955) by TedZak |
| **Video** | [Watch on YouTube](https://youtu.be/Lj3Ko2_jtqU) |
| **Category** | Forensics |
| **Level** | Easy, 20 points |
| **Tools** | `binwalk`, `dd`, `unar`, `find`, `base64` |
| **You will learn** | How to stay organized in a challenge with many layers |

## The question

The Minions stole the flag, encoded it a few times, and hid it somewhere in a file on MEGA. We also get a tip: keep decoding until you get a sentence.

## The idea

Do you know Russian dolls? You open one, and there is a smaller one inside. This challenge is the same:

```text
image  ->  archive  ->  link  ->  second image  ->  archive  ->  third image  ->  text encoded 4 times
```

Every step is easy. The hard part is **not getting lost**. So make a folder for each step, and write down what you find.

## Solution

You need a tool for RAR archives:

```bash
sudo apt install -y unar
```

### Step 1: The first image

```console
$ binwalk Hey_You.png
...
868059        0xD3EDB         RAR archive data, version 5.x
```

Take the archive out with `dd`, as we did in [Binwalk](../05-binwalk/README.md):

```console
$ dd if=Hey_You.png of=hidden.rar bs=1 skip=868059
$ lsar hidden.rar
You_Still_Here/Nothing_Here_16/..txt
You_Still_Here/Nothing_Here_1/
You_Still_Here/Nothing_Here_2/
...
```

### Step 2: Twenty folders, one file

The author wants us to waste time opening twenty folders. We don't have to. `find` shows only the files:

```console
$ unar -o out hidden.rar
$ find out -type f
out/You_Still_Here/Nothing_Here_16/..txt
```

The name of the file is `..txt`. It starts with a dot, so it is **hidden** (see [Taking LS](../02-taking-ls/README.md)).

```console
$ cat out/You_Still_Here/Nothing_Here_16/..txt
https://mega.nz/file/...
```

It is a link to a second image, `Only_Few_Steps.jpg`. Download it.

### Step 3: The second image

Do the same again. Another archive is hidden inside it:

```console
$ binwalk Only_Few_Steps.jpg
...
141318        0x22806         RAR archive data, version 5.x

$ dd if=Only_Few_Steps.jpg of=hidden2.rar bs=1 skip=141318
$ unar -o out2 hidden2.rar
$ ls out2
'YouWon(Almost).jpg'
```

### Step 4: The third image

```console
$ strings 'out2/YouWon(Almost).jpg' | grep 'CTF{'
CTF{Vmta************************************************************=)
```

The text between the brackets is Base64.

### Step 5: Decode until you get a sentence

Decode it once, and you get... more Base64. So decode the result again, and again. Four times in total:

```console
$ echo Vmta...= | base64 -d | base64 -d | base64 -d | base64 -d
********
```

Now you can read it. Put it inside the flag format to finish.

## Go deeper: let Python count for you

What if it was encoded 50 times? This small program decodes until it can't anymore:

```python
import base64

text = "PUT THE BASE64 HERE"

while True:
    try:
        text = base64.b64decode(text, validate=True).decode()
        print(text)
    except Exception:
        break
```

The last line that makes sense is the answer.

## Common mistakes

- **Opening the twenty folders by hand.** Use `find out -type f`.
- **Not seeing `..txt`.** Normal `ls` doesn't show it.
- **Decoding only once.** The tip told us to continue until we get a sentence.

## Practice

Encode your name three times, and give it to a friend:

```bash
echo yourname | base64 | base64 | base64
```

## Check your files

```console
$ sha256sum Hey_You.png
caeba93c5e867b194530166d8c71dafc06088d3dbb815a5f2b73091d59ce89d2  Hey_You.png
$ sha256sum Only_Few_Steps.jpg
6e8b32392c7bb34677424cfd18f514cbea4c75c375886d0fe036e74bccaa2e95  Only_Few_Steps.jpg
```

---

[13. PDF by fdpumyp](../13-pdf-by-fdpumyp/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [15. Simple Steganography](../15-simple-steganography/README.md)
