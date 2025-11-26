undo = []
redo = []
text = ""


while True:
    print("\nText :",text)
    print("1.type")
    print("2. undo")
    print("3.redo")
    print("4.Exit")

    ch = input("choice:")

    if ch == "1":
        new = input("enter text:")
        undo.append(text)

        text += new
        redo.clear()

    elif ch == "2":

        if undo:
            redo.append(text)
            text = undo.pop()

        else:
            print("nothing to undo")

    elif ch == "3":
        if redo:
            undo.append(text)
            text = redo.pop()

        else :
            print("Nothing to redo ")


    elif ch == "4":
        break

    else:
        print("invalid")

