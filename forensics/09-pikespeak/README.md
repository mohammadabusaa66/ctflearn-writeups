# 9. PikesPeak (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [PikesPeak](https://ctflearn.com/challenge/935) by kcbowhunter |
| **Video** | [Watch on YouTube](https://youtu.be/aImH_BgidGY) |
| **Category** | Forensics |
| **Level** | Easy, 20 points |
| **Tools** | `strings`, `grep` |
| **You will learn** | How to filter information when there is too much of it |

## The question

We get a photo of a mountain and one hint: pay attention to the strings.

## The idea

This time we don't have too little information. We have **too much**. The file has many flags, and only one is real.

In real forensics this happens every day. A log file can have a million lines, and you need one. So the skill is to **filter** well.

## Solution

### Step 1: Look at the strings

```console
$ strings PikesPeak.jpg | grep '{.*}'
CTFLEARN{********}
CTFLearn{********}
%ctflearn{********}
#cTfLeArN{********}
CTF{********}
CTFlearn{********}
ctflearning{********}
ctfLEARN{********}
...
```

There are eleven of them! I hid the part between the brackets. Which one is correct?

### Step 2: Read the format carefully

The CTFlearn website always shows the format next to the flag box: `CTFlearn{h4ck3d}`.

Look at the letters: big `C`, `T`, `F`, and small `learn`. The other lines are different. `CTFLEARN` and `CTFLearn` are wrong.

### Step 3: Let `grep` be strict

In the first videos we used `grep -i` to ignore big and small letters. This time we do the opposite. Without `-i`, `grep` is strict:

```console
$ strings PikesPeak.jpg | grep 'CTFlearn{'
CTFlearn{********}
```

**One line. That is the flag.**

## Go deeper: one letter changes everything

Compare the results:

| Command | Results |
|---|---|
| `grep -c '{'` | 30 |
| `grep -ic 'ctflearn{'` | 8 |
| `grep -c 'CTFlearn{'` | **1** |

`-c` means "count the lines". A better question gives you fewer answers.

You can also see all eleven with `exiftool -a PikesPeak.jpg | grep -i comment`. Without `-a` you see only the first one, and it is fake.

## Common mistakes

- **Trying all of them on the website.** It works here, but in many competitions wrong answers cost you points.
- **Always using `-i`.** It is great when you don't know the format. When you know it, be strict.
- **Not reading the format on the website.** It is always there.

## Practice

Use the same file and answer these questions with one command each:

1. How many lines have `CTF` in big letters?
2. How many have it in any letters, big or small?

Hint: use `grep -c` and `grep -ic`.

## Check your file

```console
$ sha256sum PikesPeak.jpg
5ef24116d818b31b19e8592d661cd1e7bbf325a4c5ccc4a643f55f982d04c669  PikesPeak.jpg
```

---

[8. Snowboard](../08-snowboard/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [10. Chalkboard](../10-chalkboard/README.md)
