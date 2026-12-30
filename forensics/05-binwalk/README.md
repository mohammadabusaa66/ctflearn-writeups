# 5. Binwalk (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Binwalk](https://ctflearn.com/challenge/108) by alexkato29 |
| **Video** | [Watch on YouTube](https://youtu.be/14eD46iUAhY) |
| **Category** | Forensics |
| **Level** | Easy, 30 points |
| **Tools** | `file`, `binwalk`, `dd` |
| **You will learn** | How to find and take out a file hidden inside another file |

## The question

We get an image, and the challenge tells us that another file is hidden inside it. We have to take it out.

## The idea

Many file types have a clear start and a clear end. A PNG image starts with the bytes `89 50 4e 47` and ends with the word `IEND`. An image viewer stops reading at the end.

So if you add a second file **after** the end, the first image still opens normally, and nobody sees the second one.

It is like a book with extra pages after "The End". Most people stop reading there.

## Solution

### Step 1: Check the file

```console
$ file PurpleThing.jpeg
PurpleThing.jpeg: PNG image data, 780 x 720, 8-bit/color RGBA, non-interlaced
```

The name says `.jpeg`, but it is really a **PNG**. A file name can lie.

`exiftool` gives us another clue:

```console
$ exiftool PurpleThing.jpeg | grep Warning
Warning                         : [minor] Trailer data after PNG IEND chunk
```

There is extra data after the end of the image.

### Step 2: Search for hidden files

`binwalk` reads the whole file and looks for the start of any known file type:

```console
$ binwalk PurpleThing.jpeg

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PNG image, 780 x 720, 8-bit/color RGBA, non-interlaced
41            0x29            Zlib compressed data, best compression
153493        0x25795         PNG image, 802 x 118, 8-bit/color RGBA, non-interlaced
```

| Position | What it is |
|---|---|
| 0 | The purple image that we can see |
| 41 | The compressed colors of that image. This is normal in every PNG |
| **153493** | **A second PNG image. This is the hidden file** |

### Step 3: Take it out

`dd` copies part of a file. We tell it to skip the first 153493 bytes and copy the rest:

```console
$ dd if=PurpleThing.jpeg of=hidden.png bs=1 skip=153493
11309 bytes (11 kB, 11 KiB) copied
```

| Part | Meaning |
|---|---|
| `if=` | Input file |
| `of=` | Output file |
| `bs=1` | Count one byte at a time |
| `skip=153493` | Start after this many bytes. Use the number from `binwalk` |

### Step 4: Open the hidden image

Open `hidden.png`. In Kali on Windows (WSL), this opens the folder in Windows:

```bash
explorer.exe .
```

**The flag is written in the image.** It starts with `ABCTF{`.

## Go deeper: why not `binwalk -e`?

Many people tell you to use `binwalk -e`, which extracts files automatically. On this challenge, with version 2.4.3, it extracts only the Zlib data and **not** the hidden image. Beginners then think that nothing is there.

You can tell `binwalk` to extract PNG images too:

```bash
binwalk --dd='png image:png' PurpleThing.jpeg
```

The result is in the folder `_PurpleThing.jpeg.extracted`, in the file `25795.png`. That name is the position in hexadecimal.

If your version of `binwalk` has different options, use `dd`. It works everywhere.

## Common mistakes

- **Trusting `binwalk -e` too much.** Always read the list first, then check that every file was extracted.
- **Thinking that every line is a secret.** The Zlib line is a normal part of a PNG.
- **Copying the wrong number.** `dd` needs the **decimal** number, not the hexadecimal one.
- **Using `strings` only.** It finds nothing here, because the flag is a picture of text.

## Practice: hide an image inside a photo

```bash
cat photo.jpg secret.png > practice.jpg
file practice.jpg
binwalk practice.jpg
```

`practice.jpg` opens as a normal photo, but `binwalk` finds the PNG inside it.

## Check your file

```console
$ sha256sum PurpleThing.jpeg
a2cbd24686fe1c9aa81d6d4042d3657a3d5513de78c408ab482d5233488ce963  PurpleThing.jpeg
```

---

[4. Exif](../04-exif/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [6. I'm a dump](../06-im-a-dump/README.md)
