import platform
import sys

try:
    if "-a" in sys.argv:
        print(platform.platform())
    elif "-v" in sys.argv:
        print(platform.uname().version)
    elif "-r" in sys.argv:
        print(platform.uname().release)
    elif "-msh" in sys.argv:
        print("0.1")
    else:
        print(platform.system())
except Exception as e:
    print([False, e])
