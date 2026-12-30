# 7. Rubber Duck (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Rubber Duck](https://ctflearn.com/challenge/933) by kcbowhunter |
| **Video** | [Watch on YouTube](https://youtu.be/aPCQVZHKR2A) |
| **Category** | Forensics |
| **Level** | Easy, 10 points |
| **Tools** | `file`, `exiftool`, `strings`, `binwalk` |
| **You will learn** | How to use a checklist, so you never forget a step |

## The question

We get a photo of a rubber duck, and we have to find the flag. The author calls it a simple challenge to get started with.

## The idea

By now you know several tools. The problem is not *how* to use them, but *which one first*. Professionals don't guess. They use a **checklist**, and they run it on every file in the same order.

Here is ours:

| Order | Command | Question it answers |
|---|---|---|
| 1 | `file` | What is this file, really? |
| 2 | `exiftool -a` | Is there a message in the metadata? |
| 3 | `strings` | Is there readable text inside? |
| 4 | `binwalk` | Is another file hidden inside? |

## Solution

### Step 1: `file`

```console
$ file RubberDuck.jpg
RubberDuck.jpg: JPEG image data, JFIF standard 1.01, ..., comment: "CTFlearn{********}", progressive, precision 8, 1536x2048, components 3
```

The first command already shows us the flag, inside the **comment** of the JPEG. I hid it with stars.

### Step 2: Check it with `exiftool`

```console
$ exiftool -a RubberDuck.jpg | grep -i comment
Comment                         : CTFlearn{********}.
```

`exiftool` shows a dot at the end. It is **not** part of the flag. It is a line break that `exiftool` prints as a dot.

## Go deeper: where is a JPEG comment stored?

```console
$ xxd RubberDuck.jpg | head -3
00000000: ffd8 ffe0 0010 4a46 4946 0001 0100 0048  ......JFIF.....H
00000010: 0048 0000 fffe 0019 4354 466c 6561 726e  .H......CTFlearn
00000020: 7b.. .... .... .... .... .... ..7d 0aff  {************}..
```

A JPEG is made of blocks, and each block starts with `ff` and one more byte. The block `ff fe` is the **comment** block. The next two bytes, `00 19`, are its length: 25 bytes. The byte `0a` after the `}` is the line break that `exiftool` showed as a dot.

## Make your own checklist tool

Save this as `check.sh`. It runs all four steps at once:

```bash
#!/bin/bash
echo "== TYPE ==";     file "$1"
echo "== COMMENTS =="; exiftool -a "$1" | grep -i comment
echo "== STRINGS ==";  strings "$1" | grep -iE 'flag|ctf|pass'
echo "== HIDDEN ==";   binwalk "$1"
```

Use it on any file:

```bash
bash check.sh RubberDuck.jpg
```

You can also download it from this folder: [check.sh](check.sh).

## Common mistakes

- **Starting with a difficult tool.** The easiest command solved it in one second.
- **Adding the dot to the flag.** The flag ends with `}`.
- **Stopping at the first tool that finds nothing.** Finish the checklist.

## Practice

Run `check.sh` on the files from all the challenges before this one. How many of them can it solve alone?

## Check your file

```console
$ sha256sum RubberDuck.jpg
c504654b2eefbfa32963acb7de43445e166d8b4dfd4d4b9e155474f42ece3ec9  RubberDuck.jpg
```

---

[6. I'm a dump](../06-im-a-dump/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [8. Snowboard](../08-snowboard/README.md)
