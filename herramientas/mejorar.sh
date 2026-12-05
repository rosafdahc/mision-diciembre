#!/bin/sh
# Mejora una imagen de Gemini con Real-ESRGAN (C:\Users\rosaf\tools\realesrgan): quita borrosidad y manchas, la agranda x2.
# Uso: sh herramientas/mejorar.sh entrada.jpg salida.png
/c/Users/rosaf/tools/realesrgan/realesrgan-ncnn-vulkan.exe -i "$1" -o "$2" -n realesr-animevideov3 -s 2
