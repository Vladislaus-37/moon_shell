import os
import sys

try:
    def get_me():
        script_path = os.path.abspath(__file__)
        script_dir = os.path.dirname(script_path)
        return script_dir

    root_dir = os.path.dirname(get_me())
    data_file = os.path.join(root_dir, 'current_user_data.txt')

    with open(data_file, 'r', encoding='utf-8') as file:
        other = [line.rstrip('\n') for line in file.readlines()]

    target = sys.argv[1] if len(sys.argv) > 1 else other[1]

    if target == "-":
        target = other[2]
    elif target.startswith("/"):
        pass
    elif target.startswith("~"):
        target = os.path.expanduser(target)
    else:
        target = os.path.join(other[0], target) 

    target = os.path.abspath(target)

    if not os.path.exists(target):
        print(f"[False, No such directory: {target}]")
        sys.exit(1)

    if not os.path.isdir(target):
        print(f"[False, Not directory: {target}]")
        sys.exit(1)

    with open(data_file, 'w', encoding='utf-8') as file:
        file.write(f"{target}\n{other[1]}\n{other[0]}")

except Exception as err:
    print([False, err])
    sys.exit(1)
