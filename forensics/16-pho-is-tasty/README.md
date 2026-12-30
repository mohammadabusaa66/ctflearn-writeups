# 16. Pho Is Tasty! (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Pho Is Tasty!](https://ctflearn.com/challenge/971) by kcbowhunter |
| **Video** | [Watch on YouTube](https://youtu.be/TsHtt7igRFY) |
| **Category** | Forensics |
| **Level** | Easy, 30 points |
| **Tools** | `strings`, `dd`, `xxd` |
| **You will learn** | How to find a pattern when your tools find nothing |

## The question

We get a photo of a bowl of Pho, a Vietnamese soup, and the flag is hidden in the JPEG file.

## The idea

Our checklist finds nothing this time. There is no comment, `binwalk` finds no second file, and `strings` doesn't show a flag.

But "nothing" is not always nothing. The flag is there, in normal letters. It is just **mixed with garbage**, so our tools don't recognize it. We need the best tool of all: our eyes.

## Solution

### Step 1: Find the strange text

```console
$ strings Pho.jpg | head -3
JFIF
oSamsung
Samsung Galaxy S8 Color Palette:
```

A color palette? This is not a normal part of a photo. Let's look at the bytes after it.

### Step 2: Look at the bytes

The palette starts at position 64. Print it with **three bytes on each line**:

```console
$ dd if=Pho.jpg bs=1 skip=64 count=69 2>/dev/null | xxd -c 3
00000000: 1d09 43  ..C
00000003: 0415 54  ..T
00000006: 0206 46  ..F
00000009: 140d 6c  ..l
0000000c: 160e 65  ..e
...
```

Read the last letter of each line, from top to bottom: **C, T, F, l, e...**

That is our flag! Two bytes of garbage, then one letter. Two bytes of garbage, then one letter.

| Part | Meaning |
|---|---|
| `skip=64` | Start after 64 bytes |
| `count=69` | Copy 69 bytes. That is 23 letters x 3 |
| `xxd -c 3` | Show 3 bytes on each line |

### Step 3: Read the full flag

Continue reading down the column. Or let the computer take only the third byte of each line:

```console
$ dd if=Pho.jpg bs=1 skip=64 count=69 2>/dev/null | xxd -p -c 3 | cut -c5-6 | xxd -r -p
CTFlearn{********}
```

`xxd -p` prints only the hexadecimal numbers, `cut -c5-6` keeps the last two characters of each line, and `xxd -r -p` changes them back to text.

## Go deeper: why three?

A color on a screen has three numbers: **red, green and blue**. So a real palette is a list of groups of three. The author used the same idea to make the secret look normal: two random numbers and one letter.

How could you find the number three alone? Look for the letters that you expect. You know that the flag starts with `C`, `T`, `F`. In the file, `C` is at position 66, `T` at 69 and `F` at 72. The distance is always three.

This is a powerful trick: **use what you know about the answer to find the pattern.**

## Common mistakes

- **Believing that `strings` shows everything.** It needs 4 readable characters **in a row**. Here there is only one at a time.
- **Looking at the normal `xxd` output only.** With 16 bytes on each line, the letters are hard to see. Change the width with `-c`.

## Practice

Print the same bytes with a different width and see how the pattern disappears:

```bash
dd if=Pho.jpg bs=1 skip=64 count=69 2>/dev/null | xxd -c 4
dd if=Pho.jpg bs=1 skip=64 count=69 2>/dev/null | xxd -c 6
```

Which one still shows the letters in a straight line? Why?

## Check your file

```console
$ sha256sum Pho.jpg
b54c74bfb8d502aaad8f20fd1590cc9d8fce2837de0c19369ccd9f48c646050b  Pho.jpg
```

---

[15. Simple Steganography](../15-simple-steganography/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [17. GandalfTheWise](../17-gandalf-the-wise/README.md)
