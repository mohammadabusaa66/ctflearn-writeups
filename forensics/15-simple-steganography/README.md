# 15. Simple Steganography (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Simple Steganography](https://ctflearn.com/challenge/894) by emiwaydodo |
| **Video** | [Watch on YouTube](https://youtu.be/kk1VHU2oRTY) |
| **Category** | Forensics |
| **Level** | Easy, 30 points |
| **Tools** | `steghide`, `exiftool`, `base64` |
| **You will learn** | How to read and write a message inside a picture |

## The question

We get an image, and the challenge gives us a hint: Steghide might be helpful.

## The idea

**Steganography** means hiding a message so that nobody knows it exists.

In the earlier challenges, the secret was *next to* the picture: in the comment, or after the end of the file. `strings` or `binwalk` could find it. This time it is **inside the picture itself**. A program called `steghide` changes the picture a tiny bit to store the message. Your eyes can't see it, and `strings` can't find it.

There is one more problem: `steghide` uses a **password**.

## Solution

```bash
sudo apt install -y steghide
```

### Step 1: Is something hidden?

```console
$ steghide info Minions1.jpeg
"Minions1.jpeg":
  format: jpeg
  capacity: 349.0 Byte
Try to get information about embedded data ? (y/n) y
Enter passphrase:
steghide: could not extract any data with that passphrase!
```

An empty password doesn't work. So where is the password?

### Step 2: Run the checklist

People often leave the password in the same file. Look at the metadata:

```console
$ exiftool -a Minions1.jpeg
...
Keywords                        : ********
...
```

`Keywords` is a normal field. Photographers use it for words like "beach" or "family". Here it has only one word, and it looks like a password.

`strings` shows it too, in the first lines:

```console
$ strings Minions1.jpeg | head -4
JFIF
0Photoshop 3.0
8BIM
********
```

### Step 3: Take the secret out

```console
$ steghide extract -sf Minions1.jpeg
Enter passphrase:
wrote extracted data to "raw.txt".
$ cat raw.txt
AEMA************************************************AAfQ
```

### Step 4: Decode it

It is Base64 again, but the result looks strange. There are gaps between the letters:

```console
$ base64 -d raw.txt | xxd | head -1
00000000: 0043 0054 0046 006c 0065 0061 0072 006e  .C.T.F.l.e.a.r.n
```

There is an empty byte `00` before every letter. This is a format called **UTF-16**, which uses two bytes for each letter. Remove the empty bytes to get a clean flag:

```console
$ base64 -d raw.txt | tr -d '\0'
CTFlearn{********}
```

## Go deeper: why did the author put the password there?

It is a game, so there has to be a way in. But real people do this too: a password on a note next to the screen, or a file called `passwords.txt`.

And if the password isn't in the file? Then attackers try a long list of common passwords, one after another. That is why a short or common password is weak, even with good encryption.

## Common mistakes

- **Giving up after the empty password.** Look for the password first.
- **Copying the flag with the invisible empty bytes.** It looks right, but the website may say that it is wrong. Use `tr`.
- **Thinking that `steghide` works on every file.** It supports JPEG, BMP, WAV and AU, but **not** PNG.

## Practice: hide a message in your photo

```bash
echo secret > note.txt
steghide embed -cf photo.jpg -ef note.txt -sf stego.jpg
steghide extract -sf stego.jpg -xf out.txt
cat out.txt
```

Now try `strings stego.jpg | grep secret`. It finds nothing. That is the difference.

## Check your file

```console
$ sha256sum Minions1.jpeg
8bb6c5e167fff9fde47bb2effe819868e621d91114ec7776c7e115ce522ce068  Minions1.jpeg
```

---

[14. Minions](../14-minions/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [16. Pho Is Tasty!](../16-pho-is-tasty/README.md)
