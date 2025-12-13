import sys
from .examples import run_example


def main():
    topic = " ".join(sys.argv[1:]) or "caching in web applications"
    result = run_example(topic)
    print("Final workflow state:")
    for name, payload in result.items():
        print(f"== {name} ==")
        print(payload)
        print()


if __name__ == "__main__":
    main()
