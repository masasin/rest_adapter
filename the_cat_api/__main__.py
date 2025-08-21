from the_cat_api.cat_api import TheCatApi
from the_cat_api.models import Breed
from the_cat_api.rest_adapter import RestAdapter


def breeds():
    catapi = RestAdapter()
    result = catapi.get("breeds")
    for d in result.data:
        print(Breed(**d))


def kitty():
    catapi = TheCatApi()
    result = catapi.get_kitty()
    print(result)


def pic():
    catapi = TheCatApi()
    kitty = catapi.get_kitty()
    catapi.fetch_image_data(kitty)
    kitty.save()


if __name__ == "__main__":
    # breeds()
    # kitty()
    pic()
