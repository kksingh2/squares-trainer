# squares trainer

a python script to practise squaring 2 digit numbers in your head, for quant interview speed maths.

quant interviewers often ask you to square 2 digit numbers on the spot and there's a target of about 6 seconds per question. doing it in your head from scratch is slow, but there are a few patterns you can use as shortcuts depending on the number. this script drills you on those patterns.

## the shortcuts the script uses

1. **ends in 5** (like 75): work out `n times (n+1)` for the first digit and stick `25` on the end. so 75 squared: 7 times 8 is 56, then 25 on the end, gives 5625.

2. **near 100** (like 96): the left half is the number plus its distance from 100. the right half is that distance squared. 96 is 4 away from 100, so left is 96 minus 4 = 92, right is 4 squared = 16, gives 9216.

3. **near 50** (like 47): use the formula `2500 + 100 times d + d squared` where d is the distance from 50. 47 is 3 below 50, so 2500 minus 300 plus 9 = 2209.

4. **nearest 10** (like 68): expand `(a + b) squared = a squared + 2ab + b squared` where a is the nearest 10. for 68: 70 squared is 4900, minus 2 times 70 times 2 = 280, plus 2 squared = 4, gives 4624.

## run

```
python squares_trainer.py
```

it asks you how many questions and your target time. afterwards it tells you your accuracy and your average time, and breaks it down by which of the 4 shortcuts each question used so you can see which one is slowest for you.

if you don't want the command line version, there's also a web version at [birkaran.com/projects/squares-trainer](https://birkaran.com/projects/squares-trainer).
