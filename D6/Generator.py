#application receives temperature readings and generates alerts.

def temperature_monitor():

    temperature = yield "Sensor Ready"

    while True:

        if temperature > 40:
            status = "High Temperature Alert"
        else:
            status = "Normal Temperature"

        temperature = yield status


sensor = temperature_monitor()

print(next(sensor))

print(sensor.send(25))
print(sensor.send(45))
print(sensor.send(30))

sensor.close()

print(next(sensor, "Sensor Closed"))

