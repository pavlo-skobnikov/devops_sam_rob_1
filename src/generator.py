def even_odd_generator():
    is_even = False
    while True:
        is_even = not is_even
        if is_even:
            yield "Парне"
        else:
            yield "Непарне"