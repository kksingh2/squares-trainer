# squares trainer

quick python script to practise squaring 2 digit numbers in your head, for quant interview speed maths.

asks you a bunch of squares, times each one, then tells you which method you're slow at.

## run

```
python squares_trainer.py
```

it asks you how many questions and your target seconds per question.

## the four methods

each number gets routed to the cheapest method:

1. ends in 5: like 75. do 7 x 8 = 56, then stick 25 on the end, gives 5625.
2. near 100 (88 to 112): for 96, do 96 + (96 - 100) = 92 on the left, 4 squared = 16 on the right, gives 9216.
3. near 50 (38 to 62): for 47, do 2500 + 100 x (47 - 50) + (47 - 50) squared, gives 2209.
4. nearest 10: round to nearest 10. for 68 use 70 squared minus 2 x 70 x 2 plus 4, gives 4624.

## what the summary tells you

at the end it prints how many you got and your average time, plus a breakdown per method.

if your "near 50" average is 8 seconds and your "nearest 10" is 4 seconds, you know where to drill.
