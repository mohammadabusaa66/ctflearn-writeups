# 11. Git Is Good (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Git Is Good](https://ctflearn.com/challenge/104) by intelagent |
| **Video** | [Watch on YouTube](https://youtu.be/OSkMVrksmRY) |
| **Category** | Forensics |
| **Level** | Easy, 30 points |
| **Tools** | `unzip`, `ls -a`, `git log` |
| **You will learn** | Why deleting a secret from your code is not enough |

## The question

We get a zip file. The challenge says that the flag used to be there, but then the author removed it.

## The idea

**Git** is the program that developers use to save the history of their code. It is the engine behind GitHub, and it is like a time machine: every saved version stays there.

So if someone saves a password by mistake and deletes it the next day, it is gone from today's version, but **not from yesterday's**.

## Solution

### Step 1: Unzip it

```console
$ unzip gitIsGood.zip
$ cd gitIsGood
$ cat flag.txt
flag{REDACTED}
```

"Redacted" means "removed on purpose".

### Step 2: Look for hidden files

We learned this in [Taking LS](../02-taking-ls/README.md):

```console
$ ls -a
.  ..  .git  flag.txt
```

There is a hidden folder called `.git`. This is where Git keeps the full history.

### Step 3: Read the history

```console
$ git log --oneline
d10f77c Edited files
195dd65 Edited files
6e824db edited files
```

There are three versions, with the newest at the top. Now add `-p` to see what changed in each one:

```console
$ git log -p
...
-flag{********}
+flag{REDACTED}
...
```

A line with `-` was **removed**, and a line with `+` was **added**. So the author removed the real flag and wrote `REDACTED`. I hid it here, but Git shows it to you.

If the list is long, press `q` to exit.

## Go deeper: this happens in real life

People publish passwords and keys on GitHub by mistake every day. Then they delete them in a new version and think that they are safe. They are not, because the old version is still in the history.

If this happens to you:

1. **Change the password or key immediately.** This is the most important step. Consider the old one stolen.
2. Then clean the history. GitHub has a guide called "Removing sensitive data from a repository".
3. Next time, keep secrets in a separate file, and add that file to `.gitignore`.

## Common mistakes

- **Looking only at `flag.txt`.** The answer is in the past, not in the present.
- **Using only `git log`.** It shows the messages. You need `-p` to see the changes.

## Practice: leak your own secret

```bash
mkdir gitpractice && cd gitpractice
git init -q
git config user.name test
git config user.email test@example.com
echo 'password=12345' > config.txt
git add . && git commit -qm 'Add config'
echo 'password=REMOVED' > config.txt
git commit -qam 'Remove password'
cat config.txt
git log -p
```

The file says `REMOVED`, but the history still knows.

## Check your file

```console
$ sha256sum gitIsGood.zip
79925f36b8bf104fa2e95981dd89b758b17c99ba9db9da20e77803ed56d8fbbd  gitIsGood.zip
```

---

[10. Chalkboard](../10-chalkboard/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [12. Tux!](../12-tux/README.md)
