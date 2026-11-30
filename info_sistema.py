import os
import platform

print("Sistema:", platform.system(), platform.release())
print("Arquitectura:", platform.machine())
print("Usuario:", os.environ.get("USER", "desconocido"))

