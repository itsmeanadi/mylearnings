def process(limit=5, *args, **kwargs):
    total = 0
    i = 0

    while i < len(args):
        n = args[i]
        i += 1

        if n < 0:
            continue

        if n > limit:
            return total

        total += n

    return total * kwargs.get("scale", 1)


print(process())
print(process(5, 2, -1, 4, scale=2))
print(process(5, 2, -1, 8, 4, scale=2))