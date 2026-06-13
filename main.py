import petname
import sys

def main():
    sys.stdout.write(f"{petname.Generate(2, "-", 6)}\n")
    # print("Hello from pets!")


if __name__ == "__main__":
    main()
