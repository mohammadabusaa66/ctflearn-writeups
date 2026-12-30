# 12. Tux! (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Tux!](https://ctflearn.com/challenge/973) by kcbowhunter |
| **Video** | [Watch on YouTube](https://youtu.be/eY8aFAjap3s) |
| **Category** | Forensics |
| **Level** | Easy, 20 points |
| **Tools** | `exiftool -a`, `base64`, `binwalk`, `unzip` |
| **You will learn** | How to combine small tricks, and how one file can be two things |

## The question

We get a picture of Tux, the Linux penguin, and the flag is hidden inside it.

## The idea

This challenge doesn't need a new trick. It needs **three old ones together**:

| Skill | We learned it in |
|---|---|
| Read all the comments | [Snowboard](../08-snowboard/README.md) |
| Decode Base64 | [Snowboard](../08-snowboard/README.md) |
| Find a file inside a file | [Binwalk](../05-binwalk/README.md) |

Harder challenges are often like this: a chain of small, easy steps.

## Solution

### Step 1: Read the comment

```console
$ exiftool -a Tux.jpg | grep -i comment
Comment                         : ICAg****************************.
```

This is Base64. Decode it, without the dot at the end:

```console
$ echo ICAg**************************** | base64 -d
      Password: ********
```

We have a password! But a password for **what**? Write it down and continue.

### Step 2: Look for a hidden file

```console
$ binwalk Tux.jpg

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JPEG image data, JFIF standard 1.01
5488          0x1570          Zip archive data, encrypted at least v1.0 to extract, compressed size: 39, uncompressed size: 27, name: flag
5679          0x162F          End of Zip archive, footer length: 22
```

A zip file is hidden at position 5488. Read the line carefully: it is **encrypted**, and the file inside is called `flag`. Now we know what the password is for.

### Step 3: Open the zip

We don't even need `dd` this time. `unzip` can find a zip file at the end of another file:

```console
$ unzip Tux.jpg
warning [Tux.jpg]:  5488 extra bytes at beginning or within zipfile
  (attempting to process anyway)
[Tux.jpg] flag password:
 extracting: flag
```

Type the password from step 1. You don't see anything while you type, and that is normal. Then:

```console
$ cat flag
CTFlearn{********}
```

## Go deeper: why does this work?

An image viewer reads from the **start** of a file. A zip program reads from the **end**, because the list of files in a zip is stored there.

So one file can be a normal picture for one program and a normal zip for another. Both are happy, and nobody complains.

## Common mistakes

- **Finding the password and stopping.** A password always opens something. Ask what.
- **Copying the spaces before "Password".** The password is only the part after the colon.

## Practice: hide a locked zip in a photo

```bash
sudo apt install -y zip
echo secret > note.txt
zip -P mypass secret.zip note.txt
cat photo.jpg secret.zip > practice.jpg
unzip -l practice.jpg
```

Send `practice.jpg` to a friend as a document, and give them the password in a comment.

## Check your file

```console
$ sha256sum Tux.jpg
7ff6951bcd7280eb887b708e44062466fb59cd6f4bd6966b1fcbe1363f322f18  Tux.jpg
```

---

[11. Git Is Good](../11-git-is-good/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [13. PDF by fdpumyp](../13-pdf-by-fdpumyp/README.md)
