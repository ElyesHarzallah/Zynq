# 2026-12-01T14:33:56.674643900
import vitis

client = vitis.create_client()
client.set_workspace(path="AUfgabe2C")

client.delete_component(name="GPIO_Interrupt")

client.delete_component(name="componentName")

comp = client.create_app_component(name="hello_world",platform = "$COMPONENT_LOCATION/../platform/export/platform/platform.xpfm",domain = "standalone_ps7_cortexa9_0",template = "hello_world")

platform = client.get_component(name="platform")
status = platform.build()

comp = client.get_component(name="hello_world")
comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

