try:
    with open("C:\\Users\\akshi\\OneDrive\\Desktop\\data.txt","r") as d:
        cnt=d.read()
        print(cnt)
except FileNotFoundError:
    print("File not found.")
finally:
    print("..")