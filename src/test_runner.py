from generator import even_odd_generator
from string_functions import print_string, analyze_string_case, get_upper_smogtether


def separate_test_run_section(section_name, function):
    """Візуально розділяє виконнаня функцій, котрі виводять текст в консоль."""
    print(f"\n=== `{section_name}` section start ===\n")
    function()
    print(f"\n=== `{section_name}` section end ===")


separate_test_run_section(
    "print_string",
    lambda: (
        print_string("Hello, World!"),
        print_string(12345)
    )
)

separate_test_run_section(
    "analyze_string_case",
    lambda: (
        analyze_string_case("HELLO"),
        analyze_string_case("hi"),
        analyze_string_case("Greetings"),
    )
)

separate_test_run_section(
    "get_upper_smogtether",
    lambda: (
        print(get_upper_smogtether()),
    )
)

def run_even_odd_generator():
    generator = even_odd_generator()
    for _ in range(5):
        print(next(generator))

separate_test_run_section(
    "even_odd_generator",
    run_even_odd_generator
)
