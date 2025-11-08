nn = 0
taka = int(input("Enter Bill: "))
note = taka // 1000
if note > 0:
    print(note, ",1000 taka notes")
    taka = taka % 1000
    nn = nn + note

note = taka // 500
if note > 0:
    print(note, ",500 taka notes")
    taka = taka % 500
    nn = nn + note

note = taka // 200
if note > 0:
    print(note, ",200 taka notes")
    taka = taka % 200
    nn = nn + note

note = taka // 100
if note > 0:
    print(note, ",100 taka notes")
    taka = taka % 100
    nn = nn + note

note = taka // 50
if note > 0:
    print(note, ",50 taka notes")
    taka = taka % 50
    nn = nn + note

note = taka // 20
if note > 0:
    print(note, ",20 taka notes")
    taka = taka % 20
    nn = nn + note

note = taka // 10
if note > 0:
    print(note, ",10 taka notes")
    taka = taka % 10
    nn = nn + note

note = taka // 5
if note > 0:
    print(note, ",5 taka notes")
    taka = taka % 5
    nn = nn + note

note = taka // 2
if note > 0:
    print(note, ",2 taka notes")
    taka = taka % 2
    nn = nn + note

note = taka // 1
if note > 0:
    print(note, ",1 taka notes")
    taka = taka % 1
    nn = nn + note

print("\nTotal Note's: ", nn)
