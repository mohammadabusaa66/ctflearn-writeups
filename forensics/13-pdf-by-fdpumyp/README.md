# 13. PDF by fdpumyp (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [PDF by fdpumyp](https://ctflearn.com/challenge/957) by K1K9 |
| **Video** | [Watch on YouTube](https://youtu.be/D1V8aoZj_H8) |
| **Category** | Forensics |
| **Level** | Easy, 20 points |
| **Tools** | `pdfinfo`, `pdfdetach`, `base64` |
| **You will learn** | What can hide inside a PDF, and how to check one safely |

## The question

We play a police investigator. A colleague gives us a PDF from a suspect and asks us to check whether something is wrong with it. He hopes to find the password for the suspect's external drive.

The file is called `dontopen.pdf`. Of course, we want to open it.

## The idea

Most people think that a PDF is like a sheet of paper. It is more like a **folder**. It can have links, forms, small programs and even **other files attached to it**.

That is also why you should never open a PDF from a stranger just by double-clicking it. First, we look at it from the outside.

## Solution

### Step 1: Ask for information

`pdfinfo` reads the PDF without showing it:

```console
$ pdfinfo dontopen.pdf
Producer:        Adobe XD
...
JavaScript:      no
Pages:           1
Encrypted:       no
...
```

There is no JavaScript, so there is no small program inside. That is good.

### Step 2: Look for attached files

```console
$ pdfdetach -list dontopen.pdf
1 embedded files
1: .\.backup
```

There is a hidden file attached to this PDF, and its name is `.backup`. That is suspicious.

### Step 3: Take it out

```console
$ pdfdetach -save 1 -o secret.txt dontopen.pdf
$ cat secret.txt
== SECRET DATA DONT LOOK AT THIS ==

external:Q1RG********************************==
pin:1234
password:MTIz************************
```

`-save 1` means "save attachment number 1", and `-o` gives it a new name.

### Step 4: Decode the right line

Two lines are Base64. Our colleague wants the password for the **external** drive, so read the line that starts with `external`. It also starts with `Q1RG`, so we know that it is a CTF flag:

```console
$ echo Q1RG********************************== | base64 -d
CTFlearn{********}
```

Now decode the other one too. The author left a small joke for people who choose the wrong line.

## Go deeper: the lazy way

```console
$ strings dontopen.pdf | tail -25
```

`strings` also shows the secret, because this attachment is not compressed. In most PDFs attachments **are** compressed, and then `strings` finds nothing. `pdfdetach` works in both cases.

## Is it safe to open a PDF?

Before you open a PDF from someone you don't know, run:

```bash
pdfinfo file.pdf
pdfdetach -list file.pdf
```

If you see JavaScript or an attachment that you didn't expect, don't open it on your normal computer.

## Common mistakes

- **Decoding the wrong line.** Read the question again: he asked about the external drive.
- **Looking only at the page.** The page itself has nothing useful.

## Practice: attach a file to a PDF

```bash
sudo apt install -y poppler-utils
echo secret > note.txt
pdfattach document.pdf note.txt practice.pdf
pdfdetach -list practice.pdf
```

## Check your file

```console
$ sha256sum dontopen.pdf
816b15321b47b8efa702ee030d9ea737561e8e7a4331e55c402577dc0afdc200  dontopen.pdf
```

---

[12. Tux!](../12-tux/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [14. Minions](../14-minions/README.md)
