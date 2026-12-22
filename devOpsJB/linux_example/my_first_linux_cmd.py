



import subprocess


text = subprocess.run(["wsl","bash","-c","echo hello wolrd;ls"],
               capture_output=True,
               text = True
               
               )

print (text.stdout)
print ("************")
print (text.stderr)