# 4. Exif (CTFlearn Writeup)

| | |
|---|---|
| **Challenge** | [Exif](https://ctflearn.com/challenge/303) by pipetogrep |
| **Video** | [Watch on YouTube](https://youtu.be/D6lLZFBT3wE) |
| **Category** | Forensics |
| **Level** | Easy, 20 points |
| **Tools** | `exiftool`, `grep` |
| **You will learn** | What EXIF is, and why you should not believe everything in it |

## The question

We get one image, and the challenge says that the password is inside it. It also gives a small hint: we can really **"own"** it with exif. Remember that word.

## The idea

In [WOW.... So Meta](../03-wow-so-meta/README.md) we learned that a photo has metadata. There are different types of metadata, and one file can have several of them:

| Type | Usually written by |
|---|---|
| **EXIF** | The camera or the phone |
| **IPTC** | News and photo agencies |
| **XMP** | Editing programs |

Today we look at **EXIF**. It can store the camera model, the date, the GPS location and the name of the owner.

## Solution

Rename the file first, because the original name has spaces in it:

```bash
mv "Computer-Password-Security-Hacker - Copy.jpg" image.jpg
```

### Step 1: Use the hint

The hint says "own", so search for that word:

```console
$ exiftool image.jpg | grep -i own
Owner Name                      : flag{********}
APP14 Flags 0                   : [14], Encoded with Blend=1 downsampling
```

The second line is there only because the word "d**own**sampling" has "own" in it. Ignore it.

**Owner Name** should be the name of the person who owns the camera. Here it is the flag. I hid it with stars, so run the command yourself to see it.

### Step 2: Without the hint

You can also read the full list and look for a strange value:

```console
$ exiftool image.jpg
...
Exif Version                    : 0231
Owner Name                      : flag{********}
GPS Latitude Ref                : South
GPS Longitude Ref               : East
...
GPS Position                    : 77 deg 17' 2.62" S, 44 deg 4' 7.30" E
```

## Go deeper: was this photo really taken in Antarctica?

This image also has a GPS location. Ask for it as simple numbers:

```console
$ exiftool -n -GPSPosition image.jpg
GPS Position                    : -77.2840608155203 44.06869575
```

Copy the two numbers into any map website. The point is in **Antarctica**, in the middle of the ice.

But look at the image: a hand and a screen full of numbers. It is very hard to believe that someone took it there. Someone probably wrote this location into the file by hand.

This is an important rule in forensics: **metadata is a clue, not proof.** Always compare it with what you see.

### Which type of metadata is it?

Add `-G1` to see where each value is stored:

```console
$ exiftool -G1 -a -s image.jpg | grep -iE 'gps|owner'
[ExifIFD]       OwnerName                       : flag{********}
[GPS]           GPSLatitudeRef                  : South
[GPS]           GPSLatitude                     : 77 deg 17' 2.62"
...
```

`ExifIFD` means the EXIF part of the file. In WOW.... So Meta the flag was in the XMP part. `exiftool` reads all of them, so you don't have to know this before you start.

## Common mistakes

- **Ignoring the words in the question.** The strange quotes around "own" were the hint.
- **Stopping when you find the flag.** The GPS location was the most interesting part of this file.
- **Believing every value.** Anyone can change metadata with one command.

## Practice: fake a location

Use a copy of any JPEG photo of yours. This command says it was taken at the pyramids of Giza:

```bash
cp photo.jpg practice.jpg
exiftool -GPSLatitude=29.9792 -GPSLatitudeRef=N -GPSLongitude=31.1342 -GPSLongitudeRef=E practice.jpg
exiftool -n -GPSPosition practice.jpg
```

It took one command. That is why metadata is not proof.

## Check your file

```console
$ sha256sum image.jpg
e475a781cb012195e76e918eac9e10c81421ec5783eab7d6de1132f05e4379fe  image.jpg
```

---

[3. WOW.... So Meta](../03-wow-so-meta/README.md) | [More forensics](../README.md) | [All writeups](../../README.md) | [5. Binwalk](../05-binwalk/README.md)
