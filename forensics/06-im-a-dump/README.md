# 6. I'm a dump (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [I'm a dump](https://ctflearn.com/challenge/883) by lancillotto |
| **Video** | [Watch on YouTube](https://youtu.be/88MA0VXvEQ0) |
| **Category** | Forensics |
| **Level** | Easy, 10 points |
| **Tools** | `file`, `strings`, `xxd` |
| **You will learn** | How to read a hex dump |

## The question

We get a file without an extension, and three hints:

- The keyword is **hexadecimal**.
- We have to remove a useless `H.E.H.U.H.E.` from the flag.
- The flag looks like `CTFlearn{...}`.

## The idea

A computer stores everything as bytes. A **hex dump** shows those bytes in two ways next to each other:

```text
position   the bytes in hexadecimal                 the same bytes as text
00000000:  6865 6c6c 6f0a                           hello.
```

`68` is the letter `h`, `65` is `e`, and so on. If a byte is not a readable letter, the text side shows a **dot**.

## Solution

The downloaded file is called `file`, which is confusing because `file` is also a command. Rename it:

```bash
mv file dump
```

### Step 1: What is it?

```console
$ file dump
dump: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, ...
```

**ELF** means that it is a Linux program. We don't need to run it. **Never run a program from the internet just to see what it does.** Reading it is enough.

### Step 2: Try `strings`

```console
$ strings dump | grep -E 'CTF|\{|\}'
CTFlearnH
{*******H
***}H
```

We are close! The flag is there, but it is cut into three pieces, and each piece has an extra `H` at the end.

### Step 3: Look at the bytes

```console
$ xxd dump | grep -A2 CTF
00001150: 48b8 4354 466c 6561 726e 48ba 7b.. ....  H.CTFlearnH.{***
00001160: .... .... 4889 45d0 4889 55d8 48c7 45e0  ****H.E.H.U.H.E.
00001170: .... ..7d 48c7 45e8 0000 0000 48c7 45f0  ***}H.E.....H.E.
```

I hid the secret letters with stars. You will see them when you run the command.

`-A2` tells `grep` to show 2 more lines **after** the match.

Now look at the end of the second line: `H.E.H.U.H.E.` That is exactly what the challenge told us to remove.

### Step 4: Put the flag together

1. Start at `CTFlearn`.
2. Remove `H.` before the `{`.
3. Keep the letters after `{`.
4. Remove `H.E.H.U.H.E.`
5. Keep the last letters, up to `}`.

**Now you have the flag**, in the format `CTFlearn{...}`.

## Go deeper: where does the `H` come from?

It is not a joke by the author. It is part of the program.

The program puts the flag into memory in pieces of 8 letters. Between the pieces there are instructions for the processor, and on 64-bit computers many of those instructions start with the byte `48`. In text, `48` is the letter `H`.

So `xxd` shows us the text **and** the instructions mixed together. You can see the instructions with this command:

```bash
objdump -d -M intel --disassemble=main dump
```

Look for the two `movabs` lines. Each one holds 8 letters of the flag, and the last piece is in one of the `mov` lines after them. The numbers look reversed, because this kind of computer stores the last byte first. This is your first small step into reverse engineering.

## Common mistakes

- **Running the file.** This one prints nothing anyway.
- **Submitting the pieces with the `H`.** The `H` is not part of the flag.
- **Stopping after `strings`.** It shows the pieces, but `xxd` shows how they fit together.

## Practice: read your own bytes

```bash
printf 'hello\nflag{read_the_bytes}\n' > note.txt
xxd note.txt
echo 7b666c61677d | xxd -r -p
```

The last command goes the other way: from hexadecimal back to text. What does it print?

## Check your file

```console
$ sha256sum dump
ba959e60b2c69730f06cc41700fc269e5024f6dbdb9265c1a3fadb15ae791ab0  dump
```

---

[5. Binwalk](../05-binwalk/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [7. Rubber Duck](../07-rubber-duck/README.md)
