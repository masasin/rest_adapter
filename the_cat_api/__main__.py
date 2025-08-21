from .models import Breed
from .rest_adapter import RestAdapter


def main():
    catapi = RestAdapter()
    result = catapi.get("breeds")
    for d in result.data:
        print(Breed(**d))


if __name__ == "__main__":
    main()
