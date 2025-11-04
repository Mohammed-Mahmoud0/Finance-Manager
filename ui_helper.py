import os
from datetime import datetime


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header(title):
    clear_screen()
    print("=" * 60)
    print(f"{title.center(60)}")
    print("=" * 60)
    print()


def press_enter_to_continue():
    input("\nPress Enter to continue...")


def print_success(message):
    print(f"\n✅ {message}")


def print_error(message):
    print(f"\n❌ {message}")


def print_warning(message):
    print(f"\n⚠️  {message}")


def print_info(message):
    print(f"\nℹ️  {message}")


def get_valid_input(prompt, input_type=str, min_val=None, max_val=None):
    while True:
        try:
            value = input_type(input(prompt))
            if min_val is not None and value < min_val:
                print_error(f"Value must be at least {min_val}")
                continue
            if max_val is not None and value > max_val:
                print_error(f"Value must be at most {max_val}")
                continue
            return value
        except ValueError:
            print_error(f"Invalid input! Please enter a valid {input_type.__name__}")
        except KeyboardInterrupt:
            return None


def get_date_input(prompt):
    while True:
        date_str = input(prompt)
        if not date_str:
            return datetime.now().strftime('%Y-%m-%d')
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            return date_str
        except ValueError:
            print_error("Invalid date format! Use YYYY-MM-DD")


def display_table(headers, rows):
    if not rows:
        print_info("No data to display")
        return
    
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))
    
    print("\n" + "-" * (sum(col_widths) + len(headers) * 3 + 1))
    header_row = " | ".join(h.ljust(col_widths[i]) for i, h in enumerate(headers))
    print(f"| {header_row} |")
    print("-" * (sum(col_widths) + len(headers) * 3 + 1))
    
    for row in rows:
        row_str = " | ".join(str(cell).ljust(col_widths[i]) for i, cell in enumerate(row))
        print(f"| {row_str} |")
    
    print("-" * (sum(col_widths) + len(headers) * 3 + 1))


def format_currency(amount):
    return f"${amount:,.2f}"


def confirm_action(message):
    response = input(f"\n{message} (yes/no): ").strip().lower()
    return response in ['yes', 'y']
