# 2. Taking LS (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Taking LS](https://ctflearn.com/challenge/103) by alexkato29 |
| **Video** | [Watch on YouTube](https://youtu.be/42EKKtbMu8A) |
| **Category** | Forensics |
| **Level** | Easy, 10 points |
| **Tools** | `unzip`, `ls -a`, `cat`, any PDF reader |
| **You will learn** | How to find hidden files and folders in Linux |

## The question

We get a zip file, and we have to find the flag inside it. The name of the challenge is also a hint: it says **LS**, and `ls` is the Linux command that lists files.

## The idea

In Linux, a file or folder is **hidden** when its name starts with a dot, like `.secret`. It is not locked or protected. The normal `ls` command just doesn't show it.

So when a folder looks almost empty, always ask: is something hidden here?

## Solution

### Step 1: Unzip the file

The name has a space in it, so put it inside quotes:

```console
$ unzip "The Flag.zip"
$ cd "The Flag"
$ ls
The Flag.pdf
```

There is only one PDF. If you open it, it asks for a password that we don't have.

The zip also creates a folder called `__MACOSX`. Mac computers add it automatically, and we don't need it here.

### Step 2: Show the hidden files

Add `-a`, which means "all":

```console
$ ls -a
.  ..  .DS_Store  .ThePassword  The Flag.pdf
```

Now we see more:

| Name | What it is |
|---|---|
| `.` | This folder |
| `..` | The folder above this one |
| `.DS_Store` | A settings file that Mac computers create. Not important here |
| `.ThePassword` | A hidden folder with a very interesting name |

### Step 3: Read the password

```console
$ ls .ThePassword
ThePassword.txt
$ cat .ThePassword/ThePassword.txt
Nice Job!  The Password is "********".
```

I hid the password here. You will see the real one when you run the command.

### Step 4: Open the PDF

Open `The Flag.pdf` in any PDF reader and type the password **without** the quotes. Keep the spaces and the capital letters exactly the same.

If you use Kali inside Windows (WSL), this opens the current folder in Windows, and then you can double-click the PDF:

```bash
explorer.exe .
```

**The flag is on the page.** It starts with `ABCTF{`. Submit all of it, including `ABCTF{` and `}`.

## Go deeper: why didn't `strings` work?

In [Forensics 101](../01-forensics-101/README.md) we found the flag with `strings`. Try it here and you get nothing. There are two reasons:

1. The PDF is encrypted, so the text inside it is scrambled.
2. The flag is a **picture** of text, not real text. Even with the password, a tool that copies text from the PDF finds nothing.

You can test the second reason yourself. Use the password you found:

```bash
sudo apt install -y poppler-utils
pdftotext -upw "PASSWORD" "The Flag.pdf" -
```

It prints an empty page. When a tool finds nothing, open the file and look at it with your eyes.

## A faster way to find hidden files

In a big folder, checking every subfolder takes a long time. `find` searches all of them:

```console
$ find . -name ".*" -not -name "."
./.ThePassword
./.DS_Store
```

## Common mistakes

- **Using only `ls`.** Make `ls -la` a habit. It shows hidden files and more details.
- **Forgetting the quotes.** `cd The Flag` gives an error, because Linux reads it as two names. Use `cd "The Flag"`.
- **Copying the quotes with the password.** The password is only the part between them.
- **Typing the wrong letter.** You can't copy the flag from a picture, so be careful with `1`, `l` and `I`, and with `0` and `O`.

## Practice: hide your own file

```bash
mkdir practice
cd practice
echo 'flag{you_found_me}' > .secret.txt
ls
ls -a
cat .secret.txt
```

The first `ls` shows nothing. The second one shows your secret file.

## Check your file

```console
$ sha256sum "The Flag.zip"
ad523aa034a7ecc0eca3cd396c78729d01db46a0e2f5f54b567c6616e44f2e95  The Flag.zip
```

---

[1. Forensics 101](../01-forensics-101/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [3. WOW.... So Meta](../03-wow-so-meta/README.md)
