# 19. abandoned place (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [abandoned place](https://ctflearn.com/challenge/1000) by fakeprofile |
| **Video** | [Watch on YouTube](https://youtu.be/KXp4teomluo) |
| **Category** | Forensics |
| **Level** | Easy, 30 points |
| **Tools** | `exiftool`, `xxd`, `dd` |
| **You will learn** | How a photo can hide its own bottom part |

## The question

We get a photo of an abandoned street. The hint says that the flag is **outside** the picture, and that everything is in the **dimensions**.

## The idea

How does a program know the size of a picture? It doesn't count the pixels. It **reads two numbers** at the start of the file: the height and the width. And it believes them.

So what happens if someone changes the height to a smaller number? The program draws the first part and stops. The rest of the picture is still in the file, but nobody sees it.

It is like a curtain that covers the bottom of a window. The view is still there.

## Solution

### Step 1: Read the size

```console
$ exiftool abondoned_street_challenge2.jpg | grep 'Image Size'
Image Size                      : 2016x900
```

2016 x 900 is a strange size for a photo. Most cameras use 4:3, 3:2 or 16:9. For a width of 2016, the 16:9 height is:

```text
2016 x 9 / 16 = 1134
```

So maybe 234 lines are missing at the bottom.

### Step 2: Find the height in the file

In this type of JPEG, the size comes after the bytes `ff c0`. Search for them:

```console
$ LC_ALL=C grep -obUaP '\xff\xc0\x00\x11\x08' abondoned_street_challenge2.jpg | cut -d: -f1
158
```

The block starts at position 158. Look at it:

```console
$ xxd -s 158 -l 10 abondoned_street_challenge2.jpg
0000009e: ffc0 0011 0803 8407 e003                 ..........
```

| Bytes | Meaning |
|---|---|
| `ff c0` | Here comes the size |
| `00 11 08` | The length of the block and the color depth |
| `03 84` | **Height: 900** |
| `07 e0` | Width: 2016 |

The height is at position 158 + 5 = **163**.

### Step 3: Open the curtain

1134 in hexadecimal is `04 6e`:

```console
$ printf '%x\n' 1134
46e
```

Make a copy and write the new height in it:

```console
$ cp abondoned_street_challenge2.jpg fixed.jpg
$ printf '\x04\x6e' | dd of=fixed.jpg bs=1 seek=163 conv=notrunc
2 bytes copied
$ exiftool fixed.jpg | grep 'Image Size'
Image Size                      : 2016x1134
```

| Part | Meaning |
|---|---|
| `seek=163` | Go to position 163 in the output file |
| `conv=notrunc` | **Very important.** Change only these bytes and keep the rest of the file |

Open `fixed.jpg`. There is more street at the bottom, and a text is written on it. That text goes inside `CTFlearn{...}`.

## Go deeper: what if you don't know the real height?

Use a number that is too big, for example 2000 (`07 d0`). The picture opens with an empty gray area at the bottom. The place where the photo ends shows you the real height.

This works because a JPEG keeps all of its data. Changing the height doesn't delete anything.

## Common mistakes

- **Forgetting `conv=notrunc`.** Without it, `dd` cuts the file after the two bytes, and the picture is destroyed.
- **Working on the original.** Always make a copy first.
- **Changing the width.** With a wrong width, the picture turns into diagonal lines.
- **Searching only for `ff c0`.** "Progressive" JPEG files use `ff c2` instead.

## Practice: hide the bottom of your photo

1. Copy a photo of yours, and find the position with the `grep` command.
2. Add 5 to that number, and look at the height with `xxd`.
3. Write a smaller height with `dd`.
4. Send it to a friend, and ask them to find what is missing.

This is also a warning: cropping a photo the wrong way can leave the hidden part inside.

## Check your file

```console
$ sha256sum abondoned_street_challenge2.jpg
060857a541fe0509c6e107cb7005e63c7e4d8433c50782f829de8f6f08b88fca  abondoned_street_challenge2.jpg
```

---

[18. Blank Page](../18-blank-page/README.md) | [More forensics](../README.md) | [All writeups](../../README.md)
