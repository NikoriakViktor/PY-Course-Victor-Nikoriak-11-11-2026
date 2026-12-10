"""я просто модуль"""

print("__file__:", __file__)
print("__name__:", __name__)
print("__doc__:", __doc__)


TEXT_1 = "my_1.py"
print("Hello World_my_1")

if __name__ == "__main__":
    print(dir())
    print("__doc__:", __doc__)
    print("__name__:", __name__)
    print("__file__:", __file__)
    print("'__cached__',:", __cached__)
    print("__package__:", __package__)
