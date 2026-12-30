# CTFlearn Writeups: Step-by-Step Solutions for Beginners

Step-by-step solutions for 21 easy [CTFlearn](https://ctflearn.com) challenges in forensics, steganography and web security. Every writeup shows the commands with their real output, explains why each step works, and has a video in [this YouTube playlist](https://www.youtube.com/playlist?list=PLBxYWcKOFxGs).

CTF means Capture The Flag. It is a security game: you solve a small puzzle and find a hidden text, the flag.

**New to CTF?** Start with [Forensics 101](forensics/01-forensics-101/README.md). All you need is one picture and five small tools.

**The flags are hidden on purpose.** Follow the steps and you will find each one yourself.

## How to use this repo

1. Open the challenge on CTFlearn and try it for 15 minutes first.
2. If you get stuck, read one step of the writeup, then try again.
3. Run every command yourself. You learn by doing it, not by reading it.

If a writeup helps you, please give this repo a star. It helps other beginners find it.

## CTFlearn forensics writeups (easy)

| # | Writeup | You will learn | Tools | Video |
|---|---|---|---|---|
| 1 | [Forensics 101](forensics/01-forensics-101/README.md) | How to find readable text hidden inside a file | `file`, `exiftool`, `strings`, `grep`, `xxd` | [Watch](https://youtu.be/UeVbPEwhdLM) |
| 2 | [Taking LS](forensics/02-taking-ls/README.md) | How to find hidden files and folders in Linux | `unzip`, `ls -a`, `cat`, any PDF reader | [Watch](https://youtu.be/42EKKtbMu8A) |
| 3 | [WOW.... So Meta](forensics/03-wow-so-meta/README.md) | How to read the hidden information stored with a photo | `exiftool`, `grep` | [Watch](https://youtu.be/inZV0mocqsg) |
| 4 | [Exif](forensics/04-exif/README.md) | What EXIF is, and why you should not believe everything in it | `exiftool`, `grep` | [Watch](https://youtu.be/D6lLZFBT3wE) |
| 5 | [Binwalk](forensics/05-binwalk/README.md) | How to find and take out a file hidden inside another file | `file`, `binwalk`, `dd` | [Watch](https://youtu.be/14eD46iUAhY) |
| 6 | [I'm a dump](forensics/06-im-a-dump/README.md) | How to read a hex dump | `file`, `strings`, `xxd` | [Watch](https://youtu.be/88MA0VXvEQ0) |
| 7 | [Rubber Duck](forensics/07-rubber-duck/README.md) | How to use a checklist, so you never forget a step | `file`, `exiftool`, `strings`, `binwalk` | [Watch](https://youtu.be/aPCQVZHKR2A) |
| 8 | [Snowboard](forensics/08-snowboard/README.md) | How to avoid a fake flag, and how to recognize Base64 | `exiftool -a`, `base64` | [Watch](https://youtu.be/WxdnNY8j0iA) |
| 9 | [PikesPeak](forensics/09-pikespeak/README.md) | How to filter information when there is too much of it | `strings`, `grep` | [Watch](https://youtu.be/aImH_BgidGY) |
| 10 | [Chalkboard](forensics/10-chalkboard/README.md) | How to let the computer try every answer (brute force) | `exiftool`, a pen or `python3` | [Watch](https://youtu.be/gaXMerM-Giw) |
| 11 | [Git Is Good](forensics/11-git-is-good/README.md) | Why deleting a secret from your code is not enough | `unzip`, `ls -a`, `git log` | [Watch](https://youtu.be/OSkMVrksmRY) |
| 12 | [Tux!](forensics/12-tux/README.md) | How to combine small tricks, and how one file can be two things | `exiftool -a`, `base64`, `binwalk`, `unzip` | [Watch](https://youtu.be/eY8aFAjap3s) |
| 13 | [PDF by fdpumyp](forensics/13-pdf-by-fdpumyp/README.md) | What can hide inside a PDF, and how to check one safely | `pdfinfo`, `pdfdetach`, `base64` | [Watch](https://youtu.be/D1V8aoZj_H8) |
| 14 | [Minions](forensics/14-minions/README.md) | How to stay organized in a challenge with many layers | `binwalk`, `dd`, `unar`, `find`, `base64` | [Watch](https://youtu.be/Lj3Ko2_jtqU) |
| 15 | [Simple Steganography](forensics/15-simple-steganography/README.md) | How to read and write a message inside a picture | `steghide`, `exiftool`, `base64` | [Watch](https://youtu.be/kk1VHU2oRTY) |
| 16 | [Pho Is Tasty!](forensics/16-pho-is-tasty/README.md) | How to find a pattern when your tools find nothing | `strings`, `dd`, `xxd` | [Watch](https://youtu.be/TsHtt7igRFY) |
| 17 | [GandalfTheWise](forensics/17-gandalf-the-wise/README.md) | What XOR is, and how to write your first solving script | `exiftool -a`, `base64`, `python3` | [Watch](https://youtu.be/kfxt64cubW8) |
| 18 | [Blank Page](forensics/18-blank-page/README.md) | How to read text that you cannot see | `wc`, `xxd`, `python3` | [Watch](https://youtu.be/DGqJS3l0-mw) |
| 19 | [abandoned place](forensics/19-abandoned-place/README.md) | How a photo can hide its own bottom part | `exiftool`, `xxd`, `dd` | [Watch](https://youtu.be/KXp4teomluo) |

## CTFlearn web writeups (easy)

| # | Writeup | You will learn | Tools | Video |
|---|---|---|---|---|
| 1 | [Basic Injection](web/01-basic-injection/README.md) | What SQL injection is, and the classic "always true" trick | A web browser, or `curl` | [Watch](https://youtu.be/8UH98ewgUhw) |
| 2 | [My Blog](https://ctflearn.com/challenge/979) | Coming soon | | |
| 3 | [Gobustme ?](web/03-gobustme/README.md) | How to find pages that exist but are not linked anywhere | `gobuster`, the `dirb` wordlist, `curl` | [Watch](https://youtu.be/yitXLFMt5JA) |

## What is finished

The easy Forensics challenges are finished, and so are 2 of the 3 easy Web challenges. My Blog, the last one, comes next. The other categories come after that.

| Category | What you do | Easy writeups |
|---|---|---|
| [Forensics](forensics/README.md) | Find information hidden inside files, such as pictures, documents and disk images. | 19 of 19 |
| [Web](web/README.md) | Understand how websites work and find the mistakes in them. | 2 of 3 |
| [Cryptography](cryptography/README.md) | Read messages that were encoded or encrypted. | 0 of 11 |
| [Reverse Engineering](reverse-engineering/README.md) | Take a finished program apart to learn what it does. | 0 of 10 |
| [Binary](binary/README.md) | Find and use mistakes in how a program handles memory and input. | 0 of 16 |
| [Programming](programming/README.md) | Write a small program to get the answer. | 0 of 7 |
| [Miscellaneous](miscellaneous/README.md) | Everything that does not fit in the other categories. | 0 of 6 |

## What you need

Kali Linux. On Windows you can run it inside WSL:

```powershell
wsl --install -d kali-linux
```

Then install the basic tools in Kali:

```bash
sudo apt update
sudo apt install -y file binutils xxd libimage-exiftool-perl unzip zip binwalk unar steghide poppler-utils
sudo apt install -y python3 git curl gobuster dirb
```

## My other series

- [LLM Red-Teaming CTF writeups](https://github.com/pingandprotect/llm-red-teaming-ctf-writeups): 20 levels of prompt injection, for beginners. You talk an AI into giving you its secret, then learn how to defend against it.
- [DVWA writeups](https://github.com/pingandprotect/dvwa-writeups): the Damn Vulnerable Web Application, solved level by level with the secure fix for each.
- [OverTheWire Bandit write-ups](https://github.com/pingandprotect/overthewire-bandit-writeups): all 34 levels of the free game that teaches the Linux command line. No passwords inside.
- [Ping & Protect on YouTube](https://www.youtube.com/@pingandprotect): the videos for all four series.

## Notes

- This is not an official page. The challenges belong to their authors on CTFlearn. I link to the challenge files and don't copy them here.
- These methods are for learning and for systems you have permission to test.
