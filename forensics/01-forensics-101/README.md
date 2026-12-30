# 1. Forensics 101 (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Forensics 101](https://ctflearn.com/challenge/96) by intelagent |
| **Video** | [Watch on YouTube](https://youtu.be/UeVbPEwhdLM) |
| **Category** | Forensics |
| **Level** | Easy, 30 points |
| **Tools** | `file`, `exiftool`, `strings`, `grep`, `xxd` |
| **You will learn** | How to find readable text hidden inside a file |

## The question

We get one picture. The flag is somewhere inside it, and we have to find it.

## The idea

A file is just a list of bytes. When you open a picture, the image viewer turns those bytes into colors. It never tells you if some of the bytes are normal text.

So don't only **look at** the picture. **Read** the file.

## Solution

Download the picture from the challenge page and open a terminal in the same folder. To keep the commands short, rename it first:

```bash
mv 95f6edfb66ef42d774a5a34581f19052.jpg picture.jpg
```

### Step 1: Is it really a picture?

A file name can lie. The `file` command ignores the name and checks the first bytes.

```console
$ file picture.jpg
picture.jpg: JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, progressive, precision 8, 236x218, components 3
```

It is a real JPEG, 236 x 218 pixels.

### Step 2: Check the metadata

Metadata is information about the file, such as the camera, the date or a comment. People often hide things there.

```console
$ exiftool picture.jpg
File Type                       : JPEG
Image Width                     : 236
Image Height                    : 218
...
```

There is no comment, author or description here. That is still useful, because now we know to look somewhere else.

### Step 3: Read the text inside the file

`strings` prints every piece of readable text in a file. By default, it shows anything with 4 or more readable characters in a row.

```console
$ strings picture.jpg | wc -l
123
```

That gives 123 lines, and most of them are random. We know a flag usually has the word `flag` in it, so we search for that word with `grep`:

```console
$ strings picture.jpg | grep -i flag
flag{********}
```

**That is the flag.** I hid it here with stars. Run the command yourself to see the real one, then submit it on CTFlearn.

`-i` means "ignore upper and lower case", so it also finds `FLAG` and `Flag`.

## Go deeper: where was it hiding?

Add `-t x` to see the position of the text inside the file:

```console
$ strings -t x picture.jpg | grep -i flag
   23b5 flag{********}
```

`23b5` is a hexadecimal number. In decimal it is 9141, so the flag starts 9,141 bytes into a file of 9,766 bytes.

Now look at the last bytes of the file:

```console
$ xxd picture.jpg | tail -1
00002620: ff00 ef7f ffd9                           ......
```

A normal JPEG ends with `ff d9`. Here those are the very last two bytes, so the flag is **before** the end of the picture, inside the image data. Many other challenges put the secret **after** `ff d9`, so check both places.

## Common mistakes

- **Searching only for `CTFlearn{`.** This challenge uses `flag{...}`, so that search finds nothing. Try `flag`, `ctf` and `{`.
- **Forgetting `-i`.** Without it, `grep flag` doesn't find `FLAG`.
- **Starting with difficult tools.** Try `file`, `exiftool` and `strings` first. They take ten seconds.

## Practice: hide your own flag

Take any JPEG photo of yours and run:

```bash
cp photo.jpg practice.jpg
printf 'flag{my_first_flag}' >> practice.jpg
strings practice.jpg | grep -i flag
```

Open `practice.jpg`. It still looks the same, because the text comes after `ff d9` and the image viewer ignores it. If you send it to a friend, send it as a file or document. Many chat apps compress photos, and that can remove your flag.

## Check your file

If your output is different, make sure you have the same file:

```console
$ sha256sum picture.jpg
87fe2befb682528dbcfe31e3aa5ead37ec7ed81190571c94e14371e183cf52d9  picture.jpg
```

---

[More forensics](../README.md) | [All writeups](../../README.md) | [2. Taking LS](../02-taking-ls/README.md)
