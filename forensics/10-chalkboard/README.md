# 10. Chalkboard (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Chalkboard](https://ctflearn.com/challenge/972) by kcbowhunter |
| **Video** | [Watch on YouTube](https://youtu.be/gaXMerM-Giw) |
| **Category** | Forensics |
| **Level** | Easy, 30 points |
| **Tools** | `exiftool`, a pen or `python3` |
| **You will learn** | How to let the computer try every answer (brute force) |

## The question

We get a picture of a chalkboard full of mathematics. The challenge says that the equations are embedded in the JPEG, so we have to find them and solve them.

## The idea

The equations on the board are only decoration. The real ones are **inside the file**, in the comment.

After that, it is a small math problem. You can solve it with a pen, or let the computer do it.

## Solution

### Step 1: Read the comment

`-b` prints the full comment with its line breaks:

```console
$ exiftool -Comment -b math.jpg
The flag for this challenge is of the form:

CTFlearn{I_Like_Math_x_y}

where x and y are the solution to these equations:

3x + 5y = 31

7x + 9y = 59
```

### Step 2: Solve it with a pen

We want to remove one of the letters. Multiply the first line by 7 and the second line by 3, so both start with `21x`:

```text
21x + 35y = 217
21x + 27y = 177
```

Now subtract the second line from the first. The `x` disappears:

```text
8y = 40
```

Find `y`, put it in the first equation, and find `x`. I leave the last step for you.

### Step 3: Build the flag

Put your two numbers in the flag, in place of `x` and `y`: `CTFlearn{I_Like_Math_x_y}`.

## Go deeper: let the computer try everything

You don't like math? There is another way. The numbers are probably small, so the computer can try every pair.

This example solves **different** equations, `2x + 3y = 12` and `4x + y = 14`:

```console
$ python3 -c 'print([(x, y) for x in range(-50, 50) for y in range(-50, 50) if 2*x + 3*y == 12 and 4*x + y == 14])'
[(3, 2)]
```

Change the numbers to match the challenge.

This is called **brute force**: try everything until something works. It tested 10,000 pairs in less than a second. It is a very important idea in security, and it is also why short passwords are weak.

## Common mistakes

- **Trying to solve the equations in the picture.** Read the file first.
- **Mixing up `x` and `y`.** `x` comes first.
- **Not checking the answer.** Put both numbers back into **both** equations.

## Practice

Write your own puzzle for a friend:

```bash
exiftool -Comment="x + y = 10 and x - y = 4" photo.jpg
```

## Check your file

```console
$ sha256sum math.jpg
a1805acfbec16c520a60942658540e026966664d356066ea633bdeb4694b2577  math.jpg
```

---

[9. PikesPeak](../09-pikespeak/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [11. Git Is Good](../11-git-is-good/README.md)
