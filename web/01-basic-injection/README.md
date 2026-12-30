# 1. Basic Injection (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Basic Injection](https://ctflearn.com/challenge/88) by intelagent |
| **Video** | [Watch on YouTube](https://youtu.be/8UH98ewgUhw) |
| **Category** | Web |
| **Level** | Easy, 30 points |
| **Tools** | A web browser, or `curl` |
| **You will learn** | What SQL injection is, and the classic "always true" trick |

## The question

The challenge gives us a website with one text box. You type a name, and the site looks it up in a database. The flag is one of the hidden rows. Our job is to make the site show us everything.

## The idea

When you type a name, the website builds a sentence for its database. It looks like this:

```text
SELECT * FROM webfour.webfour where name = 'YOUR_INPUT'
```

Notice where your input goes: **inside the two single quotes**. The site drops your text straight in, without cleaning it. That is the whole bug. If we send a quote of our own, we can close the string early and then write our own logic.

This site is helpful: it prints the exact sentence it built, so we can see what we are doing.

## Solution

### Step 1: Try a normal name

Type `Luke` in the box and press **Submit**, or do the same thing with `curl`:

```console
$ curl -s --data-urlencode "input=Luke" https://web.ctflearn.com/web4/ | grep -i "Resulting Query"
<p>Your Resulting Query: SELECT * FROM webfour.webfour where name = 'Luke' </p>
```

The `<p>` and `</p>` are only HTML tags. In a browser you don't see them.

The site finds one row, for Luke. If you type a name that is not in the table, it says `0 results`.

### Step 2: Make it always true

We send `' OR '1'='1` as the input. Read what the sentence becomes:

```text
SELECT * FROM webfour.webfour where name = '' OR '1'='1'
```

- The first `'` closes the empty name string.
- `OR '1'='1'` adds a condition that is **always true** (`1` is always equal to `1`).

So the database stops filtering by name and returns **every row** in the table, including the hidden one with the flag.

### Step 3: Read the flag

```console
$ curl -s --data-urlencode "input=' OR '1'='1" https://web.ctflearn.com/web4/ | grep -ao "CTFlearn{[^}]*}"
CTFlearn{********}
```

In a browser, just type `' OR '1'='1` in the box and press **Submit**. The flag appears in the list of results, next to a very strange name. I hid it here with stars. It is already in the right format, so submit it exactly as you see it.

## Go deeper: why this matters

SQL injection is one of the oldest and most serious web bugs. With the same idea, an attacker can skip a login, read other people's data, or delete a whole table.

**The fix:** never glue the user's text into your database sentence. Use a *prepared statement*, where the query and the data travel separately, so the database always treats your input as plain data and never as a command. It is also good to check what the user sends, but that alone is not enough.

## Common mistakes

- **Forgetting the first quote.** Then your text stays inside the quotes, the sentence is wrong, and the site says `0 results`.
- **Adding a quote at the end.** Don't write `' OR '1'='1'`. The site adds the last quote for you.
- **A space inside `OR`.** `O R` is not an SQL word, so you get `0 results`. Read the "Resulting Query" line and check that it looks like a correct sentence.

## Practice: find another true sentence

`'1'='1'` is not special. Anything that is always true works. Try this one:

```text
' OR '2'>'1
```

Then write one of your own, and read the "Resulting Query" line to see why it works.

---

[More web](../README.md) | [All writeups](../../README.md) | [3. Gobustme ?](../03-gobustme/README.md)
