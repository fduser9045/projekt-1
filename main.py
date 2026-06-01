try:
    import psutil
except ImportError:
    print("psutil module not installed. Install it with: pip install psutil")
    raise SystemExit(1)

from datetime import datetime

# Öppnar loggfilen och lägger till ny information längst ner
fil = open("mitt_system.log", "a")

fil.write("\n")
fil.write("===== Systemrapport =====\n")
fil.write("Datum: " + str(datetime.now()) + "\n")

# CPU-användning
cpu = psutil.cpu_percent()
fil.write("CPU-användning: " + str(cpu) + "%\n")

# RAM-användning
ram = psutil.virtual_memory()
fil.write("RAM-användning: " + str(ram.percent) + "%\n")

# Diskinformation
disk = psutil.disk_usage("C:\\")

fil.write("Diskanvändning: " + str(disk.percent) + "%\n")

ledigt_utrymme = round(disk.free / (1024**3), 2)
fil.write("Ledigt diskutrymme: " + str(ledigt_utrymme) + " GB\n")

fil.write("--------------------------\n")

fil.close()

print("Systeminformationen har sparats i mitt_system.log")