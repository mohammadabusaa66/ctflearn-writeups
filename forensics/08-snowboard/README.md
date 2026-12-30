# 8. Snowboard (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Snowboard](https://ctflearn.com/challenge/934) by kcbowhunter |
| **Video** | [Watch on YouTube](https://youtu.be/WxdnNY8j0iA) |
| **Category** | Forensics |
| **Level** | Easy, 20 points |
| **Tools** | `exiftool -a`, `base64` |
| **You will learn** | How to avoid a fake flag, and how to recognize Base64 |

## The question

We get a photo of a snowboard, and the flag is somewhere in the JPEG file.

## The idea

Two things can fool a beginner in this challenge:

1. **A fake flag.** Authors like to put one where you look first.
2. **A tool that doesn't show everything.** It is not broken. It is just trying to be short.

## Solution

### Step 1: Read the comment

```console
$ exiftool Snowboard.jpg | grep -i comment
Comment                         : CTFlearn{CTFIsEasy!!!}.
```

That was fast! Too fast. It looks like the flag, but it is a **fake** one that the author put there for us.

### Step 2: Ask for *all* the comments

A JPEG can have more than one comment. By default, `exiftool` shows only one of them. Add `-a` to see duplicates too:

```console
$ exiftool -a Snowboard.jpg | grep -i comment
Comment                         : CTFlearn{CTFIsEasy!!!}.
Comment                         : Q1RG********************Cg==.
```

There is a second comment, and it looks strange.

### Step 3: Recognize Base64

This is **Base64**. It is a way to write any data with simple letters and numbers. You can recognize it like this:

- It uses only `A-Z`, `a-z`, `0-9`, `+` and `/`.
- It often ends with `=` or `==`.
- Here is a trick for CTFs: text that starts with `CTF` always becomes Base64 that starts with `Q1RG`.

Copy the text without the dot at the end, and decode it:

```console
$ echo Q1RG********************Cg== | base64 -d
CTFlearn{********}
```

**This is the real flag.** I hid parts of both lines, so run the commands yourself.

## Go deeper: Base64 is not a secret code

Many people think that Base64 protects a password. It doesn't. There is no key and no password. Anyone can decode it in one second.

| | Encoding (Base64) | Encryption |
|---|---|---|
| **Goal** | Write data in a safe format | Keep data secret |
| **Needs a key?** | No | Yes |
| **Who can read it?** | Everyone | Only people with the key |

If you see a password in Base64 in real life, treat it like normal text.

## Common mistakes

- **Trusting the first flag.** If it looks too easy, keep looking.
- **Forgetting `-a`.** Always use `exiftool -a` in a CTF.
- **Copying the dot.** The dot at the end is a line break, not part of the text.

## Practice

```bash
echo 'flag{hello}' | base64
echo ZmxhZ3toZWxsb30K | base64 -d
```

Text that starts with `flag` becomes Base64 that starts with `Zmxh`. Remember it with `Q1RG`.

## Check your file

```console
$ sha256sum Snowboard.jpg
8410e71e74512d964602089afbd08fd823fa9b55b63083febf956e6788f1560b  Snowboard.jpg
```

---

[7. Rubber Duck](../07-rubber-duck/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [9. PikesPeak](../09-pikespeak/README.md)
