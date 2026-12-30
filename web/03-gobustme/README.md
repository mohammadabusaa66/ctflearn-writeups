# 3. Gobustme ? (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Gobustme ?](https://ctflearn.com/challenge/1116) by intelagent |
| **Video** | [Watch on YouTube](https://youtu.be/yitXLFMt5JA) |
| **Category** | Web |
| **Level** | Easy, 30 points |
| **Tools** | `gobuster`, the `dirb` wordlist, `curl` |
| **You will learn** | How to find pages that exist but are not linked anywhere |

## The question

We get a small, spooky website with a haunted theme. The page jokes about ghosts and crosses out the word "Ghostbusters", replacing it with **Gobuster**. That is the hint: the flag is in a folder that is not linked from any page, and we find it with a tool called `gobuster`.

## The idea

A website is like a building. Some doors are on the menu, so everyone sees them. But the owner can create extra folders and simply not link to them. If you don't know the exact name, you never find them by clicking.

`gobuster` finds them by guessing. We give it the site and a **wordlist** (a long file of common folder names like `admin`, `images`, `login`, `hidden`). It requests each name very fast and reports which ones the server actually answers.

## Solution

### Step 1: Install the tools

```bash
sudo apt install -y gobuster dirb
```

The `dirb` package comes with a ready-made wordlist at `/usr/share/dirb/wordlists/common.txt`.

### Step 2: Try every name

```console
$ gobuster dir -u https://gobustme.ctflearn.com \
    -w /usr/share/dirb/wordlists/common.txt -b 404,503
/call      (Status: 301)
/flag      (Status: 301)
/hide      (Status: 301)
/shadow    (Status: 301)
...
```

`-b 404,503` hides the "not found" and "temporarily unavailable" answers, so only the real folders stay. `301` means "moved": the server sends you to the same name with a `/` at the end, so the folder exists.

The ghosts left us a little maze.

### Step 3: Open the doors

Check each folder. Most are jokes:

```console
$ curl -s https://gobustme.ctflearn.com/flag/
No, too easy :)
```

The one called `hide` is the real one:

```console
$ curl -s https://gobustme.ctflearn.com/hide/
It was well hidden isn't it? CTFlearn{********}
```

**That is the flag.** I hid it here with stars. It is already in the CTFlearn format, so submit only the part from `CTFlearn{` to `}`.

## Go deeper: why this matters

Hiding a page is **not** the same as protecting it. If a page has secrets, a hidden name is not enough, because a tool like `gobuster` finds it in seconds. The real fix is a login or a permission check, something that actually says "no".

## Common mistakes

- **Typing the wrong address.** If the address after `-u` is wrong, `gobuster` finds nothing.
- **Forgetting the last `/` with `curl`.** `curl` doesn't follow the move, so you see `301 Moved Permanently` and not the page. Add the `/`, or use `curl -L`.
- **Stopping at the first hit.** Read every folder. The real one is often *not* the one named `flag`.

## Practice: read robots.txt

Many websites have a file called `robots.txt`. It tells search engines which pages they should not visit. Owners sometimes write their private folders there, and that shows everyone where to look.

```bash
curl -s https://gobustme.ctflearn.com/robots.txt
```

On this site it has only comments (the lines that start with `#`), so it doesn't help us. Now open `robots.txt` on a website you use every day, and look for the lines that start with `Disallow`.

---

[1. Basic Injection](../01-basic-injection/README.md) | [More web](../README.md) | [All writeups](../../README.md)
