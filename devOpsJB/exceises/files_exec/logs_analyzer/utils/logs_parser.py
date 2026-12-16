class logParser():
    def __init__(self):
        pass


    def get_kernel_panic(self,logs_files, pattern):
        for file in logs_files:
            with open(file, "r", encoding="utf-8") as f:
                lines = f.read().splitlines()
                for line in lines: 
                    if pattern in line:
                        print (f"{pattern} found")



    def get_logs_file(self,path):
        logs_file = [p for p in path.glob("*.logs") if p.is_file()]

        return logs_file
