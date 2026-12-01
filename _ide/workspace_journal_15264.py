# 2026-12-01T12:04:44.287463700
import vitis

client = vitis.create_client()
client.set_workspace(path="AUfgabe2C")

platform = client.create_platform_component(name = "platform",hw_design = "$COMPONENT_LOCATION/../../Aufgabe2/design_1_wrapperAufgabe2.xsa",os = "standalone",cpu = "ps7_cortexa9_0",domain_name = "standalone_ps7_cortexa9_0",compiler = "gcc")

comp = client.create_app_component(name="GPIO_Interrupt",platform = "$COMPONENT_LOCATION/../platform/export/platform/platform.xpfm",domain = "standalone_ps7_cortexa9_0",template = "hello_world")

platform = client.get_component(name="platform")
status = platform.build()

comp = client.get_component(name="GPIO_Interrupt")
comp.build()

status = platform.build()

comp.build()

status = platform.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.update_hw(hw_design = "E:\project\Aufgabe2\design_1_wrapper.xsa")

status = platform.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

comp = client.create_app_component(name="My_GPIO_Interrupt",platform = "$COMPONENT_LOCATION/../platform/export/platform/platform.xpfm",domain = "standalone_ps7_cortexa9_0")

client.delete_component(name="My_GPIO_Interrupt")

comp = client.clone_component(name="GPIO_Interrupt",new_name="MY_GPIO_Interrupt")

status = platform.build()

comp = client.get_component(name="MY_GPIO_Interrupt")
comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp = client.get_component(name="GPIO_Interrupt")
comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp = client.get_component(name="MY_GPIO_Interrupt")
comp.build()

status = platform.build()

comp = client.get_component(name="GPIO_Interrupt")
comp.build()

status = platform.build()

comp = client.get_component(name="MY_GPIO_Interrupt")
comp.build()

vitis.dispose()

