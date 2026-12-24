from cli.lib.functions.get_files_info import get_files_info,get_files_info_tool


# print("calculator & .",get_files_info("calculator", "."))
# print("calculator & /bin",get_files_info("calculator", "/bin"))
# print("calculator & ../",get_files_info("calculator", "../"))
# print("calculator & main.py",get_files_info("calculator", "main.py"))

get_files_info_tool("calculator", ".")
get_files_info_tool("calculator", "/bin")
get_files_info_tool("calculator", "../")
get_files_info_tool("calculator", "main.py")
