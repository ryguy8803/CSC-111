import math

def find_storage_efficiency(volume, surface_area):
    stoeff = volume / surface_area
    return stoeff

def find_volume(radius, height):
    volume = math.pi * radius ** 2 * height
    return volume

def find_surface_area(radius, height):
    surface_area = 2 * math.pi * radius * (radius + height)
    return surface_area 

with open('filee.txt', 'r') as f:
    for line in f:
        parts = line.strip().split(',')
        name = (parts[0])
        radius = float(parts[1])
        height = float(parts[2])
        cost = float(parts[3])
        volume = find_volume(radius, height)
        surface_area = find_surface_area(radius, height)
        stoeff = find_storage_efficiency(volume, surface_area)
        print(f"{name} {stoeff:.2f}")

        
        


