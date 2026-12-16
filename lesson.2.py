def check_temperature(temp):
    if temp>=40:
        return "High Temperature"
    elif temp>=30:
        return "Temperature Rising"
    elif temp<=15:
        return "Temperature Low"
    else:
        return "Normal"
temperatures=[25,35,45]
for temp in temperatures:
    print("Temperature:{temp}",check_temperature(temp))
def check_himodity(himodity):
    if himodity>=50:
        return "High Himodify"
    elif himodity>=40:
        return "Himodify Rising"
    elif himodity<=15:
        return "Himodify Low"
    else:
        return "Normal"
himoditys=[25,35,45]
for himodity in himoditys:
    print("Himodify:{himodity}",check_himodity(himodity))
def check_water_level(level):
    if level>=40:
        return "High Level"
    elif level>=30:
        return "Level Rising"
    elif level<=15:
        return "Level Low"
    else:
        return "Normal"
levels=[25,35,45]
for level in levels:
    print("Level:{level}",check_water_level(level))
def calculate_energy(voltage,current,hours):
    energy=voltage*current*hours
    print("ENERGY",energy)
    voltage(24,10)
def generate_alert(statuses,temp):
    if temp>=50:
        print("Warning: PLZ SHUTDOWN YOUR DEVICE")
        display_dashboard(statuses)
def display_dashboard(statuses):
    print("--- Device Dashboard ---")
    for key, value in statuses.items():
        print(f"{key}: {value}")