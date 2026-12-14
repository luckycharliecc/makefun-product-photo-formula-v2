import os


def get_line():
    # Every photographic decision is a slot with a shootable default,
    # so swapping 1-2 words reuses it for any small product. The
    # example carries one true detail: a coat sized for the smallest
    # sister, a real 3.5-jin Maltese, with a ruler as size proof.
    formula = [
        "FORMULA: Studio photo of [PRODUCT: name + material + colour]",
        "centred on [BACKGROUND: seamless warm-white], lit by",
        "[LIGHT: one softbox 45 degrees left, white bounce right],",
        "camera [ANGLE: 30 degrees above, straight-on],",
        "[LENS: 85mm, f/8], [STYLE: clean e-commerce, true colour,",
        "sharp surface detail, soft contact shadow], one",
        "[SCALE PROP] beside it, no text, no hands, square crop.",
    ]
    example = [
        "EXAMPLE: Studio photo of a cream knitted dog coat sized for",
        "a 3.5-jin Maltese, centred on seamless warm-white, one softbox",
        "45 degrees left, white bounce right, camera 30 degrees above",
        "straight-on, 85mm f/8, clean e-commerce, true colour, sharp",
        "stitching detail, soft contact shadow, a 30cm ruler beside",
        "it, no text, no hands, square crop.",
    ]
    return " ".join(formula) + "\n" + " ".join(example)


def main():
    o = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(o, exist_ok=True)
    with open(o + '/entry.txt', 'w') as fh:
        fh.write(get_line())


if __name__ == '__main__':
    main()
