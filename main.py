import os

os.system("python pipeline/stage_01.py")
os.system("python pipeline/stage_02.py")
os.system("python pipeline/stage_03.py")


# Ye Code Kya Karega (Step-by-Step):
# Stage 01 Run Hogi: Sabse pehle ye pipeline folder ke andar jayega aur stage_01.py ko execute karega.

# Wait Karega: Jab tak stage_01.py ka kaam poora nahi ho jata, tab tak ye agli line par nahi jayega.

# Stage 02 Run Hogi: Pehli stage khatam hote hi, ye stage_02.py ko start kar dega.

# Stage 03 Run Hogi: Last mein ye stage_03.py ko run karega.

# problem: this pipeline will run 1000 times if you run main.py 1000 times.
# to aviod that we use dvc.yaml file to run the pipeline only when there is a change in the code or data. DVC will track the changes and run the pipeline accordingly.
