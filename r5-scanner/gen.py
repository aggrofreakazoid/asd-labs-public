#!/usr/bin/env python3
"""
Генератор входа Р5 в формате io-format.md. Печатает в stdout.

    python3 gen.py K [seed] [--size 200000] [--alphabet abcd]

K — число сигнатур, --size — размер данных в байтах. Данные — случайный
текст из --alphabet (по умолчанию 8 букв, чтобы короткие сигнатуры
встречались часто), в который вставлены вхождения сигнатур. Сигнатуры
генерируются семействами: часть — префиксы и суффиксы друг друга, как
«he», «she», «hers».

Проверяющий скрипт вызывает генератор сам (python3 gen.py K) для --bench:
размер данных фиксирован, растёт число сигнатур.
"""
import argparse
import random
import sys


def signatures(k, rng, alphabet):
    sigs = []
    while len(sigs) < k:
        base = "".join(rng.choice(alphabet) for _ in range(rng.randint(5, 12)))
        family = [base]
        if rng.random() < 0.5:
            family.append(base[rng.randint(1, 3):])        # суффикс
        if rng.random() < 0.5:
            family.append(base[:rng.randint(3, len(base) - 1)])   # префикс
        if rng.random() < 0.3:
            family.append(base + "".join(rng.choice(alphabet) for _ in range(3)))
        sigs.extend(family)
    sigs = sigs[:k]
    rng.shuffle(sigs)
    return sigs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("k", type=int, nargs="?", default=100)
    ap.add_argument("seed", type=int, nargs="?", default=1)
    ap.add_argument("--size", type=int, default=200000)
    ap.add_argument("--alphabet", default="abcdefgh")
    a = ap.parse_args()
    rng = random.Random(a.seed)
    sigs = signatures(a.k, rng, a.alphabet)
    data = [rng.choice(a.alphabet) for _ in range(a.size)]
    for _ in range(a.size // 50):                     # вставленные вхождения
        s = rng.choice(sigs) if sigs else ""
        if s and len(s) < a.size:
            p = rng.randrange(a.size - len(s))
            data[p:p + len(s)] = s
    out = sys.stdout
    out.write("SIGNATURES\n")
    out.write("".join(s + "\n" for s in sigs))
    out.write("DATA\n")
    out.write("".join(data))


if __name__ == "__main__":
    main()
