import tkinter as tk
import psutil
import time
import threading
from pynvml import *

def get_stats(label_cpu, label_gpu, label_ram):
    nvmlInit()
    handle = nvmlDeviceGetHandleByIndex(0)
    while True:
        # CPU
        cpu = psutil.cpu_percent(interval=1)

        ram = psutil.virtual_memory().percent
        
        # GPU 
        res = nvmlDeviceGetUtilizationRates(handle)
        gpu = res.gpu
        #ram 

        
        label_cpu.config(text=f"CPU: {cpu}%")
        label_gpu.config(text=f"RTX 5060Ti: {gpu}%")
        label_ram.config(text=f"RAM: {ram}%")
        time.sleep(1)

root = tk.Tk()
root.title("PC Performance Monitor")
root.geometry("300x180")
root.attributes("-topmost", True)

l_cpu = tk.Label(root, text="CPU: ...", font=("Arial", 18), fg="blue")
l_cpu.pack(pady=10)

l_gpu = tk.Label(root, text="GPU: ...", font=("Arial", 18), fg="green")
l_gpu.pack(pady=10)

l_ram = tk.Label(root, text="RAM: ...", font=("Arial", 18), fg="red")
l_ram.pack(pady=10)

thread = threading.Thread(target=get_stats, args=(l_cpu, l_gpu, l_ram), daemon=True)
thread.start()

root.mainloop()