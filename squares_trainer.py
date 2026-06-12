# squares trainer - practise squaring 2 digit numbers for quant interviews
# asks random squares, times you, tells you which method you are slow at

import random
import time


def pick_method(n):
    if n % 10 == 5:
        return "ends in 5"
    if abs(n - 100) <= 12:
        return "near 100"
    if abs(n - 50) <= 12:
        return "near 50"
    return "nearest 10"


how_many = int(input("how many questions? "))
target = float(input("target seconds per question? "))

print()
print("ok let's go, type the answer and press enter")
print()

correct_count = 0
times = []
by_method = {}

session_start = time.time()

for i in range(how_many):
    n = random.randint(12, 99)
    answer = n * n
    method = pick_method(n)

    t1 = time.time()
    guess = input("Q" + str(i + 1) + ".  " + str(n) + "^2 = ")
    t2 = time.time()
    elapsed = t2 - t1
    times.append(elapsed)

    got_it = (guess.strip() == str(answer))

    if got_it:
        correct_count = correct_count + 1
        line = "ok  "
    else:
        line = "wrong, answer was " + str(answer) + "  "

    if elapsed > target:
        slow = " (slow)"
    else:
        slow = ""

    print("   " + line + str(round(elapsed, 1)) + "s" + slow)
    print()

    if method not in by_method:
        by_method[method] = [0, 0, 0]
    by_method[method][0] = by_method[method][0] + 1
    if got_it:
        by_method[method][1] = by_method[method][1] + 1
    by_method[method][2] = by_method[method][2] + elapsed


total_time = time.time() - session_start

print("=========================")
print("session summary")
print("=========================")
print("answered: ", how_many)
print("correct:  ", correct_count, "/", how_many)
print("accuracy: ", round(100 * correct_count / how_many), "%")
print("avg time: ", round(sum(times) / how_many, 1), "s")
print("total:    ", round(total_time), "s")
print()
print("by method:")
for m in by_method:
    n_done = by_method[m][0]
    n_correct = by_method[m][1]
    t_total = by_method[m][2]
    avg = round(t_total / n_done, 1)
    print(" ", m, "-", n_done, "qs,", n_correct, "right, avg", avg, "s")
