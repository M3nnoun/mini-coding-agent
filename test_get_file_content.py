from cli.lib.functions.get_file_content import get_file_content

def _test_get_content(working_directory: str, file_path: str):
    result = get_file_content(working_directory, file_path)
    print(f"{file_path} length: {len(result)}")
    print(f"{file_path} truncated: {'truncated' in result}")

##other test

_test_get_content("calculator", "main.py")
_test_get_content("calculator", "pkg/calculator.py")
_test_get_content("calculator", "/bin/cat")
_test_get_content("calculator", "pkg/does_not_exist.py")
