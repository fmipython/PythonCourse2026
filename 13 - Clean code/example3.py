import os, sys
import json
from math import *

MaxGrade = 6
count = 0


def LoadStudents(fileName, students=[]):
    f = open(fileName)
    for line in f.readlines():
        parts = line.strip().split(",")
        if len(parts) == 0:
            continue
        students.append({"name": parts[0], "grades": [int(g) for g in parts[1:]]})
    return students


def average(list):
    sum = 0
    for i in range(len(list)):
        sum = sum + list[i]
    if len(list) > 0:
        return sum / len(list)
    else:
        return None


def grade_name(avg):
    if avg == None:
        return "No grades"
    if avg >= 5.5:
        return "Excellent"
    elif avg >= 4.5:
        return "Very good"
    elif avg >= 3.5:
        return "Good"
    elif avg >= 3:
        return "Average"
    elif avg >= 2:
        return "Poor"


def print_report(students, title, show_avg, show_name, show_best, separator, output_file):
    global count
    print(f"Report")
    print("%s" % title)
    best = None
    for s in students:
        count += 1
        avg = average(s["grades"])
        name = grade_name(avg)
        if show_avg == True and show_name == True:
            print(s["name"] + separator + str(avg) + separator + name)
        elif show_avg == True:
            print(s["name"] + separator + str(avg))
        elif show_name == True:
            print(s["name"] + separator + name)
        if show_best and (best == None or avg > best[1]):
            best = (s["name"], avg)
    if show_best:
        print("Best student: {} with {}".format(best[0], best[1]))
    if output_file != None:
        try:
            out = open(output_file, "w")
            out.write(str(count))
        except:
            pass


def main():
    if len(sys.argv) < 2:
        print("Usage: example3.py <file>")
        return
    unused = 42
    students = LoadStudents(sys.argv[1])
    print_report(students, "Grades", True, True, True, " | ", None)


if __name__ == "__main__":
    main()
