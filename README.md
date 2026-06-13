# Squares Trainer

A Python script to practise squaring two-digit numbers in your head, built for quant interview speed maths.

Quant interviewers often ask you to square a two-digit number on the spot, with a target of about six seconds. Doing it from scratch is slow, but there are a few shortcuts depending on the number. This script drills you on those shortcuts and tells you which one is slowing you down.

## The four shortcuts

1. **Ends in 5** (like 75): work out the first digit times the next number up, then write 25 on the end. So 75 squared: 7 times 8 is 56, then 25, giving 5625.
2. **Near 100** (like 96): the left half is the number plus its distance from 100, the right half is that distance squared. 96 is 4 below 100, so left is 96 minus 4 = 92, right is 4 squared = 16, giving 9216.
3. **Near 50** (like 47): use 2500 plus 100 times the distance from 50, plus the distance squared. 47 is 3 below 50, so 2500 minus 300 plus 9 = 2209.
4. **Nearest 10** (like 68): round to the nearest 10 and expand. 70 squared is 4900, minus 2 times 70 times 2 = 280, plus 2 squared = 4, giving 4624.

## How the code works

The script picks a random number, starts a timer, waits for your answer, and checks it. It records the time taken and which shortcut fits that number. At the end it prints your accuracy and average time, broken down by shortcut, so you can see which method to drill.

## Run it

```
python squares_trainer.py
```

It asks how many questions you want and your target time per question.

There is also a web version at [birkaran.com/projects/squares-trainer](https://birkaran.com/projects/squares-trainer).
