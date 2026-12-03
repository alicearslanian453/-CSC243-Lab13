# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 14:33:55 2026

@author: lenovo
"""

rows = []
sold = {}
kinds = {}

try:
    with open("snacks.txt") as file:
        content = file.read()
        lines = content.split("\n")
        for line in lines:
            if line != "":
                fields = line.split(",")
                if fields[2].isdigit():
                    name = fields[0]
                    snack = fields[1]
                    amount = int(fields[2])
                    rows.append([name, snack, amount])
                    sold[name] = amount
                    if snack in kinds:
                        kinds[snack].append(name)
                    else:
                        kinds[snack] = [name]

    print(len(rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    if "chips" in kinds:
        print(len(kinds["chips"]))

    with open("big.txt", "w") as file:
        for row in rows:
            if row[2] >= 3:
                file.write(row[0] + "\n")
except FileNotFoundError:
    print("File not found.")