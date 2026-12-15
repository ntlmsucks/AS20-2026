import platform

if platform.system() == "Windows":
    print("Windows upptäckt, programmet fortsätter")
else:
    print(f"{platform.system()} upptäckt, scriptet är avsett för Windows")
    exit()

