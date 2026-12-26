def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        _ = 100 / 0
    elif operation_number == 2:
        with open("/non/existent/file", "r"):
            pass
    elif operation_number == 3:
        _ = "Hello" + 9


def test_error_types():
    print("=== Garden Error Types Demo ===")
    for operation in (0, 1, 2, 3, 4):
        print(f"Testing operation {operation}...")
        try:
            garden_operations(operation)
            print("Operation completed successfully")
        except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError) as error:
            print(f"Caught {error.__class__.__name__}:", error)
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_error_types()
