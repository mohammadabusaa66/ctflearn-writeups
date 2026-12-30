# 3. WOW.... So Meta (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [WOW.... So Meta](https://ctflearn.com/challenge/348) by 3301_ |
| **Video** | [Watch on YouTube](https://youtu.be/inZV0mocqsg) |
| **Category** | Forensics |
| **Level** | Easy, 20 points |
| **Tools** | `exiftool`, `grep` |
| **You will learn** | How to read the hidden information stored with a photo |

## The question

We get a photo of a beach. Our "target" took it, and we have to find out something about him from it. The word **Meta** in the name is a hint for **metadata**.

## The idea

A photo file has two parts:

1. **The picture:** what you see.
2. **The metadata:** information about the picture, such as the date, the camera and the program that edited it. Phones can even save the exact place on the map.

You don't see the metadata when you look at the photo, but it is there, and anyone can read it.

## Solution

Download the photo and rename it, to keep the commands short:

```bash
mv 3UWLBAUCb9Z2.jpg photo.jpg
```

### Step 1: Read all the metadata

```console
$ exiftool photo.jpg
File Type                       : JPEG
Software                        : Photos 1.5
Date/Time Original              : 2014:12:27 16:45:55
Exif Image Width                : 4002
Exif Image Height               : 1536
...
Camera Serial Number            : flag{********}
Image Width                     : 800
Image Height                    : 307
...
```

There are more than 50 lines. Read them slowly, and ask about each one: is this a normal value?

**Camera Serial Number** should be a number made by the camera company. Here it is the flag. I hid it with stars, so run the command yourself to see it.

### Step 2: The fast way

If you don't want to read every line, search for the flag:

```console
$ exiftool photo.jpg | grep -i flag
Camera Serial Number            : flag{********}
```

This works only when the secret has the word `flag` in it. In harder challenges it doesn't, so learn to read the whole list.

## Go deeper: what else does the photo tell us?

This is real forensics. We can learn more about our target:

| Metadata | What we learn |
|---|---|
| `Date/Time Original: 2014:12:27 16:45:55` | The photo was taken on 27 December 2014, in the afternoon. That fits the sunset in the picture |
| `Software: Photos 1.5` | It came from Photos, Apple's app, so he probably uses a Mac |
| `Exif Image Width: 4002`, but `Image Width: 800` | The original photo was much bigger. Someone made it smaller later |

Did he save his location? Let's check:

```console
$ exiftool -gps:all photo.jpg
```

It prints no location, so this photo has no GPS data.

Be careful: metadata is easy to change, so it is a clue and not proof.

## Protect yourself

Your own photos have metadata too. Before you share one publicly, make a clean copy:

```bash
exiftool -all= -o clean.jpg photo.jpg
```

Then run `exiftool clean.jpg`. The date, the software and the serial number are gone.

## Common mistakes

- **Reading only the first lines.** The flag is near the end of the list.
- **Looking only at fields like Comment or Author.** A secret can be in any field, even a boring one.
- **Editing the photo first.** Some programs delete the metadata when they save. Always work on a copy.

## Practice: write your own secret

Use any JPEG photo of yours:

```bash
cp photo.jpg practice.jpg
exiftool -Comment="flag{my_secret_note}" practice.jpg
exiftool -Comment practice.jpg
```

`exiftool` keeps the old version as `practice.jpg_original`, so you can't lose your photo.

## Check your file

```console
$ sha256sum photo.jpg
ef53bf1021434f64f7f9376627861463d80a13c1e15d9b07bd33db8a76aee8ef  photo.jpg
```

---

[2. Taking LS](../02-taking-ls/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [4. Exif](../04-exif/README.md)
