from importlib.resources import files


def draw (rank):
    sunflower = files("sunflower").joinpath("data/data.dat").read_text()
    size = 64
    if int(rank) > 0:
        size = size + 32 * int(rank)
    sunflower = sunflower.replace("size", str(size))
    return sunflower
