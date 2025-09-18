def even_odd_generator():
    is_even = True
    while True:
        if is_even:
            yield "Парне"
        else:
            yield "Непарне"
        is_even = not is_even
