"""Enumerate two deterministic toy rules. No model, measurements or network."""
from itertools import product


def predict(labels):
    last = labels[-1]
    majority = max("AB", key=labels.count)
    return last, (last if labels.count("A") == 2 else majority)


def main():
    for split, counts in [("2:2", {2}), ("3:1", {1, 3})]:
        cases = ["".join(row) for row in product("AB", repeat=4) if row.count("A") in counts]
        different = [seq for seq in cases if len(set(predict(seq))) == 2]
        print(f"{split}: rules disagree on {len(different)}/{len(cases)} label orders")
        for seq in different:
            last, tie = predict(seq)
            print(f"  {seq}: last -> {last}; majority (last breaks ties) -> {tie}")


if __name__ == "__main__":
    main()
