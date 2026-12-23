import subprocess

text = subprocess.run(["wsl","bash","-c","touch file2;ls"],
               capture_output=True,
               text = True
               
               )

print (text.stdout)
print ("************")
print (text.stderr)