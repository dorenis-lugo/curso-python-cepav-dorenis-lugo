# Duracion en segundos de una actividad en horas, minutos y segundos
horas = (input ("ingresa la hora:")) 
minutos = (input ("ingresa los minutos:"))
segundos = (input ("ingresa los segundos:"))
duracion = (int(horas) * 3600) + (int(minutos) * 60) + int(segundos)
print("La duracion de la actividad en segundos es:", duracion)  
