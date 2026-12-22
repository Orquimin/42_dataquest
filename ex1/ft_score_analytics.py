import sys


def arg_to_int_list(s: list[str]) -> list[int]:
    res = []
    for i in range(1, len(s)):
        try:
            res.append(int(s[i]))
        except Exception:
            print(f"Invalid parameter: \'{s[i]}\'")
    return res


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    list_arg = arg_to_int_list(sys.argv)
    if not len(list_arg):
        print(f"No scores provided. Usage: {sys.argv[0]} <score1> <score2>")
    else:
        maxi = max(list_arg)
        mini = min(list_arg)
        print(f"Scores processed: {list_arg}\n"
              f"Total players: {len(list_arg)}\n"
              f"Total score: {sum(list_arg)}\n"
              f"High score: {maxi}\n"
              f"Low score: {mini}\n"
              f"Score range: {maxi - mini}\n"
              )
    print(f"Total argument: {len(list_arg)}")
