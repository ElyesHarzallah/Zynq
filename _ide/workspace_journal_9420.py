# 2026-12-01T13:34:09.350889200
import vitis

client = vitis.create_client()
client.set_workspace(path="AUfgabe2C")

platform = client.get_component(name="platform")
status = platform.build()

comp = client.get_component(name="GPIO_Interrupt")
comp.build()

vitis.dispose()

vitis.dispose()

